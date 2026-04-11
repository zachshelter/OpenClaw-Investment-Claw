# MEMORY.md - 长期记忆

只写长期稳定的偏好与框架，不写短期噪音和未确认结论。

## 投研框架
- 覆盖：A 股、港股、美股、ETF
- 当前首版范围：A 股为主；港股只看恒生科技 ETF、恒生科技成分股、港股创新药龙头；美股暂只看 SPY / DIA / QQQ 三个指数 ETF
- 当前优先主题：AI算力、半导体设备、创新药、商业航天、机器人
- 边界：只做研究，不做期权、仓位、组合、自动执行
- 风格：中短期波段为主，持有通常不超 6 个月，不做日内
- 偏好：只优先研究行业龙头、核心资产、高流动性 ETF；不碰游资票、纯炒作小票、低流动性、ST
- 候选池：核心 20–30 个，A/B/C 三组
- 核心筛选纪律：先过红线过滤，再看龙头与流动性，不因单一题材热度放宽标准
- 高优先交付：盘前简报 > 盘后复盘 > 候选池维护 > 事件快评 > 行业跟踪 > 研究卡 > 深度报告 > 估值模型
- 高优先事件：财报/预告、宏观数据、政策/监管

## 候选池筛选逻辑
- `leader_2of3` 只看三项：市值前列、流动性前列、主观龙头名单；不包含 `leader_by_flow`
- `leader_by_flow` 代表短期资金关注度龙头，只作加分项，不作为核心入池充分条件
- `leader_by_flow` 当前口径：iFind smart stock 主题命中 + 当日成交额前列 + 当日涨幅前列且为正 + `leader_by_liquidity=Y` 的组合打分，得分 ≥ 2 记为 Y
- 恒生科技成分以官方名单优先；A股主题池可用 TuShare / iFind 交叉，但 iFind smart stock 主要用于发现层与情绪层
- 数据源分层新增口径：官方原文 = Tier 1；iFind 非智能选股 = Tier 2A；iFind smart stock = Tier 2B
- 商业航天、机器人、创新药要持续去题材化：优先中军、核心零部件、主链与高流动性龙头，不因泛概念映射自动入池

## 输出标准
- 评级：R5–R1
- 动作：观察 / 跟踪 / 重点关注
- 时间维度：1–5T / 2–4W / 1–3M / 3–6M
- 必含：结论、评级、动作、证据、催化剂、风险、失效条件、历史变化
- 风格：中文，buy-side memo，结论先行，不写空话

## 已知待办
- 各市场流动性硬阈值待确认
- 主观龙头名单首版待人工确认
- 港股创新药的替代交叉校验口径待补（不强依赖 iFind smart stock）
- 美股盘前简报频率待确认（每日 or 有事件才做）

## Promoted From Short-Term Memory (2026-04-11)

<!-- openclaw-memory-promotion:memory:memory/2026-04-11.md:132:147 -->
- - evidence: memory/.dreams/session-corpus/2026-04-11.txt:53-53 - recalls: 0 - status: staged - Candidate: Assistant: [[reply_to_current]] 做完了。 ## 已完成 我已经把 **L2 的 iFind 交叉校验** 跑完，并写回字段体系了。 ### 更新了这些文件 - `data/processed/universe/universe_master.csv` - `data/processed/universe/candidate_pool.csv` - `outputs/daily/2026-04-11/ifind_l2_crosscheck.md` - `data/raw/ifind/ifind_l2_crosscheck_r - confidence: 0.00 - evidence: memory/.dreams/session-corpus/2026-04-11.txt:54-54 - recalls: 0 - status: staged - Candidate: User: System (untrusted): [2026-04-11 12:58:20 GMT+8] Exec completed (vivid-ke, code 0) :: done matched 11 unmatched 2 Conversation info (untrusted metadata): ```json { "message_id": "361", "sender_id": "7536918787", "sender": "Zach H", "timestamp": "Sat 2026-04-11 13:00 GMT+8" } - confidence: 0.00 - evidence: memory/.dreams/session-corpus/2026-04-11.txt:55-55 - recalls: 0 - status: staged - Candidate: Assistant: [[reply_to_current]] 对，**不一定要用 smart stock，而且很多时候不该只用 smart stock。** ## 结论 **smart stock 更适合“发现”和“情绪感知”，不适合单独拿来做正式候选池筛选。** 要做正式筛选，**更稳的是基础接口 + smart stock 作为补充。** ## 你可以这样理解 ### 1. smart stock 适合干什么 - 找概念池 - 看市场现在把谁叫“龙头” - 发现新题材 / 新标签 - 做情绪层补充 它的本质更像： - **标签匹配** - **情绪 - confidence: 0.00 - evidence: memory/.dreams/session-corpus/2026-04-11.txt:56-56 - recalls: 0 - status: staged - Candidate: - status: staged - Candidate: User: Conversation info (untrusted metadata): ```json { "message_id": "312", "sender_id": "7536918787", "sender": "Zach H", "timestamp": "Sat 2026-04-11 00:57 GMT+8" } ``` Sender (untrusted metadata): ```json { "label": "Zach H (7536918787)", "id": "7536918787", "name": "Zach H" - confidence: 0.00 - evidence: memory/.dreams/session-corpus/2026-04-11.txt:14-14 - recalls: 0 - status: staged - Candidate: Assistant: 好，盘点完毕。 --- ## 启动缺口清单 ### 🔴 关键缺失（阻塞日常运转） | # | 缺失项 | 说明 | |---|--------|------| | 1 | **核心候选池无数据** | `candidate_pool.csv` 只有表头，0 条标的。没有候选池就无法做盘前/盘后/周报 | | 2 | **重点研究宇宙（L1）无数据** | `universe_master.csv` 只有表头，L1=80-120 个标的未填充 | | 3 | **输出目录未创建** [score=0.807 recalls=3 avg=0.729 source=memory/2026-04-11.md:245-263]
