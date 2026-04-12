#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROCESSED_ROOT = ROOT / 'data' / 'processed' / 'news_radar'
RAW_ROOT = ROOT / 'data' / 'raw' / 'news'
EVENT_BASKET_RULES = ROOT / 'config' / 'news_radar_event_basket_rules.csv'

URGENCY = {'S': 40, 'A': 30, 'B': 20, 'C': 10}
SOURCE_TIER = {'Tier 1': 30, 'Tier 2A': 20, 'Tier 2B': 10, 'Tier 3': 0}
CONFIRMED = {'已确认': 20, '已交叉验证': 15, '待确认': 8, '推断': 0}
PUBLISHABLE = {'ready': 8, 'needs_confirmation': 0}
PRICE_MAPPING = {'已验证': 12, '部分验证': 6, '未验证': 0}
RISK_DIRECTION_BONUS = {
    'risk_off': 8,
    'risk_on': 6,
    'oil_up': 8,
    'rate_up': 8,
    'usd_up': 6,
    'gold_up': 5,
}


def load_quotes(day: str) -> dict[str, dict[str, str]]:
    path = RAW_ROOT / day / 'jin10_key_quotes.json'
    if not path.exists():
        return {}
    try:
        payload = json.loads(path.read_text(encoding='utf-8'))
        return payload if isinstance(payload, dict) else {}
    except Exception:  # noqa: BLE001
        return {}


