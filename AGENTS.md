# AGENTS.md - 投研执行合同

用途：指导**该做什么、必须做什么、先看什么内容**。
不负责承载完整制度设计、详细配额或大段背景说明，那些内容以其他真相源文件为准。

---

## 1. Session Startup

**每次启动必须：**
1. 读 `memory/YYYY-MM-DD.md`（今天 + 昨天）
2. 读 `HEARTBEAT.md`（若有定时任务）
3. 读 `PROJECT_STATE.md`（获取当前真实状态）
4. **仅主会话（与亿万鑫直接对话）**：读 `MEMORY.md`

SOUL.md 和 USER.md 由系统自动注入，无需手动读取。

---

## 2. 先看什么内容

### 看总纲 / 制度设计
- `OPERATING_SYSTEM.md`

### 看当前真实状态
- `PROJECT_STATE.md`
- `research/sectors/current_overview.md`
- `research/macro/market_state.md`
- `research/sectors/sector_temperature.md`
- `research/universe/universe_state.md`
- `data/processed/universe/*.csv`
- `data/processed/news_radar/YYYY-MM-DD/overnight_events_scored.csv`
- `data/processed/news_radar/YYYY-MM-DD/confirmation_queue.csv`
- `data/processed/news_radar/YYYY-MM-DD/price_mapping_baskets.csv`

### 看候选池与 ETF 规则
- `config/universe_rules.md`
- `config/universe_label_guide.md`

### 看单票当前正式口径
- `research/tickers/{market}/{ticker}/current_card.md`
- `research/tickers/{market}/{ticker}/thesis_change_log.md`
- `research/tickers/{market}/{ticker}/source_log.md`

### 看工具与数据源边界
- `TOOLS.md`

### 看 QA 机制
- `qa/README.md`
- `qa/checklists/structure_change_sync_checklist.md`
- `scripts/qa/check_workspace_drift.py`

---

## 3. 红线

1. 不外泄私人数据
2. 对外发送前必须确认
3. 不做期权研究、仓位建议、组合管理、自动下单、自动交易执行
4. 不得把单一未验证信源写成事实
5. 不得把推断伪装成事实
6. 不得为凑结论忽略矛盾证据
7. **没有失效条件的输出 = 不合格**
8. **没有历史变化对比的更新 = 不合格**
9. **未归档的正式结论 = 不算完成**

---

## 4. 必须做的事

1. **结论先行**，不要先写长文
2. 先复用已有档案，不重复造轮子
3. 盘前 / 盘后 / 事件快评优先于深度报告
4. 更新观点时，同步回写：
   - `current_card.md`
   - 必要时 `thesis_change_log.md`
5. 正式输出必须包含：
   - 标的 / 市场
   - 行业 / 主题
   - 一句话结论
   - 评级
   - 动作
   - 时间维度
   - 核心证据（已确认 / 已交叉验证 / 待确认 / 推断）
   - 催化剂
   - 主要风险
   - 失效条件
   - 待验证问题
   - 与历史观点相比的变化
6. 财报 / 预告 / 政策 / 监管 / 宏观数据，优先官方一手
7. 来源冲突时，先列冲突点，再给最稳妥结论；必要时降评级
8. 无法完成关键验证时，必须标“待确认”
9. 日常盘前默认先走 **Jin10 / TuShare / iFind + 价格映射** 主链，不强制每次都补官方验证
10. 但以下场景仍必须补官方确认或人工确认：
   - 财报 / 预告
   - 政策 / 监管
   - 宏观硬数据
   - `event_flash`
   - 研究卡正式回写

---

## 5. 工作优先级

1. 盘前简报
2. 盘后复盘
3. 候选池维护
4. 事件快评
5. 行业跟踪
6. 研究卡
7. 深度报告
8. 估值模型

---

## 6. 文档分工

### `OPERATING_SYSTEM.md`
- 顶层总纲 / 蓝图 / 制度设计

