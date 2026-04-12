# 上层输出清理登记｜2026-04-12

## 结论
由于本轮发生了较大的底层改动（主题拆分、L1 严格全量重跑、L2 扩容至 30），**上层正式总结分析类输出必须按最新底层状态重写；过程型结构归档则保留为历史记录，不再反复打补丁。**

---

## 1. 需要重写并已完成的上层正式输出

### A. 正式盘后 / 周报
1. `outputs/daily/2026-04-10/postmarket_ahk.md`
   - 处理方式：**已重写**
   - 原因：旧版基于旧的 L2 与旧主题结构，已不适合作为当前正式口径引用

2. `outputs/weekly/2026-W15/weekly_report.md`
   - 处理方式：**已重写**
   - 原因：周报属于上层总收口，必须反映最新正式底层状态（L1=114，L2=30）

---

## 2. 保留为“过程型归档”，不重写正文的文件

这些文件的角色不是当前正式观点，而是**结构变更过程记录**。应保留，不应重写成当前口径正文。

### A. 2026-04-11 过程归档
- `outputs/daily/2026-04-11/candidate_pool_v3_etf_upgrade.md`
- `outputs/daily/2026-04-11/candidate_pool_v4_1_remove_a_innov_drug_etf.md`
- `outputs/daily/2026-04-11/candidate_pool_v4_etf_expansion.md`
- `outputs/daily/2026-04-11/candidate_pool_v5_1_refill_stocks.md`
- `outputs/daily/2026-04-11/candidate_pool_v5_split_etf_watchlist.md`
- `outputs/daily/2026-04-11/etf_watchlist_v6_1_selection.md`
- `outputs/daily/2026-04-11/etf_watchlist_v6_2_single_choice.md`
- `outputs/daily/2026-04-11/etf_watchlist_v6_3_promotions.md`
- `outputs/daily/2026-04-11/etf_watchlist_v6_layer_upgrade.md`
- `outputs/daily/2026-04-11/ifind_l2_crosscheck.md`
- `outputs/daily/2026-04-11/l2_research_cards_enhanced_init.md`
- `outputs/daily/2026-04-11/l2_research_cards_init.md`
- `outputs/daily/2026-04-11/l2_tier1_source_entries_init.md`
- `outputs/daily/2026-04-11/leader_by_flow_upgrade.md`
- `outputs/daily/2026-04-11/market_sector_state_init.md`
- `outputs/daily/2026-04-11/market_sector_state_quant_update.md`
- `outputs/daily/2026-04-11/universe_init_v1.md`
- `outputs/daily/2026-04-11/universe_init_v2.md`

### B. 2026-04-12 过程归档
- `outputs/daily/2026-04-12/agents_slimdown_v1.md`
- `outputs/daily/2026-04-12/ai_compute_theme_split_v1.md`
- `outputs/daily/2026-04-12/full_universe_rerun_v2.md`
- `outputs/daily/2026-04-12/full_universe_rescreen_v1.md`
- `outputs/daily/2026-04-12/l1_target_range_fix_v1.md`
- `outputs/daily/2026-04-12/l2_ab_alignment_check.md`
- `outputs/daily/2026-04-12/l2_expansion_v1.md`
- `outputs/daily/2026-04-12/l2_expansion_v2.md`
- `outputs/daily/2026-04-12/mainline_priority_recalc.md`
- `outputs/daily/2026-04-12/market_allocation_refactor_v1.md`
- `outputs/daily/2026-04-12/qa_drift_checker_v2.md`
- `outputs/daily/2026-04-12/qa_gate_policy_v1.md`
- `outputs/daily/2026-04-12/qa_scorecard_init_v1.md`
- `outputs/daily/2026-04-12/startup_gap_fix_v1.md`
- `outputs/daily/2026-04-12/structure_change_sync_mechanism_v1.md`

### 保留原因
- 这些文件记录的是“怎么改过来”的路径
- 它们不是当前正式研究结论
- 重写它们会破坏历史可追溯性

---

## 3. 保留为数据快照，不做正文重写的文件

### 行情 / 快照类 CSV
- `outputs/daily/2026-04-10/postmarket_quote_snapshot_2026-04-10.csv`
- `outputs/daily/2026-04-12/postmarket_quote_snapshot_2026-04-10.csv`

### 处理原则
- 作为附件或原始快照保留
- 不承担正式结论职责
- 如后续引用，只能作为数据附录，不能替代正文口径

---

## 4. 当前正式上层输出边界

从现在起，真正属于“上层正式总结分析”的，主要只有：
1. `premarket_*.md`
2. `postmarket_*.md`
3. `weekly_report.md`
4. 正式事件快评（若后续形成固定模板）

除此之外，大部分 `outputs/daily/*_v*.md` 更适合作为：
- 结构调整记录
- 规则升级归档
- 数据处理说明
- QA / 机制建设日志

不应再把这些过程文件误当成当前正式观点层输出。

---

## 5. 后续执行规则

### 规则 A
若底层结构大改：
- **重写上层正式输出**
- **保留过程型归档**
- **不再用“勘误 + 补丁”无限叠加**

### 规则 B
若只是局部补票、单票调整、轻微排序变化：
- 优先更新当前真相源文件
- 上层正式输出按下一次正常盘前 / 盘后 / 周报自然吸收
- 不额外重写整份历史正式输出

### 规则 C
以后判断一个文件要不要重写，只问一个问题：
> 这个文件是在表达“当前正式研究结论”，还是在记录“结构调整过程”？

- 前者：要重写
- 后者：保留历史

---

## 6. 本轮清理后的最终结论

- **已重写**：周报、首份 postmarket
- **应保留不重写**：所有 universe / candidate_pool / ETF / QA / 规则演进类归档
- **应保留为快照**：CSV 数据附件
- **后续不再混淆“正式结论层”和“结构过程层”**
