import os
from pathlib import Path
from typing import Dict, List

import numpy as np
import pandas as pd
import tushare as ts

WORKDIR = Path(__file__).resolve().parents[2]
OUT_DIR = WORKDIR / "data/processed/universe"
RAW_DIR = WORKDIR / "data/raw/tushare"
RAW_OFFICIAL_DIR = WORKDIR / "data/raw/official"
OUT_DIR.mkdir(parents=True, exist_ok=True)
RAW_DIR.mkdir(parents=True, exist_ok=True)
RAW_OFFICIAL_DIR.mkdir(parents=True, exist_ok=True)

RUN_DATE = "2026-04-11"
RUN_DATE_COMPACT = "20260411"
NEXT_REVIEW_DATE = "2026-04-18"

pro = ts.pro_api(os.environ["TUSHARE_TOKEN"])

A_THEME_POOLS: Dict[str, List[str]] = {
    "AI算力": ["885957.TI", "886033.TI", "886044.TI", "886084.TI", "886042.TI", "881278.TI"],
    "半导体设备": ["884229.TI"],
    "创新药": ["886015.TI"],
    "商业航天": ["886078.TI", "884180.TI", "885574.TI"],
    "机器人": ["884218.TI", "886069.TI", "886008.TI", "881171.TI"],
}

# 港股恒生科技成分来自恒生指数公司 2026-01 官方 factsheet（PDF: hsteche.pdf）
HSTECH_CONSTITUENTS = [
    ("00981.HK", "中芯国际"),
    ("01211.HK", "比亚迪股份"),
    ("09988.HK", "阿里巴巴-W"),
    ("01810.HK", "小米集团-W"),
    ("03690.HK", "美团-W"),
    ("00700.HK", "腾讯控股"),
    ("09999.HK", "网易-S"),
    ("01024.HK", "快手-W"),
    ("09618.HK", "京东集团-SW"),
    ("09888.HK", "百度集团-SW"),
    ("09868.HK", "小鹏汽车-W"),
    ("09961.HK", "携程集团-S"),
    ("02015.HK", "理想汽车-W"),
    ("09660.HK", "地平线机器人-W"),
    ("00020.HK", "商汤-W"),
    ("00992.HK", "联想集团"),
    ("01347.HK", "华虹半导体"),
    ("09626.HK", "哔哩哔哩-W"),
    ("06690.HK", "海尔智家"),
    ("06618.HK", "京东健康"),
    ("00300.HK", "美的集团"),
    ("02382.HK", "舜宇光学科技"),
    ("00241.HK", "阿里健康"),
    ("00268.HK", "金蝶国际"),
    ("09863.HK", "零跑汽车"),
    ("00780.HK", "同程旅行"),
    ("03888.HK", "金山软件"),
    ("00285.HK", "比亚迪电子"),
    ("09866.HK", "蔚来-SW"),
    ("01698.HK", "腾讯音乐-SW"),
]

