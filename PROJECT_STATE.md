# PROJECT_STATE.md - Investment OS 当前状态

> 最近更新：2026-04-11 23:35（Asia/Shanghai）
> 用途：记录 Investment OS 的**当前落地状态**、最新稳定口径、缺口与下一步，不替代 `OPERATING_SYSTEM.md` 的顶层设计说明。

---

## 1. 文档定位

### `OPERATING_SYSTEM.md`
- 定位：顶层总纲 / 蓝图 / 制度设计说明
- 用途：说明系统目标、角色、流程、目录、输出机制、研究节奏与设计原则

### `PROJECT_STATE.md`
- 定位：当前状态总记录 / 项目驾驶舱
- 用途：回答“现在已经做到哪一步、当前真实口径是什么、还差什么、下一步做什么”

### 当前原则
- **顶层设计看 `OPERATING_SYSTEM.md`**
- **当前真实状态看 `PROJECT_STATE.md` + 关键运行文件**
- **聊天里形成的重要优化，不得只停留在聊天，必须回写文件**

---

## 2. 当前阶段判断

当前 Investment OS 已从“初始搭架子”进入：

**可运行但未完全闭环的 V1.5 阶段**

已具备：
- 候选池框架
- ETF Watchlist 独立层
- L2 个股研究档案骨架与首版研究卡
- 数据源分层与证据规则
- 输出模板与部分日内归档

尚未完全闭环：
- 盘前 / 盘后 / 周报稳定生产
- 宏观 / 行业状态层正式初始化
- QA 打分与自动化脚本化
- 单票档案的 Tier 1 原文持续补齐

---

## 3. 当前稳定口径

### 3.1 市场范围
- A 股为主
- 港股仅聚焦：
  - 恒生科技 ETF
  - 恒生科技成分股
  - 港股创新药龙头
- 美股当前只保留：
  - SPY
  - DIA
  - QQQ

### 3.2 优先主题
- AI算力
- 半导体设备
- 创新药
- 商业航天
- 机器人

### 3.3 候选池结构
- L1 重点研究宇宙：**62**
- L2 核心候选池（个股）：**22**
- ETF Watchlist：**22**

### 3.4 关键规则
- **核心候选池默认只放个股**
- **ETF 独立维护，不再混入核心候选池**
- `leader_2of3` 只看：
  1. 市值前列
  2. 流动性前列
  3. 主观龙头名单
- `leader_by_flow` 是短期资金关注度加分项，不是正式入池充分条件
- 商业航天、机器人、创新药继续执行去题材化纪律

### 3.5 数据源分层
- Tier 1：官方原文 / 一手披露
- Tier 2A：高可信结构化接口
  - iFind 非智能选股
  - 更接近官方转录的结构化 TuShare 字段
- Tier 2B：聚合接口 / 发现层
  - 金十
  - iFind smart stock
  - 部分聚合型 TuShare 接口
- Tier 3：媒体 / 二手资料 / 浏览器补充

一句话口径：
- **官方原文 = Tier 1**
- **iFind 非智能选股 = Tier 2A**
- **iFind smart stock = Tier 2B**

---

## 4. 当前文件层级里的真相源（Source of Truth）

### 顶层制度
- `OPERATING_SYSTEM.md`：顶层总纲
- `AGENTS.md`：执行纪律、输出要求、升级规则
- `TOOLS.md`：数据源、Tier、工具优先级
- `MEMORY.md`：长期稳定偏好与关键口径

### 当前运行状态
- `research/universe/universe_state.md`：L1 / L2 / ETF Watchlist 当前状态
- `data/processed/universe/universe_master.csv`：重点研究宇宙主表
- `data/processed/universe/candidate_pool.csv`：L2 个股核心池
- `data/processed/universe/etf_watchlist.csv`：ETF 观察层主表

