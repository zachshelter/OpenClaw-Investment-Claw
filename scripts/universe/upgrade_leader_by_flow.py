import json
import math
import subprocess
from pathlib import Path
from typing import Dict, List

import pandas as pd

WORKDIR = Path(__file__).resolve().parents[2]
DATE = '2026-04-11'
UNIVERSE_PATH = WORKDIR / 'data/processed/universe/universe_master.csv'
POOL_PATH = WORKDIR / 'data/processed/universe/candidate_pool.csv'
RAW_DIR = WORKDIR / 'data/raw/ifind'
OUT_DIR = WORKDIR / 'outputs/daily/2026-04-11'
RAW_DIR.mkdir(parents=True, exist_ok=True)
OUT_DIR.mkdir(parents=True, exist_ok=True)

KEYWORDS: Dict[str, List[str]] = {
    'AI算力': ['光模块', 'CPO', '算力'],
    '半导体设备': ['半导体设备'],
    '创新药': ['创新药龙头', '创新药'],
    '商业航天': ['卫星龙头', '商业航天'],
    '机器人': ['机器人', '人形机器人龙头'],
}

A_THEMES = list(KEYWORDS.keys())


def run_realtime(codes: List[str]) -> dict:
    cp = subprocess.run(
        [
            'python3', 'skills/ifind/scripts/realtime.py',
            '--codes', ','.join(codes),
            '--indicators', 'latest,changeRatio,amount'
        ],
        cwd=WORKDIR,
        capture_output=True,
        text=True,
        check=False,
    )
    if cp.returncode != 0:
        raise RuntimeError(cp.stderr or cp.stdout)
    return json.loads(cp.stdout)


def run_stock_picking(keyword: str) -> dict:
    cp = subprocess.run(
        ['python3', 'skills/ifind/scripts/stock_picking.py', '--keyword', keyword, '--type', 'stock'],
        cwd=WORKDIR,
        capture_output=True,
        text=True,
        check=False,
    )
    if cp.returncode != 0:
        return {'success': False, 'data': []}
    try:
        return json.loads(cp.stdout)
    except Exception:
        return {'success': False, 'data': []}


def parse_realtime(data: dict) -> pd.DataFrame:
    rows = []
    for item in data.get('data', []):
        table = item.get('table') or {}
        rows.append({
            'ticker': item.get('thscode'),
            'latest': (table.get('latest') or [None])[0],
            'change_ratio': (table.get('changeRatio') or [None])[0],
            'amount_today_100m': ((table.get('amount') or [0])[0] or 0) / 1e8,
        })
    return pd.DataFrame(rows)


def parse_stock_picking(data: dict) -> pd.DataFrame:
    if not data.get('data'):
        return pd.DataFrame(columns=['ticker', 'name'])
    table = data['data'][0].get('table') or {}
    return pd.DataFrame({
        'ticker': table.get('股票代码', []),
        'name': table.get('股票简称', []),
    })


def build_smart_hits() -> Dict[str, set]:
    hits = {}
    raw = {}
    for theme, kws in KEYWORDS.items():
        theme_frames = []
        raw[theme] = {}
        for kw in kws:
            res = run_stock_picking(kw)
            raw[theme][kw] = res
            df = parse_stock_picking(res)
            if not df.empty:
                theme_frames.append(df)
        if theme_frames:
            merged = pd.concat(theme_frames, ignore_index=True).drop_duplicates(['ticker', 'name'])
            hits[theme] = set(merged['ticker'].tolist()) | set(merged['name'].tolist())
        else:
            hits[theme] = set()
    (RAW_DIR / f'ifind_leader_by_flow_raw_{DATE}.json').write_text(json.dumps(raw, ensure_ascii=False, indent=2), encoding='utf-8')
    return hits


def top_cutoff(n: int) -> int:
    if n <= 5:
        return 2
    return 3


def append_note(text: str, suffix: str) -> str:
    text = str(text)
    marker = ' leader_by_flow=' 
    if marker in text:
        text = text.split(marker)[0].rstrip()
    return f'{text} leader_by_flow={suffix}'


