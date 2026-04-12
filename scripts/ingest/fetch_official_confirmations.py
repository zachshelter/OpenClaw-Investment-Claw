#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import html
import json
import re
from datetime import date, datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin, urlparse
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[2]
RAW_ROOT = ROOT / 'data' / 'raw' / 'news'
PROCESSED_ROOT = ROOT / 'data' / 'processed' / 'news_radar'
REGISTRY = ROOT / 'config' / 'news_radar_official_sources.csv'


def canonical_confirmation_key(dedupe_key: str) -> str:
    if dedupe_key in {
        'geopolitics.middle-east.us-iran-progress',
        'geopolitics.middle-east.us-iran-breakdown',
        'geopolitics.middle-east.us-iran-stalemate',
    }:
        return 'geopolitics.middle-east.us-iran-talks'
    return dedupe_key

KEYWORDS_BY_KEY = {
    'geopolitics.middle-east.hormuz': ['hormuz', 'strait', 'iran', 'shipping', 'maritime'],
    'geopolitics.middle-east.us-iran-talks': ['iran', 'talk', 'talks', 'negotiat', 'nuclear', 'sanction'],
    'commodity.oil': ['oil', 'crude', 'opec', 'eia', 'energy'],
    'commodity.gold': ['gold', 'bullion', 'precious'],
    'macro.inflation': ['cpi', 'inflation', 'ppi', 'prices'],
    'macro.jobs': ['jobs', 'employment', 'payroll', 'labor'],
    'macro.credit-growth': ['gdp', 'm2', 'credit', 'social financing'],
    'policy.chip': ['chip', 'chips', 'semiconductor', 'export', 'technology'],
    'policy.drug': ['drug', 'medicine', 'approval', 'clinical', 'health'],
}

PHRASES_BY_KEY = {
    'geopolitics.middle-east.hormuz': ['strait of hormuz', 'hormuz'],
    'geopolitics.middle-east.us-iran-talks': ['iran talks', 'talks with iran', 'iran nuclear'],
    'commodity.oil': ['oil market report', 'weekly petroleum status report'],
    'macro.inflation': ['consumer price index', 'producer price index', 'cpi', 'ppi'],
    'macro.jobs': ['employment situation', 'nonfarm payroll', 'jobs report'],
    'macro.credit-growth': ['gross domestic product', 'social financing', 'money supply'],
    'policy.chip': ['export control', 'export controls', 'semiconductor', 'entity list'],
    'policy.drug': ['drug approval', 'clinical trial', 'reimbursement drug list'],
}

MIN_KEYWORD_HITS_BY_KEY = {
    'geopolitics.middle-east.hormuz': 2,
    'geopolitics.middle-east.us-iran-talks': 2,
    'macro.inflation': 2,
    'macro.jobs': 2,
    'macro.credit-growth': 2,
    'policy.chip': 2,
    'policy.drug': 2,
}

GENERIC_LINK_HINTS = [
    'news', 'press', 'release', 'statement', 'brief', 'briefing', 'article', 'announcement',
    'speech', 'remarks', 'report', 'update', 'latest', 'media', 'petroleum', 'shipping',
]


class AnchorParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: list[dict[str, str]] = []
        self._href: str | None = None
        self._chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs) -> None:
        if tag.lower() == 'a':
            href = dict(attrs).get('href')
            if href:
                self._href = href
                self._chunks = []

    def handle_data(self, data: str) -> None:
        if self._href is not None:
            self._chunks.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == 'a' and self._href is not None:
            text = ' '.join(part.strip() for part in self._chunks if part.strip())
            self.links.append({'href': self._href, 'text': text})
            self._href = None
            self._chunks = []


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def strip_html(text: str) -> str:
    text = re.sub(r'(?is)<script.*?>.*?</script>', ' ', text)
    text = re.sub(r'(?is)<style.*?>.*?</style>', ' ', text)
    text = re.sub(r'(?s)<[^>]+>', ' ', text)
    text = html.unescape(text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def fetch_url(url: str, timeout: int) -> tuple[int, str, str, str]:
    req = Request(url, headers={
        'User-Agent': 'Mozilla/5.0 OpenClaw Official Confirmation Probe',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,text/xml;q=0.8,*/*;q=0.7',
    })
    with urlopen(req, timeout=timeout) as resp:
        body = resp.read()
        content_type = resp.headers.get('Content-Type', '')
        final_url = resp.geturl()
        status = getattr(resp, 'status', 200)
    text = body.decode('utf-8', errors='replace')
    return status, content_type, final_url, text


def title_from_html(page: str) -> str:
    match = re.search(r'(?is)<title[^>]*>(.*?)</title>', page)
    return strip_html(match.group(1)) if match else ''


def headline_allows_official_hit(dedupe_key: str, headline: str) -> bool:
    dedupe_key = canonical_confirmation_key(dedupe_key)
    headline = headline.lower()
    if dedupe_key == 'commodity.oil':
        return any(token in headline for token in ['opec', 'eia', '月度原油市场报告', '石油市场报告', '库存', '产量', 'oil market report', 'petroleum status'])
    return True


def match_official_page(dedupe_key: str, headline: str, page_text: str) -> tuple[bool, list[str], list[str]]:
    dedupe_key = canonical_confirmation_key(dedupe_key)
    lowered = page_text.lower()
    keywords = KEYWORDS_BY_KEY.get(dedupe_key, [])
    phrases = PHRASES_BY_KEY.get(dedupe_key, [])
    matched_keywords = [kw for kw in keywords if kw in lowered]
    matched_phrases = [ph for ph in phrases if ph in lowered]
    matched_keywords = list(dict.fromkeys(matched_keywords))
    matched_phrases = list(dict.fromkeys(matched_phrases))
    min_keyword_hits = MIN_KEYWORD_HITS_BY_KEY.get(dedupe_key, 99)
    hit = headline_allows_official_hit(dedupe_key, headline) and (bool(matched_phrases) or len(matched_keywords) >= min_keyword_hits)
    return hit, matched_keywords, matched_phrases


def same_host(a: str, b: str) -> bool:
    return urlparse(a).netloc == urlparse(b).netloc


def extract_candidate_links(page: str, base_url: str, dedupe_key: str, max_links: int) -> list[dict[str, str]]:
    parser = AnchorParser()
    parser.feed(page)
    dedupe_key = canonical_confirmation_key(dedupe_key)
    keywords = KEYWORDS_BY_KEY.get(dedupe_key, [])
    phrases = PHRASES_BY_KEY.get(dedupe_key, [])
    candidates: list[tuple[int, dict[str, str]]] = []
    seen: set[str] = set()

    for link in parser.links:
        href = (link.get('href') or '').strip()
        if not href or href.startswith('#') or href.startswith('javascript:') or href.startswith('mailto:'):
            continue
        full_url = urljoin(base_url, href)
        if not full_url.startswith(('http://', 'https://')):
            continue
        if not same_host(base_url, full_url):
            continue
        normalized = full_url.split('#')[0]
        if normalized in seen:
            continue
        seen.add(normalized)

        text = (link.get('text') or '').strip()
        combined = f"{normalized.lower()} {text.lower()}"
        score = 0
        score += sum(3 for phrase in phrases if phrase in combined)
        score += sum(1 for kw in keywords if kw in combined)
        score += sum(1 for hint in GENERIC_LINK_HINTS if hint in combined)
        if re.search(r'/20\d\d/', normalized):
            score += 2
        if any(ext in normalized.lower() for ext in ['.pdf', '.jpg', '.png', '.zip']):
            score -= 3
        if score <= 0:
            continue
        candidates.append((score, {'url': normalized, 'anchor_text': text}))

    candidates.sort(key=lambda item: item[0], reverse=True)
    return [item[1] for item in candidates[:max_links]]


def log_payload(raw_log, payload: dict[str, object]) -> None:
    raw_log.write(json.dumps(payload, ensure_ascii=False) + '\n')


def main() -> None:
    parser = argparse.ArgumentParser(description='Fetch official confirmation pages for queued events.')
    parser.add_argument('--date', default=str(date.today()), help='Target date, format YYYY-MM-DD')
    parser.add_argument('--limit', type=int, default=12, help='Max number of queued events to probe')
    parser.add_argument('--per-event', type=int, default=3, help='Max official source URLs to probe per event')
    parser.add_argument('--candidate-links', type=int, default=4, help='Max same-site candidate links to probe per source')
    parser.add_argument('--timeout', type=int, default=15, help='Per-request timeout seconds')
    args = parser.parse_args()

    day = args.date
    raw_dir = RAW_ROOT / day
    processed_dir = PROCESSED_ROOT / day
    raw_dir.mkdir(parents=True, exist_ok=True)
    processed_dir.mkdir(parents=True, exist_ok=True)

    queue_rows = load_csv(processed_dir / 'confirmation_queue.csv')
    registry_rows = load_csv(REGISTRY)
    registry = {row['source_id']: row for row in registry_rows}

    selected = [row for row in queue_rows if (row.get('needs_followup') or '').upper() == 'Y'][: args.limit]
    raw_log_path = raw_dir / 'official_confirmation_fetches.jsonl'
    summary_path = processed_dir / 'official_confirmation_checks.csv'
    md_path = processed_dir / 'official_confirmation_summary.md'

    summary_rows: list[dict[str, str]] = []
    raw_log_path.write_text('', encoding='utf-8')

    with raw_log_path.open('a', encoding='utf-8') as raw_log:
        for row in selected:
            dedupe_key = row.get('dedupe_key', '')
            headline = row.get('headline', '')
            source_ids = [s for s in (row.get('confirmation_source_ids', '') or '').split('|') if s]
            urls = [u for u in (row.get('confirmation_urls', '') or '').split('|') if u]
            probes = list(zip(source_ids, urls))[: args.per_event]

            checked = 0
            reachable = 0
            hits = 0
            matched_source_ids: list[str] = []
            matched_sources: list[str] = []
            matched_urls: list[str] = []
            notes: list[str] = []

            for source_id, url in probes:
                checked += 1
                source_name = registry.get(source_id, {}).get('source_name', source_id)
                base_payload = {
                    'fetched_at': datetime.now().isoformat(timespec='seconds'),
                    'dedupe_key': dedupe_key,
                    'headline': headline,
                    'source_id': source_id,
                    'source_name': source_name,
                    'url': url,
                }
                try:
                    status, content_type, final_url, page = fetch_url(url, args.timeout)
                    reachable += 1
                    plain_text = strip_html(page)[:5000]
                    page_title = title_from_html(page)
                    hit, matched_keywords, matched_phrases = match_official_page(dedupe_key, headline, plain_text)
                    homepage_hit = hit
                    best_url = final_url
                    best_title = page_title
                    best_keywords = matched_keywords
                    best_phrases = matched_phrases
                    best_preview = plain_text[:600]

                    candidate_hits = 0
                    candidate_links = extract_candidate_links(page, final_url, dedupe_key, args.candidate_links)
                    if not hit and candidate_links:
                        for candidate in candidate_links:
                            candidate_url = candidate['url']
                            try:
                                c_status, c_content_type, c_final_url, c_page = fetch_url(candidate_url, args.timeout)
                                c_text = strip_html(c_page)[:5000]
                                c_title = title_from_html(c_page)
                                c_hit, c_keywords, c_phrases = match_official_page(dedupe_key, headline, c_text)
                                log_payload(raw_log, {
                                    **base_payload,
                                    'probe_type': 'candidate',
                                    'candidate_url': candidate_url,
                                    'anchor_text': candidate.get('anchor_text', ''),
                                    'status': 'ok',
                                    'http_status': c_status,
                                    'content_type': c_content_type,
                                    'final_url': c_final_url,
                                    'page_title': c_title,
                                    'matched_keywords': c_keywords,
                                    'matched_phrases': c_phrases,
                                    'hit': c_hit,
                                    'preview': c_text[:600],
                                })
                                if c_hit:
                                    hit = True
                                    candidate_hits += 1
                                    best_url = c_final_url
                                    best_title = c_title
                                    best_keywords = c_keywords
                                    best_phrases = c_phrases
                                    best_preview = c_text[:600]
                                    break
                            except HTTPError as exc:
                                log_payload(raw_log, {
                                    **base_payload,
                                    'probe_type': 'candidate',
                                    'candidate_url': candidate_url,
                                    'anchor_text': candidate.get('anchor_text', ''),
                                    'status': 'http_error',
                                    'http_status': exc.code,
                                    'error': exc.reason,
                                })
                            except URLError as exc:
                                log_payload(raw_log, {
                                    **base_payload,
                                    'probe_type': 'candidate',
                                    'candidate_url': candidate_url,
                                    'anchor_text': candidate.get('anchor_text', ''),
                                    'status': 'url_error',
                                    'error': str(exc.reason),
                                })
                            except Exception as exc:  # noqa: BLE001
                                log_payload(raw_log, {
                                    **base_payload,
                                    'probe_type': 'candidate',
                                    'candidate_url': candidate_url,
                                    'anchor_text': candidate.get('anchor_text', ''),
                                    'status': 'error',
                                    'error': str(exc),
                                })

                    if hit:
                        hits += 1
                        matched_source_ids.append(source_id)
                        matched_sources.append(source_name)
                        matched_urls.append(best_url)
                    log_payload(raw_log, {
                        **base_payload,
                        'probe_type': 'homepage',
                        'status': 'ok',
                        'http_status': status,
                        'content_type': content_type,
                        'final_url': final_url,
                        'page_title': best_title,
                        'matched_keywords': best_keywords,
                        'matched_phrases': best_phrases,
                        'hit': hit,
                        'homepage_hit': homepage_hit,
                        'candidate_hits': candidate_hits,
                        'preview': best_preview,
                    })
                except HTTPError as exc:
                    log_payload(raw_log, {**base_payload, 'probe_type': 'homepage', 'status': 'http_error', 'http_status': exc.code, 'error': exc.reason})
                    notes.append(f'{source_name}:{exc.code}')
                except URLError as exc:
                    log_payload(raw_log, {**base_payload, 'probe_type': 'homepage', 'status': 'url_error', 'error': str(exc.reason)})
                    notes.append(f'{source_name}:url_error')
                except Exception as exc:  # noqa: BLE001
                    log_payload(raw_log, {**base_payload, 'probe_type': 'homepage', 'status': 'error', 'error': str(exc)})
                    notes.append(f'{source_name}:error')

            summary_rows.append({
                'dedupe_key': dedupe_key,
                'headline': headline,
                'checked_source_count': str(checked),
                'reachable_source_count': str(reachable),
                'official_hit_count': str(hits),
                'matched_source_ids': '|'.join(dict.fromkeys(matched_source_ids)),
                'matched_sources': '|'.join(dict.fromkeys(matched_sources)),
                'matched_urls': '|'.join(dict.fromkeys(matched_urls)),
                'fetch_status': 'official_hit' if hits else ('reachable_no_hit' if reachable else 'unreachable'),
                'notes': ';'.join(notes),
            })

    fieldnames = [
        'dedupe_key', 'headline', 'checked_source_count', 'reachable_source_count', 'official_hit_count',
        'matched_source_ids', 'matched_sources', 'matched_urls', 'fetch_status', 'notes'
    ]
    with summary_path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(summary_rows)

    lines = [f'# Official Confirmation Summary｜{day}', '']
    if not summary_rows:
        lines.append('- 当前无待抓取确认队列。')
    else:
        for row in summary_rows:
            lines.append(f"## {row['dedupe_key']}")
            lines.append(f"- headline：{row['headline']}")
            lines.append(f"- checked / reachable / hits：{row['checked_source_count']} / {row['reachable_source_count']} / {row['official_hit_count']}")
            lines.append(f"- status：{row['fetch_status']}")
            if row['matched_sources']:
                lines.append(f"- matched_sources：{row['matched_sources']}")
            if row['matched_urls']:
                lines.append(f"- matched_urls：{row['matched_urls']}")
            if row['notes']:
                lines.append(f"- notes：{row['notes']}")
            lines.append('')
    md_path.write_text('\n'.join(lines) + '\n', encoding='utf-8')

    print(f'output={summary_path}')
    print(f'raw_log={raw_log_path}')
    print(f'summary_md={md_path}')
    print(f'rows={len(summary_rows)}')


if __name__ == '__main__':
    main()
