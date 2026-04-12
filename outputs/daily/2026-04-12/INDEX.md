# 2026-04-12 输出索引

## 结论
这一天以**结构重构与规则收口**为主，不是常规盘前 / 盘后输出日。
因此本目录下文件以**过程归档**为主，少量为**数据快照**与**清理索引**。

如果你要看**当前正式结论**，优先看：
- `outputs/weekly/2026-W15/weekly_report.md`
- `outputs/daily/2026-04-10/postmarket_ahk.md`
- `research/sectors/current_overview.md`
- `research/macro/market_state.md`
- `research/universe/universe_state.md`

---

## A. 结构重构主归档
这些文件记录“底层怎么被改对”的主路径。

1. `ai_compute_theme_split_v1.md`
   - AI 主线拆分为五个子主题的正式归档

2. `mainline_priority_recalc.md`
   - 主线优先级重算归档

3. `full_universe_rerun_v2.md`
   - 从更大候选源严格全量重跑 `universe_master`

4. `full_universe_rescreen_v1.md`
   - 基于新 L1 的复核 / 重筛记录

5. `l2_expansion_v1.md`
   - L2 首轮扩容：23 → 27

6. `l2_expansion_v2.md`
   - L2 第二轮扩容：27 → 30

---

## B. 规则 / 制度收口归档
这些文件记录“系统怎么固化机制”。

1. `agents_slimdown_v1.md`
   - AGENTS 执行合同化

2. `l1_target_range_fix_v1.md`
   - L1 目标区间修正

3. `market_allocation_refactor_v1.md`
   - 市场分配口径重构

4. `structure_change_sync_mechanism_v1.md`
   - 结构性变更同步机制归档

5. `startup_gap_fix_v1.md`
   - 启动缺口修补归档

---

## C. QA / 机制建设归档
这些文件记录“如何防漂移、如何验收”。

1. `qa_drift_checker_v2.md`
2. `qa_gate_policy_v1.md`
3. `qa_scorecard_init_v1.md`
4. `l2_ab_alignment_check.md`

---

## D. 清理与目录治理
1. `output_cleanup_registry_v1.md`
   - 本轮输出清理登记
   - 说明哪些文件属于正式结论层，哪些属于过程归档层，哪些属于快照层

2. `INDEX.md`
   - 本文件
   - 作用：作为 2026-04-12 目录入口，不让过程文件堆成一层难读

---

## E. 数据快照
1. `postmarket_quote_snapshot_2026-04-10.csv`
   - 4/10 盘后行情快照
   - 只作数据附件，不替代正式正文判断

---

## 当前使用规则
### 如果你要看“当前正式观点”
不要优先翻本目录里的 `_v1/_v2` 过程文件，优先读：
- `weekly_report.md`
- `postmarket_ahk.md`
- `current_overview.md`
- `market_state.md`
- `universe_state.md`

### 如果你要追“这轮是怎么改过来的”
从这个顺序看：
1. `ai_compute_theme_split_v1.md`
2. `mainline_priority_recalc.md`
3. `full_universe_rerun_v2.md`
4. `full_universe_rescreen_v1.md`
5. `l2_expansion_v1.md`
6. `l2_expansion_v2.md`
7. `output_cleanup_registry_v1.md`

### 从现在开始的轻清理约定
- 本目录保留现有路径不动
- 过程文件继续可留存，但应在 `INDEX.md` 登记
- 正式输出与过程归档不再混读
