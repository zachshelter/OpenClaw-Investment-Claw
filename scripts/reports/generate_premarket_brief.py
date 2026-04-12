#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import re
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
PROCESSED_NEWS = ROOT / 'data' / 'processed' / 'news_radar'
RAW_NEWS = ROOT / 'data' / 'raw' / 'news'
UNIVERSE_ROOT = ROOT / 'data' / 'processed' / 'universe'
OUTPUT_ROOT = ROOT / 'outputs' / 'daily'

CURRENT_OVERVIEW = ROOT / 'research' / 'sectors' / 'current_overview.md'
MARKET_STATE = ROOT / 'research' / 'macro' / 'market_state.md'
UNIVERSE_STATE = ROOT / 'research' / 'universe' / 'universe_state.md'

SH_TZ = ZoneInfo('Asia/Shanghai')

THEME_ALIAS = {
    '创新药（A/H）': ['创新药', '港股创新药'],
    '创新药(A/H)': ['创新药', '港股创新药'],
    '光通信/CPO': ['光通信/CPO'],
    '半导体设备': ['半导体设备'],
    '存储芯片': ['存储芯片'],
    'AI芯片/国产算力': ['AI芯片/国产算力'],
    '算力基础设施': ['算力基础设施'],
    '恒生科技': ['恒生科技'],
    'AI服务器/ODM': ['AI服务器/ODM'],
    '机器人': ['机器人'],
    '商业航天': ['商业航天'],
}


def read_text(path: Path) -> str:
    return path.read_text(encoding='utf-8') if path.exists() else ''


def load_csv(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    with path.open(newline='', encoding='utf-8') as f:
        return list(csv.DictReader(f))


def load_json(path: Path):
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding='utf-8'))


def parse_theme_order(text: str) -> list[str]:
    match = re.search(r'按\s*\*\*(.*?)\*\*\s*排序', text, re.S)
    if not match:
        return []
    raw = match.group(1).replace('\n', ' ')
    return [part.strip() for part in raw.split('→') if part.strip()]


def theme_rank(theme_order: list[str], theme: str) -> int:
    for idx, label in enumerate(theme_order):
        aliases = THEME_ALIAS.get(label, [label])
        if theme in aliases:
            return idx
    return 999


def short_line(text: str, limit: int = 68) -> str:
    text = ' '.join((text or '').replace('\n', ' ').split())
    return text if len(text) <= limit else text[: limit - 1] + '…'


def filter_relevant_events(rows: list[dict[str, str]]) -> list[dict[str, str]]:
    filtered: list[dict[str, str]] = []
    for row in rows:
        try:
            score = int(row.get('priority_score', '0') or 0)
        except ValueError:
            score = 0
        anchor = (row.get('current_anchor_match') or '').upper() == 'Y'
        if score >= 60 or anchor or row.get('confirmed_status') == '已交叉验证':
            filtered.append(row)
    return filtered


def pick_event(rows: list[dict[str, str]], predicate) -> dict[str, str] | None:
    matches = [row for row in rows if predicate(row)]
    return matches[0] if matches else None


def summarize_event(row: dict[str, str] | None) -> str:
    if not row:
        return '暂无高优先级命中。'
    return f"{short_line(row.get('headline', ''))}（{row.get('confirmed_status', '')}，价格映射{row.get('price_mapping_status', '')}）"


def collect_mappings(rows: list[dict[str, str]], field: str, limit: int = 4) -> list[str]:
    counts: dict[str, int] = defaultdict(int)
    for row in rows:
        for item in (row.get(field, '') or '').split('|'):
            item = item.strip()
            if item:
                counts[item] += 1
    return [k for k, _ in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:limit]]


def pick_focus_names(rows: list[dict[str, str]], theme_order: list[str], limit: int = 5) -> list[dict[str, str]]:
    group_rank = {'A': 0, 'B': 1, 'C': 2}
    rating_rank = {'R5': 0, 'R4': 1, 'R3': 2, 'R2': 3, 'R1': 4}
    sorted_rows = sorted(
        rows,
        key=lambda r: (
            group_rank.get(r.get('priority_group', ''), 9),
            theme_rank(theme_order, r.get('theme', '')),
            rating_rank.get(r.get('rating', ''), 9),
        ),
    )
    picked: list[dict[str, str]] = []
    theme_count: dict[str, int] = defaultdict(int)
    has_hk = False
    for row in sorted_rows:
        theme = row.get('theme', '')
        if theme_count[theme] >= 2:
            continue
        picked.append(row)
        theme_count[theme] += 1
        has_hk = has_hk or row.get('market') == 'HK'
        if len(picked) >= limit:
            break
    if not has_hk:
        hk_rows = [r for r in sorted_rows if r.get('market') == 'HK']
        if hk_rows and picked:
            picked[-1] = hk_rows[0]
    return picked[:limit]


