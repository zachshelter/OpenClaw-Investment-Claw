# PROJECT_STATE.md - Investment OS 当前状态

> 最近更新：2026-04-12 21:25（Asia/Shanghai）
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
- 光通信/CPO
- AI芯片/国产算力
- 算力基础设施
- 存储芯片
- AI服务器/ODM
- 半导体设备
- 创新药
- 商业航天
- 机器人

### 3.3 候选池结构
- L1 当前阶段舒适规模：**40–70**，最大 **120**
- L1 重点研究宇宙：**114**
- L2 当前阶段舒适规模：**20–30**，最大 **40**
- L2 核心候选池（个股）：**30**
- ETF Watchlist：**22**
- 当前 L2 个股池市场结构：**A 股 21 / 港股 9 / 美股个股 0**

### 3.4 关键规则
- **核心候选池默认只放个股**
- **ETF 独立维护，不再混入核心候选池**
- **L2 默认按 20–30 的舒适区管理，必要时可扩至 40**
- **当前阶段不使用 A/HK/US/ETF 机械均分配额**；默认按 **A 股主战场、港股精选、美股个股暂不纳入、ETF 独立维护** 执行
- 旧的“大一统 AI算力”口径已拆成五个子主题：
  1. 光通信/CPO
  2. AI芯片/国产算力
  3. 算力基础设施
  4. 存储芯片
  5. AI服务器/ODM
- `leader_2of3` 只看：
  1. 市值前列
  2. 流动性前列
  3. 主观龙头名单
- `leader_by_flow` 是短期资金关注度加分项，不是正式入池充分条件
- 商业航天、机器人、创新药继续执行去题材化纪律

### 3.5 数据源分层
- Tier 1：官方原文 / 一手披露
- Tier 2A：高可信原始媒体 / 高可信结构化接口
  - Reuters / Bloomberg 原文
  - iFind 非智能选股
  - 更接近官方转录的结构化 TuShare 字段
- Tier 2B：聚合接口 / 发现层
  - 金十
  - iFind smart stock
  - 部分聚合型 TuShare 新闻接口
- Tier 3：媒体 / 二手资料 / 浏览器补充

一句话口径：
- **官方原文 = Tier 1**
- **Reuters / Bloomberg + iFind 非智能选股 + 高可信 TuShare 结构化字段 = Tier 2A**
- **金十 / iFind smart stock / 聚合型 TuShare 新闻 = Tier 2B**

---

## 4. 当前文件层级里的真相源（Source of Truth）

### 顶层制度
- `OPERATING_SYSTEM.md`：顶层总纲
- `AGENTS.md`：执行合同（该做什么、必须做什么、先看什么）
- `TOOLS.md`：数据源、Tier、工具优先级
- `MEMORY.md`：长期稳定偏好与关键口径

### 当前运行状态
- `research/universe/universe_state.md`：L1 / L2 / ETF Watchlist 当前状态
- `research/sectors/current_overview.md`：当前主线优先级与行业资源分配顺序
- `data/processed/universe/universe_master.csv`：重点研究宇宙主表
- `data/processed/universe/candidate_pool.csv`：L2 个股核心池
- `data/processed/universe/etf_watchlist.csv`：ETF 观察层主表
- `data/processed/news_radar/long_term_framework.csv`：长期监控框架主表
- `data/processed/news_radar/current_risk_anchors.csv`：当前风险锚主表

### 单票档案
- `research/tickers/{market}/{ticker}/current_card.md`：单票当前正式口径
- `research/tickers/{market}/{ticker}/thesis_change_log.md`：观点历史变化
- `research/tickers/{market}/{ticker}/source_log.md`：来源与验证入口

### 过程记录
- `outputs/daily/YYYY-MM-DD/`：当日输出目录，内部再区分“正式结论层”与“过程归档层”
- `memory/YYYY-MM-DD*.md`：对话与日内变更摘要

### 当前固定输出分层
- **正式结论层**：`premarket_*.md`、`postmarket_*.md`、`weekly_report.md`、正式事件快评主文
- **过程归档层**：`outputs/daily/*_v*.md`、结构重跑、扩容、QA、规则升级、机制建设记录
- **快照层**：CSV 行情快照、原始统计附件
- 当前执行原则：若底层结构大改，**正式结论层直接重写正文**；过程归档保留历史，不靠补丁叠加冒充当前正式口径

---

## 5. 本轮已完成的关键建设