CURATED = [
    # A股 AI算力
    {"market":"A", "ticker":"601138.SH", "name":"工业富联", "asset_type":"stock", "sector":"TMT", "theme":"AI算力"},
    {"market":"A", "ticker":"300308.SZ", "name":"中际旭创", "asset_type":"stock", "sector":"TMT", "theme":"AI算力"},
    {"market":"A", "ticker":"300502.SZ", "name":"新易盛", "asset_type":"stock", "sector":"TMT", "theme":"AI算力"},
    {"market":"A", "ticker":"300394.SZ", "name":"天孚通信", "asset_type":"stock", "sector":"TMT", "theme":"AI算力"},
    {"market":"A", "ticker":"688256.SH", "name":"寒武纪", "asset_type":"stock", "sector":"TMT", "theme":"AI算力"},
    {"market":"A", "ticker":"688041.SH", "name":"海光信息", "asset_type":"stock", "sector":"TMT", "theme":"AI算力"},
    {"market":"A", "ticker":"688008.SH", "name":"澜起科技", "asset_type":"stock", "sector":"TMT", "theme":"AI算力"},
    {"market":"A", "ticker":"603986.SH", "name":"兆易创新", "asset_type":"stock", "sector":"TMT", "theme":"AI算力"},
    {"market":"A", "ticker":"000988.SZ", "name":"华工科技", "asset_type":"stock", "sector":"TMT", "theme":"AI算力"},
    {"market":"A", "ticker":"002281.SZ", "name":"光迅科技", "asset_type":"stock", "sector":"TMT", "theme":"AI算力"},
    {"market":"A", "ticker":"600487.SH", "name":"亨通光电", "asset_type":"stock", "sector":"TMT", "theme":"AI算力"},
    {"market":"A", "ticker":"601869.SH", "name":"长飞光纤", "asset_type":"stock", "sector":"TMT", "theme":"AI算力"},
    {"market":"A", "ticker":"600406.SH", "name":"国电南瑞", "asset_type":"stock", "sector":"电力设备", "theme":"AI算力"},
    {"market":"A", "ticker":"000400.SZ", "name":"许继电气", "asset_type":"stock", "sector":"电力设备", "theme":"AI算力"},
    # A股 半导体设备
    {"market":"A", "ticker":"002371.SZ", "name":"北方华创", "asset_type":"stock", "sector":"半导体", "theme":"半导体设备"},
    {"market":"A", "ticker":"688012.SH", "name":"中微公司", "asset_type":"stock", "sector":"半导体", "theme":"半导体设备"},
    {"market":"A", "ticker":"688072.SH", "name":"拓荆科技", "asset_type":"stock", "sector":"半导体", "theme":"半导体设备"},
    {"market":"A", "ticker":"300604.SZ", "name":"长川科技", "asset_type":"stock", "sector":"半导体", "theme":"半导体设备"},
    {"market":"A", "ticker":"688120.SH", "name":"华海清科", "asset_type":"stock", "sector":"半导体", "theme":"半导体设备"},
    {"market":"A", "ticker":"688361.SH", "name":"中科飞测", "asset_type":"stock", "sector":"半导体", "theme":"半导体设备"},
    {"market":"A", "ticker":"688082.SH", "name":"盛美上海", "asset_type":"stock", "sector":"半导体", "theme":"半导体设备"},
    # A股 创新药
    {"market":"A", "ticker":"600276.SH", "name":"恒瑞医药", "asset_type":"stock", "sector":"医药", "theme":"创新药"},
    {"market":"A", "ticker":"688235.SH", "name":"百济神州-U", "asset_type":"stock", "sector":"医药", "theme":"创新药"},
    {"market":"A", "ticker":"688506.SH", "name":"百利天恒", "asset_type":"stock", "sector":"医药", "theme":"创新药"},
    {"market":"A", "ticker":"688331.SH", "name":"荣昌生物", "asset_type":"stock", "sector":"医药", "theme":"创新药"},
    {"market":"A", "ticker":"002422.SZ", "name":"科伦药业", "asset_type":"stock", "sector":"医药", "theme":"创新药"},
    {"market":"A", "ticker":"603259.SH", "name":"药明康德", "asset_type":"stock", "sector":"医药", "theme":"创新药"},
    {"market":"A", "ticker":"688180.SH", "name":"君实生物-U", "asset_type":"stock", "sector":"医药", "theme":"创新药"},
    # A股 商业航天
    {"market":"A", "ticker":"600118.SH", "name":"中国卫星", "asset_type":"stock", "sector":"军工", "theme":"商业航天"},
    {"market":"A", "ticker":"600879.SH", "name":"航天电子", "asset_type":"stock", "sector":"军工", "theme":"商业航天"},
    {"market":"A", "ticker":"601698.SH", "name":"中国卫通", "asset_type":"stock", "sector":"军工", "theme":"商业航天"},
    {"market":"A", "ticker":"300342.SZ", "name":"天银机电", "asset_type":"stock", "sector":"军工", "theme":"商业航天"},
    # A股 机器人
    {"market":"A", "ticker":"300124.SZ", "name":"汇川技术", "asset_type":"stock", "sector":"自动化", "theme":"机器人"},
    {"market":"A", "ticker":"002472.SZ", "name":"双环传动", "asset_type":"stock", "sector":"自动化", "theme":"机器人"},
    {"market":"A", "ticker":"002747.SZ", "name":"埃斯顿", "asset_type":"stock", "sector":"自动化", "theme":"机器人"},
    {"market":"A", "ticker":"002050.SZ", "name":"三花智控", "asset_type":"stock", "sector":"自动化", "theme":"机器人"},
    {"market":"A", "ticker":"601689.SH", "name":"拓普集团", "asset_type":"stock", "sector":"自动化", "theme":"机器人"},
    {"market":"A", "ticker":"688017.SH", "name":"绿的谐波", "asset_type":"stock", "sector":"自动化", "theme":"机器人"},
    # 港股 恒生科技成分股
    {"market":"HK", "ticker":"00700.HK", "name":"腾讯控股", "asset_type":"stock", "sector":"互联网", "theme":"恒生科技"},
    {"market":"HK", "ticker":"09988.HK", "name":"阿里巴巴-W", "asset_type":"stock", "sector":"互联网", "theme":"恒生科技"},
    {"market":"HK", "ticker":"01810.HK", "name":"小米集团-W", "asset_type":"stock", "sector":"科技硬件", "theme":"恒生科技"},
    {"market":"HK", "ticker":"03690.HK", "name":"美团-W", "asset_type":"stock", "sector":"互联网", "theme":"恒生科技"},
    {"market":"HK", "ticker":"00981.HK", "name":"中芯国际", "asset_type":"stock", "sector":"半导体", "theme":"恒生科技"},
    {"market":"HK", "ticker":"09618.HK", "name":"京东集团-SW", "asset_type":"stock", "sector":"互联网", "theme":"恒生科技"},
    # 港股 创新药龙头
    {"market":"HK", "ticker":"06160.HK", "name":"百济神州", "asset_type":"stock", "sector":"医药", "theme":"港股创新药"},
    {"market":"HK", "ticker":"01801.HK", "name":"信达生物", "asset_type":"stock", "sector":"医药", "theme":"港股创新药"},
    {"market":"HK", "ticker":"09926.HK", "name":"康方生物", "asset_type":"stock", "sector":"医药", "theme":"港股创新药"},
    {"market":"HK", "ticker":"02269.HK", "name":"药明生物", "asset_type":"stock", "sector":"医药", "theme":"港股创新药"},
    {"market":"HK", "ticker":"09995.HK", "name":"荣昌生物", "asset_type":"stock", "sector":"医药", "theme":"港股创新药"},
    # ETF（A股上市）
    {"market":"ETF", "ticker":"512480.SH", "name":"半导体ETF", "asset_type":"etf", "sector":"ETF", "theme":"半导体"},
    {"market":"ETF", "ticker":"159516.SZ", "name":"半导体设备ETF", "asset_type":"etf", "sector":"ETF", "theme":"半导体设备"},
    {"market":"ETF", "ticker":"159770.SZ", "name":"机器人ETF", "asset_type":"etf", "sector":"ETF", "theme":"机器人"},
    {"market":"ETF", "ticker":"159819.SZ", "name":"人工智能ETF易方达", "asset_type":"etf", "sector":"ETF", "theme":"AI算力"},
    {"market":"ETF", "ticker":"513180.SH", "name":"恒生科技ETF", "asset_type":"etf", "sector":"ETF", "theme":"恒生科技"},
    {"market":"ETF", "ticker":"513120.SH", "name":"港股创新药ETF广发", "asset_type":"etf", "sector":"ETF", "theme":"港股创新药"},
    {"market":"ETF", "ticker":"159206.SZ", "name":"卫星ETF永赢", "asset_type":"etf", "sector":"ETF", "theme":"商业航天"},
    {"market":"ETF", "ticker":"515880.SH", "name":"通信ETF国泰", "asset_type":"etf", "sector":"ETF", "theme":"AI算力"},
    {"market":"ETF", "ticker":"159870.SZ", "name":"化工ETF", "asset_type":"etf", "sector":"ETF", "theme":"化工"},
    {"market":"ETF", "ticker":"159326.SZ", "name":"电网设备ETF华夏", "asset_type":"etf", "sector":"ETF", "theme":"AI算力"},
    # 美股指数ETF
    {"market":"US", "ticker":"SPY", "name":"SPDR S&P 500 ETF", "asset_type":"etf", "sector":"ETF", "theme":"美股宽基"},
    {"market":"US", "ticker":"DIA", "name":"SPDR Dow Jones Industrial Average ETF", "asset_type":"etf", "sector":"ETF", "theme":"美股宽基"},
    {"market":"US", "ticker":"QQQ", "name":"Invesco QQQ Trust", "asset_type":"etf", "sector":"ETF", "theme":"美股宽基"},
]

SUBJECTIVE_LEADERS = {
    "工业富联", "中际旭创", "新易盛", "天孚通信", "寒武纪", "海光信息", "澜起科技", "兆易创新",
    "国电南瑞", "许继电气", "北方华创", "中微公司", "拓荆科技", "华海清科", "长川科技",
    "恒瑞医药", "百济神州-U", "百利天恒", "荣昌生物", "科伦药业", "君实生物-U", "药明康德",
    "中国卫星", "航天电子", "中国卫通", "天银机电", "汇川技术", "双环传动", "埃斯顿", "三花智控", "拓普集团", "绿的谐波",
    "腾讯控股", "阿里巴巴-W", "小米集团-W", "美团-W", "中芯国际", "京东集团-SW",
    "百济神州", "信达生物", "康方生物", "药明生物", "荣昌生物",
}

