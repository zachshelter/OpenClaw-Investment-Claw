# 结构性变更同步机制固化｜2026-04-12｜V1

## 一句话结论
已将“结构性变更同步流程”正式固化为**文档机制 + 清单 + 扫描脚本**三件套，后续主题拆分、排序重排、分层机制调整不再只靠人工记忆同步。

## 本轮已完成

### 1. 固化制度入口
已更新：
- `AGENTS.md`
- `PROJECT_STATE.md`

新增固定要求：
- 结构性变更先区分 **当前真相 / 模板 / 历史归档**
- 固定更新顺序：
  1. 主表 + 状态文件
  2. 当前运行说明文件
  3. 受影响单票卡片
  4. 模板
  5. 历史归档仅补附注或勘误
- 变更后必须统一验收，不通过不得视为完成

### 2. 新增人工执行清单
已新增：
- `qa/checklists/structure_change_sync_checklist.md`

用途：
- 每次主题拆分、排序重排、A/B/C 规则变化时，按固定顺序勾选执行

### 3. 新增自动扫描脚本
已新增：
- `scripts/qa/check_workspace_drift.py`

当前检查项：
- 模板 CSV 与运行主表表头是否一致
- `candidate_pool.csv` / `etf_watchlist.csv` 必填字段是否为空
- 当前真相文件 / 模板 / 单票 `current_card.md` 是否残留已废弃表述

## 本轮验证结果
执行：
- `python3 scripts/qa/check_workspace_drift.py`

结果：
- `header_sync`：PASS
- `required_fields`：PASS
- `forbidden_text`：PASS
- `total_issues: 0`

## 当前固定 QA 入口
- 清单：`qa/checklists/structure_change_sync_checklist.md`
- 扫描：`python3 scripts/qa/check_workspace_drift.py`

## 后续建议
1. 把更多“结构一致性”规则逐步加进脚本
2. 后续接上 `qa/scorecards/`，形成正式 QA 闭环
3. 每次正式结构变更后，都要求写一份 `outputs/daily/YYYY-MM-DD/*sync*.md` 归档