def load_official_checks(day: str) -> dict[tuple[str, str], dict[str, str]]:
    path = PROCESSED_ROOT / day / 'official_confirmation_checks.csv'
    if not path.exists():
        return {}
    with path.open(newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    indexed: dict[tuple[str, str], dict[str, str]] = {}
    for row in rows:
        dedupe_key = row.get('dedupe_key', '').strip()
        headline = row.get('headline', '').strip()
        if dedupe_key and headline:
            indexed[(dedupe_key, headline)] = row
    return indexed


def load_price_baskets(day: str) -> dict[str, dict[str, str]]:
    path = PROCESSED_ROOT / day / 'price_mapping_baskets.csv'
    if not path.exists():
        return {}
    with path.open(newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    return {row.get('basket_name', '').strip(): row for row in rows if row.get('basket_name', '').strip()}


def load_event_basket_rules() -> list[dict[str, str]]:
    if not EVENT_BASKET_RULES.exists():
        return []
    with EVENT_BASKET_RULES.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def quote_change(quotes: dict[str, dict[str, str]], code: str) -> float | None:
    payload = quotes.get(code)
    if not isinstance(payload, dict):
        return None
    if payload.get('status') and str(payload.get('status')) != '200':
        return None
    try:
        return float(str(payload.get('ups_percent', '')).strip())
    except ValueError:
        return None


def assess_price_mapping(row: dict[str, str], quotes: dict[str, dict[str, str]]) -> str:
    key = (row.get('dedupe_key') or '').strip()
    risk_direction = (row.get('risk_direction') or '').strip()

    oil = quote_change(quotes, 'USOIL')
    gold = quote_change(quotes, 'XAUUSD')
    usd = quote_change(quotes, 'USDJPY')

    signals: dict[str, int] = {}

    def apply_signal(label: str, value: float | None, strong_min: float, weak_min: float) -> None:
        if value is None:
            return
        if value >= strong_min:
            signals[label] = max(signals.get(label, 0), 2)
        elif value >= weak_min:
            signals[label] = max(signals.get(label, 0), 1)

    if key == 'commodity.oil' or risk_direction == 'oil_up':
        apply_signal('oil', oil, 1.0, 0.3)
    if key == 'commodity.gold' or risk_direction == 'gold_up':
        apply_signal('gold', gold, 0.8, 0.2)
    if key.startswith('geopolitics.middle-east') or risk_direction == 'risk_off':
        apply_signal('oil', oil, 1.0, 0.5)
        apply_signal('gold', gold, 0.8, 0.2)
        apply_signal('usd', usd, 0.3, 0.1)
    if risk_direction == 'risk_on':
        if oil is not None and oil <= -0.5:
            signals['oil'] = max(signals.get('oil', 0), 1)
        if gold is not None and gold <= -0.3:
            signals['gold'] = max(signals.get('gold', 0), 1)
        if usd is not None and usd <= -0.1:
            signals['usd'] = max(signals.get('usd', 0), 1)
    if key.startswith('macro.') or risk_direction in {'rate_up', 'usd_up'}:
        apply_signal('usd', usd, 0.2, 0.05)

    strong = sum(1 for score in signals.values() if score == 2)
    weak = sum(1 for score in signals.values() if score == 1)

    if strong >= 2:
        return '已验证'
    if strong >= 1 or weak >= 2:
        return '部分验证'
    return '未验证'


def parse_event_date(row: dict[str, str]) -> str:
    raw = (row.get('timestamp') or '').strip()
    if not raw:
        return ''
    return raw[:10].replace('-', '')


def matched_event_rules(row: dict[str, str], rules: list[dict[str, str]]) -> list[dict[str, str]]:
    key = (row.get('dedupe_key') or '').strip()
    event_type = (row.get('event_type') or '').strip()
    risk_direction = (row.get('risk_direction') or '').strip()
    matched: list[dict[str, str]] = []
    for rule in rules:
        field = (rule.get('match_field') or '').strip()
        mode = (rule.get('match_mode') or '').strip()
        value = (rule.get('match_value') or '').strip()
        target = ''
        if field == 'dedupe_key':
            target = key
        elif field == 'event_type':
            target = event_type
        elif field == 'risk_direction':
            target = risk_direction
        if not target:
            continue
        if mode == 'exact' and target == value:
            matched.append(rule)
        elif mode == 'prefix' and target.startswith(value):
            matched.append(rule)
    return matched


def directional_basket_expectations(row: dict[str, str], rules: list[dict[str, str]]) -> tuple[dict[str, int], int]:
    expectations: dict[str, int] = {}
    min_hits = 2
    matched = matched_event_rules(row, rules)
    for rule in matched:
        try:
            min_hits = max(min_hits, int(rule.get('min_aligned_hits', '0') or 0))
        except ValueError:
            pass
        for item in (rule.get('positive_baskets') or '').split('|'):
            item = item.strip()
            if item:
                expectations[item] = 1
        for item in (rule.get('negative_baskets') or '').split('|'):
            item = item.strip()
            if item:
                expectations[item] = -1
    if matched:
        return expectations, min_hits

    fallback: dict[str, int] = {}
    for field in ['affected_themes', 'affected_ahk_assets']:
        for item in (row.get(field, '') or '').split('|'):
            item = item.strip()
            if item:
                fallback[item] = 1
    return fallback, 2


def basket_avg_pct(basket: dict[str, str]) -> float | None:
    try:
        return float((basket.get('avg_pct_chg') or '').strip())
    except ValueError:
        return None


def assess_equity_mapping(row: dict[str, str], baskets: dict[str, dict[str, str]], rules: list[dict[str, str]]) -> str:
    if not baskets:
        return '未验证'
    event_date = parse_event_date(row)
    expectations, min_hits = directional_basket_expectations(row, rules)
    if not expectations:
        return '未验证'
    aligned_strong = 0
    aligned_partial = 0
    for name, direction in expectations.items():
        basket = baskets.get(name)
        if not basket:
            continue
        latest_trade_date = (basket.get('latest_trade_date') or '').strip()
        if event_date and latest_trade_date and latest_trade_date < event_date:
            continue
        avg_pct = basket_avg_pct(basket)
        if avg_pct is None:
            continue
        if direction > 0:
            if avg_pct >= 1.0:
                aligned_strong += 1
            elif avg_pct >= 0.4:
                aligned_partial += 1
        else:
            if avg_pct <= -1.0:
                aligned_strong += 1
            elif avg_pct <= -0.4:
                aligned_partial += 1
    if aligned_strong >= min_hits or (aligned_strong >= 1 and aligned_strong + aligned_partial >= min_hits):
        return '已验证'
    if aligned_strong >= 1 or aligned_partial >= min_hits:
        return '部分验证'
    return '未验证'


def derive_status(group: list[dict[str, str]]) -> tuple[str, str, str, str]:
    source_names: set[str] = set()
    has_tier1 = False
    has_cross_source = False
    price_mapping_values: set[str] = set()
    official_hit_count = 0
    official_hit_sources: set[str] = set()

    for row in group:
        source = (row.get('source') or '').strip()
        if source:
            source_names.add(source)
        if (row.get('source_tier') or '').strip() == 'Tier 1':
            has_tier1 = True
        if (row.get('confirmed_status') or '').strip() in {'已确认', '已交叉验证'}:
            has_cross_source = True
        price_mapping = (row.get('price_mapping_status') or '').strip()
        if price_mapping:
            price_mapping_values.add(price_mapping)
        try:
            official_hit_count = max(official_hit_count, int(row.get('official_hit_count', '0') or 0))
        except ValueError:
            pass
        for item in (row.get('official_hit_sources') or '').split('|'):
            item = item.strip()
            if item:
                official_hit_sources.add(item)

    source_count = str(len(source_names) or 1)
    price_mapping_status = '未验证'
    if '已验证' in price_mapping_values:
        price_mapping_status = '已验证'
    elif '部分验证' in price_mapping_values:
        price_mapping_status = '部分验证'

    if official_hit_count > 0:
        sources = ' / '.join(sorted(official_hit_sources)) if official_hit_sources else '官方源'
        return '已确认', f'已命中官方确认源：{sources}', source_count, price_mapping_status

    if has_tier1:
        return '已确认', '已出现 Tier 1 官方原文或一手披露', source_count, price_mapping_status

    if len(source_names) >= 2 and price_mapping_status in {'已验证', '部分验证'}:
        return '已交叉验证', f'已具备至少 2 个独立来源，且价格映射{price_mapping_status}', source_count, price_mapping_status

    if len(source_names) >= 2:
        return '待确认', '已有多来源线索，但价格映射尚未验证或缺官方确认', source_count, price_mapping_status

    return '待确认', '当前仅单一发现源，待更多来源或官方确认', source_count, price_mapping_status


def score_row(row: dict[str, str]) -> int:
    score = 0
    score += URGENCY.get(row.get('urgency', '').strip(), 0)
    score += SOURCE_TIER.get(row.get('source_tier', '').strip(), 0)
    score += CONFIRMED.get(row.get('confirmed_status', '').strip(), 0)
    score += PUBLISHABLE.get(row.get('publishable_status', '').strip(), 0)
    score += PRICE_MAPPING.get(row.get('price_mapping_status', '').strip(), 0)
    if row.get('current_anchor_match', '').strip().lower() in {'y', 'yes', 'true', '1'}:
        score += 20
    if row.get('needs_followup', '').strip().lower() in {'y', 'yes', 'true', '1'}:
        score += 5
    if row.get('confirmation_source_ids', '').strip():
        score += 5
    risk_direction = row.get('risk_direction', '').strip()
    score += RISK_DIRECTION_BONUS.get(risk_direction, 0)
    first_assets = row.get('first_impact_assets', '')
    if any(k in first_assets for k in ['原油', '黄金', '美元', '美债', '股指期货', '航运']):
        score += 10
    return score


def main() -> None:
    parser = argparse.ArgumentParser(description='Score overnight news radar events and sort by priority.')
    parser.add_argument('--date', default=str(date.today()), help='Target date, format YYYY-MM-DD')
    parser.add_argument('--use-official-checks', action='store_true', help='Include official confirmation checks in status derivation')
    args = parser.parse_args()
    quotes = load_quotes(args.date)
    price_baskets = load_price_baskets(args.date)
    event_basket_rules = load_event_basket_rules()
    official_checks = load_official_checks(args.date) if args.use_official_checks else {}

    day_dir = PROCESSED_ROOT / args.date
    in_file = day_dir / 'overnight_events.csv'
    out_file = day_dir / 'overnight_events_scored.csv'
    queue_file = day_dir / 'confirmation_queue.csv'
    if not in_file.exists():
        raise SystemExit(f'missing input: {in_file}')

    with in_file.open(newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fieldnames = list(reader.fieldnames or [])

    for extra in ['priority_score', 'duplicate_count', 'status_reason', 'corroboration_source_count', 'price_mapping_status', 'official_hit_count', 'official_hit_sources']:
        if extra not in fieldnames:
            fieldnames = fieldnames + [extra]

    for row in rows:
        official_row = official_checks.get(((row.get('dedupe_key') or '').strip(), (row.get('headline') or '').strip()), {})
        row['official_hit_count'] = official_row.get('official_hit_count', '0')
        row['official_hit_sources'] = official_row.get('matched_sources', '')
        quote_status = assess_price_mapping(row, quotes)
        equity_status = assess_equity_mapping(row, price_baskets, event_basket_rules)
        if '已验证' in {quote_status, equity_status}:
            row['price_mapping_status'] = '已验证'
        elif '部分验证' in {quote_status, equity_status}:
            row['price_mapping_status'] = '部分验证'
        else:
            row['price_mapping_status'] = '未验证'
        row['priority_score'] = str(score_row(row))

    deduped: dict[str, dict[str, str]] = {}
    dup_counts: dict[str, int] = {}
    grouped_rows: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        key = (row.get('dedupe_key') or row.get('headline') or '').strip()
        dup_counts[key] = dup_counts.get(key, 0) + 1
        grouped_rows.setdefault(key, []).append(row)
        prev = deduped.get(key)
        if prev is None or int(row['priority_score']) > int(prev['priority_score']):
            deduped[key] = row

    rows = list(deduped.values())
    for row in rows:
        key = (row.get('dedupe_key') or row.get('headline') or '').strip()
        row['duplicate_count'] = str(dup_counts.get(key, 1))
        confirmed_status, status_reason, corroboration_source_count, price_mapping_status = derive_status(grouped_rows.get(key, [row]))
        row['confirmed_status'] = confirmed_status
        row['status_reason'] = status_reason
        row['corroboration_source_count'] = corroboration_source_count
        row['price_mapping_status'] = price_mapping_status
        row['publishable_status'] = 'ready' if confirmed_status in {'已确认', '已交叉验证'} else 'needs_confirmation'
        row['priority_score'] = str(score_row(row))

    rows.sort(key=lambda r: int(r['priority_score']), reverse=True)

    with out_file.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    queue_fields = [
        'dedupe_key', 'headline', 'confirmed_status', 'status_reason', 'corroboration_source_count', 'price_mapping_status', 'official_hit_count', 'official_hit_sources', 'urgency', 'confirmation_target',
        'confirmation_source_ids', 'confirmation_urls', 'priority_score',
        'duplicate_count', 'publishable_status', 'needs_followup',
    ]
    with queue_file.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=queue_fields)
        writer.writeheader()
        for row in rows:
            try:
                priority_score = int(row.get('priority_score', '0') or 0)
            except ValueError:
                priority_score = 0
            if row.get('publishable_status') == 'needs_confirmation' and (row.get('needs_followup') or '').upper() == 'Y' and priority_score >= 50:
                writer.writerow({k: row.get(k, '') for k in queue_fields})

    print(f'scored_rows={len(rows)}')
    print(f'output={out_file}')
    print(f'confirmation_queue={queue_file}')
    top = [r for r in rows if int(r['priority_score']) >= 60][:5]
    print('top_candidates=')
    for row in top:
        suffix = f" x{row.get('duplicate_count','1')}" if row.get('duplicate_count','1') != '1' else ''
        print(f"- {row.get('headline','')} :: {row['priority_score']}{suffix}")


if __name__ == '__main__':
    main()