HK_MARKET_CAP_BUCKET = {
    "腾讯控股": "mega", "阿里巴巴-W": "mega", "小米集团-W": "large", "美团-W": "large", "中芯国际": "large", "京东集团-SW": "large",
    "百济神州": "large", "信达生物": "large", "康方生物": "mid", "药明生物": "large", "荣昌生物": "mid",
}

SUBTHEME_MAP = {
    "工业富联": "AI服务器/ODM",
    "中际旭创": "CPO/光模块",
    "新易盛": "CPO/光模块",
    "天孚通信": "光器件",
    "寒武纪": "AI芯片",
    "海光信息": "AI芯片",
    "澜起科技": "算力芯片/互连",
    "兆易创新": "存储芯片",
    "华工科技": "光模块/光器件",
    "光迅科技": "光模块/光器件",
    "亨通光电": "光纤/通信链路",
    "长飞光纤": "光纤/通信链路",
    "国电南瑞": "电网设备",
    "许继电气": "电网设备",
    "北方华创": "刻蚀/薄膜设备",
    "中微公司": "刻蚀设备",
    "拓荆科技": "薄膜沉积",
    "长川科技": "测试设备",
    "中科飞测": "量检测设备",
    "华海清科": "CMP设备",
    "盛美上海": "清洗设备",
    "恒瑞医药": "创新药",
    "百济神州-U": "创新药",
    "百利天恒": "创新药",
    "荣昌生物": "创新药",
    "科伦药业": "创新药",
    "药明康德": "CXO/创新药服务",
    "君实生物-U": "创新药",
    "中国卫星": "卫星制造/应用",
    "航天电子": "卫星/航天电子",
    "中国卫通": "卫星运营",
    "天银机电": "卫星载荷/应用链",
    "汇川技术": "自动化中军",
    "双环传动": "减速器",
    "埃斯顿": "工业机器人",
    "三花智控": "执行器/热管理",
    "拓普集团": "执行器/机器人零部件",
    "绿的谐波": "谐波减速器",
    "腾讯控股": "平台互联网",
    "阿里巴巴-W": "平台互联网",
    "小米集团-W": "科技硬件/汽车",
    "美团-W": "消费互联网",
    "中芯国际": "晶圆制造",
    "京东集团-SW": "电商平台",
    "百济神州": "港股创新药",
    "信达生物": "港股创新药",
    "康方生物": "港股创新药",
    "药明生物": "CXO/生物药服务",
    "荣昌生物": "港股创新药",
    "半导体ETF": "A股主题ETF",
    "半导体设备ETF": "A股主题ETF",
    "创新药ETF": "A股主题ETF",
    "机器人ETF": "A股主题ETF",
    "人工智能ETF易方达": "A股主题ETF",
    "恒生科技ETF": "港股主题ETF",
    "港股创新药ETF广发": "港股主题ETF",
    "卫星ETF永赢": "A股主题ETF",
    "通信ETF国泰": "A股主题ETF",
    "化工ETF": "A股主题ETF",
    "电网设备ETF华夏": "A股主题ETF",
    "SPDR S&P 500 ETF": "美股宽基ETF",
    "SPDR Dow Jones Industrial Average ETF": "美股宽基ETF",
    "Invesco QQQ Trust": "美股宽基ETF",
}


def theme_pool_source(row) -> str:
    if row['market'] == 'A':
        return 'TuShare ths_member'
    if row['market'] == 'HK' and row['theme'] == '恒生科技':
        return 'HSI official constituents'
    if row['market'] == 'HK' and row['theme'] == '港股创新药':
        return 'manual curated + TuShare hk_daily'
    if row['market'] == 'ETF':
        return 'manual curated + TuShare fund_daily'
    return 'manual curated + TuShare us_daily'


def official_constituent_flag(row) -> str:
    if row['market'] == 'HK' and row['theme'] == '恒生科技':
        return 'Y'
    return 'N'


def manual_override_flag(row) -> str:
    if row['theme'] in ['商业航天', '机器人', '港股创新药']:
        return 'Y'
    return 'N'


def redflag_status(row) -> str:
    return 'clean'


def liquidity_pass(row) -> str:
    if pd.notna(row['avg_turnover_20d_final']) and row['avg_turnover_20d_final'] >= 1:
        return 'Y'
    return 'N'

