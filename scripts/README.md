
# scripts/

本目录只放“建议实现”的脚本入口，不代表当前已经全部接通。

建议分层：
- `ingest/`：数据拉取与手工导入
- `scoring/`：可交易宇宙、候选池打分与重平衡
- `reports/`：盘前、盘后、周报、事件快评生成
- `qa/`：结构检查、证据检查、归档检查

## 当前已落地的新闻雷达骨架
- `scripts/ingest/fetch_news_radar.py`：初始化每日新闻雷达目录，拉取金十快讯 / 日历 / 关键报价 + TuShare `news` / `major_news`，并把命中事件标准化
- `scripts/ingest/fetch_price_mapping.py`：按 `config/news_radar_price_mapping.csv` 拉取我们关注行业与风格篮子的最新价格快照，生成行业价格映射成员表与篮子汇总表
- `config/news_radar_event_basket_rules.csv`：沉淀“事件 → 行业 / 风格篮子”的方向性判定规则，区分受益篮子与承压篮子
- `scripts/ingest/fetch_official_confirmations.py`：读取 `confirmation_queue.csv`，自动抓取官方确认源首页/入口页，并继续跟少量高分同站候选页，输出首版官方确认检查结果（按需使用，不是日常默认步骤）
- `scripts/scoring/score_news_events.py`：对标准化后的隔夜事件做首版优先级排序、去重，输出 `confirmation_queue.csv`，并补 `待确认 / 已交叉验证 / 已确认` 的首版状态机字段；当前已接入基于 Jin10 关键报价 + 行业 / 风格篮子方向一致性的价格映射校验。默认**不读取**官方确认检查结果；只有显式加 `--use-official-checks` 时才会把官方确认纳入状态提升
- `scripts/reports/generate_premarket_brief.py`：把 `overnight_events_scored.csv`、`confirmation_queue.csv`、候选池、ETF watchlist 和当前真相源文档合成为正式盘前正文

注意：当前仍是 **MVP**，已接通金十 + TuShare 新闻首版采集、跨资产价格映射、行业/风格价格映射，以及新闻雷达到盘前正文的首版联通；**日常默认链路不再强制官方验证**，而是以 Jin10 / TuShare / iFind 这类高可信源 + 价格映射为主。新增的方向性篮子判定会尽量避免把“有波动”误当成“事件映射成立”，也会减少把“71000美元”“黄金期”“指数纳入”这种文本噪音误判成宏观 / 避险 / 政策事件。当前又进一步补了两点：地缘事件开始区分“升级 / 缓和”，日历预告类内容单独标成 `calendar_preview` 并默认降权，不再和已发生事件混着打分。官方确认自动抓取能力仍保留，用于财报 / 政策 / 监管 / 宏观硬数据 / event_flash / 研究卡正式回写等需要更强确认的场景。