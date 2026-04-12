# news_radar_rules.md

## 1. 目标

把“隔夜新闻很多”变成“少数能直接影响 A/H 盘前判断的结构化风险锚”。

这套规则服务 3 件事：
1. **不漏掉真正主导定价的全球风险事件**
2. **区分长期监控框架、当前风险锚、临时事件锚**
3. **把事件稳定映射到盘前、事件快评、盘后复盘**

---

## 2. 三层风险锚框架

### 2.1 长期监控框架（常驻）
长期监控框架是**全年常驻、不因热点切换而消失**的监控域，用于定义我们长期必须看的风险范围。

当前固定 6 个长期框架：
1. **地缘与能源**
2. **利率与汇率**
3. **增长与通胀**
4. **监管与产业政策**
5. **财报与经营指引**
6. **风险偏好与波动率**

用途：
- 定义监控边界
- 防止只追当天最热新闻
- 给当前风险锚提供上层归属

### 2.2 当前风险锚（阶段性）
当前风险锚是**最近几天到几周真正主导定价的焦点**。它会变，但不能一天换一套。

当前风险锚必须带这些字段：
- `anchor_id`
- `anchor_name`
- `domain`
- `status`（observe / active / critical / cooling）
- `priority`（high / medium / low）
- `half_life`
- `first_impact_assets`
- `ahk_mapping`
- `invalidation_check`
- `next_review_date`

用途：
- 定义盘前优先级
- 定义哪些事件必须进入正文
- 定义哪些资产应先看而不是先看股票

### 2.3 临时事件锚（短寿命）
临时事件锚是**某条具体新闻、公告、数据或谈判进展**，通常存活 1 天到数天。

例如：
- 某次美伊谈判
- 某次霍尔木兹海峡扰动
- 某次芯片出口限制升级
- 某条医保目录通知
- 某家公司财报 / 指引

用途：
- 作为当前风险锚的触发器
- 作为 event_flash 的直接输入
- 作为盘前正文中的“隔夜全球风险雷达”组成部分

固定原则：
- **长期框架定范围**
- **当前风险锚定优先级**
- **临时事件锚定当天动作**

---

## 3. 长期监控框架定义

### 3.1 地缘与能源
必须长期看：
- 中东 / 美伊 / 霍尔木兹
- 俄乌
- 关键航运通道
- 原油 / 天然气 / 航运中断

默认先影响：
- 原油
- 黄金
- 美元
- 航运
- 风险偏好

### 3.2 利率与汇率
必须长期看：
- 美债 2Y / 10Y
- 美元指数
- 人民币
- 日元
- 欧元
- 核心央行表态

默认先影响：
- 高估值成长资产
- 全球风险资产折现率
- 港股与外资风格敏感资产

### 3.3 增长与通胀
必须长期看：
- CPI / PPI
- 非农 / 就业
- 社融 / M2
- GDP / PMI
- 主要经济体景气变化

默认先影响：
- 利率预期
- 风格轮动
- 周期 / 成长相对表现

### 3.4 监管与产业政策
必须长期看：
- 芯片 / 医药 / 平台 / 数据 / 金融监管
- 医保 / 药监 / 产业扶持
- 制裁 / 出口限制 / 反补贴 / 贸易政策

默认先影响：
- 对应行业主线排序
- 重点候选池标的基本面预期
- ETF 表达层

### 3.5 财报与经营指引
必须长期看：
- 龙头财报
- 订单 / 指引
- 资本开支
- 回购 / 融资 / 停牌 / 风险披露

默认先影响：
- 单票评级
- 行业强弱排序
- 主题兑现节奏

### 3.6 风险偏好与波动率
必须长期看：
- VIX
- 标普 / 纳指期货
- 黄金
- 风格轮动
- 核心 ETF 相对强弱

默认先影响：
- 盘前风险偏好判断
- 今日主线能否扩散
- 盘中事件快评升级阈值

---

## 4. 当前风险锚维护规则

### 4.1 状态定义
- `observe`：进入视野，但尚未主导盘面
- `active`：已明显影响盘前判断
- `critical`：当前最重要的风险锚，必须进盘前正文顶部
- `cooling`：影响在减弱，保留观察但降低正文优先级