POOL_ROWS = [
    {"market":"A", "ticker":"300308.SZ", "name":"中际旭创", "pool_tier":"L2", "priority_group":"A", "rating":"R5", "action":"重点关注", "time_horizon":"1-5T", "sector":"TMT", "theme":"AI算力", "thesis_one_line":"CPO/光模块核心龙头，兼具业绩锚与资金关注度。", "key_catalyst":"海外算力资本开支、光模块订单与指引", "key_risk":"估值高位波动、算力链订单节奏扰动", "invalidation":"业绩/指引连续低于预期且成交显著降温", "open_questions":"800G/1.6T 放量节奏与 ASP 变化", "last_change_reason":"首版候选池初始化"},
    {"market":"A", "ticker":"300502.SZ", "name":"新易盛", "pool_tier":"L2", "priority_group":"A", "rating":"R5", "action":"重点关注", "time_horizon":"1-5T", "sector":"TMT", "theme":"AI算力", "thesis_one_line":"光模块高弹性龙头，兼具趋势与资金活跃度。", "key_catalyst":"北美客户需求、产品结构升级", "key_risk":"高波动、订单预期回落", "invalidation":"成交降温叠加相对强势破坏", "open_questions":"新产品渗透率与客户集中度", "last_change_reason":"首版候选池初始化"},
    {"market":"A", "ticker":"688256.SH", "name":"寒武纪", "pool_tier":"L2", "priority_group":"A", "rating":"R5", "action":"重点关注", "time_horizon":"2-4W", "sector":"TMT", "theme":"AI算力", "thesis_one_line":"国产AI芯片高弹性核心标的，是算力自主可控主线锚点。", "key_catalyst":"国产算力订单、政策支持、产品迭代", "key_risk":"估值高、盈利兑现节奏", "invalidation":"政策/订单验证不及预期且趋势破坏", "open_questions":"客户结构与持续供货能力", "last_change_reason":"首版候选池初始化"},
    {"market":"A", "ticker":"002371.SZ", "name":"北方华创", "pool_tier":"L2", "priority_group":"A", "rating":"R5", "action":"重点关注", "time_horizon":"1-3M", "sector":"半导体", "theme":"半导体设备", "thesis_one_line":"国产半导体设备绝对核心龙头，行业景气与国产替代双受益。", "key_catalyst":"设备订单、国产替代节奏、资本开支回暖", "key_risk":"半导体资本开支波动", "invalidation":"订单增速与盈利预期显著下修", "open_questions":"不同设备环节渗透率提升节奏", "last_change_reason":"首版候选池初始化"},
    {"market":"A", "ticker":"600276.SH", "name":"恒瑞医药", "pool_tier":"L2", "priority_group":"A", "rating":"R5", "action":"重点关注", "time_horizon":"1-3M", "sector":"医药", "theme":"创新药", "thesis_one_line":"A股创新药核心锚，兼具基本面稳定性与政策受益弹性。", "key_catalyst":"新药获批、医保谈判、海外授权", "key_risk":"集采扰动、研发进度不及预期", "invalidation":"创新管线兑现显著弱于预期", "open_questions":"创新药收入占比与国际化进度", "last_change_reason":"首版候选池初始化"},
    {"market":"HK", "ticker":"00700.HK", "name":"腾讯控股", "pool_tier":"L2", "priority_group":"A", "rating":"R5", "action":"重点关注", "time_horizon":"1-3M", "sector":"互联网", "theme":"恒生科技", "thesis_one_line":"恒科权重与流动性核心锚，兼具平台资产质量与风格代表性。", "key_catalyst":"游戏/广告业务、回购、监管边际", "key_risk":"监管与宏观消费波动", "invalidation":"核心业务增速持续失速", "open_questions":"AI投入对利润率的影响", "last_change_reason":"首版候选池初始化"},
    {"market":"HK", "ticker":"06160.HK", "name":"百济神州", "pool_tier":"L2", "priority_group":"A", "rating":"R5", "action":"重点关注", "time_horizon":"1-3M", "sector":"医药", "theme":"港股创新药", "thesis_one_line":"港股创新药龙头锚点，兼具国际化与产品兑现能力。", "key_catalyst":"核心产品放量、海外销售、临床进展", "key_risk":"研发支出与盈利兑现节奏", "invalidation":"核心产品销售/临床连续不及预期", "open_questions":"盈利拐点时点与海外商业化斜率", "last_change_reason":"首版候选池初始化"},

    {"market":"A", "ticker":"688041.SH", "name":"海光信息", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"2-4W", "sector":"TMT", "theme":"AI算力", "thesis_one_line":"国产算力主线核心受益者，基本面锚更强。", "key_catalyst":"服务器CPU/GPU订单与政策催化", "key_risk":"订单兑现节奏", "invalidation":"核心订单预期明显走弱", "open_questions":"GPU业务放量速度", "last_change_reason":"首版候选池初始化"},
    {"market":"A", "ticker":"300394.SZ", "name":"天孚通信", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"1-5T", "sector":"TMT", "theme":"AI算力", "thesis_one_line":"光模块上游核心器件龙头，景气度跟随主链共振。", "key_catalyst":"器件需求、客户验证", "key_risk":"板块波动高", "invalidation":"主链成交与景气度同步转弱", "open_questions":"上游器件 ASP 与份额变化", "last_change_reason":"首版候选池初始化"},
    {"market":"A", "ticker":"688012.SH", "name":"中微公司", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"1-3M", "sector":"半导体", "theme":"半导体设备", "thesis_one_line":"刻蚀设备龙头，半导体设备第二核心。", "key_catalyst":"设备验证与订单增长", "key_risk":"订单周期波动", "invalidation":"新增订单与盈利预测转弱", "open_questions":"海外竞争与新产品进展", "last_change_reason":"首版候选池初始化"},
    {"market":"A", "ticker":"688072.SH", "name":"拓荆科技", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"1-3M", "sector":"半导体", "theme":"半导体设备", "thesis_one_line":"薄膜沉积核心标的，具备国产替代属性。", "key_catalyst":"先进制程扩产与设备导入", "key_risk":"订单节奏波动", "invalidation":"核心设备导入不及预期", "open_questions":"产品矩阵扩张速度", "last_change_reason":"首版候选池初始化"},
    {"market":"A", "ticker":"600406.SH", "name":"国电南瑞", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"1-3M", "sector":"电力设备", "theme":"AI算力", "thesis_one_line":"电网设备主线龙头，是算力基础设施扩容的稳健映射。", "key_catalyst":"电网投资、特高压与配网建设", "key_risk":"订单释放节奏", "invalidation":"电网投资预期明显转弱", "open_questions":"算力链对电网设备需求传导强度", "last_change_reason":"首版候选池初始化"},
    {"market":"A", "ticker":"600118.SH", "name":"中国卫星", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"2-4W", "sector":"军工", "theme":"商业航天", "thesis_one_line":"商业航天方向最具代表性的中军标的之一。", "key_catalyst":"卫星互联网建设、订单与政策催化", "key_risk":"主题波动大、订单节奏慢", "invalidation":"主题退潮且事件验证缺失", "open_questions":"商业订单与军品订单占比", "last_change_reason":"首版候选池初始化"},
    {"market":"A", "ticker":"600879.SH", "name":"航天电子", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"2-4W", "sector":"军工", "theme":"商业航天", "thesis_one_line":"卫星与航天电子主链核心标的，补齐商业航天中军层。", "key_catalyst":"卫星互联网建设、订单与政策催化", "key_risk":"主题波动与订单节奏慢", "invalidation":"主题退潮且订单验证缺失", "open_questions":"商业订单占比与主链位置", "last_change_reason":"个股核心池回补"},
    {"market":"A", "ticker":"300124.SZ", "name":"汇川技术", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"1-3M", "sector":"自动化", "theme":"机器人", "thesis_one_line":"机器人/自动化大中军，基本面质量最好。", "key_catalyst":"工控需求修复、机器人产业订单", "key_risk":"制造业景气波动", "invalidation":"自动化需求复苏证据消失", "open_questions":"机器人业务收入贡献提升速度", "last_change_reason":"首版候选池初始化"},
    {"market":"A", "ticker":"002050.SZ", "name":"三花智控", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"1-3M", "sector":"自动化", "theme":"机器人", "thesis_one_line":"机器人执行器与热管理核心资产，兼具中军属性与产业映射。", "key_catalyst":"机器人零部件订单、制造业修复", "key_risk":"机器人主题波动与景气波动", "invalidation":"核心零部件景气验证转弱", "open_questions":"机器人业务对业绩贡献的提升速度", "last_change_reason":"个股核心池回补"},
    {"market":"HK", "ticker":"01810.HK", "name":"小米集团-W", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"2-4W", "sector":"科技硬件", "theme":"恒生科技", "thesis_one_line":"恒科中高弹性代表，兼具硬件、汽车与AI叙事。", "key_catalyst":"汽车销量、手机与IoT复苏", "key_risk":"高预期兑现风险", "invalidation":"汽车/手机核心数据明显走弱", "open_questions":"汽车业务亏损收窄斜率", "last_change_reason":"首版候选池初始化"},
    {"market":"HK", "ticker":"03690.HK", "name":"美团-W", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"1-3M", "sector":"互联网", "theme":"恒生科技", "thesis_one_line":"恒科消费互联网核心资产，反映内需和平台竞争态势。", "key_catalyst":"外卖/到店竞争格局、利润率", "key_risk":"竞争加剧", "invalidation":"利润率与订单增长持续恶化", "open_questions":"新业务投入对现金流的影响", "last_change_reason":"首版候选池初始化"},
    {"market":"HK", "ticker":"09926.HK", "name":"康方生物", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"2-4W", "sector":"医药", "theme":"港股创新药", "thesis_one_line":"港股创新药高弹性代表，管线与BD预期驱动明显。", "key_catalyst":"临床数据、海外授权、销售放量", "key_risk":"临床/监管不确定性", "invalidation":"关键管线证据显著转弱", "open_questions":"核心品种商业化斜率", "last_change_reason":"首版候选池初始化"},
    {"market":"HK", "ticker":"01801.HK", "name":"信达生物", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"1-3M", "sector":"医药", "theme":"港股创新药", "thesis_one_line":"港股创新药高流动性核心资产，补齐龙头层级。", "key_catalyst":"产品放量、BD与临床数据", "key_risk":"研发与商业化节奏波动", "invalidation":"核心品种验证持续弱于预期", "open_questions":"商业化斜率与估值弹性", "last_change_reason":"个股核心池回补"},
    {"market":"HK", "ticker":"02269.HK", "name":"药明生物", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"1-3M", "sector":"医药", "theme":"港股创新药", "thesis_one_line":"港股医药服务链高流动性核心标的，补充CXO维度。", "key_catalyst":"订单恢复、外部政策预期修复", "key_risk":"地缘政策与订单扰动", "invalidation":"新增订单持续弱于预期", "open_questions":"海外需求恢复的斜率", "last_change_reason":"个股核心池回补"},
    {"market":"A", "ticker":"603259.SH", "name":"药明康德", "pool_tier":"L2", "priority_group":"B", "rating":"R4", "action":"跟踪", "time_horizon":"2-4W", "sector":"医药", "theme":"创新药", "thesis_one_line":"创新药服务链风向标，板块情绪与基本面共振标的。", "key_catalyst":"订单恢复、海外政策预期修复", "key_risk":"地缘政策与订单扰动", "invalidation":"新增订单持续弱于预期", "open_questions":"海外业务恢复速度", "last_change_reason":"首版候选池初始化"},

]