def main():
    universe = pd.read_csv(UNIVERSE_PATH)
    pool = pd.read_csv(POOL_PATH)
    a_df = universe[(universe['market'] == 'A') & (universe['asset_type'] == 'stock') & (universe['theme'].isin(A_THEMES))].copy()

    realtime = parse_realtime(run_realtime(a_df['ticker'].tolist()))
    smart_hits = build_smart_hits()
    a_df = a_df.merge(realtime, on='ticker', how='left')
    a_df['smart_hit'] = a_df.apply(lambda r: (r['ticker'] in smart_hits.get(r['theme'], set())) or (r['name'] in smart_hits.get(r['theme'], set())), axis=1)

    result_rows = []
    for theme, d in a_df.groupby('theme'):
        d = d.copy()
        n = len(d)
        amt_cut = top_cutoff(n)
        chg_cut = top_cutoff(n)
        d['amount_rank'] = d['amount_today_100m'].rank(method='min', ascending=False)
        d['change_rank'] = d['change_ratio'].rank(method='min', ascending=False)
        d['score'] = 0
        d.loc[d['smart_hit'], 'score'] += 1
        d.loc[d['amount_rank'] <= amt_cut, 'score'] += 1
        d.loc[(d['change_rank'] <= chg_cut) & (d['change_ratio'] > 0), 'score'] += 1
        d.loc[d['leader_by_liquidity'] == 'Y', 'score'] += 1
        d['leader_by_flow_new'] = d['score'].apply(lambda x: 'Y' if x >= 2 else 'N')
        result_rows.append(d)

    scored = pd.concat(result_rows, ignore_index=True)

    # write back universe
    score_map = scored.set_index('ticker')[['leader_by_flow_new', 'score', 'smart_hit', 'amount_today_100m', 'change_ratio']].to_dict('index')
    for idx, row in universe.iterrows():
        if row['ticker'] in score_map:
            meta = score_map[row['ticker']]
            universe.at[idx, 'leader_by_flow'] = meta['leader_by_flow_new']
            suffix = f"组合口径({int(meta['score'])}分,smart={'Y' if meta['smart_hit'] else 'N'},amt={meta['amount_today_100m']:.2f}亿,chg={meta['change_ratio']:.2f}%)"
            universe.at[idx, 'notes'] = append_note(row['notes'], suffix)

    # write back pool
    for idx, row in pool.iterrows():
        if row['ticker'] in score_map:
            meta = score_map[row['ticker']]
            pool.at[idx, 'evidence_status'] = f"已确认(行情+iFind组合校验,{int(meta['score'])}分)"
            pool.at[idx, 'change_vs_prev'] = 'leader_by_flow升级为组合口径'

    universe.to_csv(UNIVERSE_PATH, index=False)
    pool.to_csv(POOL_PATH, index=False)

    scored = scored[['ticker', 'name', 'theme', 'smart_hit', 'amount_today_100m', 'change_ratio', 'leader_by_liquidity', 'score', 'leader_by_flow_new']].sort_values(['theme', 'score', 'amount_today_100m'], ascending=[True, False, False])
    scored.to_csv(RAW_DIR / f'leader_by_flow_combo_{DATE}.csv', index=False)

    lines = []
    lines.append(f'# leader_by_flow 升级说明（{DATE}）')
    lines.append('')
    lines.append('## 新口径')
    lines.append('`leader_by_flow` 不再只看 smart stock 命中，而是改为 4 项组合打分：')
    lines.append('1. iFind smart stock 主题命中')
    lines.append('2. 当日成交额位居主题前列')
    lines.append('3. 当日涨幅位居主题前列且为正')
    lines.append('4. 原有结构流动性标签 leader_by_liquidity=Y')
    lines.append('')
    lines.append('判定规则：总分 >= 2 记为 `leader_by_flow=Y`。')
    lines.append('')
    lines.append('## 各主题结果')
    for theme, d in scored.groupby('theme'):
        lines.append(f'### {theme}')
        for _, r in d.iterrows():
            lines.append(f"- {r['ticker']} {r['name']} | score={int(r['score'])} | flow={r['leader_by_flow_new']} | smart={'Y' if r['smart_hit'] else 'N'} | amt={r['amount_today_100m']:.2f}亿 | chg={r['change_ratio']:.2f}%")
        lines.append('')
    lines.append('## 结论')
    lines.append('这个版本比“只看 smart stock”更稳，但仍属于情绪/资金关注度近似口径，不替代正式资金流指标。')
    (OUT_DIR / 'leader_by_flow_upgrade.md').write_text('\n'.join(lines), encoding='utf-8')

    print('done')
    print(scored[['leader_by_flow_new']].value_counts().to_string())


if __name__ == '__main__':
    main()