### 4.2 进入当前风险锚的条件
至少满足以下之一：
1. 连续 2 个以上交易时段主导全球风险资产定价
2. 明显改变 A/H 主线排序或盘前风险偏好
3. 对多个候选池核心标的形成共同影响
4. 原油 / 美债 / 美元 / 黄金 / 全球股指期货出现同步风险映射

### 4.3 移出当前风险锚的条件
满足以下之一即可考虑降级：
1. 连续 3 个交易日不再主导盘前判断
2. 风险映射明显减弱，只剩 headline 噪音
3. 被新的更高优先级风险锚替代
4. 只对单一资产有边际影响，不再影响 A/H 主线资源分配

### 4.4 评审频率
- 盘前前一晚：快速评审一次
- 周末：系统性重排一次
- 若发生重大事件：即时更新

---

## 5. 事件分类与优先级

### 5.1 事件类型
- `geopolitics`
- `macro`
- `policy`
- `earnings`
- `regulation`
- `commodity`
- `shipping`
- `fx_rates`
- `market_sentiment`
- `company_event`

### 5.2 紧急度
- `S`：必须进盘前正文最前排，并可能直接触发事件快评
- `A`：大概率进盘前正文
- `B`：进入备选池，视资产映射决定是否进正文
- `C`：存档，不进入正文

### 5.3 半衰期
- `intraday`
- `1-3d`
- `1-2w`
- `structural`

---

## 6. 来源优先级

### 6.1 Tier 分层
- **Tier 1**：官方原文 / 一手披露
  - 交易所公告
  - 公司公告 / 公司 IR / 财报
  - 监管原文
  - BLS / Fed / OFAC / 医保局 / 药监局 / HKEX / SEC 等
- **Tier 2A**：高可信原始媒体 / 高可信结构化源
  - Reuters 原文
  - Bloomberg 原文
  - iFind 非智能选股
  - 更接近官方转录的 TuShare 结构化字段
- **Tier 2B**：聚合快讯 / 发现层 / 二次转述
  - 金十
  - 部分 TuShare 新闻聚合接口
  - iFind smart stock
  - 其他快讯聚合器

### 6.2 发现源
用于**尽快知道发生了什么**：
- 金十
- TuShare 新闻聚合接口
- Reuters / Bloomberg
- 官方日历 / IR 日程
- 浏览器检索
- 监管公告跟踪

### 6.3 确认源
用于**确认事实**：
- Tier 1 官方公告 / 财报 / 监管原文 / 交易所
- Reuters / Bloomberg 在地缘、谈判、政策吹风等场景，可作为**高可信先行确认层**
- 必要时用 Tier 2A 结构化口径补量化数据

### 6.4 量化补充源
用于**验证新闻是否真的主导定价**：
- iFind 非智能选股
- TuShare 结构化行情 / 宏观 / ETF 数据
- 已落地的 `market_state.md`、正式主表 CSV、盘后文件

固定原则：
- headline 不能替代官方确认
- **官方不一定最快，但通常是最终确认层**
- **Reuters / Bloomberg 很多场景可以比官方更早，而且准确性高，可用于盘前正文与第一反应**
- **金十、TuShare、iFind 在当前阶段可作为日常高可信主链；若双源及以上一致且价格映射一致，可升为“已交叉验证”**
- 日常默认盘前流程**不强制官方验证**，先以高可信发现源 + 价格映射完成主链
- 财报 / 政策 / 监管 / 宏观硬数据 / `event_flash` / 研究卡正式回写，仍应补官方确认或人工确认
- Jin10 / TuShare 新闻聚合默认仍不直接等同于官方原文
- iFind / TuShare 结构化数据适合量化补充，不直接替代政策 / 财报 / 宏观原文

---

## 7. 盘前纳入规则

### 必须进盘前正文的事件
满足以下任一项：
1. 当前风险锚状态为 `critical`
2. 事件紧急度为 `S`
3. 明显改变 A/H 风险偏好或主线排序
4. 影响多个核心池标的或核心 ETF 表达层
5. 盘前若不写，会导致重点名单和盘中触发条件失真
6. Reuters / Bloomberg / Jin10 / TuShare 新闻已形成高可信交叉，且市场已出现明确价格映射

### 只进备查层，不进正文的事件
- 只影响单一小票、且不在核心池内
- 没有资产映射，只有话题热度
- 无法确认真伪、且没有第二来源交叉支持的单一传闻
- 与当前长期框架、当前风险锚都无明显关系