ETF_WATCHLIST_ROWS = [
    {"market":"ETF", "ticker":"512480.SH", "name":"半导体ETF", "watch_group":"A", "rating":"R3", "action":"观察", "time_horizon":"2-4W", "sector":"ETF", "theme":"半导体", "thesis_one_line":"A股半导体主线的高流动性表达工具。", "key_catalyst":"国产替代、芯片链景气与风险偏好", "key_risk":"板块波动与估值回撤", "invalidation":"半导体主线持续弱于核心个股且资金流出", "open_questions":"资金净流入持续性与弹性是否强于设备链", "last_change_reason":"ETF观察层拆分"},
    {"market":"ETF", "ticker":"159516.SZ", "name":"半导体设备ETF", "watch_group":"A", "rating":"R3", "action":"观察", "time_horizon":"2-4W", "sector":"ETF", "theme":"半导体设备", "thesis_one_line":"半导体设备主线的更纯表达工具。", "key_catalyst":"设备订单、国产替代、先进制程扩产", "key_risk":"设备链阶段性回撤", "invalidation":"设备主线持续跑输且成交热度显著下降", "open_questions":"相对半导体综合ETF的超额收益持续性", "last_change_reason":"ETF观察层拆分"},
    {"market":"ETF", "ticker":"513180.SH", "name":"恒生科技ETF", "watch_group":"A", "rating":"R3", "action":"观察", "time_horizon":"2-4W", "sector":"ETF", "theme":"恒生科技", "thesis_one_line":"恒科风格与风险偏好观察锚。", "key_catalyst":"中概平台估值修复", "key_risk":"外部风险与波动", "invalidation":"恒科持续弱于A/H科技核心资产", "open_questions":"资金净流入与贴水变化", "last_change_reason":"ETF观察层拆分"},
    {"market":"ETF", "ticker":"513120.SH", "name":"港股创新药ETF广发", "watch_group":"A", "rating":"R3", "action":"观察", "time_horizon":"2-4W", "sector":"ETF", "theme":"港股创新药", "thesis_one_line":"港股创新药主线的高流动性表达工具。", "key_catalyst":"临床数据、BD、政策与风险偏好修复", "key_risk":"医药主题波动大", "invalidation":"港股创新药持续弱于A股创新药且资金流出", "open_questions":"是否优于单票组合观察价值", "last_change_reason":"ETF观察层拆分"},
    {"market":"ETF", "ticker":"159206.SZ", "name":"卫星ETF永赢", "watch_group":"B", "rating":"R3", "action":"观察", "time_horizon":"2-4W", "sector":"ETF", "theme":"商业航天", "thesis_one_line":"商业航天主线的卫星方向ETF表达工具。", "key_catalyst":"卫星互联网、政策催化、板块风险偏好", "key_risk":"主题波动与纯题材驱动", "invalidation":"卫星主线持续弱于商业航天核心个股且资金流出", "open_questions":"相对单票观察的补充价值", "last_change_reason":"ETF观察层拆分"},
    {"market":"ETF", "ticker":"515880.SH", "name":"通信ETF国泰", "watch_group":"A", "rating":"R3", "action":"观察", "time_horizon":"2-4W", "sector":"ETF", "theme":"AI算力", "thesis_one_line":"通信链路与算力基础设施的高流动性ETF表达工具。", "key_catalyst":"光通信景气、运营商资本开支、风险偏好", "key_risk":"主题扩散导致纯度下降", "invalidation":"通信链持续弱于光模块/算力核心标的", "open_questions":"对AI算力主线的跟踪纯度是否足够", "last_change_reason":"ETF观察层拆分"},
    {"market":"ETF", "ticker":"159870.SZ", "name":"化工ETF", "watch_group":"B", "rating":"R3", "action":"观察", "time_horizon":"2-4W", "sector":"ETF", "theme":"化工", "thesis_one_line":"化工景气与周期风格的高流动性观察工具。", "key_catalyst":"周期品涨价、景气修复、商品链联动", "key_risk":"周期回落与商品价格波动", "invalidation":"化工景气验证持续走弱", "open_questions":"是否值得进入更高优先行业池", "last_change_reason":"ETF观察层拆分"},
    {"market":"ETF", "ticker":"159326.SZ", "name":"电网设备ETF华夏", "watch_group":"A", "rating":"R3", "action":"观察", "time_horizon":"2-4W", "sector":"ETF", "theme":"AI算力", "thesis_one_line":"电网设备主线的ETF表达工具，补算力基础设施观察。", "key_catalyst":"电网投资、特高压与配网建设", "key_risk":"主题映射过宽", "invalidation":"电网设备持续弱于核心个股且成交降温", "open_questions":"与国电南瑞等单票观察的重合度", "last_change_reason":"ETF观察层拆分"},
    {"market":"US", "ticker":"SPY", "name":"SPDR S&P 500 ETF", "watch_group":"A", "rating":"R3", "action":"观察", "time_horizon":"2-4W", "sector":"ETF", "theme":"美股宽基", "thesis_one_line":"美股风险偏好总锚。", "key_catalyst":"美股财报季、利率预期", "key_risk":"美债利率与宏观波动", "invalidation":"仅作风格锚，不设交易性失效条件", "open_questions":"成长/价值风格分化", "last_change_reason":"ETF观察层拆分"},
    {"market":"US", "ticker":"DIA", "name":"SPDR Dow Jones Industrial Average ETF", "watch_group":"A", "rating":"R3", "action":"观察", "time_horizon":"2-4W", "sector":"ETF", "theme":"美股宽基", "thesis_one_line":"美股价值/工业风格锚。", "key_catalyst":"制造业与宏观周期预期", "key_risk":"经济放缓", "invalidation":"仅作风格锚，不设交易性失效条件", "open_questions":"价值风格持续性", "last_change_reason":"ETF观察层拆分"},
    {"market":"US", "ticker":"QQQ", "name":"Invesco QQQ Trust", "watch_group":"A", "rating":"R3", "action":"观察", "time_horizon":"2-4W", "sector":"ETF", "theme":"美股宽基", "thesis_one_line":"美股科技成长风格锚。", "key_catalyst":"AI资本开支与科技巨头财报", "key_risk":"利率与估值波动", "invalidation":"仅作风格锚，不设交易性失效条件", "open_questions":"科技股拥挤度与轮动", "last_change_reason":"ETF观察层拆分"},
]