### 候选池与 ETF 层
- 完成 L1 / L2 首版初始化
- ETF 从核心池拆出，独立为 `ETF Watchlist`
- ETF 已分 A / B / C 三层
- 已完成从更大候选源出发的 **`universe_master` 严格全量重跑**，当前 L1 扩展到 114，结构为 **A股 57 / 港股 35 / ETF 22**
- 在严格重跑确认 L1 边界纠正后，L2 已完成两轮正式扩容，当前为 **30** 只；第一批新增 **688525.SH 佰维存储、601869.SH 长飞光纤、300476.SZ 胜宏科技、09988.HK 阿里巴巴-W**；第二批新增 **688008.SH 澜起科技、601689.SH 拓普集团、00981.HK 中芯国际**
- 原“AI算力”主题已按方案 A 拆分为五个子主题，并同步重分类到 `universe_master` / `candidate_pool`
- 在此前池内补位的基础上，当前 L2 正式保留 `603986.SH 兆易创新`、`601138.SH 工业富联`，并将 `600879.SH 航天电子` 调回 L1 观察层
- L2 个股池与 ETF Watchlist 已补首轮 `catalyst_date` 催化窗口字段，便于盘前 / 盘后与事件优先级排序

### 规则与模板
- 完成 `universe_master.csv` / `candidate_pool.csv` / `etf_watchlist.csv` 模板落地
- 完成 `config/universe_rules.md`
- 完成 `config/universe_label_guide.md`
- 完成共享字段规范 `skills/_shared/common_research_conventions.md`
- 已把 3 份正式事件快评样本反向抽象进 `templates/event_flash_template.md`
- `skills/event_flash/references/output-schema.md` 已同步升级，正式纳入“事件分类与时点、已确认 / 待确认 / 市场猜测、影响分层、数据源说明”口径
- `templates/premarket_template.md` 与 `skills/premarket_brief/` 已升级为“全球风险雷达 → 资产映射 → 重点名单 → 盘中触发”框架，盘前不再只围绕候选池和日历生成
- 已新增 `config/news_radar_rules.md`，正式区分**长期监控框架 / 当前风险锚 / 临时事件锚**
- 已新增 `config/news_radar_official_sources.csv`，沉淀新闻雷达官方确认源清单
- 已新增 `config/news_radar_price_mapping.csv`，沉淀我们关注行业与风格篮子的价格映射配置
- 已新增 `config/news_radar_event_basket_rules.csv`，把“事件 → 行业 / 风格篮子”的方向性判定规则单独沉淀出来
- 已新增 `data/raw/news/` 与 `data/processed/news_radar/` 首版目录、主表与模板文件
- 已新增 `scripts/ingest/fetch_news_radar.py`、`scripts/scoring/score_news_events.py` 两个 MVP 脚本入口
- `fetch_news_radar.py` 已接上金十快讯 / 日历 / 关键报价 + TuShare `news` / `major_news` 的首版采集，并能把关键词命中的隔夜事件标准化到 `overnight_events.csv`
- `scripts/ingest/fetch_price_mapping.py` 已接通首版行业价格映射抓取，能基于关注行业与风格篮子生成 `price_mapping_members.csv` 与 `price_mapping_baskets.csv`
- `scripts/reports/generate_premarket_brief.py` 已接通首版正式盘前生成，能把 `overnight_events_scored.csv`、`confirmation_queue.csv`、候选池、ETF watchlist 与当前真相源文件合成到 `outputs/daily/YYYY-MM-DD/premarket_ahk.md`
- `scripts/ingest/fetch_official_confirmations.py` 已接通首版官方确认自动抓取，读取 `confirmation_queue.csv` 后自动抓官方确认入口页，并继续跟少量高分同站候选页，把命中特定事件短语的结果写入 `official_confirmation_checks.csv`；当前保留为**按需确认能力**，不再作为日常默认主链步骤
- `score_news_events.py` 已能对标准化后的隔夜事件给出首版优先级排序
- 已补 `config/news_radar_source_priority.md`，明确发现源 / 高可信先行确认层 / 最终确认源 / 量化验证源 / 垂直补充源的接入优先级
- `overnight_events.csv` 已补 `source_role`、`dedupe_key`、`confirmation_target`、`confirmation_source_ids`、`confirmation_urls`、`publishable_status` 等字段，新闻内容开始从“快讯堆积”转向“可去重、可确认、可发布”的结构化事件流
- `score_news_events.py` 已接入基于 `dedupe_key` 的首版事件去重，避免多条相近 headline 重复污染盘前正文
- 已新增 `confirmation_queue.csv`，把高优先级但仍待确认的事件自动补链到对应官方确认源，形成“发现 → 去重 → 确认队列”的首版闭环
- 已补新闻状态机字段：`confirmed_status`、`status_reason`、`corroboration_source_count`、`price_mapping_status`，开始正式区分 `待确认 / 已交叉验证 / 已确认`；当前日常默认链路以 Jin10 / TuShare / iFind 这类高可信源 + 价格映射为主，其中价格映射已从原油 / 黄金 / 美元扩展到我们关注的行业与风格篮子；官方确认自动抓取保留为按需能力，用于需要更强确认的场景
- 已补首版**事件 → 行业 / 风格篮子方向性判定**：`score_news_events.py` 现在会读取 `config/news_radar_event_basket_rules.csv`，按 dedupe_key / risk_direction 判断哪些篮子应受益、哪些应承压；行业映射不再只看“有没有波动”，而开始看**方向是否与事件一致**
- 地缘事件已开始区分**升级 / 缓和**两类处理逻辑；其中美伊谈判进一步拆成**推进 / 僵持 / 破裂**三类，减少把中性谈判 headline 机械打成 risk-off；`misc.geopolitics` 又进一步拆成**硬事件 / 后果评估 / 表态回应**，避免 IMF / 欧盟 / 评论型 headline 挤进硬事件层；日历预告类内容已单独标为 `calendar_preview` 并默认降权，避免把“未来要发生的日程”误当成“已经发生的主导事件”
- `fetch_news_radar.py` 已收紧首版文本识别，减少把“71000美元”误判为美元宏观事件、把“黄金期”误判为黄金避险事件、把“指数纳入”误判为政策芯片事件这类噪音
- 已确认当前执行口径：**官方验证保留，但不再作为日常默认主链步骤**；日常盘前先跑高可信新闻源 + 价格映射，财报 / 政策 / 监管 / 宏观硬数据 / `event_flash` / 研究卡正式回写再补官方确认

