#!/usr/bin/env python3
from __future__ import annotations

import argparse
import csv
import json
import os
import subprocess
from datetime import date, datetime, timedelta
from pathlib import Path
import shutil
from typing import Any

import tushare as ts

ROOT = Path(__file__).resolve().parents[2]
RAW_ROOT = ROOT / 'data' / 'raw' / 'news'
PROCESSED_ROOT = ROOT / 'data' / 'processed' / 'news_radar'
TEMPLATE = PROCESSED_ROOT / 'overnight_events_template.csv'
ANCHORS = PROCESSED_ROOT / 'current_risk_anchors.csv'
OFFICIAL_SOURCES = ROOT / 'config' / 'news_radar_official_sources.csv'

JIN10_QUOTES = {
    'XAUUSD': '现货黄金',
    'USOIL': 'WTI原油',
    'USDJPY': '美元/日元',
    'SPX500': '标普500',
    'NAS100': '纳斯达克100',
}

TUSHARE_NEWS_LIMIT = 100
TUSHARE_MAJOR_NEWS_LIMIT = 50

KEYWORDS = [
    '美伊', '伊朗', '霍尔木兹', '中东', '原油', '油价', '航运', '谈判', '制裁',
    '美债收益率', '美元指数', '纳指', '标普', 'CPI', '非农', '社融', 'M2', '芯片', '创新药',
    '医保', '药监', '算力', '监管', '停火', '空袭', '关税', 'GDP', 'PPI', '纳入纳斯达克100',
]

GEO_KEYWORDS = ['美伊', '伊朗', '霍尔木兹', '中东', '空袭', '停火', '谈判', '制裁']
OIL_KEYWORDS = ['原油', '油价', 'WTI', '布伦特', 'OPEC', 'EIA', '石油']
GOLD_KEYWORDS = ['现货黄金', 'COMEX黄金', '伦敦金', '金价', '黄金价格']
RATE_KEYWORDS = ['美债收益率', '10年期美债', '2年期美债', '美元指数', '联储', 'CPI', 'PPI', '非农']
CHIP_RESTRICT_KEYWORDS = ['出口限制', '制裁', '实体清单', '关税', '禁售', '限制销售']
CHIP_SUPPORT_KEYWORDS = ['补贴', '扶持', '支持', '扩产', '国产替代', '纳入指数', '成分股调整']
DRUG_SUPPORT_KEYWORDS = ['获批', '批准', '优先审评', '医保目录', '医保谈判', '纳入目录', '临床积极']
DRUG_RESTRICT_KEYWORDS = ['集采', '退审', '黑框', '处罚', '暂停销售', '安全警告']
INDEX_INCLUSION_KEYWORDS = ['纳入纳斯达克100', '纳入指数', '成分股调整', '调入指数', '被纳入']
COMPANY_EVENT_KEYWORDS = ['开源', '适配', '发布', '订单', '签约', '量产', '合作', '获批', '临床', '回购']
TECH_SUBJECT_KEYWORDS = ['芯片', '半导体', '算力', '昇腾', '摩尔线程', '沐曦', '昆仑芯', 'MiniMax', '大模型']
DRUG_SUBJECT_KEYWORDS = ['创新药', '药物', '临床', '获批', '适应症', 'FDA', 'CDE']
CALENDAR_PREVIEW_KEYWORDS = ['今日重点关注的财经数据与事件', '下周重要事件与数据预告', '本周重要事件与数据预告', '财经数据与事件前瞻', '本周财经日历']
GEO_EASING_KEYWORDS = ['停火', '达成一致', '会谈友好', '积极进展', '启动谈判', '恢复谈判', '重启谈判', '缓和', '降温']
GEO_ESCALATION_KEYWORDS = ['拒绝', '袭击', '空袭', '封锁', '制裁', '威胁', '冲突升级', '不会允许', '不会实现']
US_IRAN_PROGRESS_KEYWORDS = ['达成一致', '会谈友好', '积极进展', '启动谈判', '恢复谈判', '重启谈判', '通报谈判情况', '继续谈判']
US_IRAN_BREAKDOWN_KEYWORDS = ['拒绝', '不会允许', '全面做好准备', '制裁', '停止资助', '绝不会', '未能达成一致', '核问题', '不会接受']
US_IRAN_STALEMATE_KEYWORDS = ['还没离开谈判桌', '持续谈判', '谈判情况', '继续推动谈判', '仍在谈判']
HORMUZ_OPERATIONAL_KEYWORDS = ['霍尔木兹', '海峡', '航运', '船只', '驱逐舰', '海军', '油轮', '巡逻', '锁定']
GEO_IMPACT_KEYWORDS = ['下调预期', '下调', '影响已显现', '全球物价', '物价需时日才能回落', '经济预测', '增长预期', '对经济影响', '冲击的不对称性', '恢复至战前水平', '产能恢复']
GEO_REACTION_KEYWORDS = ['谴责', '回应', '发言人', '通报', '声明', '期待谈判', '要求立即停止']