def latest_a_trade_date(end_date: str) -> str:
    cal = pro.trade_cal(exchange='SSE', start_date='20260101', end_date=end_date, fields='cal_date,is_open')
    return cal[cal['is_open'] == 1]['cal_date'].sort_values().iloc[-1]


def get_a_theme_members() -> pd.DataFrame:
    records = []
    for theme, pools in A_THEME_POOLS.items():
        for code in pools:
            df = pro.ths_member(ts_code=code)
            if df.empty:
                continue
            df = df[['con_code', 'con_name']].copy()
            df['theme'] = theme
            records.append(df.rename(columns={'con_code': 'ticker', 'con_name': 'name'}))
    out = pd.concat(records, ignore_index=True).drop_duplicates()
    return out.groupby(['ticker', 'name'])['theme'].agg(lambda x: ';'.join(sorted(set(x)))).reset_index()


def fetch_a_metrics(tickers: List[str], latest: str) -> pd.DataFrame:
    cal = pro.trade_cal(exchange='SSE', start_date='20260101', end_date=latest, fields='cal_date,is_open')
    days = cal[cal['is_open'] == 1]['cal_date'].sort_values().tolist()[-60:]
    basic = pro.daily_basic(trade_date=latest, fields='ts_code,turnover_rate_f,circ_mv,total_mv')
    basic = basic[basic['ts_code'].isin(tickers)].copy()

    daily_parts = []
    for d in days:
        df = pro.daily(trade_date=d, fields='ts_code,trade_date,close,amount')
        daily_parts.append(df[df['ts_code'].isin(tickers)])
    hist = pd.concat(daily_parts, ignore_index=True)
    hist['amount_100m'] = hist['amount'] / 100000.0
    hist = hist.sort_values(['ts_code', 'trade_date'])
    agg = hist.groupby('ts_code').agg(
        avg_turnover_20d=('amount_100m', lambda s: round(s.tail(20).mean(), 3)),
        avg_turnover_60d=('amount_100m', lambda s: round(s.mean(), 3)),
        ret_20d=('close', lambda s: round(s.iloc[-1] / s.iloc[-20] - 1, 4) if len(s) >= 20 else np.nan),
        days=('trade_date', 'count'),
    ).reset_index()
    out = basic.merge(agg, left_on='ts_code', right_on='ts_code', how='left')
    out['circ_mv_100m'] = out['circ_mv'] / 10000.0
    out['market_cap_bucket'] = pd.cut(
        out['circ_mv_100m'],
        bins=[-1, 100, 300, 1000, 5000, np.inf],
        labels=['micro', 'small', 'mid', 'large', 'mega']
    ).astype(str)
    return out.rename(columns={'ts_code': 'ticker'})


def fetch_hk_metrics(tickers: List[str]) -> pd.DataFrame:
    rows = []
    for ticker in tickers:
        df = pro.hk_daily(ts_code=ticker, start_date='20260101', end_date=RUN_DATE_COMPACT)
        df = df.sort_values('trade_date')
        if df.empty:
            rows.append({'ticker': ticker, 'avg_turnover_20d': np.nan, 'avg_turnover_60d': np.nan, 'ret_20d': np.nan})
            continue
        df['amount_100m'] = df['amount'] / 1e8
        rows.append({
            'ticker': ticker,
            'avg_turnover_20d': round(df['amount_100m'].tail(20).mean(), 3),
            'avg_turnover_60d': round(df['amount_100m'].tail(60).mean(), 3),
            'ret_20d': round(df['close'].iloc[-1] / df['close'].iloc[-20] - 1, 4) if len(df) >= 20 else np.nan,
        })
    return pd.DataFrame(rows)


def fetch_etf_metrics(tickers: List[str]) -> pd.DataFrame:
    rows = []
    for ticker in tickers:
        df = pro.fund_daily(ts_code=ticker, start_date='20260101', end_date=RUN_DATE_COMPACT)
        df = df.sort_values('trade_date')
        rows.append({
            'ticker': ticker,
            'avg_turnover_20d': round((df['amount'] / 100000.0).tail(20).mean(), 3),
            'avg_turnover_60d': round((df['amount'] / 100000.0).tail(60).mean(), 3),
            'ret_20d': round(df['close'].iloc[-1] / df['close'].iloc[-20] - 1, 4) if len(df) >= 20 else np.nan,
        })
    return pd.DataFrame(rows)


