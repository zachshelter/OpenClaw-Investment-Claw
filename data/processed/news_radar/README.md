# data/processed/news_radar/

存放新闻雷达的结构化结果与当前风险锚。

## 固定文件
- `long_term_framework.csv`：长期监控框架
- `current_risk_anchors.csv`：当前风险锚主表
- `overnight_events_template.csv`：隔夜事件标准化模板

## 按日输出
- `YYYY-MM-DD/overnight_events.csv`
- `YYYY-MM-DD/overnight_events_scored.csv`
- `YYYY-MM-DD/confirmation_queue.csv`
- `YYYY-MM-DD/current_risk_anchors_snapshot.csv`
- `YYYY-MM-DD/official_confirmation_checks.csv`
- `YYYY-MM-DD/risk_radar_summary.md`

## 原则
- 长期框架定范围
- 当前风险锚定优先级
- 临时事件锚定当天动作
- `confirmation_queue.csv` 只保留**待确认且仍需跟进**的事件，不再混入已 ready 事件
- 盘前正文优先吸收高优先级事件；若价格映射或确认尚未完成，必须在正文里显式标注“待确认 / 未验证”，不能写成既成事实