### 单票研究档案
- 已为当前 L2 个股与历史移出标的创建研究档案目录
- 当前研究档案基础文件已扩展到 144 个
- 已沉淀更大候选源快照：`data/raw/tushare/full_universe_raw_candidates_2026-04-12.csv`
- 已补首版：
  - `current_card.md`
  - `profile.md`
  - `thesis_change_log.md`
  - `event_log.md`
  - `source_log.md`
  - `valuation.md`
- 已补 Tier 1 官方来源入口

### 环境底板
- `research/macro/market_state.md` 已完成轻量首版，并进一步升级为 **Tier 1 + Tier 2A 量化补全版**
- `research/sectors/sector_temperature.md` 已完成轻量首版，并进一步升级为 **Tier 2A 量化补全版**
- `research/sectors/current_overview.md` 已建立，用于固定当前主线优先级顺序
- 每日复盘、周度复盘、候选池维护现在已有可直接引用的市场环境层、行业温度层和行业总览层
- `outputs/events/` 已补齐 3 类正式样本：**宏观数据 / 单票财报 / 政策监管**，事件快评层已从“空目录”进入“有范式可复用”状态

---

## 6. 当前缺口

### 高优先级缺口
1. 盘前 / 盘后 / 周报还未稳定进入日常生产
2. L2 个股档案的公司官网 IR 精确 URL 仍待逐只补齐
3. `market_state.md` 中两融全市场完整口径、美元指数官方 ICE 口径仍可继续升级

### 中优先级缺口
5. 正式**盘前样本**已补首版，盘前模板与 skill 也已升级；当前实时新闻流已经接上**金十首版采集 + TuShare 新闻首版采集 + 官方确认源清单 + 行业/风格价格映射配置 + 事件标准化 + 首版评分 + 首版去重 + 确认队列 + 首版状态机 + 首版价格映射校验 + 首版盘前正文联通**，并已明确**Jin10 / TuShare / iFind 可作为当前日常高可信主链，Reuters / Bloomberg 可作为高可信先行确认层，官方原文作为最终确认层**；当前日常默认不再强制跑官方确认自动抓取，而把它保留给财报 / 政策 / 监管 / 宏观硬数据 / event_flash / 研究卡正式回写等场景；当前行业价格映射已经覆盖我们关注主线与主要风格篮子，且已补第一版**方向性事件→行业篮子判定**，但仍缺**更细的公司级 / 子行业级映射、Reuters / Bloomberg 真正接入、更精确的官方正文抓取、盘前生成脚本进一步模板化、跨来源合并校验**；`outputs/events/` 已补齐 3 类事件快评样本，`outputs/weekly/` 已有首版周报
6. `qa/scorecards/` 已有首版正式评分卡，但评分频率、阻断阈值与周度复核机制仍待继续固化
7. `scripts/reports/` 已接通首版盘前生成；`scripts/scoring/` 已与盘前生成联通；`scripts/qa/` 已补口径漂移扫描脚本，QA 已有首版闭环但仍可继续强化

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
- 让 `AGENTS.md` 再次膨胀回“半总纲”，与 `OPERATING_SYSTEM.md` / `PROJECT_STATE.md` 角色重叠

