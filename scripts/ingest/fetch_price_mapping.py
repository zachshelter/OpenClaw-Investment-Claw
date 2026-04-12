#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import os
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import Any

import tushare as ts

ROOT = Path(__file__).resolve().parents[2]
CONFIG = ROOT / 'config' / 'news_radar_price_mapping.csv'
RAW_ROOT = ROOT / 'data' / 'raw' / 'news'
PROCESSED_ROOT = ROOT / 'data' / 'processed' / 'news_radar'


def load_config() -> list[dict[str, str]]:
    with CONFIG.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def init_pro() -> Any:
    token = os.getenv('TUSHARE_TOKEN')
    if not token:
        raise RuntimeError('missing TUSHARE_TOKEN')
    return ts.pro_api(token)


def compact(day: str) -> str:
    return day.replace('-', '')


def fetch_latest_pct(pro: Any, row: dict[str, str], day: str) -> dict[str, str]:
    ts_code = row['ts_code']
    market = row['market']
    instrument_type = row['instrument_type']
    end_date = datetime.strptime(day, '%Y-%m-%d') - timedelta(days=1)
    start_date = end_date - timedelta(days=10)
    start_compact = start_date.strftime('%Y%m%d')
    end_compact = end_date.strftime('%Y%m%d')

    df = None
    if instrument_type == 'equity' and market == 'A':
        df = pro.daily(ts_code=ts_code, start_date=start_compact, end_date=end_compact)
    elif instrument_type == 'equity' and market == 'HK':
        df = pro.hk_daily(ts_code=ts_code, start_date=start_compact, end_date=end_compact)
    elif instrument_type == 'fund':
        df = pro.fund_daily(ts_code=ts_code, start_date=start_compact, end_date=end_compact)
    elif instrument_type == 'us_equity':
        df = pro.us_daily(ts_code=ts_code)
        if df is not None and not df.empty:
            df = df[df['trade_date'] <= end_compact]
    else:
        raise RuntimeError(f'unsupported mapping row: {row}')

    if df is None or df.empty:
        return {
            'trade_date': '', 'close': '', 'pct_chg': '', 'change': '', 'status': 'missing'
        }

    df = df.sort_values('trade_date', ascending=False)
    latest = df.iloc[0]
    return {
        'trade_date': str(latest.get('trade_date', '') or ''),
        'close': str(latest.get('close', '') or ''),
        'pct_chg': str(latest.get('pct_chg', '') or ''),
        'change': str(latest.get('change', '') or ''),
        'status': 'ok',
    }


def basket_status(avg_pct: float, positive_ratio: float, negative_ratio: float) -> str:
    abs_avg = abs(avg_pct)
    if abs_avg >= 1.5:
        return '已验证'
    if abs_avg >= 0.6:
        return '部分验证'
    if positive_ratio >= 0.7 or negative_ratio >= 0.7:
        return '部分验证'
    return '未验证'


def main() -> None:
    parser = argparse.ArgumentParser(description='Fetch price mapping baskets for news radar.')
    parser.add_argument('--date', default=str(date.today()), help='Target date, format YYYY-MM-DD')
    args = parser.parse_args()

    pro = init_pro()
    day = args.date
    raw_dir = RAW_ROOT / day
    processed_dir = PROCESSED_ROOT / day
    raw_dir.mkdir(parents=True, exist_ok=True)
    processed_dir.mkdir(parents=True, exist_ok=True)

    config_rows = load_config()
    member_rows: list[dict[str, str]] = []

    for row in config_rows:
        fetched = fetch_latest_pct(pro, row, day)
        member_rows.append({**row, **fetched})

    member_fields = list(config_rows[0].keys()) + ['trade_date', 'close', 'pct_chg', 'change', 'status']
    members_path = processed_dir / 'price_mapping_members.csv'
    with members_path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=member_fields)
        writer.writeheader()
        writer.writerows(member_rows)

    grouped: dict[str, list[dict[str, str]]] = {}
    for row in member_rows:
        grouped.setdefault(row['basket_name'], []).append(row)

    basket_rows: list[dict[str, str]] = []
    for basket_name, rows in grouped.items():
        valid = []
        latest_trade_date = ''
        positives = 0
        negatives = 0
        weighted_sum = 0.0
        weight_sum = 0.0
        top_member = ''
        top_abs = -1.0
        trigger_tags = rows[0].get('trigger_tags', '')
        basket_type = rows[0].get('basket_type', '')
        for row in rows:
            latest_trade_date = max(latest_trade_date, row.get('trade_date', ''))
            try:
                pct = float(row.get('pct_chg', '') or '')
                weight = float(row.get('weight', '1') or '1')
            except ValueError:
                continue
            valid.append(pct)
            weighted_sum += pct * weight
            weight_sum += weight
            if pct > 0:
                positives += 1
            elif pct < 0:
                negatives += 1
            if abs(pct) > top_abs:
                top_abs = abs(pct)
                top_member = f"{row.get('ts_code')} {row.get('name')} {pct:.2f}%"
        member_count = len(valid)
        avg_pct = weighted_sum / weight_sum if weight_sum else 0.0
        positive_ratio = positives / member_count if member_count else 0.0
        negative_ratio = negatives / member_count if member_count else 0.0
        basket_rows.append({
            'basket_name': basket_name,
            'basket_type': basket_type,
            'trigger_tags': trigger_tags,
            'latest_trade_date': latest_trade_date,
            'member_count': str(member_count),
            'avg_pct_chg': f'{avg_pct:.4f}',
            'positive_ratio': f'{positive_ratio:.4f}',
            'negative_ratio': f'{negative_ratio:.4f}',
            'mapping_status': basket_status(avg_pct, positive_ratio, negative_ratio),
            'top_member': top_member,
        })

    baskets_path = processed_dir / 'price_mapping_baskets.csv'
    with baskets_path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['basket_name', 'basket_type', 'trigger_tags', 'latest_trade_date', 'member_count', 'avg_pct_chg', 'positive_ratio', 'negative_ratio', 'mapping_status', 'top_member'])
        writer.writeheader()
        writer.writerows(sorted(basket_rows, key=lambda r: (r['basket_type'], r['basket_name'])))

    print(f'members={members_path}')
    print(f'baskets={baskets_path}')
    print(f'basket_count={len(basket_rows)}')


if __name__ == '__main__':
    main()
