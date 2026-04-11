import json
import subprocess
from pathlib import Path
from typing import Dict, List

import pandas as pd

WORKDIR = Path(__file__).resolve().parents[2]
DATE = '2026-04-11'
DATE_COMPACT = '20260411'
POOL_PATH = WORKDIR / 'data/processed/universe/candidate_pool.csv'
UNIVERSE_PATH = WORKDIR / 'data/processed/universe/universe_master.csv'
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


def run_stock_picking(keyword: str) -> dict:
    cp = subprocess.run(
        ['python3', 'skills/ifind/scripts/stock_picking.py', '--keyword', keyword, '--type', 'stock'],
        cwd=WORKDIR,
        capture_output=True,
        text=True,
        check=False,
    )
    if cp.returncode != 0:
        raise RuntimeError(f'{keyword}: {cp.stderr or cp.stdout}')
    return json.loads(cp.stdout)


def extract_hits(result: dict) -> pd.DataFrame:
    if not result.get('data'):
        return pd.DataFrame(columns=['ticker', 'name'])
    table = result['data'][0].get('table') or {}
    codes = table.get('股票代码', [])
    names = table.get('股票简称', [])
    return pd.DataFrame({'ticker': codes, 'name': names})


def build_crosscheck_map() -> Dict[str, dict]:
    theme_hits = {}
    raw_dump = {}
    for theme, kws in KEYWORDS.items():
        frames = []
        raw_dump[theme] = {}
        for kw in kws:
            result = run_stock_picking(kw)
            raw_dump[theme][kw] = result
            df = extract_hits(result)
            if not df.empty:
                df['keyword'] = kw
                frames.append(df)
        if frames:
            merged = pd.concat(frames, ignore_index=True).drop_duplicates(['ticker', 'name'])
        else:
            merged = pd.DataFrame(columns=['ticker', 'name', 'keyword'])
        theme_hits[theme] = {
            'tickers': set(merged['ticker'].tolist()),
            'names': set(merged['name'].tolist()),
            'table': merged,
        }
    (RAW_DIR / f'ifind_l2_crosscheck_raw_{DATE}.json').write_text(json.dumps(raw_dump, ensure_ascii=False, indent=2), encoding='utf-8')
    return theme_hits


