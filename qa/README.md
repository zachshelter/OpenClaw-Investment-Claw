
# qa/

用于保存评分卡、检查清单与复盘结果。

## 固定流程
1. 发生结构性变更时，先执行 `qa/checklists/structure_change_sync_checklist.md`
2. 跑自动扫描：`python3 scripts/qa/check_workspace_drift.py`
3. 将结果写入 `qa/scorecards/`
4. 若有阻断项，先修复再视为完成

## 评分频率
- 结构性变更后必评
- 周报发布前必评
- 正式盘前 / 盘后 / 事件输出，如涉及候选池调整、主线排序变化、数据源降级或关键证据冲突，也必评

## 阻断阈值
- 脚本 FAIL：直接阻断
- 总分 85–100：通过
- 总分 80–84：条件通过，必须写待修项与补修时点
- 总分 <80：阻断
- 注意：阻断规则优先于总分

## 当前入口
- 检查清单：`qa/checklists/structure_change_sync_checklist.md`
- 自动扫描：`scripts/qa/check_workspace_drift.py`
- 评分模板：`templates/scorecard_template.md`
