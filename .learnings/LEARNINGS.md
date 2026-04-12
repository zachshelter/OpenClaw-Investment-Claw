# Learnings

Corrections, insights, and knowledge gaps captured during development.

**Categories**: correction | insight | knowledge_gap | best_practice

---

## [LRN-20260412-001] best_practice

**Logged**: 2026-04-12T09:36:00+08:00
**Priority**: high
**Status**: pending
**Area**: docs

### Summary
主题或分层规则发生结构性变化时，容易在“状态文件、运行文件、单票卡片、归档说明”之间产生口径漂移。

### Details
本轮 AI算力主题拆分先发生了一次“四子主题”重分类，随后又继续拆出存储芯片并重排主线优先级。由于相关信息同时存在于 PROJECT_STATE、current_overview、market_state、sector_temperature、candidate_pool、current_card 和周/日报归档中，且这些文件分属“当前真相”“运行层”“历史归档”三类，手工逐层更新时容易出现局部已改、局部未改，或表头/摘要已改但正文排序表未改的问题。

### Suggested Action
建立“结构性变更同步清单”：先定义 source of truth，再区分当前文件与历史归档；每次结构变更后，按清单批量检查 summary、排序表、主表字段、单票 change_vs_prev、模板和状态文件，最后用关键词检索做一次统一验收。

### Metadata
- Source: conversation
- Related Files: PROJECT_STATE.md, research/sectors/current_overview.md, research/macro/market_state.md, research/sectors/sector_temperature.md, data/processed/universe/candidate_pool.csv
- Tags: docs, drift, process, source-of-truth
- Pattern-Key: harden.doc_sync
- Recurrence-Count: 1
- First-Seen: 2026-04-12
- Last-Seen: 2026-04-12

---