### 7.1 事件 → 行业 / 风格篮子判定规则
- 先按 `dedupe_key` / `risk_direction` 判断事件属于哪一类，不直接拿 headline 关键词硬映射行业
- 再按 `config/news_radar_event_basket_rules.csv` 判断：
  - **哪些篮子应受益**
  - **哪些篮子应承压**
  - **至少需要几个方向一致的篮子** 才能算价格映射成立
- 价格映射不是只看“有没有波动”，而是看**波动方向是否与事件一致**
- 例子：
  - 中东升级 / 霍尔木兹风险，默认看 `资源`、`防守风格` 受益，`高估值成长`、`港股成长`、`风险偏好` 承压
  - 中东缓和 / 谈判推进，默认看 `风险偏好`、`高估值成长`、`港股成长` 修复，`资源`、`防守风格` 相对降温
  - 美伊谈判推进，按 `risk_on` 观察；美伊谈判破裂 / 制裁升级，按 `risk_off` 观察；美伊谈判僵持，先保留为观察线索，不强行做方向性验证
  - IMF / 欧盟 / 发言人这类**后果评估 / 表态回应**，默认不进硬事件验证层，先留在观察层
  - 芯片扶持 / 指数纳入，默认看 `半导体`、`半导体设备`、`AI芯片/国产算力`、`存储芯片` 受益
  - 利率 / 美元上行，默认看 `高估值成长`、`港股成长`、`科技成长` 承压，`防守风格` 相对受益
- `calendar_preview` 这类日历/预告类内容单独作为观察线索处理，默认降权，不直接按“已发生事件”去做行业映射
- 默认先做到**行业 / 风格篮子层**，不要一上来就假装能精确到单票
- 若 headline 只有模糊热词、没有明确事件归属，则宁可保守判 `未验证`，不为了抬状态硬映射

---

## 8. 目录与文件规范

### 原始层
- `data/raw/news/YYYY-MM-DD/news_capture.jsonl`
- `data/raw/news/YYYY-MM-DD/official_links.md`
- `data/raw/news/YYYY-MM-DD/source_capture_checklist.md`

### 处理层
- `data/processed/news_radar/overnight_events_template.csv`
- `data/processed/news_radar/long_term_framework.csv`
- `data/processed/news_radar/current_risk_anchors.csv`
- `config/news_radar_event_basket_rules.csv`
- `data/processed/news_radar/YYYY-MM-DD/overnight_events.csv`
- `data/processed/news_radar/YYYY-MM-DD/overnight_events_scored.csv`
- `data/processed/news_radar/YYYY-MM-DD/price_mapping_members.csv`
- `data/processed/news_radar/YYYY-MM-DD/price_mapping_baskets.csv`
- `data/processed/news_radar/YYYY-MM-DD/current_risk_anchors_snapshot.csv`
- `data/processed/news_radar/YYYY-MM-DD/risk_radar_summary.md`

### 脚本入口
- `scripts/ingest/fetch_news_radar.py`
- `scripts/ingest/fetch_price_mapping.py`
- `scripts/scoring/score_news_events.py`

---

## 9. 首版执行顺序

1. 先维护 `long_term_framework.csv`
2. 再维护 `current_risk_anchors.csv`
3. 每个交易日前一晚运行 `fetch_news_radar.py`
4. 将隔夜新闻标准化到 `overnight_events.csv`
5. 运行 `fetch_price_mapping.py`，生成行业 / 风格 / ETF / 核心票篮子价格映射
6. 运行 `score_news_events.py` 得到排序结果（默认不读官方确认检查结果）
7. 只把最高优先级、最能改变 A/H 定价的事件写入正式盘前
8. 若涉及财报 / 政策 / 监管 / 宏观硬数据，或要升级为 `event_flash` / 正式研究卡回写，再按需运行官方确认步骤
9. 若单条事件足够重大，升级为 `event_flash`

---

## 10. 当前首版默认风险锚（V1）

当前先重点维护：
1. **地缘与能源**
2. **美国通胀与利率重定价**
3. **A 股科技成长主线内部强弱分化**
4. **创新药支付与政策落地**
5. **财报 / 一季报密集披露窗口**

后续不靠记忆维护，统一以 `current_risk_anchors.csv` 为准。
