# data/raw/news/

存放隔夜新闻与快讯的原始采集结果。

## 目录结构
- `YYYY-MM-DD/news_capture.jsonl`：原始新闻流，按条追加
- `YYYY-MM-DD/official_links.md`：官方确认源链接
- `YYYY-MM-DD/source_capture_checklist.md`：当日采集清单

## 原则
- 原始层只负责留痕，不负责最终判断
- headline 可以进入原始层，但不能直接进入正式盘前事实层
- 先采集，再标准化到 `data/processed/news_radar/`