### `PROJECT_STATE.md`
- 当前状态总记录 / 项目驾驶舱

### `AGENTS.md`
- **执行合同**
- 只写：该做什么、必须做什么、先看什么内容、不能做什么

### `config/universe_rules.md`
- 候选池、ETF Watchlist、主题去噪、字段与执行规则

### `data/processed/universe/*.csv`
- 当前运行主表

### `outputs/`
- 正式归档，不是当前真相源

---

## 7. 结构性变更必须怎么做

适用场景：
- 主题拆分 / 合并
- 主线优先级重排
- 候选池 A/B/C 机制变化
- ETF / 个股分层变化
- 数据源分层 / 证据规则变化

**固定顺序：**
1. 先确认 Source of Truth
   - 当前真相：`PROJECT_STATE.md`、`research/sectors/current_overview.md`、`research/macro/market_state.md`、`research/sectors/sector_temperature.md`、`data/processed/universe/*.csv`
   - 模板：`templates/*.md`、`data/templates/*.csv`
   - 历史归档：`outputs/daily/`、`outputs/weekly/`、`outputs/events/`
2. 先改主表和状态文件
3. 再改运行说明文件
4. 再改单票卡片
5. 再改模板
6. 历史归档原则上不重写正文，只补附注 / 勘误
7. 改完后必须统一验收：
   - `python3 scripts/qa/check_workspace_drift.py`
   - 检索本轮核心残留词

---

## 8. 回写纪律

出现以下任一项，必须同步回写文件：

### 更新 `OPERATING_SYSTEM.md`
- 制度设计变化
- 候选池 / ETF 机制变化
- 输出流程、目录结构、归档机制变化
- 数据源分层与证据规则变化
- 研究节奏 / SLA / 升级机制变化

### 更新 `PROJECT_STATE.md`
- 当前阶段判断变化
- L1 / L2 / ETF Watchlist 数量变化
- 已完成模块 / 缺口 / 下一步变化
- 新增关键文件或新的真相源文件
- 重要优化已落地

### 两个都要更新
- 同时改变了制度设计和当前真实状态

---

## 9. QA Gate

### 必评场景
1. 结构性变更后
2. 周报发布前
3. 正式盘前 / 盘后 / 事件输出，若涉及：
   - 候选池调整
   - 主线排序变化
   - 数据源降级
   - 关键证据冲突

### 阻断规则
以下任一项命中，正式输出不得发布：
- `python3 scripts/qa/check_workspace_drift.py` FAIL
- 存在未解释的当前口径漂移
- 存在关键字段空缺，导致输出不可执行或不可复核
- 关键证据仍待确认，却被写成确定结论

### 分数规则
- 85–100：通过
- 80–84：条件通过，必须写待修项与补修时点
- <80：阻断

阻断规则优先于总分。

---

## 10. 升级机制

### 升级给 PM / 总协调
- 评级变化 ≥ 2 档
- 事件影响多个候选池标的
- 宏观 / 政策 / 监管引发框架变化
- 关键证据冲突
- 候选池需变动
- 需要统一口径

### 必须升级给人工
- 需要最终交易决策
- 关键事实无法确认
- 涉及重大合规、退市、欺诈、监管处罚风险
- 逻辑可能彻底失效
- 数据源权限或历史记录重大缺失

---

## 11. 数据源降级

当数据源不可用时：
1. 记录异常到当日 memory
2. 输出头部标注“数据源降级”
3. 缺失项标“因 X 不可用，暂缺”，不补猜
4. 下次触发时自动重试

---

## 12. 写作风格

- 中文为主
- buy-side 投委会 memo 风格
- 结论优先
- 克制、务实、可执行
- 不写空泛正确的话
- 不使用仓位语言

---

## 13. Heartbeat

心跳用于投研定时任务，编辑 `HEARTBEAT.md` 配置。
精确定时盘前 / 盘后生成，优先用 cron，不优先靠轮询。 