def pick_etfs(rows: list[dict[str, str]], theme_order: list[str], limit: int = 4) -> list[dict[str, str]]:
    group_rank = {'A': 0, 'B': 1, 'C': 2}
    sorted_rows = sorted(rows, key=lambda r: (group_rank.get(r.get('watch_group', ''), 9), theme_rank(theme_order, r.get('theme', ''))))
    picked: list[dict[str, str]] = []
    for row in sorted_rows:
        market = row.get('market', '')
        if market == 'US':
            continue
        picked.append(row)
        if len(picked) >= limit:
            break
    return picked


def pick_calendar(calendar_rows: list[dict[str, str]], day: str) -> dict[str, list[str]]:
    buckets = {'宏观数据': [], '财报 / 预告': [], '政策 / 监管': [], '其他事件': []}
    for item in calendar_rows:
        pub_time = str(item.get('pub_time', '') or '')
        if not pub_time.startswith(day):
            continue
        try:
            star = int(item.get('star', 0) or 0)
        except ValueError:
            star = 0
        if star < 3:
            continue
        title = str(item.get('title', '') or '').strip()
        line = f"{pub_time[11:16]}｜{title}"
        if any(k in title for k in ['财报', '业绩', '年报', '季报']):
            buckets['财报 / 预告'].append(line)
        elif any(k in title for k in ['央行', '美联储', 'GDP', 'CPI', 'PPI', '非农', '贸易帐', 'M2', '社融', '工业产出', '失业率']):
            buckets['宏观数据'].append(line)
        elif any(k in title for k in ['国新办', '政策', '监管', '发布会', '讲话', 'OPEC', 'EIA', 'IMF']):
            buckets['政策 / 监管'].append(line)
        else:
            buckets['其他事件'].append(line)
    return buckets


def latest_postmarket_path(day: str, market: str) -> Path | None:
    target_day = day.replace('-', '')
    pattern = f'postmarket_{market}.md'
    candidates: list[Path] = []
    for path in OUTPUT_ROOT.glob(f'*/{pattern}'):
        date_part = path.parent.name.replace('-', '')
        if date_part and date_part < target_day:
            candidates.append(path)
    if not candidates:
        return None
    return sorted(candidates, key=lambda p: p.parent.name)[-1]


def latest_postmarket_summary(day: str, market: str) -> str:
    postmarket_path = latest_postmarket_path(day, market)
    text = read_text(postmarket_path) if postmarket_path else ''
    match = re.search(r'## 1\. 今日一句话复盘\n\n\*\*结论：(.+?)\*\*', text, re.S)
    if match:
        return short_line(match.group(1), 90)
    return '上一交易日仍是结构性主线占优，光通信/CPO最强，港股核心资产修复但扩散不足。'


