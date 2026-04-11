
# OpenClaw 基础版金融投研团队 OS

本目录是为 A 股、港股、美股与 ETF 研究设计的基础版工作区草案。

主要文件：
- `OPERATING_SYSTEM.md`：完整方案（A–N），顶层总纲
- `PROJECT_STATE.md`：当前状态总记录、缺口、下一步与真相源索引
- `AGENTS.md`：角色、硬规则、输出规范、升级规则
- `TOOLS.md`：数据源、工具、脚本约定、输入输出路径
- `MEMORY.md`：长期偏好与边界
- `templates/`：日报、周报、事件、研究卡模板
- `skills/`：可复用研究流程
- `data/templates/`：CSV 模板
- `research/`：标的与专题档案
- `outputs/`：盘前、盘后、周报、事件输出归档路径

使用建议：
1. 先按 `AGENTS.md + TOOLS.md + MEMORY.md` 建立主工作区。
2. 用 `OPERATING_SYSTEM.md` 看顶层设计，用 `PROJECT_STATE.md` 看当前真实状态。
3. 先跑通盘前、盘后、事件快评与候选池维护。
4. 研究卡稳定后，再考虑把高负载角色拆成独立 agent。
