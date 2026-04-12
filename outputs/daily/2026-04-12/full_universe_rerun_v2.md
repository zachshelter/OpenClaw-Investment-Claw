# 严格全量重跑 universe_master｜2026-04-12

## 一句话结论
这次不是在旧的 62 只里做局部修修补补，而是从**更大的候选源**重新生成 `universe_master`。结果：**L1 从 62 扩到 114；L2 基于新 L1 复核后，维持当前 23 不变。**

## 这次重跑用了什么候选源
- A股：TuShare 更大主题池（快照已存 `data/raw/tushare/full_universe_raw_candidates_2026-04-12.csv`）
- 港股：恒生科技官方成分全量 + 港股创新药龙头
- ETF：当前 ETF watchlist 全量

## 新的 L1 结构
- A股：57
- 港股：35
- ETF / 美股宽基：22
- 合计：114

## 为什么会比 62 大很多
1. 旧的 62 只本质上还是一版偏窄的运行池，不是真正的“研究宇宙”
2. 港股恒生科技这次按官方成分全量纳入 L1
3. AI 拆分后的五个子主题，在 A股层面补足了更完整的代表标的
4. 本轮不再把 70 当硬上限，而是允许在 120 以内按结构合理扩容

## 对 L2 的结论
- 当前 23 只 L2 暂时维持
- 原因：前一轮对存储芯片、AI服务器/ODM 的补位方向是对的
- 这次真正需要修正的是 L1，不是为了“表示重跑过”而继续乱动 L2

## 已同步文件
- `data/processed/universe/universe_master.csv`
- `research/universe/universe_state.md`
- `research/universe/weekly_pool_review_2026-W15.md`
- `PROJECT_STATE.md`
- `config/universe_rules.md`
- `OPERATING_SYSTEM.md`