### 单票档案
- `research/tickers/{market}/{ticker}/current_card.md`：单票当前正式口径
- `research/tickers/{market}/{ticker}/thesis_change_log.md`：观点历史变化
- `research/tickers/{market}/{ticker}/source_log.md`：来源与验证入口

### 过程记录
- `outputs/daily/YYYY-MM-DD/`：当日正式输出与结构优化记录
- `memory/YYYY-MM-DD*.md`：对话与日内变更摘要

---

## 5. 本轮已完成的关键建设

### 候选池与 ETF 层
- 完成 L1 / L2 首版初始化
- ETF 从核心池拆出，独立为 `ETF Watchlist`
- ETF 已分 A / B / C 三层
- L2 个股池回补至 22 只，结构更平衡

### 规则与模板
- 完成 `universe_master.csv` / `candidate_pool.csv` / `etf_watchlist.csv` 模板落地
- 完成 `config/universe_rules.md`
- 完成 `config/universe_label_guide.md`
- 完成共享字段规范 `skills/_shared/common_research_conventions.md`

### 单票研究档案
- 已为 22 只 L2 个股创建研究档案目录
- 已创建 132 个基础文件
- 已补首版：
  - `current_card.md`
  - `profile.md`
  - `thesis_change_log.md`
  - `event_log.md`
  - `source_log.md`
  - `valuation.md`
- 已补 Tier 1 官方来源入口

---

## 6. 当前缺口

### 高优先级缺口
1. 盘前 / 盘后 / 周报还未稳定进入日常生产
2. `research/macro/market_state.md` 仍待初始化
3. `research/sectors/sector_temperature.md` 仍待初始化
4. L2 个股档案的公司官网 IR 精确 URL 仍待逐只补齐

### 中优先级缺口
5. `outputs/events/`、`outputs/weekly/` 仍缺正式样本
6. `qa/scorecards/` 还未形成正式评分卡
7. `scripts/reports/`、`scripts/qa/`、`scripts/scoring/` 仍未真正接通

### 低优先级缺口
8. `research/special_topics/` 仍为空
9. 部分旧文档仍可能残留过时表述，需要持续扫口径漂移

---

## 7. 文档同步纪律（防跑偏）

这是当前项目必须遵守的规则：

### 7.1 什么情况必须回写 `OPERATING_SYSTEM.md`
出现以下任一项，必须同步更新顶层总纲：
- 系统目标变化
- 角色职责变化
- 候选池结构变化
- ETF / 个股分层机制变化
- 输出流程、目录结构、归档机制变化
- 数据源分层与证据规则变化
- 研究节奏 / SLA / 升级机制变化

### 7.2 什么情况必须回写 `PROJECT_STATE.md`
出现以下任一项，必须同步更新当前状态总记录：
- 当前阶段判断变化
- L1 / L2 / ETF Watchlist 数量变化
- 已完成模块 / 缺口 / 下一步变化
- 新增关键文件或新的真相源文件
- 重要优化已落地，需要沉淀成“当前状态”

### 7.3 什么情况必须同时更新两者
如果某次优化既改变了**制度设计**，又改变了**当前真实状态**，则必须同时更新：
- `OPERATING_SYSTEM.md`
- `PROJECT_STATE.md`

### 7.4 禁止
- 只在聊天里形成新规则，不回写文件
- 只改运行文件，不同步顶层口径
- 只改总纲，不更新当前状态，导致总纲与现状脱节

---

## 8. 下一步建议

推荐优先级：
1. 生成第一版正式盘后 / 周报
2. 初始化 `market_state.md` 与 `sector_temperature.md`
3. 逐只补 L2 个股公司官网 IR 精确 URL
4. 建立 QA scorecard
5. 把高频流程逐步脚本化

---

## 9. 最近一次人工确认
- 2026-04-11：确认 `OPERATING_SYSTEM.md` 是顶层总纲，不是唯一项目现状记录；新增 `PROJECT_STATE.md` 作为当前状态总记录，并要求重大优化后同步回写顶层总纲，避免跑偏。
