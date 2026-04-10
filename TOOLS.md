# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.


# TOOLS.md

## Tooling Policy

本文件只记录“已知可用或计划接入”的工具与数据源；任何未明确确认的权限，不得假设为已接通。

## Data Source Tiers

### Tier 1｜一手 / 官方优先
- 交易所公告
- 公司公告 / 新闻稿 / 财报 / 预告
- SEC / HKEX / 巨潮资讯 / 监管机构
- 宏观官方发布

用途：财报、政策、监管、宏观数据等高优先级事件的最终确认。

### Tier 2｜已知可用或计划接入的数据接口
- iFind 正式版数据接口
- TuShare 全量接口
- AkShare
- 金十数据（MCP）
- Longbridge
- 用户手工导入 Excel / CSV

用途：行情、财务、日历、事件、清单导入、基础筛选与候选池维护。

### Tier 3｜辅助来源
- 主流财经媒体
- 未来导入的机构研报
- 浏览器检索到的可信二手资料

用途：补充背景、交叉验证、快速建立上下文；不得替代一手确认。

## Trust Rules

1. 财报 / 预告 / 宏观 / 政策 / 监管结论，优先使用 Tier 1。
2. 只要不是官方一手来源，默认需要交叉验证。
3. 单一来源、无法验证的内容，必须标记为“待确认”。
4. 若不同来源冲突，输出中必须保留冲突点，不得只写顺手的一边。

## Input / Output Conventions

### Manual Imports
用户可能手工导入：
- 研究清单
- 持仓参考信息
- 观察池
- ETF 列表
- 行业主观龙头名单

导入流程：
1. 放入 `data/raw/manual_imports/`
2. 先做标准化清洗
3. 再写入 `data/processed/`
4. 形成候选池或研究任务

### Research Outputs
- 盘前：`outputs/daily/YYYY-MM-DD/premarket_ahk.md` / `premarket_us.md`
- 盘后：`outputs/daily/YYYY-MM-DD/postmarket_ahk.md` / `postmarket_us.md`
- 事件：`outputs/events/YYYY-MM-DD/`
- 周报：`outputs/weekly/YYYY-WW/weekly_report.md`
- 标的档案：`research/tickers/{market}/{ticker}/`

## Planned Script Entrypoints (Need Implementation)

以下为建议脚本入口命名，仅作为约定，不代表已实现：

### ingest
- `scripts/ingest/import_manual_csv.py`
- `scripts/ingest/pull_ifind_snapshot.py`
- `scripts/ingest/pull_tushare_daily.py`
- `scripts/ingest/pull_akshare_reference.py`
- `scripts/ingest/pull_longbridge_events.py`
- `scripts/ingest/pull_jin10_macro.py`

### scoring
- `scripts/scoring/update_security_master.py`
- `scripts/scoring/update_universe_scores.py`
- `scripts/scoring/rebalance_candidate_pool.py`

### reports
- `scripts/reports/build_premarket.py`
- `scripts/reports/build_postmarket.py`
- `scripts/reports/build_weekly.py`
- `scripts/reports/build_event_flash.py`
- `scripts/reports/update_research_card.py`

### qa
- `scripts/qa/check_output_schema.py`
- `scripts/qa/check_evidence_flags.py`
- `scripts/qa/check_archive_paths.py`

## Naming Rules

建议命名格式：
- 标的文件夹：`{market}_{ticker}_{short_name}`
- 事件文件：`{market}_{ticker}_{yyyymmdd}_{event_type}.md`
- 周报路径：`outputs/weekly/{year}-W{week}/weekly_report.md`

## Failure Handling

若出现以下情况，必须停止自动输出结论并明确提示：
- 数据源不可用或权限不明
- 关键字段缺失
- 文件导入失败
- 时间戳或市场映射错误
- 历史档案不存在但本次输出要求比较历史观点

## Research Hygiene Shortlist

每次正式输出前至少检查：
1. 是否区分事实 / 待确认 / 推断
2. 是否给出评级、动作、时间维度
3. 是否写明风险与失效条件
4. 是否写明与历史观点相比的变化
5. 是否写入正确路径
