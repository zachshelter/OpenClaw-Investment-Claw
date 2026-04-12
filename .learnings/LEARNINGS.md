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

## [LRN-20260412-002] correction

**Logged**: 2026-04-12T20:25:00+08:00
**Priority**: high
**Status**: pending
**Area**: docs

### Summary
正式盘前如果只围绕候选池、主线排序、前一交易日盘后和日历生成，而没有强制扫描隔夜全球风险事件，就会漏掉真正主导当天风险偏好的关键信息。

### Details
本轮首版正式盘前样本虽然完成了个股重点名单、ETF 辅助观察层和盘中触发条件，但用户指出当前市场实际围绕美伊冲突、霍尔木兹海峡、谈判、原油与地缘风险交易，而盘前正文没有捕捉到这些主导性新闻。回查后确认：workspace 中不存在相关关键词沉淀；premarket skill 与 template 也没有把“隔夜全球风险雷达”设为强制步骤，导致盘前流程偏向当前真相源和日历，却缺少实时新闻发现层。

### Suggested Action
把正式盘前升级为“全球风险雷达 → 资产映射 → 重点名单 → 盘中触发”的固定框架；强制先扫地缘、原油、黄金、美元、美债、全球股指期货、制裁与谈判，再映射到 A/H 主线、ETF 和个股重点名单。若缺实时新闻流，只能产出结构简版盘前，不得冒充完整版。

### Metadata
- Source: user_feedback
- Related Files: templates/premarket_template.md, skills/premarket_brief/SKILL.md, skills/premarket_brief/references/output-schema.md, outputs/daily/2026-04-13/premarket_ahk.md
- Tags: premarket, news-radar, geopolitics, process, correction
- See Also: LRN-20260412-001
- Pattern-Key: harden.premarket_global_risk_scan
- Recurrence-Count: 1
- First-Seen: 2026-04-12
- Last-Seen: 2026-04-12

---

## [LRN-20260413-001] correction

**Logged**: 2026-04-13T01:02:00+08:00
**Priority**: high
**Status**: pending
**Area**: docs

### Summary
执行层局部优化不应每一刀都停下来征求确认，默认应由助手直接判断推进，用户事后纠偏。

### Details
本轮新闻雷达与盘前链路细化过程中，助手连续以“这一刀要不要继续”方式逐步征求确认，虽然能降低误改风险，但明显拖慢节奏，也增加了用户管理负担。用户明确要求：这类执行层细化应由助手基于专业判断直接推进，若出现错误再由用户提示纠偏。只有当修改会触及顶层制度、长期边界、重大 tradeoff 或高风险动作时，才需要暂停征求确认。

### Suggested Action
把这条执行偏好固化到行为文档与长期记忆：默认对去噪、分类、脚本微调、盘前正文优化等执行层问题直接推进，不再一刀一确认；仅在顶层口径变化或高风险场景时停下来问。

### Metadata
- Source: user_feedback
- Related Files: SOUL.md, MEMORY.md
- Tags: workflow, autonomy, correction, execution
- Pattern-Key: harden.execute_without_micro_confirmation
- Recurrence-Count: 1
- First-Seen: 2026-04-13
- Last-Seen: 2026-04-13

---