### 7.5 结构性变更固定同步流程（必须执行）
适用场景：
- 主题拆分 / 合并
- 主线优先级重排
- 候选池 A/B/C 机制变化
- ETF / 个股分层变化
- 数据源分层或证据规则调整

固定顺序：
1. 先确认本轮 **Source of Truth**
   - 当前真相：`PROJECT_STATE.md`、`research/sectors/current_overview.md`、`research/macro/market_state.md`、`research/sectors/sector_temperature.md`、`data/processed/universe/*.csv`
   - 模板：`templates/*.md`、`data/templates/*.csv`
   - 历史归档：`outputs/daily/`、`outputs/weekly/`、`outputs/events/`
2. 先改主表和状态文件，再改运行说明文件，再改受影响单票卡片，再改模板
3. 历史归档原则上不重写正文，必要时只补附注或单独写勘误；但若文件属于 **正式结论层**，且底层结构已显著变化，应直接按最新真相源重写正文
4. 改完后必须统一验收：
   - 运行 `python3 scripts/qa/check_workspace_drift.py`
   - 对本轮关键词做残留检索
   - 若仍有残留，必须标明哪些是历史快照、哪些是待修当前文件

### 7.6 当前固定 QA 入口
- 结构变更同步清单：`qa/checklists/structure_change_sync_checklist.md`
- 口径残留与空字段扫描：`scripts/qa/check_workspace_drift.py`

### 7.7 QA 评分频率与阻断阈值（已固化）
固定频率：
- 结构性变更后必评
- 周报发布前必评
- 正式盘前 / 盘后 / 事件输出，若涉及候选池调整、主线排序变化、数据源降级或关键证据冲突，也必评

固定阈值：
- 脚本 FAIL → 直接阻断
- 总分 **85–100** → 通过
- 总分 **80–84** → 条件通过，必须列待修项与补修时点
- 总分 **<80** → 阻断

补充规则：
- 阻断规则优先于总分
- 周报与结构变更类输出不得以赶时间为由跳过 QA

---

## 8. 下一步建议

推荐优先级：
1. 在当前首版方向性事件→行业篮子逻辑落地后，继续补**公司级 / 子行业级映射与事件正负面细分**，让不同事件能更准确地识别哪些行业与核心票真正被市场交易
2. 逐只补 L2 个股公司官网 IR 精确 URL
3. 继续沉淀 QA scorecard 频率与周度复核
4. 把高频流程逐步脚本化
5. 视需要继续细化“算力基础设施”内部观察线

---

## 9. 最近一次人工确认
- 2026-04-11：确认 `OPERATING_SYSTEM.md` 是顶层总纲，不是唯一项目现状记录；新增 `PROJECT_STATE.md` 作为当前状态总记录，并要求重大优化后同步回写顶层总纲，避免跑偏。
- 2026-04-12：确认原“AI算力”主题过宽，按方案 A 正式拆分为光通信/CPO、AI芯片/国产算力、算力基础设施、AI服务器/ODM、存储芯片 五个子主题，并先执行重分类，不调整候选池名单。
- 2026-04-12：在完成主题拆分后，继续把当前主线优先级正式重算为：光通信/CPO → 半导体设备 → 创新药（A/H） → 存储芯片 → AI芯片/国产算力 → 算力基础设施 → 恒生科技 → AI服务器/ODM → 机器人 → 商业航天。
- 2026-04-12：确认 `AGENTS.md` 应瘦身为执行合同，只保留“该做什么、必须做什么、先看什么内容、不能做什么”；详细制度、当前状态与候选池细则分别交由 `OPERATING_SYSTEM.md`、`PROJECT_STATE.md`、`config/universe_rules.md` 承载。
- 2026-04-12：确认个股核心池不再使用 A/HK/US/ETF 机械均分配额；当前阶段按 **A 股主战场、港股精选、美股个股暂不纳入、ETF 独立维护** 执行，并将默认区间收敛为 **A 股 14–18、港股 4–8、美股个股 0**。
- 2026-04-12：确认 L1 重点研究宇宙当前阶段舒适区为 **40–70**，**最大 120**；严格全量重跑时不再把 70 当硬上限。
- 2026-04-12：确认 L2 个股核心池当前阶段舒适区为 **20–30**，**最大 40**；30 不再视为绝对硬上限。