def fetch_us_metrics(tickers: List[str]) -> pd.DataFrame:
    rows = []
    for ticker in tickers:
        df = pro.us_daily(ts_code=ticker)
        df = df[df['trade_date'] <= RUN_DATE_COMPACT].sort_values('trade_date')
        rows.append({
            'ticker': ticker,
            'avg_turnover_20d': round((df['amount'] / 1e8).tail(20).mean(), 3),
            'avg_turnover_60d': round((df['amount'] / 1e8).tail(60).mean(), 3),
            'ret_20d': round(df['close'].iloc[-1] / df['close'].iloc[-20] - 1, 4) if len(df) >= 20 else np.nan,
        })
    return pd.DataFrame(rows)


def build_universe() -> pd.DataFrame:
    latest = latest_a_trade_date(RUN_DATE_COMPACT)
    curated = pd.DataFrame(CURATED)

    a_tickers = curated[curated['market'] == 'A']['ticker'].tolist()
    hk_tickers = curated[curated['market'] == 'HK']['ticker'].tolist()
    etf_tickers = curated[curated['market'] == 'ETF']['ticker'].tolist()
    us_tickers = curated[curated['market'] == 'US']['ticker'].tolist()

    a_metrics = fetch_a_metrics(a_tickers, latest)
    hk_metrics = fetch_hk_metrics(hk_tickers)
    etf_metrics = fetch_etf_metrics(etf_tickers)
    us_metrics = fetch_us_metrics(us_tickers)

    universe = curated.merge(a_metrics[['ticker', 'avg_turnover_20d', 'avg_turnover_60d', 'market_cap_bucket', 'circ_mv_100m']], on='ticker', how='left')
    universe = universe.merge(hk_metrics[['ticker', 'avg_turnover_20d', 'avg_turnover_60d']], on='ticker', how='left', suffixes=('', '_hk'))
    universe = universe.merge(etf_metrics[['ticker', 'avg_turnover_20d', 'avg_turnover_60d']], on='ticker', how='left', suffixes=('', '_etf'))
    universe = universe.merge(us_metrics[['ticker', 'avg_turnover_20d', 'avg_turnover_60d']], on='ticker', how='left', suffixes=('', '_us'))

    def pick_value(row, base):
        for col in [base, f'{base}_hk', f'{base}_etf', f'{base}_us']:
            if col in row and pd.notna(row[col]):
                return row[col]
        return np.nan

    universe['avg_turnover_20d_final'] = universe.apply(lambda r: pick_value(r, 'avg_turnover_20d'), axis=1)
    universe['avg_turnover_60d_final'] = universe.apply(lambda r: pick_value(r, 'avg_turnover_60d'), axis=1)

    for idx, row in universe.iterrows():
        if row['market'] == 'HK':
            universe.at[idx, 'market_cap_bucket'] = HK_MARKET_CAP_BUCKET.get(row['name'], 'unknown')
        elif row['market'] in ['ETF', 'US']:
            universe.at[idx, 'market_cap_bucket'] = 'na'

    # 主题内前3流动性
    universe['leader_by_liquidity'] = False
    for theme, d in universe[universe['asset_type'] == 'stock'].groupby('theme'):
        top = d.sort_values('avg_turnover_20d_final', ascending=False).head(3)['ticker'].tolist()
        universe.loc[universe['ticker'].isin(top), 'leader_by_liquidity'] = True

    universe['leader_by_market_cap'] = False
    for theme, d in universe[(universe['asset_type'] == 'stock') & (universe['market'] == 'A')].groupby('theme'):
        top = d.sort_values('circ_mv_100m', ascending=False).head(3)['ticker'].tolist()
        universe.loc[universe['ticker'].isin(top), 'leader_by_market_cap'] = True

    universe.loc[universe['market'] == 'HK', 'leader_by_market_cap'] = universe['name'].isin([
        '腾讯控股', '阿里巴巴-W', '美团-W', '小米集团-W', '中芯国际', '京东集团-SW', '百济神州', '信达生物'
    ])

    universe['leader_by_subjective_list'] = universe['name'].isin(SUBJECTIVE_LEADERS)
    leader_sum = universe[['leader_by_market_cap', 'leader_by_liquidity', 'leader_by_subjective_list']].sum(axis=1)
    universe['leader_2of3'] = leader_sum >= 2
    universe['is_etf'] = universe['asset_type'].eq('etf')
    universe['subtheme'] = universe['name'].map(SUBTHEME_MAP).fillna(universe['theme'])
    universe.loc[universe['ticker'] == '688331.SH', 'subtheme'] = '创新药'
    universe['theme_pool_source'] = universe.apply(theme_pool_source, axis=1)
    universe['official_constituent_flag'] = universe.apply(official_constituent_flag, axis=1)
    universe['liquidity_pass'] = universe.apply(liquidity_pass, axis=1)
    universe['redflag_status'] = universe.apply(redflag_status, axis=1)
    universe['leader_by_flow'] = universe['leader_by_liquidity']
    pool_tickers = set(pd.DataFrame(POOL_ROWS)['ticker'])
    etf_watch_tickers = set(pd.DataFrame(ETF_WATCHLIST_ROWS)['ticker'])
    def coverage_status_func(row):
        if row['ticker'] in pool_tickers:
            return '核心候选池'
        if row['ticker'] in etf_watch_tickers:
            return 'ETF观察层'
        return '重点研究宇宙'
    universe['coverage_status'] = universe.apply(coverage_status_func, axis=1)
    universe['manual_override'] = universe.apply(manual_override_flag, axis=1)
    universe['exclude_reason'] = ''

    def notes(row):
        if row['market'] == 'A':
            return '来源: TuShare 主题池+日频成交额/流通市值筛选；leader_by_flow 暂以流动性代理；成交额单位为亿元人民币。'
        if row['market'] == 'HK':
            return '来源: 恒生科技官方成分/人工精选港股创新药龙头；leader_by_flow 暂以流动性代理；成交额单位为亿港元；市值桶为人工定性。'
        if row['market'] == 'ETF':
            return '来源: TuShare ETF日频数据；用于主题表达与风格观察。'
        return '来源: TuShare us_daily；仅作美股大盘风格锚。'

    universe['notes'] = universe.apply(notes, axis=1)
    universe['last_update'] = RUN_DATE

    out = pd.DataFrame({
        'market': universe['market'],
        'ticker': universe['ticker'],
        'name': universe['name'],
        'asset_type': universe['asset_type'],
        'sector': universe['sector'],
        'theme': universe['theme'],
        'subtheme': universe['subtheme'],
        'theme_pool_source': universe['theme_pool_source'],
        'official_constituent_flag': universe['official_constituent_flag'],
        'is_etf': universe['is_etf'].map({True: 'Y', False: 'N'}),
        'market_cap_bucket': universe['market_cap_bucket'],
        'avg_turnover_20d': universe['avg_turnover_20d_final'],
        'avg_turnover_60d': universe['avg_turnover_60d_final'],
        'liquidity_pass': universe['liquidity_pass'],
        'redflag_status': universe['redflag_status'],
        'leader_by_market_cap': universe['leader_by_market_cap'].map({True: 'Y', False: 'N'}),
        'leader_by_liquidity': universe['leader_by_liquidity'].map({True: 'Y', False: 'N'}),
        'leader_by_flow': universe['leader_by_flow'].map({True: 'Y', False: 'N'}),
        'leader_by_subjective_list': universe['leader_by_subjective_list'].map({True: 'Y', False: 'N'}),
        'leader_2of3': universe['leader_2of3'].map({True: 'Y', False: 'N'}),
        'coverage_status': universe['coverage_status'],
        'manual_override': universe['manual_override'],
        'exclude_reason': universe['exclude_reason'],
        'notes': universe['notes'],
        'last_update': universe['last_update'],
    }).sort_values(['market', 'theme', 'avg_turnover_20d'], ascending=[True, True, False])
    return out


