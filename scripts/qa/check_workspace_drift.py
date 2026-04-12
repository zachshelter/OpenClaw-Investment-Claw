#!/usr/bin/env python3
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

HEADER_PAIRS = [
    (ROOT / 'data/templates/universe_master.csv', ROOT / 'data/processed/universe/universe_master.csv'),
    (ROOT / 'data/templates/candidate_pool.csv', ROOT / 'data/processed/universe/candidate_pool.csv'),
    (ROOT / 'data/templates/etf_watchlist.csv', ROOT / 'data/processed/universe/etf_watchlist.csv'),
]

CSV_REQUIRED_FIELDS = {
    ROOT / 'data/processed/universe/candidate_pool.csv': [
        'rating', 'action', 'time_horizon', 'key_catalyst', 'catalyst_date',
        'key_risk', 'invalidation', 'last_change_date', 'last_change_reason',
        'owner', 'next_review_date'
    ],
    ROOT / 'data/processed/universe/etf_watchlist.csv': [
        'rating', 'action', 'time_horizon', 'key_catalyst', 'catalyst_date',
        'key_risk', 'invalidation', 'last_change_date', 'last_change_reason',
        'owner', 'next_review_date'
    ],
}

CURRENT_TRUTH_FORBIDDEN_TEXT = {
    ROOT / 'PROJECT_STATE.md': ['四个子主题'],
    ROOT / 'research/sectors/current_overview.md': ['四个子主题', 'AI服务器/存储/ODM'],
    ROOT / 'research/macro/market_state.md': ['四个子主题', 'AI服务器/存储/ODM'],
    ROOT / 'research/sectors/sector_temperature.md': ['四个子主题', 'AI服务器/存储/ODM'],
    ROOT / 'templates/candidate_pool_template.md': ['C 组（储备观察）：'],
    ROOT / 'data/processed/universe/candidate_pool.csv': ['四个子主题', 'AI服务器/存储/ODM'],
}

CURRENT_CARD_GLOB = ROOT / 'research/tickers'
CURRENT_CARD_FORBIDDEN = ['四个子主题', 'AI服务器/存储/ODM']

# 历史归档和历史变化记录默认不纳入残留词阻断范围
HISTORICAL_EXCLUDE_GLOBS = [
    'outputs/**',
    'memory/**',
    'research/sectors/history/**',
    'research/universe/weekly_pool_review_*.md',
    'research/tickers/*/*/thesis_change_log.md',
    'research/tickers/*/*/event_log.md',
]

# 对少数明确保留历史快照意义的文件做显式白名单，便于以后放宽扫描范围时仍有边界
KEYWORD_ALLOWLIST = {
    ROOT / 'outputs/daily/2026-04-12/ai_compute_theme_split_v1.md': ['四个子主题', 'AI服务器/存储/ODM'],
    ROOT / 'outputs/daily/2026-04-12/mainline_priority_recalc.md': ['四个子主题', 'AI服务器/存储/ODM'],
    ROOT / 'qa/checklists/structure_change_sync_checklist.md': ['四个子主题', 'AI服务器/存储/ODM'],
}

CURRENT_OVERVIEW_PATH = ROOT / 'research/sectors/current_overview.md'
SUMMARY_PREFIX = '当前研究资源应按 **'
SUMMARY_SUFFIX = '** 排序'


def relative(path: Path) -> str:
    return str(path.relative_to(ROOT))


def read_csv_header(path: Path) -> list[str]:
    with path.open('r', encoding='utf-8', newline='') as f:
        return next(csv.reader(f))


def is_historical_path(path: Path) -> bool:
    rel = relative(path)
    return any(path.match(pattern) or rel.startswith(pattern.rstrip('/**')) for pattern in HISTORICAL_EXCLUDE_GLOBS)


def check_headers() -> list[str]:
    issues = []
    for template_path, live_path in HEADER_PAIRS:
        if not template_path.exists() or not live_path.exists():
            issues.append(f'缺文件: {relative(template_path)} 或 {relative(live_path)}')
            continue
        if read_csv_header(template_path) != read_csv_header(live_path):
            issues.append(f'表头不一致: {relative(template_path)} vs {relative(live_path)}')
    return issues


def check_required_fields() -> list[str]:
    issues = []
    for path, fields in CSV_REQUIRED_FIELDS.items():
        if not path.exists():
            issues.append(f'缺文件: {relative(path)}')
            continue
        with path.open('r', encoding='utf-8', newline='') as f:
            rows = list(csv.DictReader(f))
        for field in fields:
            blanks = [row.get('ticker', '?') for row in rows if not (row.get(field) or '').strip()]
            if blanks:
                sample = ', '.join(blanks[:5])
                issues.append(f'空字段: {relative(path)}::{field} -> {len(blanks)} 条, 示例: {sample}')
    return issues