def contains_any(text: str, keywords: list[str]) -> bool:
    return any(keyword in text for keyword in keywords)


def is_macro_credit_event(text: str) -> bool:
    return any(keyword in text for keyword in ['社融', 'M2货币供应', '货币供应年率', '新增信贷', '一季度GDP', '季度GDP', '国内生产总值'])


def is_chip_policy_event(text: str) -> bool:
    has_chip_subject = any(keyword in text for keyword in ['芯片', '半导体', '算力', 'BIS', '实体清单'])
    has_policy_action = any(keyword in text for keyword in ['出口限制', '关税', '制裁', '补贴', '扶持', '支持', '禁售', '限制销售'])
    return has_chip_subject and has_policy_action


def is_drug_policy_event(text: str) -> bool:
    has_drug_subject = any(keyword in text for keyword in ['创新药', '医保', '药监', 'FDA', 'CDE', 'NMPA'])
    has_policy_action = any(keyword in text for keyword in ['获批', '批准', '优先审评', '医保目录', '医保谈判', '集采', '退审', '处罚'])
    return has_drug_subject and has_policy_action


def is_calendar_preview(text: str) -> bool:
    return contains_any(text, CALENDAR_PREVIEW_KEYWORDS)


def is_us_iran_event(text: str) -> bool:
    talk_keywords = ['谈判', '会谈', '离开谈判桌', '谈判情况', '达成一致', '核问题']
    if '美伊' in text and contains_any(text, talk_keywords):
        return True
    if '伊朗' in text and contains_any(text, talk_keywords) and any(k in text for k in ['美国', '美方', '特朗普', '白宫']):
        return True
    return False


def is_us_iran_progress_event(text: str) -> bool:
    return is_us_iran_event(text) and contains_any(text, US_IRAN_PROGRESS_KEYWORDS) and not contains_any(text, US_IRAN_BREAKDOWN_KEYWORDS)


def is_us_iran_breakdown_event(text: str) -> bool:
    return is_us_iran_event(text) and contains_any(text, US_IRAN_BREAKDOWN_KEYWORDS)


def is_us_iran_stalemate_event(text: str) -> bool:
    return is_us_iran_event(text) and not is_us_iran_progress_event(text) and not is_us_iran_breakdown_event(text)


def is_geo_easing_event(text: str) -> bool:
    return contains_any(text, GEO_KEYWORDS) and contains_any(text, GEO_EASING_KEYWORDS) and not contains_any(text, GEO_ESCALATION_KEYWORDS)


def is_geo_impact_assessment_event(text: str) -> bool:
    return contains_any(text, GEO_KEYWORDS) and contains_any(text, GEO_IMPACT_KEYWORDS) and not contains_any(text, HORMUZ_OPERATIONAL_KEYWORDS) and not is_us_iran_event(text)


def is_geo_reaction_event(text: str) -> bool:
    return contains_any(text, GEO_KEYWORDS) and contains_any(text, GEO_REACTION_KEYWORDS) and not is_geo_impact_assessment_event(text) and not contains_any(text, HORMUZ_OPERATIONAL_KEYWORDS) and not is_us_iran_event(text)


def is_geo_escalation_event(text: str) -> bool:
    return contains_any(text, GEO_KEYWORDS) and contains_any(text, GEO_ESCALATION_KEYWORDS)

