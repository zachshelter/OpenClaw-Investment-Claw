# QA 评分频率与阻断阈值固化｜2026-04-12｜V1

## 一句话结论
已将 QA 的**评分频率、发布阈值、阻断规则**正式固化到顶层制度、当前状态、QA 说明和评分模板中，后续正式输出不再只有分数，没有明确的“过 / 不过”结论。

## 本轮已完成
- 更新 `AGENTS.md`
- 更新 `PROJECT_STATE.md`
- 更新 `qa/README.md`
- 更新 `templates/scorecard_template.md`
- 更新 `qa/scorecards/2026-04-12_workspace_qa_v1.md`

## 固定评分频率
以下场景必须生成或更新 `qa/scorecards/`：
1. 结构性变更后必评
2. 周报发布前必评
3. 正式盘前 / 盘后 / 事件输出，如涉及：
   - 候选池调整
   - 主线排序变化
   - 数据源降级
   - 关键证据冲突

## 固定阻断阈值
### 直接阻断
- `python3 scripts/qa/check_workspace_drift.py` FAIL
- 存在未解释的当前口径漂移
- 存在关键字段空缺，导致输出不可执行或不可复核
- 关键证据仍待确认，却在正文写成确定结论

### 分数判定
- 85–100：通过
- 80–84：条件通过，必须写待修项与补修时点
- <80：阻断

### 优先级规则
- 阻断规则优先于总分
- 周报与结构变更类输出不得以赶时间为由跳过 QA

## 本轮验证
执行：
- `python3 scripts/qa/check_workspace_drift.py`

结果：
- `total_issues: 0`
- 当前脚本检查项全部 PASS

## 当前固定入口
- 清单：`qa/checklists/structure_change_sync_checklist.md`
- 扫描：`scripts/qa/check_workspace_drift.py`
- 评分模板：`templates/scorecard_template.md`
- 评分卡：`qa/scorecards/`
