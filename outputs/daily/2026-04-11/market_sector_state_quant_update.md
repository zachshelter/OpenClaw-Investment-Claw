# 市场状态与行业温度量化补全

> 时间：2026-04-11 23:53 Asia/Shanghai
> 目标：用 Tier 1 与 Tier 2A 数据把 `market_state.md` 与 `sector_temperature.md` 的关键量化字段补满。

## 本轮使用的数据层级
- Tier 1：
  - 中国人民银行（MLF 公告）
  - 国家统计局（中国 GDP / CPI / PPI）
  - BEA（美国 GDP）
  - FRED / Federal Reserve（联储利率区间、VIX、美元强弱代理、CPI 指数）
- Tier 2A：
  - TuShare（LPR、收益率曲线、指数/ETF/个股近 1M / 3M 表现、两融、北向资金）

## 本轮补齐的关键字段

### market_state.md
- Fed 政策利率区间
- 中国 LPR 与 MLF 最新口径
- 美债 10Y
- 美元强弱代理
- 中国 GDP / CPI / PPI
- 美国 GDP / CPI
- VIX
- 美股风险偏好代理
- 两融代理口径
- 北向资金趋势
- A/H/美主要市场近 1M / 3M 表现

### sector_temperature.md
- 12 个行业桶近 1M 代理表现
- 主线 / 交易性主题 / 防守观察的量化校准
- 商业航天、机器人、恒科等主题温度的再校准

## 当前结论摘要
- AI算力仍是最强主线，近 1M 强于宽基非常明显
- 半导体设备与创新药是第二梯队主线
- 商业航天与机器人当前更适合交易性跟踪，不宜抢主线资源
- 宽基指数不强，但主线内部强度仍足以支持当前 L2 结构
