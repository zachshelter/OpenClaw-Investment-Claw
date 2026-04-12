# 结构性变更同步清单

适用场景：
- 主题拆分 / 合并
- 主线优先级重排
- 候选池 A/B/C 机制变化
- ETF / 个股分层变化
- 数据源分层 / 证据规则变化

## 固定执行顺序

### 1. 先确认 Source of Truth
#### 当前真相
- `PROJECT_STATE.md`
- `research/sectors/current_overview.md`
- `research/macro/market_state.md`
- `research/sectors/sector_temperature.md`
- `data/processed/universe/universe_master.csv`
- `data/processed/universe/candidate_pool.csv`
- `data/processed/universe/etf_watchlist.csv`

#### 模板
- `templates/*.md`
- `data/templates/*.csv`

#### 历史归档
- `outputs/daily/`
- `outputs/weekly/`
- `outputs/events/`

### 2. 先改当前真相文件
- [ ] 主表字段已更新
- [ ] `PROJECT_STATE.md` 已更新
- [ ] 当前运行说明文件已更新

### 3. 再改受影响下游文件
- [ ] 受影响 `current_card.md` 已更新
- [ ] 必要时 `thesis_change_log.md` 已更新
- [ ] 模板文件已更新

### 4. 历史归档处理原则
- [ ] 历史归档不重写正文
- [ ] 如需说明，补附注或单独写勘误文件

### 5. 统一验收
- [ ] 已运行 `python3 scripts/qa/check_workspace_drift.py`
- [ ] 已检索本轮核心残留词
- [ ] 脚本输出已通过，或未通过项已明确记录
- [ ] 本轮结果已归档到 `outputs/daily/YYYY-MM-DD/`

## 常见残留词示例
- `四个子主题`
- `AI服务器/存储/ODM`
- 个股核心池模板里的默认 `C 组（储备观察）`

## 结果标准
不满足以下任一项，结构性变更不得视为完成：
1. 当前真相文件口径一致
2. 模板与当前机制一致
3. 扫描脚本通过或异常已解释
4. 本轮修复有归档记录
