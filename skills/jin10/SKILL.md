---
name: jin10
slug: jin10
description: 通过金十数据 MCP 接口获取实时快讯、文章、行情报价和财经日历。用于盘前/盘后快速获取市场动态、搜索特定主题快讯、查实时行情、跟踪本周经济数据发布。
author: investment-claw
version: 1.0.0
credentials:
  - name: mcporter + jin10 MCP server
    description: 通过 mcporter CLI 调用金十 MCP 服务，无需额外 token。
requirements:
  bins:
    - mcporter
  network_access: true
---

# jin10

通过 `mcporter` 调用金十数据 MCP 服务，获取实时财经快讯、深度文章、行情报价和财经日历。

## 何时使用

当用户需要以下内容时，优先使用本 skill：

- 获取**最新市场快讯**（实时滚动）
- **搜索特定关键词**的快讯或文章（如 "CPI"、"光模块"、"北向资金"）
- 查看**实时行情报价**（黄金、原油、外汇等）
- 查看**本周财经日历**（宏观经济数据发布时间表）
- 获取某篇金十**文章的完整内容**

## 工具清单

### 1. `list_flash` — 获取实时快讯流

```bash
mcporter call jin10.list_flash --output json
# 翻页：传入上次返回的 next_cursor
mcporter call jin10.list_flash cursor='<next_cursor>' --output json
```

- 每次返回 20 条快讯，按时间倒序
- 返回字段：`content`（正文）、`time`（时间）、`url`（链接）、`title`（可选，直播类有标题）
- `has_more: true` 表示还有更早的快讯可翻
- **用途：** 盘前/盘后快速浏览最新市场动态

### 2. `search_flash` — 按关键词搜索快讯

```bash
mcporter call jin10.search_flash keyword='CPI' --output json
```

- 最多返回 150 条，不支持翻页
- 关键词支持中文和英文
- **用途：** 搜索特定事件、标的、政策的所有相关快讯

### 3. `list_news` — 获取文章列表

```bash
mcporter call jin10.list_news --output json
# 翻页
mcporter call jin10.list_news cursor='<next_cursor>' --output json
```

- 每次返回 20 篇文章
- 返回字段：`id`、`title`、`introduction`（摘要）、`time`、`url`
- **用途：** 浏览金十深度分析文章列表

### 4. `get_news` — 获取文章详情

```bash
mcporter call 'jin10.get_news(id: "<id>")' --output json
```

- 需要先从 `list_news` 或 `search_news` 获取文章 ID
- 注意：id 必须作为**字符串**传入，使用函数调用语法 `jin10.get_news(id: "...")`
- 返回字段：`id`、`title`、`introduction`、`content`（完整正文，含 HTML 格式）、`time`、`url`
- **用途：** 获取某篇文章的完整内容用于深度分析

### 5. `search_news` — 按关键词搜索文章

```bash
mcporter call jin10.search_news keyword='光模块' --output json
# 翻页
mcporter call jin10.search_news keyword='光模块' cursor='<next_cursor>' --output json
```

- 支持 cursor 分页
- **用途：** 搜索特定主题的深度分析文章

### 6. `get_quote` — 获取实时行情报价

```bash
mcporter call jin10.get_quote code=XAUUSD --output json
mcporter call jin10.get_quote code=USOIL --output json
```

- 返回字段：`name`（品种名）、`open`、`close`、`high`、`low`、`ups_percent`、`ups_price`、`volume`、`time`
- 常用品种代码：
  - `XAUUSD` — 现货黄金
  - `XAGUSD` — 现货白银
  - `USOIL` — WTI原油
  - `UKOIL` — 布伦特原油
  - `USDJPY` — 美元/日元
  - `EURUSD` — 欧元/美元
  - `GBPUSD` — 英镑/美元
  - `US30` — 道琼斯指数
  - `NAS100` — 纳斯达克100指数
  - `SPX500` — 标普500指数
- 不支持 `USDCNY`（人民币汇率）
- **用途：** 盘前/盘中/盘后快速查看主要品种实时价格

### 7. `list_calendar` — 获取本周财经日历

```bash
mcporter call jin10.list_calendar --output json
```

- 返回当前自然周（周一到周日）的所有财经数据发布
- 返回字段：`title`（数据名称）、`pub_time`（发布时间）、`previous`（前值）、`consensus`（预期值）、`actual`（实际值，未公布为 null）、`star`（重要性 1-4）、`affect_txt`（利多/利空/未公布）
- **用途：** 盘前简报中标注今日重要经济数据、周报中汇总本周数据

## 调用模式

### 盘前简报

```bash
# 1. 今日财经日历重点
mcporter call jin10.list_calendar --output json | python3 -c "..."
# 筛选 star >= 3 的未公布数据

# 2. 隔夜快讯
mcporter call jin10.list_flash --output json

# 3. 主要品种报价
mcporter call jin10.get_quote code=XAUUSD --output json
mcporter call jin10.get_quote code=USOIL --output json
```

### 事件快评

```bash
# 搜索特定事件相关快讯
mcporter call jin10.search_flash keyword='CPI' --output json
mcporter call jin10.search_news keyword='通胀' --output json
# 获取相关文章详情
mcporter call 'jin10.get_news(id: "<id>")' --output json
```

### 盘后复盘

```bash
# 今日全部快讯（需翻页）
mcporter call jin10.list_flash --output json
# 按后续 cursor 继续翻页
```

## 注意事项

1. **数据层级：** 金十属于 Tier 2（已接入数据接口），快讯和文章为二手信息，引用时需标注来源。事实性结论仍需 Tier 1（官方一手来源）确认。
2. **频率控制：** MCP 调用有频率限制，避免短时间大量请求。翻页拉取快讯时隔 1-2 秒。
3. **快讯时效：** 快讯流按时间倒序，最新在前。拉取多页时注意时间范围。
4. **日历范围：** `list_calendar` 只返回当前自然周，跨周数据需要下周再查。
5. **行情品种：** 不支持所有品种，A 股个股行情用 TuShare，金十行情主要用于大宗商品和外汇。
6. **get_news 的 id 参数：** 必须用函数调用语法 `jin10.get_news(id: "...")`，不能直接传 `id=216071`（会被解析为整数报错）。
7. **search_flash 返回量大：** 最多 150 条，结果可能很长，建议用 python 过滤关键字段后再展示。

## 与 TuShare 的分工

| 场景 | 用金十 | 用 TuShare |
|------|--------|------------|
| 实时快讯/新闻 | ✅ | ❌ |
| A 股个股行情 | ❌ | ✅ |
| 大宗商品/外汇实时报价 | ✅ | 部分 |
| 财经日历 | ✅（本周） | 部分 |
| 财务数据/估值 | ❌ | ✅ |
| 板块/资金流 | ❌ | ✅ |
| 公告检索 | ❌ | ✅ |
| 深度文章分析 | ✅ | ❌ |
