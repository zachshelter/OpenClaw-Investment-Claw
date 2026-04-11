---
name: research_card_update
description: 维护单一标的研究档案，回写 current_card、thesis_change_log、event_log。用于盘前、盘后、事件快评、周报后的单票正式回写，或个股核心池 A / B 组标的初始化建档。默认服务个股，不把 ETF watchlist 当常规研究卡对象。
---

# 目标
让 `current_card.md` 成为单票唯一当前口径，让观点变化能正式回写、可追踪、可复盘。

## 使用
- 单票正式观点发生变化
- 财报、预告、政策、监管、经营数据改变单票逻辑
- 个股核心池 A / B 组新纳入标的需要初始化档案

## 不用在这里
- 只做事件第一反应，用 `event_flash`
- 只做池子层面升降级，用 `universe_maintenance`
- 只做 QA，用 `evidence_hygiene`

## 核心流程
1. 读取 `current_card.md` 与最近几条 `thesis_change_log.md`。
2. 判断本次是强化、削弱、失效，还是仅证据刷新。
3. 只在存在实质变化时更新正式口径。
4. 回写 `current_card.md`，不要保留旧版本混杂内容。
5. 追加 `thesis_change_log.md`。
6. 若有明确事件，追加 `event_log.md`。
7. 若变化会影响池子分组，提醒同步 `universe_maintenance`。

## 关键规则
- 默认服务 **个股**，ETF 不是常规 research card 对象。
- 关键事实未确认时，不要把推断写成正式结论，评级原则上不高于 R3。
- `current_card.md` 只保留当前口径，历史变化放进 log。
- 没有实质变化时，不要强行制造变化。

## 输出
按顺序输出：
1. 是否发生实质变化
2. 更新了哪些文件
3. 当前正式结论摘要
4. 变化原因
5. 待补事实或文件
6. 是否需要同步 `universe_maintenance`

## 参考
- 统一字段与标签：`../_shared/common_research_conventions.md`
- 字段与模板：`references/schema.md`