def build_report(day: str, market: str) -> str:
    theme_order = parse_theme_order(read_text(CURRENT_OVERVIEW))
    market_state_text = read_text(MARKET_STATE)
    universe_state_text = read_text(UNIVERSE_STATE)
    candidate_rows = load_csv(UNIVERSE_ROOT / 'candidate_pool.csv')
    etf_rows = load_csv(UNIVERSE_ROOT / 'etf_watchlist.csv')
    scored_rows = load_csv(PROCESSED_NEWS / day / 'overnight_events_scored.csv')
    queue_rows = load_csv(PROCESSED_NEWS / day / 'confirmation_queue.csv')
    calendar_rows = load_json(RAW_NEWS / day / 'jin10_list_calendar.json') or []

    relevant_events = filter_relevant_events(scored_rows)
    geopolitics = pick_event(relevant_events, lambda r: r.get('dedupe_key', '').startswith('geopolitics.'))
    oil = pick_event(relevant_events, lambda r: r.get('dedupe_key', '') == 'commodity.oil')
    macro = pick_event(relevant_events, lambda r: r.get('dedupe_key', '').startswith('macro.'))
    market_sentiment = pick_event(relevant_events, lambda r: r.get('dedupe_key', '') == 'misc.market_sentiment')
    chip_policy = pick_event(relevant_events, lambda r: r.get('dedupe_key', '') == 'policy.chip')

    focus_names = pick_focus_names(candidate_rows, theme_order)
    focus_etfs = pick_etfs(etf_rows, theme_order)
    calendar = pick_calendar(calendar_rows, day)
    market_summary_match = re.search(r'## 一句话结论\n- (.+)', market_state_text)
    market_summary = short_line(market_summary_match.group(1), 80) if market_summary_match else '结构性主线仍强于宽基。'
    l2_match = re.search(r'L2 核心候选池（个股） \| 舒适区 20–30，最大 40 \| (\d+) \|', universe_state_text)
    l2_summary = f"{l2_match.group(1)}只核心候选池，今日盘前先验证结构，不主动做名单调整。" if l2_match else '当前候选池先验证结构表达，不主动做名单调整。'

    top_theme = theme_order[0] if theme_order else '光通信/CPO'
    second_theme = theme_order[1] if len(theme_order) > 1 else '半导体设备'
    third_theme = theme_order[2] if len(theme_order) > 2 else '创新药（A/H）'
    mappings = '、'.join(collect_mappings(relevant_events[:5], 'affected_ahk_assets')) or '高估值成长、资源、航运'
    followup_items = [row for row in queue_rows if (row.get('needs_followup') or '').upper() == 'Y'][:4]

    version = '完整版' if relevant_events else '结构简版'
    now_text = datetime.now(SH_TZ).strftime('%Y-%m-%d %H:%M')
    focus_tickers = '、'.join(f"{row.get('ticker')} {row.get('name')}" for row in focus_names[:2])
    if geopolitics and geopolitics.get('confirmed_status') == '待确认':
        conclusion = f"周一盘前先按 {top_theme} → {second_theme} → {third_theme} 的结构主线排资源，但中东/霍尔木兹 headline 热度高而价格映射未确认，先不要机械切到油气叙事。"
    else:
        conclusion = f"周一盘前继续按 {top_theme} → {second_theme} → {third_theme} 的结构主线排资源，隔夜新闻更多影响风险偏好与盘中验证节奏，不足以改写主线顺序。"
    macro_summary = summarize_event(macro) if macro else f"暂无高优先宏观硬事件；当前只能先用风险资产温度补充观察，{summarize_event(market_sentiment)}"
    style_summary = summarize_event(market_sentiment) if market_sentiment else '全球股指期货与成长风格的直接映射仍待补更多实时报价。'

    lines: list[str] = []
    lines.append(f'# 正式盘前简报｜A/H股｜{day}')
    lines.append('')
    lines.append(f'> 生成时间：{now_text}（Asia/Shanghai）')
    lines.append(f'> 适用交易日：{day}')
    lines.append(f'> 当前版本：{version}')
    lines.append('> 说明：本版已接入新闻雷达评分结果、确认队列与首版价格映射；官方确认抓取能力已保留，但默认未纳入状态提升，因此盘前正文会继续明确区分已交叉验证、待确认与未验证。')
    lines.append('')
    lines.append('## 1. 今日一句话结论')
    lines.append(f'- 市场状态：{market_summary}')
    lines.append(f'- 今日研究主线：{" → ".join(theme_order[:5]) if theme_order else "光通信/CPO → 半导体设备 → 创新药（A/H）"}')
    lines.append(f'- 今日最高优先级标的：{focus_tickers}')
    lines.append(f'- 一句话结论：{conclusion}')
    lines.append('')
    lines.append('## 2. 隔夜全球风险雷达')
    lines.append(f'- 地缘 / 战争 / 谈判：{summarize_event(geopolitics)}')
    lines.append(f'- 原油 / 黄金 / 航运：{summarize_event(oil)}')
    lines.append(f'- 美元 / 美债 / 利率：{macro_summary}')
    lines.append(f'- 全球股指期货 / 风格：{style_summary}')
    lines.append(f'- 对 A/H 的直接映射：优先影响 {mappings}，因此更要盯住高估值成长是否受压、资源/航运是否只是 headline 交易。')
    lines.append(f'- 今日最需要防错的点：{short_line((followup_items[0].get("headline") if followup_items else "当前最怕把单一 headline 当成已确认事实。"), 88)}')
    lines.append('')
    lines.append('## 3. 隔夜 / 上一交易日重要变化')
    lines.append(f'- 宏观：{macro_summary}')
    lines.append(f'- 政策 / 监管：{summarize_event(chip_policy)}')
    lines.append('- 财报 / 预告：仍以年报 / 一季报密集披露为主，今天优先看核心票有没有新增硬信息。')
    lines.append(f'- 行业 / 主题：上一交易日正式盘后结论仍有效，{latest_postmarket_summary(day, market)}')
    lines.append(f'- 候选池异动：{short_line(l2_summary, 80)}')
    lines.append('')
    lines.append('## 4. 今日重点跟踪名单（最多 5 个）')
    for row in focus_names:
        lines.append(f"### {row.get('ticker')} {row.get('name')}")
        lines.append(f"- 标的 / 市场：{row.get('name')} / {row.get('market')}")
        lines.append(f"- 行业 / 主题：{row.get('theme')} / {row.get('subtheme')}")
        lines.append(f"- 一句话结论：{row.get('thesis_one_line')}")
        lines.append(f"- 评级：{row.get('rating')}")
        lines.append(f"- 建议动作：{row.get('action')}")
        lines.append(f"- 时间维度：{row.get('time_horizon')}")
        lines.append(f"- 核心证据：{row.get('evidence_status')}")
        lines.append(f"- 今日催化剂：{row.get('key_catalyst')}")
        lines.append(f"- 盘中升级触发条件：若 {row.get('theme')} 方向强于同梯队主题且对应 ETF 共振，则提高日内优先级。")
        lines.append(f"- 盘中降级触发条件：若 {row.get('theme')} 方向高开低走且表达层 ETF 不跟，则回到结构观察，不追日内波动。")
        lines.append(f"- 主要风险：{row.get('key_risk')}")
        lines.append(f"- 失效条件：{row.get('invalidation')}")
        lines.append(f"- 待验证问题：{row.get('open_questions')}")
        lines.append(f"- 与历史观点相比的变化：{row.get('change_vs_prev') or '暂无结构变化，继续沿当前正式口径跟踪。'}")
        lines.append('')
    lines.append('## 5. 辅助观察 ETF')
    for row in focus_etfs:
        lines.append(f"### {row.get('ticker')} {row.get('name')}")
        lines.append(f"- ETF / 市场：{row.get('name')} / {row.get('market')}")
        lines.append(f"- 主题 / 风格：{row.get('theme')} / {row.get('subtheme')}")
        lines.append(f"- 一句话用途：{row.get('thesis_one_line')}")
        lines.append(f"- 当前 watch_group / action：{row.get('watch_group')} / {row.get('action')}")
        lines.append(f"- 今日要看的验证点：{row.get('key_catalyst')}")
        lines.append(f"- 降温信号：{row.get('invalidation')}")
        lines.append('')
    lines.append('## 6. 今日关键日历')
    for title in ['宏观数据', '财报 / 预告', '政策 / 监管', '其他事件']:
        items = calendar.get(title, [])
        if items:
            lines.append(f"- {title}：" + '；'.join(items[:4]))
        else:
            lines.append(f"- {title}：暂无高星级命中，需盘前人工补扫。")
    lines.append('')
    lines.append('## 7. 盘中触发条件')
    lines.append(f'- 若 {top_theme} 继续显著强于 {second_theme} 与 {third_theme}，则盘后继续维持主线排序，不做平权描述。')
    lines.append(f'- 若 {second_theme} 与 {third_theme} 同步增强，则可把第二梯队写成并行强化，而不是单线稳态。')
    lines.append('- 若中东 / 霍尔木兹事件从待确认升级到已确认，且原油 / 黄金同步转强，则单独升级事件快评，不把地缘风险只写成背景噪音。')
    lines.append('- 若港股核心资产共振走强，则重新评估恒生科技是否从修复转向扩散。')
    lines.append('')
    lines.append('## 8. 风险与待验证问题')
    for row in followup_items[:4]:
        lines.append(f"- {short_line(row.get('headline', ''), 88)}｜{row.get('status_reason', '')}")
    if not followup_items:
        lines.append('- 当前无高优先级待跟踪事件。')
    lines.append('')
    lines.append('## 9. 需要同步更新的档案清单')
    lines.append('- 若盘中地缘事件由待确认升级为已确认，更新 `research/macro/market_state.md`。')
    lines.append('- 若主线排序出现变化，更新 `research/sectors/current_overview.md`。')
    for row in focus_names[:3]:
        lines.append(f"- 若 {row.get('ticker')} 出现硬事件，更新 `research/tickers/{row.get('market')}/{row.get('ticker')}/current_card.md` 与 `event_log.md`。")
    lines.append('')
    lines.append('## 10. 数据源说明')
    lines.append('- 事件发现源：Jin10 快讯 / 日历、TuShare `news` / `major_news`。')
    lines.append('- 正式确认源：官方确认源清单、`confirmation_queue.csv` 指向的官方站点、当前真相源文档。')
    lines.append('- 量化补充源：Jin10 关键报价、`candidate_pool.csv`、`etf_watchlist.csv`、上一交易日正式盘后。')
    lines.append('')
    lines.append('---')
    lines.append('')
    lines.append('*说明：本文件由新闻雷达评分结果直连生成，当前已具备“发现 → 去重 → 确认队列 → 盘前正文”的首版闭环；官方确认抓取默认只保留为按需能力，更细粒度价格映射仍待补齐。*')
    return '\n'.join(lines) + '\n'


def main() -> None:
    parser = argparse.ArgumentParser(description='Generate premarket brief from news radar + current truth sources.')
    parser.add_argument('--date', default=str(date.today()), help='Target trading date, format YYYY-MM-DD')
    parser.add_argument('--market', default='ahk', help='Output market suffix, default ahk')
    args = parser.parse_args()

    content = build_report(args.date, args.market)
    out_dir = OUTPUT_ROOT / args.date
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f'premarket_{args.market}.md'
    out_path.write_text(content, encoding='utf-8')
    print(f'output={out_path}')


if __name__ == '__main__':
    main()
