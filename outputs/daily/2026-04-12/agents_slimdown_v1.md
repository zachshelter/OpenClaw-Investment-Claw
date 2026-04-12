# AGENTS 瘦身重构｜2026-04-12｜V1

## 一句话结论
已将 `AGENTS.md` 从“半总纲”重构为**执行合同**，只保留：该做什么、必须做什么、先看什么内容、不能做什么，以及执行顺序与 QA gate。

## 本轮改动

### 从 AGENTS 中拿掉的内容
- 大段系统定位说明
- 详细团队角色长文
- 详细候选池机制与市场配额表
- 详细评级解释与长篇规则背景
- 复盘评分长表述

### AGENTS 现在保留的内容
- Session Startup
- 先看什么内容
- 红线
- 必须做的事
- 工作优先级
- 文档分工
- 结构性变更固定顺序
- 回写纪律
- QA Gate
- 升级机制
- 数据源降级
- 写作风格
- Heartbeat

## 文档分工进一步明确
- `OPERATING_SYSTEM.md`：总纲 / 制度设计
- `PROJECT_STATE.md`：当前状态 / 当前口径
- `AGENTS.md`：执行合同
- `config/universe_rules.md`：候选池与 ETF 细则

## 当前效果
- AGENTS 不再和总纲、当前状态文件重复抢角色
- 市场配额、候选池结构等细节以后优先去 `config/universe_rules.md` / `PROJECT_STATE.md` 改
- 执行层文件更短、更硬、更适合真正启动时快速读取