CHECKLIST = """# Source Capture Checklist｜{day}

## Fast discovery
- [ ] 金十快讯 / 日历
- [ ] 全球关键新闻检索（地缘 / 原油 / 美债 / 美元 / 黄金 / 股指期货）
- [ ] 候选池核心票公告 / IR 日程

## Official confirmation
- [ ] 监管 / 政策原文
- [ ] 公司官方 IR / 交易所公告
- [ ] 宏观数据官方发布

## A/H mapping
- [ ] 是否影响当前风险锚
- [ ] 是否改变主线排序
- [ ] 是否需要升级 event_flash
"""


def ensure_file(path: Path, content: str) -> None:
    if not path.exists():
        path.write_text(content, encoding='utf-8')


def copy_if_missing(src: Path, dst: Path) -> None:
    if src.exists() and not dst.exists():
        shutil.copyfile(src, dst)


def run_json_command(command: str) -> Any:
    proc = subprocess.run(
        command,
        shell=True,
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding='utf-8',
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or proc.stdout.strip() or f'command failed: {command}')
    text = proc.stdout.strip()
    return json.loads(text) if text else None


def safe_run_json(command: str) -> tuple[Any, str | None]:
    try:
        return run_json_command(command), None
    except Exception as exc:  # noqa: BLE001
        return None, str(exc)


def init_tushare_pro() -> Any:
    token = os.getenv('TUSHARE_TOKEN')
    if not token:
        raise RuntimeError('missing TUSHARE_TOKEN')
    return ts.pro_api(token)


def build_time_window(day: str) -> tuple[str, str]:
    target = datetime.strptime(day, '%Y-%m-%d')
    start = (target - timedelta(days=1)).strftime('%Y-%m-%d 00:00:00')
    end = target.strftime('%Y-%m-%d 23:59:59')
    return start, end


def matches_keywords(text: str) -> bool:
    if any(keyword in text for keyword in KEYWORDS):
        return True
    if contains_any(text, GOLD_KEYWORDS):
        return True
    if contains_any(text, OIL_KEYWORDS):
        return True
    if contains_any(text, INDEX_INCLUSION_KEYWORDS):
        return True
    return False


def save_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')


