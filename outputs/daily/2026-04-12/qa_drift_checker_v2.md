# QA 漂移扫描器增强｜2026-04-12｜V2

## 一句话结论
已把 `scripts/qa/check_workspace_drift.py` 从“基础残留词扫描”升级为**带排序一致性检查、关键词白名单、历史归档排除规则**的 V2 版。

## 本轮增强点

### 1. 排序一致性检查
新增：
- `current_overview` 一句话结论排序 vs 排序表自动对比
- 排名列是否连续检查

用途：
- 防止再次出现“摘要说一套，表格排另一套”的情况

### 2. 历史归档排除规则
新增排除范围：
- `outputs/**`
- `memory/**`
- `research/sectors/history/**`
- `research/universe/weekly_pool_review_*.md`
- `research/tickers/*/*/thesis_change_log.md`
- `research/tickers/*/*/event_log.md`

原则：
- 历史快照默认不作为当前口径阻断项
- 当前真相文件才按严格标准拦截

### 3. 关键词白名单
新增白名单文件：
- `outputs/daily/2026-04-12/ai_compute_theme_split_v1.md`
- `outputs/daily/2026-04-12/mainline_priority_recalc.md`
- `qa/checklists/structure_change_sync_checklist.md`

用途：
- 允许历史快照或检查清单中的示例词保留
- 避免把“示例文字”误判成当前漂移

## 当前扫描能力
脚本现在会检查：
1. 模板 CSV 与运行主表表头一致性
2. L2 / ETF 主表关键字段空值
3. 当前真相文件与 `current_card.md` 的废弃表述残留
4. 全局关键词策略（带排除和白名单）
5. `current_overview.md` 排序一致性

## 本轮验证结果
执行：
- `python3 scripts/qa/check_workspace_drift.py`

结果：
- `header_sync`：PASS
- `required_fields`：PASS
- `forbidden_text`：PASS
- `keyword_policy`：PASS
- `current_overview_order`：PASS
- `total_issues: 0`

## 当前固定入口
- 清单：`qa/checklists/structure_change_sync_checklist.md`
- 扫描：`python3 scripts/qa/check_workspace_drift.py`

## 下一步可继续增强
1. 增加“主线排序与 PROJECT_STATE 最近确认段落”的交叉校验
2. 增加更多废弃术语字典
3. 将结果接入正式 QA scorecard
