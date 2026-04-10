# TOOLS.md - 工具与数据源

本文件只记录工具与数据源配置，投研纪律见 AGENTS.md。

## 已接入数据源

### iFinD（同花顺）— `skills/ifind/`

- **认证：** 环境变量 `IFIND_REFRESH_TOKEN`
- **能力：** 实时行情、历史 OHLCV、高频数据、基本面/财务指标、EDB 宏观、基金估值、交易日历、选股、公告、技术指标、资金流
- **限制：** 基础数据每周 500 万条，报价 1.5 亿条，EDB 500 万条；QPS 10
- **用途：** A 股/港股行情、财务、筛选、技术面、资金流的首选数据源
- **使用前：** 先用 `data_volume.py` 检查剩余配额；脚本在 `skills/ifind/scripts/`

### TuShare — `skills/tushare-data/`

- **认证：** 环境变量 `TUSHARE_TOKEN`
- **能力：** A 股行情、指数、ETF/基金、财务、估值、资金流、公告新闻、板块概念、宏观数据、北向资金
- **用途：** iFinD 的补充和交叉验证源；适合批量历史数据拉取、板块/概念筛选、资金流向分析

### 金十数据 — `skills/jin10/`

- **认证：** mcporter + `JIN10_MCP_TOKEN`
- **调用方式：** 通过 `mcporter` CLI 调 MCP 服务
- **能力：** 实时快讯、深度文章、行情报价、财经日历
- **用途：** 盘前/盘后快速获取市场动态、搜索主题快讯、跟踪经济数据发布日历
- **时效优势：** 快讯更新最快，适合事件驱动研究的第一响应

## 数据源选择优先级

| 场景 | 首选 | 补充/验证 |
|------|------|-----------|
| A 股实时行情 | iFinD | TuShare |
| 历史 OHLCV | iFinD | TuShare |
| 财务指标 | iFinD | TuShare |
| 技术指标（MACD/KDJ 等） | iFinD | — |
| 资金流/主力资金 | iFinD | TuShare 北向资金 |
| 板块/概念分类 | TuShare | — |
| 宏观 EDB | iFinD | TuShare |
| 实时快讯/新闻 | 金十 | — |
| 财经日历 | 金十 | — |
| 公告查询 | iFinD | TuShare |
| 港股/美股行情 | iFinD | — |
| ETF/基金估值 | iFinD | TuShare |

## 数据源分层（Tier）

### Tier 1｜一手 / 官方优先
- 交易所公告、公司公告/新闻稿/财报/预告
- SEC / HKEX / 巨潮资讯 / 监管机构
- 宏观官方发布
- **用途：** 财报、政策、监管、宏观数据的最终确认，不得被低 Tier 替代

### Tier 2｜已接入数据接口
- iFinD、TuShare、金十
- **用途：** 行情、财务、日历、事件、筛选与候选池维护
- **注意：** 接口数据口径可能与官方披露有差异，关键数字需回溯 Tier 1 确认

### Tier 3｜辅助来源
- 主流财经媒体、浏览器检索的可信二手资料、未来导入的机构研报
- **用途：** 补充背景、交叉验证、快速建立上下文
- **限制：** 不得替代一手确认，不得单独作为事实依据

## 信任规则

1. 最终结论必须回溯到最高可用 Tier；关键数字（财报/政策/监管）必须 Tier 1 确认
2. Tier 2 数据冲突时，保留冲突点，以更接近官方口径者为先
3. 金十快讯为新闻聚合（Tier 2→3），不等同于官方确认，需标"待确认"直到找到 Tier 1 来源
4. Tier 3 来源不得单独支撑事实性结论
5. 单一来源无法验证 → 标"待确认"，升级处理
6. 来源冲突 → 先列冲突点，再列最稳妥结论，必要时降评级

## 频率与配额管理

- iFinD 有周配额，高频任务（盘前/盘后批量拉取）需提前检查 `data_volume.py`
- 批量查询优先合并标的，减少单条调用次数
- 避免短时间内重复拉取相同数据

## 导入流程

手工导入 CSV/Excel → `data/raw/manual_imports/` → 标准化清洗 → `data/processed/`

## 输出路径

- 盘前：`outputs/daily/YYYY-MM-DD/premarket_*.md`
- 盘后：`outputs/daily/YYYY-MM-DD/postmarket_*.md`
- 事件：`outputs/events/YYYY-MM-DD/`
- 周报：`outputs/weekly/YYYY-WW/weekly_report.md`
- 标的档案：`research/tickers/{market}/{ticker}/`

## 数据源降级

当数据源不可用时：
1. 记录异常到当日 memory，标明接口/时段
2. 输出头部标注"数据源降级"
3. 缺失项标"因 X 不可用，暂缺"，不补猜
4. 尝试用备选数据源补充（如 iFinD 挂了用 TuShare 兜底）
5. 下次触发时自动重试

## 计划接入（未实现）

| 数据源 | 用途 | 优先级 |
|--------|------|--------|
| AkShare | A 股补充数据、行业/宏观参考 | 中 |
| Longbridge | 港美股事件、资讯流 | 中 |

## 计划脚本入口（未实现）

```
scripts/ingest/     — 数据拉取与导入
scripts/scoring/    — 标的评分与候选池维护
scripts/reports/    — 盘前/盘后/周报/事件快评生成
scripts/qa/         — 输出格式与证据检查
```