def load_official_sources() -> dict[str, dict[str, str]]:
    if not OFFICIAL_SOURCES.exists():
        return {}
    with OFFICIAL_SOURCES.open(newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    return {row['source_id']: row for row in rows}


def build_official_links(day: str) -> str:
    lines = [f'# Official Links｜{day}', '']
    if not OFFICIAL_SOURCES.exists():
        lines.append('- official source registry missing')
        return '\n'.join(lines) + '\n'
    with OFFICIAL_SOURCES.open(newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    grouped: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        grouped.setdefault(row['framework_id'], []).append(row)
    for framework_id, items in grouped.items():
        lines.append(f'## {framework_id}')
        for row in items:
            url = row['url'] or '（公司 IR 需按标的补齐）'
            lines.append(f"- {row['source_name']}｜{row['category']}｜{url}")
        lines.append('')
    return '\n'.join(lines) + '\n'


def infer_event_type(text: str) -> str:
    if is_calendar_preview(text):
        return 'calendar_preview'
    if contains_any(text, GEO_KEYWORDS):
        return 'geopolitics'
    if contains_any(text, INDEX_INCLUSION_KEYWORDS):
        return 'company_event'
    if contains_any(text, OIL_KEYWORDS) or contains_any(text, GOLD_KEYWORDS) or '天然气' in text:
        return 'commodity'
    if any(k in text for k in ['CPI', '非农', 'PMI', '通胀', 'PPI', '美元指数', '美债收益率']) or is_macro_credit_event(text):
        return 'macro'
    if is_chip_policy_event(text) or is_drug_policy_event(text) or ('监管' in text and any(k in text for k in ['医保', '药监', '芯片', '半导体', '创新药'])):
        return 'policy'
    if contains_any(text, COMPANY_EVENT_KEYWORDS) and (contains_any(text, TECH_SUBJECT_KEYWORDS) or contains_any(text, DRUG_SUBJECT_KEYWORDS)):
        return 'company_event'
    return 'market_sentiment'


def infer_dedupe_key(text: str) -> str:
    if is_calendar_preview(text):
        return 'calendar.preview'
    if is_geo_easing_event(text):
        return 'geopolitics.middle-east.easing'
    if contains_any(text, HORMUZ_OPERATIONAL_KEYWORDS):
        return 'geopolitics.middle-east.hormuz'
    if is_us_iran_progress_event(text):
        return 'geopolitics.middle-east.us-iran-progress'
    if is_us_iran_breakdown_event(text):
        return 'geopolitics.middle-east.us-iran-breakdown'
    if is_us_iran_stalemate_event(text):
        return 'geopolitics.middle-east.us-iran-stalemate'
    if is_geo_impact_assessment_event(text):
        return 'geopolitics.middle-east.impact'
    if is_geo_reaction_event(text):
        return 'geopolitics.middle-east.reaction'
    if is_geo_escalation_event(text):
        return 'geopolitics.middle-east.escalation'
    if contains_any(text, INDEX_INCLUSION_KEYWORDS):
        return 'company.index-inclusion'
    if contains_any(text, OIL_KEYWORDS):
        return 'commodity.oil'
    if contains_any(text, GOLD_KEYWORDS):
        return 'commodity.gold'
    if any(k in text for k in ['CPI', '通胀', 'PPI']):
        return 'macro.inflation'
    if any(k in text for k in ['非农', '就业']) and '就业' in text:
        return 'macro.jobs'
    if is_macro_credit_event(text):
        return 'macro.credit-growth'
    if is_chip_policy_event(text):
        return 'policy.chip'
    if is_drug_policy_event(text):
        return 'policy.drug'
    return f"misc.{infer_event_type(text)}"


def infer_confirmation_source_ids(text: str) -> list[str]:
    if is_calendar_preview(text) or is_geo_impact_assessment_event(text) or is_geo_reaction_event(text):
        return []
    if any(k in text for k in ['霍尔木兹', '海峡', '船只', '航运', '水雷']):
        return ['src-ukmto', 'src-imo', 'src-whitehouse', 'src-centcom']
    if is_us_iran_event(text) or any(k in text for k in ['制裁', '核问题']):
        return ['src-whitehouse', 'src-state', 'src-centcom', 'src-ofac']
    if contains_any(text, OIL_KEYWORDS):
        return ['src-eia', 'src-opec']
    if any(k in text for k in ['CPI', '通胀', '非农', 'PPI']):
        return ['src-bls-cpi', 'src-fred', 'src-fed']
    if is_macro_credit_event(text):
        return ['src-stats-cn', 'src-pbc']
    if is_chip_policy_event(text):
        return ['src-bis', 'src-ustr', 'src-miit', 'src-mofcom']
    if is_drug_policy_event(text):
        return ['src-nhsa', 'src-nmpa', 'src-cde', 'src-fda']
    return []




def infer_confirmation_target(text: str, source_ids: list[str], source_registry: dict[str, dict[str, str]]) -> str:
    if source_ids:
        return '/'.join(source_registry[s]['source_name'] for s in source_ids if s in source_registry)
    return '待人工指定'


def infer_publishable_status(confirmed_status: str) -> str:
    if confirmed_status in {'已确认', '已交叉验证'}:
        return 'ready'
    return 'needs_confirmation'


def infer_urgency(text: str) -> str:
    if is_calendar_preview(text) or is_geo_reaction_event(text):
        return 'C'
    if any(k in text for k in ['霍尔木兹', '封锁霍尔木兹海峡', '原油暴涨']):
        return 'S'
    if is_geo_impact_assessment_event(text):
        return 'B'
    if is_us_iran_breakdown_event(text):
        return 'A'
    if is_us_iran_progress_event(text):
        return 'A'
    if is_us_iran_stalemate_event(text):
        return 'B'
    if any(k in text for k in ['制裁', 'CPI', '非农', '芯片', '医保', '药监', 'GDP', 'OPEC']):
        return 'A'
    return 'B'


def infer_assets(text: str) -> tuple[str, str, str, str]:
    first_assets: list[str] = []
    ahk_assets: list[str] = []
    themes: list[str] = []
    risk_direction = ''
    if is_calendar_preview(text):
        return '', '', '', ''
    if is_us_iran_progress_event(text):
        first_assets.extend(['原油', '黄金', '美元指数', '全球股指期货'])
        ahk_assets.extend(['风险偏好', '高估值成长', '港股成长'])
        themes.extend(['地缘与能源', '风险偏好'])
        risk_direction = 'risk_on'
    elif is_us_iran_breakdown_event(text):
        first_assets.extend(['原油', '黄金', '美元指数', '航运', '全球股指期货'])
        ahk_assets.extend(['高估值成长', '港股成长', '风险偏好', '资源'])
        themes.extend(['地缘与能源', '风险偏好'])
        risk_direction = 'risk_off'
    elif is_us_iran_stalemate_event(text):
        first_assets.extend(['原油', '黄金', '美元指数', '全球股指期货'])
        themes.extend(['地缘与能源', '风险偏好'])
        risk_direction = ''
    elif is_geo_easing_event(text):
        first_assets.extend(['原油', '黄金', '美元指数', '全球股指期货'])
        ahk_assets.extend(['风险偏好', '高估值成长', '港股成长'])
        themes.extend(['地缘与能源', '风险偏好'])
        risk_direction = 'risk_on'
    elif is_geo_impact_assessment_event(text):
        ahk_assets.extend(['风险偏好', '高估值成长'])
        themes.extend(['地缘与能源', '风险偏好'])
        risk_direction = 'risk_off'
    elif is_geo_reaction_event(text):
        themes.append('地缘与能源')
    elif contains_any(text, GEO_KEYWORDS):
        first_assets.extend(['原油', '黄金', '美元指数', '航运', '全球股指期货'])
        ahk_assets.extend(['高估值成长', '港股成长', '风险偏好', '资源'])
        themes.extend(['地缘与能源', '风险偏好'])
        risk_direction = 'risk_off'
    if contains_any(text, OIL_KEYWORDS):
        first_assets.append('原油')
        ahk_assets.extend(['资源', '化工'])
        themes.append('地缘与能源')
        risk_direction = risk_direction or 'oil_up'
    if contains_any(text, GOLD_KEYWORDS):
        first_assets.append('黄金')
        ahk_assets.append('防守风格')
        risk_direction = risk_direction or 'gold_up'
    if any(k in text for k in ['美债收益率', '10年期美债', '2年期美债', '美元指数', 'CPI', '通胀', 'PPI', '非农']):
        first_assets.extend(['美债', '美元指数'])
        ahk_assets.extend(['港股成长', '高估值成长', '科技成长'])
        themes.extend(['利率与汇率', '增长与通胀'])
        risk_direction = risk_direction or 'rate_up'
    if is_macro_credit_event(text):
        ahk_assets.extend(['A股顺周期', '风险偏好'])
        themes.append('增长与通胀')
    if contains_any(text, INDEX_INCLUSION_KEYWORDS):
        ahk_assets.extend(['存储芯片', '半导体', '科技成长'])
        themes.extend(['财报与经营指引', '风险偏好'])
        risk_direction = risk_direction or 'chip_support'
    elif contains_any(text, COMPANY_EVENT_KEYWORDS) and contains_any(text, TECH_SUBJECT_KEYWORDS):
        ahk_assets.extend(['半导体', 'AI芯片/国产算力', '科技成长'])
        themes.extend(['财报与经营指引', '风险偏好'])
        risk_direction = risk_direction or 'chip_support'
    elif is_chip_policy_event(text):
        ahk_assets.extend(['半导体', '半导体设备', 'AI芯片/国产算力', '存储芯片'])
        themes.append('监管与产业政策')
        if contains_any(text, CHIP_RESTRICT_KEYWORDS):
            risk_direction = risk_direction or 'chip_restrict'
        elif contains_any(text, CHIP_SUPPORT_KEYWORDS):
            risk_direction = risk_direction or 'chip_support'
    if is_drug_policy_event(text):
        ahk_assets.extend(['创新药', '港股创新药'])
        themes.append('监管与产业政策')
        if contains_any(text, DRUG_RESTRICT_KEYWORDS):
            risk_direction = risk_direction or 'drug_restrict'
        elif contains_any(text, DRUG_SUPPORT_KEYWORDS):
            risk_direction = risk_direction or 'drug_support'
    elif contains_any(text, COMPANY_EVENT_KEYWORDS) and contains_any(text, DRUG_SUBJECT_KEYWORDS):
        ahk_assets.extend(['创新药', '港股创新药'])
        themes.extend(['财报与经营指引', '风险偏好'])
        risk_direction = risk_direction or 'drug_support'
    if any(k in text for k in ['比特币', '纳指', '标普', '风险偏好']) and '跌' in text:
        ahk_assets.extend(['风险偏好', '高估值成长', '港股成长'])
        themes.append('风险偏好')
    if any(k in text for k in ['比特币', '纳指', '标普', '风险偏好']) and any(k in text for k in ['涨', '反弹', '走强']):
        ahk_assets.extend(['风险偏好', '高估值成长', '港股成长'])
        themes.append('风险偏好')
        risk_direction = risk_direction or 'risk_on'
    first_assets = list(dict.fromkeys(first_assets))
    ahk_assets = list(dict.fromkeys(ahk_assets))
    themes = list(dict.fromkeys(themes))
    return '|'.join(first_assets), '|'.join(ahk_assets), '|'.join(themes), risk_direction


def normalize_jin10_flashes(flashes: list[dict[str, Any]]) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    for item in flashes:
        content = item.get('content', '')
        if not matches_keywords(content):
            continue
        records.append({
            'timestamp': item.get('time', ''),
            'source': 'jin10.list_flash',
            'source_role': 'discovery',
            'source_tier': 'Tier 2B',
            'headline': content[:120],
            'summary': content,
            'url': item.get('url', ''),
        })
    return records


def fetch_tushare_news(day: str) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    pro = init_tushare_pro()
    start, end = build_time_window(day)
    news_df = pro.news(start_date=start, end_date=end, limit=TUSHARE_NEWS_LIMIT)
    major_df = pro.major_news(start_date=start, end_date=end, limit=TUSHARE_MAJOR_NEWS_LIMIT)
    news_rows = [] if news_df is None else news_df.fillna('').to_dict('records')
    major_rows = [] if major_df is None else major_df.fillna('').to_dict('records')
    return news_rows, major_rows


def normalize_tushare_news(news_rows: list[dict[str, Any]], major_rows: list[dict[str, Any]]) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    for item in news_rows:
        title = str(item.get('title', '') or '')
        content = str(item.get('content', '') or '')
        text = f'{title} {content}'.strip()
        if not text or not matches_keywords(text):
            continue
        records.append({
            'timestamp': str(item.get('datetime', '') or ''),
            'source': 'tushare.news',
            'source_role': 'discovery',
            'source_tier': 'Tier 2B',
            'headline': (title or content)[:120],
            'summary': content or title,
            'url': '',
        })
    for item in major_rows:
        title = str(item.get('title', '') or '')
        text = title.strip()
        if not text or not matches_keywords(text):
            continue
        records.append({
            'timestamp': str(item.get('pub_time', '') or ''),
            'source': 'tushare.major_news',
            'source_role': 'discovery',
            'source_tier': 'Tier 2B',
            'headline': title[:120],
            'summary': title,
            'url': str(item.get('url', '') or ''),
        })
    return records


def append_raw_events(news_capture: Path, records: list[dict[str, str]]) -> list[dict[str, str]]:
    matched: list[dict[str, str]] = []
    with news_capture.open('a', encoding='utf-8') as f:
        for item in records:
            payload = {
                'captured_at': datetime.now().isoformat(timespec='seconds'),
                'source': item.get('source', ''),
                'headline': item.get('headline', ''),
                'summary': item.get('summary', ''),
                'time': item.get('timestamp', ''),
                'url': item.get('url', ''),
            }
            f.write(json.dumps(payload, ensure_ascii=False) + '\n')
            matched.append(item)
    return matched


def write_structured_events(path: Path, matched_records: list[dict[str, str]], source_registry: dict[str, dict[str, str]]) -> None:
    with TEMPLATE.open(newline='', encoding='utf-8') as f:
        fieldnames = next(csv.reader(f))
    with path.open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for idx, item in enumerate(matched_records, start=1):
            content = item.get('summary', '') or item.get('headline', '')
            first_assets, ahk_assets, themes, risk_direction = infer_assets(content)
            source_ids = infer_confirmation_source_ids(content)
            urls = [source_registry[s]['url'] for s in source_ids if s in source_registry and source_registry[s].get('url')]
            writer.writerow({
                'event_id': f'evt-{idx:03d}',
                'timestamp': item.get('timestamp', ''),
                'source': item.get('source', ''),
                'source_role': item.get('source_role', 'discovery'),
                'source_tier': item.get('source_tier', 'Tier 2B'),
                'region': 'global',
                'event_type': infer_event_type(content),
                'headline': item.get('headline', content[:120]),
                'summary': content,
                'confirmed_status': '待确认',
                'status_reason': '当前仅单一发现源，待更多来源或官方确认',
                'corroboration_source_count': '1',
                'price_mapping_status': '未验证',
                'urgency': infer_urgency(content),
                'half_life': '1-3d',
                'dedupe_key': infer_dedupe_key(content),
                'confirmation_target': infer_confirmation_target(content, source_ids, source_registry),
                'confirmation_source_ids': '|'.join(source_ids),
                'confirmation_urls': '|'.join(urls),
                'publishable_status': infer_publishable_status('待确认'),
                'first_impact_assets': first_assets,
                'affected_ahk_assets': ahk_assets,
                'affected_themes': themes,
                'affected_tickers': '',
                'risk_direction': risk_direction,
                'current_anchor_match': 'Y' if (infer_event_type(content) not in {'calendar_preview'} and any(k in content for k in ['美伊', '霍尔木兹', '原油', 'CPI', '芯片', '医保', 'GDP'])) else 'N',
                'needs_followup': 'N' if infer_event_type(content) == 'calendar_preview' else 'Y',
                'notes': item.get('url', ''),
            })


def write_summary(path: Path, flashes: list[dict[str, Any]], calendar: list[dict[str, Any]], quotes: dict[str, Any], matched_records: list[dict[str, str]], tushare_news_rows: list[dict[str, Any]], tushare_major_rows: list[dict[str, Any]], errors: list[str]) -> None:
    lines = ['# Risk Radar Summary', '']
    lines.append('## Capture Summary')
    lines.append(f'- 金十快讯总条数：{len(flashes)}')
    lines.append(f'- TuShare 新闻快讯条数：{len(tushare_news_rows)}')
    lines.append(f'- TuShare 长文新闻条数：{len(tushare_major_rows)}')
    lines.append(f'- 关键词命中条数：{len(matched_records)}')
    lines.append(f'- 本周财经日历条数：{len(calendar)}')
    lines.append(f'- 关键报价条数：{len(quotes)}')
    lines.append('')
    lines.append('## Top Keyword Hits')
    hits = matched_records[:8]
    if hits:
        for item in hits:
            lines.append(f"- {item.get('timestamp','')}｜{item.get('source','')}｜{item.get('headline','')[:160]}")
    else:
        lines.append('- 暂无关键词命中，需人工补检')
    lines.append('')
    lines.append('## Key Quotes')
    if quotes:
        for code, payload in quotes.items():
            if isinstance(payload, dict):
                lines.append(f"- {code}｜{payload.get('name', '')}｜最新 {payload.get('close', '')}｜涨跌 {payload.get('ups_percent', '')}%")
    else:
        lines.append('- 报价待补')
    lines.append('')
    lines.append('## Calendar Reminder')
    important = [item for item in calendar if int(item.get('star', 0) or 0) >= 3][:8]
    if important:
        for item in important:
            lines.append(f"- {item.get('pub_time','')}｜{item.get('title','')}｜预期 {item.get('consensus','')}｜实际 {item.get('actual','')}")
    else:
        lines.append('- 本周高星级日历待人工筛选')
    if errors:
        lines.append('')
        lines.append('## Errors')
        for err in errors:
            lines.append(f'- {err}')
    path.write_text('\n'.join(lines) + '\n', encoding='utf-8')


def main() -> None:
    parser = argparse.ArgumentParser(description='Fetch and initialize news radar inputs.')
    parser.add_argument('--date', default=str(date.today()), help='Target date, format YYYY-MM-DD')
    parser.add_argument('--no-jin10', action='store_true', help='Skip Jin10 calls')
    parser.add_argument('--no-tushare', action='store_true', help='Skip Tushare news calls')
    args = parser.parse_args()

    day = args.date
    raw_day = RAW_ROOT / day
    processed_day = PROCESSED_ROOT / day
    raw_day.mkdir(parents=True, exist_ok=True)
    processed_day.mkdir(parents=True, exist_ok=True)
    source_registry = load_official_sources()

    ensure_file(raw_day / 'source_capture_checklist.md', CHECKLIST.format(day=day))
    (raw_day / 'official_links.md').write_text(build_official_links(day), encoding='utf-8')
    ensure_file(raw_day / 'news_capture.jsonl', '')

    copy_if_missing(TEMPLATE, processed_day / 'overnight_events.csv')
    copy_if_missing(ANCHORS, processed_day / 'current_risk_anchors_snapshot.csv')

    flashes: list[dict[str, Any]] = []
    calendar: list[dict[str, Any]] = []
    quotes: dict[str, Any] = {}
    errors: list[str] = []
    matched_records: list[dict[str, str]] = []
    matched_count = 0
    tushare_news_rows: list[dict[str, Any]] = []
    tushare_major_rows: list[dict[str, Any]] = []

    if not args.no_jin10:
        flash_data, err = safe_run_json('mcporter call jin10.list_flash --output json')
        if err:
            errors.append(f'jin10.list_flash: {err}')
        else:
            save_json(raw_day / 'jin10_list_flash.json', flash_data)
            flashes = list((flash_data or {}).get('items', []))
            matched_records.extend(normalize_jin10_flashes(flashes))

        calendar_data, err = safe_run_json('mcporter call jin10.list_calendar --output json')
        if err:
            errors.append(f'jin10.list_calendar: {err}')
        else:
            save_json(raw_day / 'jin10_list_calendar.json', calendar_data)
            calendar = list(calendar_data or [])

        for code in JIN10_QUOTES:
            payload, err = safe_run_json(f'mcporter call jin10.get_quote code={code} --output json')
            if err:
                errors.append(f'jin10.get_quote {code}: {err}')
                continue
            quotes[code] = payload
        save_json(raw_day / 'jin10_key_quotes.json', quotes)

    if not args.no_tushare:
        try:
            tushare_news_rows, tushare_major_rows = fetch_tushare_news(day)
            save_json(raw_day / 'tushare_news.json', tushare_news_rows)
            save_json(raw_day / 'tushare_major_news.json', tushare_major_rows)
            matched_records.extend(normalize_tushare_news(tushare_news_rows, tushare_major_rows))
        except Exception as exc:  # noqa: BLE001
            errors.append(f'tushare.news/major_news: {exc}')

    matched_records = append_raw_events(raw_day / 'news_capture.jsonl', matched_records)
    matched_count = len(matched_records)

    write_structured_events(processed_day / 'overnight_events.csv', matched_records, source_registry)
    write_summary(processed_day / 'risk_radar_summary.md', flashes, calendar, quotes, matched_records, tushare_news_rows, tushare_major_rows, errors)

    print(f'initialized raw={raw_day}')
    print(f'initialized processed={processed_day}')
    print(f'events_template={(processed_day / "overnight_events.csv").exists()}')
    print(f'anchors_snapshot={(processed_day / "current_risk_anchors_snapshot.csv").exists()}')
    print(f'jin10_flash_items={len(flashes)}')
    print(f'tushare_news_items={len(tushare_news_rows)}')
    print(f'tushare_major_news_items={len(tushare_major_rows)}')
    print(f'keyword_hits={matched_count}')
    print(f'calendar_items={len(calendar)}')
    print(f'quotes_items={len(quotes)}')
    if errors:
        print('errors=')
        for err in errors:
            print(f'- {err}')


if __name__ == '__main__':
    main()
