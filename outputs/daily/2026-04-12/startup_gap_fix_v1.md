# 启动缺口修复｜2026-04-12｜V1

## 一句话结论
已完成一轮启动缺口修复：**收口当前正式文件的主题口径漂移，去掉个股核心池模板里的默认 C 组残留，并为 L2 个股池与 ETF Watchlist 补上首轮 `catalyst_date` 催化窗口字段。**

## 本轮已完成

### 1. 收口主题口径漂移
已修正当前正式运行文件中的“五个子主题”口径：
- `research/sectors/current_overview.md`
- `PROJECT_STATE.md`
- `research/macro/market_state.md`
- `research/sectors/sector_temperature.md`
- 受影响的 5 份 `current_card.md`
- `data/processed/universe/candidate_pool.csv` 中相关 `change_vs_prev`

### 2. 修正候选池周评模板
已更新：
- `templates/candidate_pool_template.md`

调整为：
- 个股核心池默认按 **A / B 组**维护
- 不再默认保留 **C 组**
- 若后续恢复 C 组，需要单独说明原因

### 3. 补齐催化窗口字段
已更新：
- `data/processed/universe/candidate_pool.csv`
- `data/processed/universe/etf_watchlist.csv`

处理方式：
- 本轮先补 **催化窗口**，不伪造精确公告日
- 统一使用可执行窗口表达，例如：
  - `2026-04下旬~2026-05上旬（财报/订单指引窗口）`
  - `2026-05中旬~2026-05下旬（港股业绩窗口）`
  - `2026-05~2026-06（ASCO/临床/BD窗口）`

## 当前效果
- 盘前 / 盘后 / 事件优先级排序现在有了首轮时间锚
- 当前主线排序与状态文件不再互相打架
- 候选池周评模板已与“ETF 独立、个股池默认 A/B”口径对齐

## 仍未完成的下一步
1. 生成第一份正式 `postmarket_*.md`
2. 补 ETF 独立评审模板
3. 逐只补 L2 公司官网 IR 精确 URL
4. 建立 QA scorecard 首版
