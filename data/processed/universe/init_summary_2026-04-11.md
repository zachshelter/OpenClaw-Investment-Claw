# 首版研究宇宙初始化（2026-04-11）

## 数据来源
- A股主题池：TuShare `ths_member` / `daily_basic` / `daily`
- 港股恒生科技：恒生指数公司 2026-01 factsheet（官方成分清单）
- 港股与美股/ETF 行情：TuShare `hk_daily` / `fund_daily` / `us_daily`

## 当前输出
- `data/processed/universe/universe_master.csv`
- `data/processed/universe/candidate_pool.csv`
- `data/processed/universe/etf_watchlist.csv`
- `data/raw/official/hstech_constituents_20260411.csv`

## 口径说明
- A股与A股ETF成交额单位：亿元人民币
- 港股成交额单位：亿港元
- 美股ETF成交额单位：亿美元
- 港股市值桶为人工定性，暂未做精确市值拉取
- 商业航天、机器人、创新药主题仍需二次人工校准，避免概念池过宽带来的噪音