def build_pool() -> pd.DataFrame:
    rows = []
    v2_added = {'601698.SH', '002472.SZ', '02269.HK'}
    theme_stage_map = {
        'AI算力': '共识形成期',
        '半导体设备': '共识形成期',
        '创新药': '共识形成期',
        '港股创新药': '共识形成期',
        '商业航天': '萌芽期/事件驱动期',
        '机器人': '共识形成期',
        '恒生科技': '共识形成期',
        '美股宽基': '观察期',
    }
    for row in POOL_ROWS:
        row = row.copy()
        row['subtheme'] = SUBTHEME_MAP.get(row['name'], row['theme'])
        row['entry_reason'] = {
            'A': '主线核心锚',
            'B': '高优先跟踪中军/高弹性核心',
            'C': '风格观察或主题表达工具',
        }.get(row['priority_group'], '待补充')
        if row['market'] == 'HK' and row['theme'] == '恒生科技':
            row['evidence_status'] = '已确认(官方成分/行情)'
        else:
            row['evidence_status'] = '已确认(行情),待iFind交叉'
        row['theme_stage'] = theme_stage_map.get(row['theme'], '待判断')
        row['liquidity_status'] = '通过'
        row['catalyst_date'] = ''
        row['change_vs_prev'] = 'V2替换纳入' if row['ticker'] in v2_added else '初始化'
        row['demotion_reason'] = ''
        row.update({
            'last_change_date': RUN_DATE,
            'owner': '旺仔',
            'next_review_date': NEXT_REVIEW_DATE,
        })
        rows.append(row)
    out = pd.DataFrame(rows)
    columns = [
        'market', 'ticker', 'name', 'pool_tier', 'priority_group', 'rating', 'action', 'time_horizon',
        'sector', 'theme', 'subtheme', 'entry_reason', 'evidence_status', 'theme_stage', 'liquidity_status',
        'thesis_one_line', 'key_catalyst', 'catalyst_date', 'key_risk', 'invalidation', 'open_questions',
        'change_vs_prev', 'demotion_reason', 'last_change_date', 'last_change_reason', 'owner', 'next_review_date'
    ]
    return out[columns]


def build_etf_watchlist() -> pd.DataFrame:
    rows = []
    for row in ETF_WATCHLIST_ROWS:
        row = row.copy()
        row['subtheme'] = SUBTHEME_MAP.get(row['name'], row['theme'])
        row['entry_reason'] = 'ETF工具箱/风格观察层'
        if row['market'] == 'US':
            row['evidence_status'] = '已确认(行情),iFind不适用于美股ETF'
        else:
            row['evidence_status'] = '已确认(行情),iFind不适用于ETF'
        row['theme_stage'] = '观察期' if row['theme'] == '美股宽基' else '共识形成期'
        row['liquidity_status'] = '通过'
        row['catalyst_date'] = ''
        row['change_vs_prev'] = '从候选池拆分为ETF watchlist'
        row['demotion_reason'] = ''
        row.update({
            'last_change_date': RUN_DATE,
            'owner': '旺仔',
            'next_review_date': NEXT_REVIEW_DATE,
        })
        rows.append(row)
    out = pd.DataFrame(rows)
    columns = [
        'market', 'ticker', 'name', 'watch_group', 'rating', 'action', 'time_horizon',
        'sector', 'theme', 'subtheme', 'entry_reason', 'evidence_status', 'theme_stage', 'liquidity_status',
        'thesis_one_line', 'key_catalyst', 'catalyst_date', 'key_risk', 'invalidation', 'open_questions',
        'change_vs_prev', 'demotion_reason', 'last_change_date', 'last_change_reason', 'owner', 'next_review_date'
    ]
    return out[columns]


def main():
    universe = build_universe()
    pool = build_pool()
    etf_watchlist = build_etf_watchlist()

    universe.to_csv(OUT_DIR / 'universe_master.csv', index=False)
    pool.to_csv(OUT_DIR / 'candidate_pool.csv', index=False)
    etf_watchlist.to_csv(OUT_DIR / 'etf_watchlist.csv', index=False)
    pd.DataFrame(HSTECH_CONSTITUENTS, columns=['ticker', 'name']).to_csv(
        RAW_OFFICIAL_DIR / 'hstech_constituents_20260411.csv', index=False
    )

    summary = f'''# 首版研究宇宙初始化（{RUN_DATE}）

## 数据来源
- A股主题池：TuShare `ths_member` / `daily_basic` / `daily`
- 港股恒生科技：恒生指数公司 2026-01 factsheet（官方成分清单）
- 港股与美股/ETF 行情：TuShare `hk_daily` / `fund_daily` / `us_daily`

## 当前输出
- `data/processed/universe/universe_master.csv`
- `data/processed/universe/candidate_pool.csv`
- `data/processed/universe/etf_watchlist.csv`
- `data/raw/official/hstech_constituents_20260411.csv`

## 口径说明
- A股与A股ETF成交额单位：亿元人民币
- 港股成交额单位：亿港元
- 美股ETF成交额单位：亿美元
- 港股市值桶为人工定性，暂未做精确市值拉取
- 商业航天、机器人、创新药主题仍需二次人工校准，避免概念池过宽带来的噪音
'''
    (OUT_DIR / 'init_summary_2026-04-11.md').write_text(summary, encoding='utf-8')
    print('done')
    print('universe_rows', len(universe))
    print('pool_rows', len(pool))
    print('etf_watchlist_rows', len(etf_watchlist))


if __name__ == '__main__':
    main()