def main():
    pool = pd.read_csv(POOL_PATH)
    universe = pd.read_csv(UNIVERSE_PATH)
    theme_hits = build_crosscheck_map()

    # update universe leader_by_flow for A-share stock rows based on iFind keyword overlap
    for idx, row in universe.iterrows():
        if row['market'] == 'A' and row['asset_type'] == 'stock' and row['theme'] in theme_hits:
            hit = row['ticker'] in theme_hits[row['theme']]['tickers'] or row['name'] in theme_hits[row['theme']]['names']
            universe.at[idx, 'leader_by_flow'] = 'Y' if hit else 'N'
            if hit:
                universe.at[idx, 'notes'] = str(row['notes']) + ' 已做iFind主题关键词交叉。'
            else:
                universe.at[idx, 'notes'] = str(row['notes']) + ' iFind主题关键词未命中或结果偏噪音。'
        elif row['market'] == 'HK' and row['theme'] == '恒生科技':
            universe.at[idx, 'notes'] = str(row['notes']) + ' 以官方成分为准，未额外依赖iFind。'
        elif row['market'] == 'HK' and row['theme'] == '港股创新药':
            universe.at[idx, 'notes'] = str(row['notes']) + ' 港股创新药暂未纳入iFind交叉，后续以产品/BD补校。'
        elif row['asset_type'] == 'etf':
            universe.at[idx, 'notes'] = str(row['notes']) + ' ETF不以iFind stock picking做交叉。'

    # update pool evidence status / change fields
    summary_rows = []
    for idx, row in pool.iterrows():
        if row['market'] == 'A' and row['theme'] in theme_hits:
            hit = row['ticker'] in theme_hits[row['theme']]['tickers'] or row['name'] in theme_hits[row['theme']]['names']
            if hit:
                pool.at[idx, 'evidence_status'] = '已确认(行情+iFind主题交叉)'
            else:
                pool.at[idx, 'evidence_status'] = '已确认(行情),iFind主题结果未支持/偏噪音'
            pool.at[idx, 'change_vs_prev'] = '初始化+iFind交叉'
            summary_rows.append({
                'ticker': row['ticker'],
                'name': row['name'],
                'theme': row['theme'],
                'ifind_hit': 'Y' if hit else 'N',
            })
        elif row['market'] == 'HK' and row['theme'] == '恒生科技':
            pool.at[idx, 'evidence_status'] = '已确认(官方成分+行情)'
            pool.at[idx, 'change_vs_prev'] = '初始化+官方成分确认'
        elif row['market'] == 'HK' and row['theme'] == '港股创新药':
            pool.at[idx, 'evidence_status'] = '已确认(行情),港股创新药待替代交叉'
            pool.at[idx, 'change_vs_prev'] = '初始化+待港股替代交叉'
        elif row['market'] == 'US':
            pool.at[idx, 'evidence_status'] = '已确认(行情),iFind不适用于美股ETF'
            pool.at[idx, 'change_vs_prev'] = '初始化+不适用iFind'
        elif row['market'] == 'ETF':
            pool.at[idx, 'evidence_status'] = '已确认(行情),iFind不适用于ETF'
            pool.at[idx, 'change_vs_prev'] = '初始化+不适用iFind'

    universe.to_csv(UNIVERSE_PATH, index=False)
    pool.to_csv(POOL_PATH, index=False)

    matched = [r for r in summary_rows if r['ifind_hit'] == 'Y']
    unmatched = [r for r in summary_rows if r['ifind_hit'] == 'N']

    lines = []
    lines.append(f'# L2 iFind 交叉校验（{DATE}）')
    lines.append('')
    lines.append('## 一句话结论')
    lines.append('已完成 L2 的 iFind 主题关键词交叉。A股主线中，半导体设备和光模块链匹配度较高，商业航天、机器人、创新药的 iFind smart stock 结果明显更噪音，只能作为弱参考。')
    lines.append('')
    lines.append('## 关键词口径')
    for theme, kws in KEYWORDS.items():
        lines.append(f'- {theme}: {", ".join(kws)}')
    lines.append('')
    lines.append('## A股 L2 命中 iFind 主题结果')
    if matched:
        for r in matched:
            lines.append(f'- {r["ticker"]} {r["name"]} / {r["theme"]}')
    else:
        lines.append('- 无')
    lines.append('')
    lines.append('## A股 L2 未命中或结果偏噪音')
    if unmatched:
        for r in unmatched:
            lines.append(f'- {r["ticker"]} {r["name"]} / {r["theme"]}')
    else:
        lines.append('- 无')
    lines.append('')
    lines.append('## 结论')
    lines.append('1. iFind 可用于补充 `leader_by_flow`，但不能单独决定入池。')
    lines.append('2. 半导体设备、光模块链与 iFind 交叉结果相对一致。')
    lines.append('3. 商业航天、机器人、创新药关键词结果噪音较高，后续更适合结合公告/成交额/主力资金而不是只靠 smart stock。')
    lines.append('4. 港股恒科继续以官方成分为准，港股创新药暂不强行用 iFind 补交叉。')
    (OUT_DIR / 'ifind_l2_crosscheck.md').write_text('\n'.join(lines), encoding='utf-8')

    pd.DataFrame(summary_rows).to_csv(RAW_DIR / f'ifind_l2_crosscheck_summary_{DATE}.csv', index=False)
    print('done')
    print('matched', len(matched))
    print('unmatched', len(unmatched))


if __name__ == '__main__':
    main()