def check_forbidden_text() -> list[str]:
    issues = []
    for path, terms in CURRENT_TRUTH_FORBIDDEN_TEXT.items():
        if not path.exists():
            issues.append(f'缺文件: {relative(path)}')
            continue
        text = path.read_text(encoding='utf-8')
        for term in terms:
            if term in text:
                issues.append(f'残留词: {relative(path)} -> {term}')

    for path in CURRENT_CARD_GLOB.rglob('current_card.md'):
        if is_historical_path(path):
            continue
        text = path.read_text(encoding='utf-8')
        for term in CURRENT_CARD_FORBIDDEN:
            if term in text:
                issues.append(f'残留词: {relative(path)} -> {term}')
    return issues


def check_keyword_policy() -> list[str]:
    issues = []
    monitored = []
    for pattern in ('*.md', '*.csv'):
        monitored.extend(ROOT.rglob(pattern))

    seen = set()
    for path in monitored:
        if path in seen or not path.is_file():
            continue
        seen.add(path)

        if is_historical_path(path):
            continue

        rel = relative(path)
        if rel.startswith('.git/') or rel.startswith('.learnings/'):
            continue

        text = path.read_text(encoding='utf-8', errors='ignore')
        for term in ['四个子主题', 'AI服务器/存储/ODM']:
            if term not in text:
                continue
            allow_terms = KEYWORD_ALLOWLIST.get(path, [])
            if term in allow_terms:
                continue
            issues.append(f'全局残留词: {rel} -> {term}')
    return issues


def extract_summary_order(text: str) -> list[str]:
    for line in text.splitlines():
        if SUMMARY_PREFIX in line and SUMMARY_SUFFIX in line:
            body = line.split(SUMMARY_PREFIX, 1)[1].split(SUMMARY_SUFFIX, 1)[0]
            return [part.strip() for part in body.split('→')]
    return []


def extract_table_order(text: str) -> list[str]:
    order = []
    for line in text.splitlines():
        match = re.match(r'^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|', line)
        if match:
            order.append((int(match.group(1)), match.group(2).strip()))
    order.sort(key=lambda x: x[0])
    return [theme for _, theme in order]


def check_current_overview_order() -> list[str]:
    issues = []
    if not CURRENT_OVERVIEW_PATH.exists():
        return [f'缺文件: {relative(CURRENT_OVERVIEW_PATH)}']

    text = CURRENT_OVERVIEW_PATH.read_text(encoding='utf-8')
    summary_order = extract_summary_order(text)
    table_order = extract_table_order(text)

    if not summary_order:
        issues.append('current_overview 未找到一句话结论排序')
        return issues
    if not table_order:
        issues.append('current_overview 未找到排序表')
        return issues

    if summary_order != table_order:
        issues.append(
            'current_overview 排序不一致: '
            f'结论={" > ".join(summary_order)} | 表格={" > ".join(table_order)}'
        )

    expected_rank = list(range(1, len(table_order) + 1))
    actual_rank = []
    for line in text.splitlines():
        match = re.match(r'^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|', line)
        if match:
            actual_rank.append(int(match.group(1)))
    if actual_rank and actual_rank != expected_rank:
        issues.append(f'current_overview 排名列不连续: {actual_rank}')

    return issues


def main() -> int:
    checks = {
        'header_sync': check_headers(),
        'required_fields': check_required_fields(),
        'forbidden_text': check_forbidden_text(),
        'keyword_policy': check_keyword_policy(),
        'current_overview_order': check_current_overview_order(),
    }

    total_issues = sum(len(v) for v in checks.values())
    print('# Workspace Drift Check')
    print(f'root: {ROOT}')
    print('historical_excludes:', ', '.join(HISTORICAL_EXCLUDE_GLOBS))
    print('allowlist_files:', ', '.join(relative(p) for p in KEYWORD_ALLOWLIST) or 'none')
    print()

    for name, issues in checks.items():
        status = 'PASS' if not issues else 'FAIL'
        print(f'[{status}] {name}')
        for issue in issues:
            print(f' - {issue}')
        if not issues:
            print(' - ok')
        print()

    print(f'total_issues: {total_issues}')
    return 1 if total_issues else 0


if __name__ == '__main__':
    sys.exit(main())
