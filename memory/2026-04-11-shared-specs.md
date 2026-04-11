# Session: 2026-04-11 15:13:12 UTC

- **Session Key**: agent:investment-claw:telegram:direct:7536918787
- **Session ID**: e65dea66-6be9-49e0-8964-313e3f39ec38
- **Source**: telegram

## Conversation Summary

assistant: 我直接把“统一字段字典”抽成共享规范，再把 7 个 skill 都挂到这份规范上，避免后面又各写各的。
assistant: `rg` 这台环境没装，我顺手把这个也记成一条环境 gotcha，后面少踩一次。
assistant: 我再扫一遍旧口径词，重点看有没有还在漂的同义词。
assistant: 有个小误报，我把反引号里的文件名也扫进去了，我改成只检查 `references/` 和 `../_shared/` 这两类真实引用。
assistant: [[reply_to_current]] 做完了，这轮已经把 **7 个 skill 的输出字段口径抽成一份共享规范**，后面再改不需要 7 处一起改了。

## 这轮核心变化
### 新增共享规范
- `skills/_shared/common_research_conventions.md`

里面统一了这些口径：
- **个股核心池** vs **ETF watchlist**
- 个股动作：`观察 / 跟踪 / 重点关注`
- ETF `action`：`观察 / 重点观察`
- ETF `watch_group`：A=`重点观察`，B=`跟踪观察`，C=`储备观察`
- 评级：`R5 ~ R1`
- 时间维度：`1–5T / 2–4W / 1–3M / 3–6M`
- 证据标签：`已确认 / 已交叉验证 / 待确认 / 推断`
- 来源层级：`Tier 1 / Tier 2 / Tier 3`
- 龙头规则：`leader_2of3`、`leader_by_flow`、smart stock 的正式边界

### 7 个 skill 全部接上共享规范
我已经把这 7 个主文件都挂到了共享规范：
- `skills/research_card_update/SKILL.md`
- `skills/weekly_report/SKILL.md`
- `skills/industry_tracker/SKILL.md`
- `skills/evidence_hygiene/SKILL.md`
- `skills/premarket_brief/SKILL.md`
- `skills/postmarket_review/SKILL.md`
- `skills/event_flash/SKILL.md`

对应的 `references/*.md` 也都补了“遵循共享规范”的说明。

## 结果
现在这些 skill 在以下地方已经统一：
- 字段名字
- 时间维度写法
- 证据标签
- 个股 / ETF 的动作口径
- 变化类别命名
- 龙头与来源层级解释

## 额外顺手做的
我把一个环境小坑也记进 `.learnings/ERRORS.md` 了：
- 这台环境 **没装 `rg`**
- 后面做全文搜索时，优先用 `python3` / `grep`

## 已校验
- 7 个 `SKILL.md` 的共享引用都存在
- `references/` 和 `../_shared/` 路径都正常

如果你愿意，下一步我建议做最后一层：
**把这些 skill 对应的“输出模板文件”也建出来**，比如盘前、盘后、周报、事件快评的 skeleton，后面产出会更稳。
user: Conversation info (untrusted metadata):
```json
{
  "message_id": "442",
  "sender_id": "7536918787",
  "sender": "Zach H",
  "timestamp": "Sat 2026-04-11 23:08 GMT+8"
}
```

Sender (untrusted metadata):
```json
{
  "label": "Zach H (7536918787)",
  "id": "7536918787",
  "name": "Zach H"
}
```

rg 是什么用来做啥的
assistant: [[reply_to_current]] `rg` 是 **ripgrep**，一个很快的全文搜索命令。

你可以把它理解成更适合代码和文档目录的 `grep`，常用来做这几类事：

- **全项目搜关键词**
  - 例如找哪里写过 `leader_by_flow`
- **按文件类型搜**
  - 只搜 `.md`、`.py`、`.csv`
- **带行号看结果**
  - 方便直接定位到哪一行
- **配合正则批量查口径漂移**
  - 比如一次找 `1-5T` 和 `1–5T` 两种写法

### 例子
```bash
rg "leader_by_flow" skills/
```

```bash
rg -n "1–5T|2–4W|1–3M|3–6M" skills/
```

```bash
rg -n "待确认|推断|已交叉验证" .
```

### 为什么我刚才想用它
因为我要快速扫 7 个 skill 里有没有：
- 旧字段名
- 同义词漂移
- 不一致的时间维度写法

它做这种“全目录体检”很顺手。

### 和 `grep` 的区别
简单说：
- `grep` 更基础，系统几乎都有
- `rg` 更快、默认更适合代码目录、体验更好

如果你愿意，我可以顺手帮你看这台机器要不要装 `ripgrep`。
user: Conversation info (untrusted metadata):
```json
{
  "message_id": "444",
  "sender_id": "7536918787",
  "sender": "Zach H",
  "timestamp": "Sat 2026-04-11 23:08 GMT+8"
}
```

Sender (untrusted metadata):
```json
{
  "label": "Zach H (7536918787)",
  "id": "7536918787",
  "name": "Zach H"
}
```

要怎么安装呢
assistant: [[reply_to_current]] 你这台是 mac，最直接：

```bash
brew install ripgrep
```

装完验证一下：

```bash
rg --version
```

如果看到版本号就好了。

## 补充
### 如果还没装 Homebrew
先装 Homebrew：

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

然后再跑：

```bash
brew install ripgrep
```

### 常见用法
```bash
rg "leader_by_flow" skills/
rg -n "待确认|推断|已确认" .
```

如果你要，我也可以直接帮你装。
user: Conversation info (untrusted metadata):
```json
{
  "message_id": "446",
  "sender_id": "7536918787",
  "sender": "Zach H",
  "timestamp": "Sat 2026-04-11 23:09 GMT+8"
}
```

Sender (untrusted metadata):
```json
{
  "label": "Zach H (7536918787)",
  "id": "7536918787",
  "name": "Zach H"
}
```

帮我装吧
assistant: 我先直接装，顺手帮你验一下能不能用。
assistant: [[reply_to_current]] 装好了。

## 已完成
- `ripgrep` 已安装
- 当前版本：`15.1.0`

现在可以直接用：
```bash
rg "leader_by_flow" skills/
rg -n "待确认|推断|已确认" .
```

如果你愿意，我下一步可以顺手把几个你最常用的 `rg` 搜索命令整理成一小份速查表。
user: System (untrusted): [2026-04-11 23:10:30 GMT+8] Exec completed (gentle-b, code 0) :: 0: 14 files, 6.4MB ==> Running `brew cleanup ripgrep`... Disable this behaviour by setting `HOMEBREW_NO_INSTALL_CLEANUP=1`. Hide these hints with `HOMEBREW_NO_ENV_HINTS=1` (see `m…

Conversation info (untrusted metadata):
```json
{
  "message_id": "449",
  "sender_id": "7536918787",
  "sender": "Zach H",
  "timestamp": "Sat 2026-04-11 23:11 GMT+8"
}
```

Sender (untrusted metadata):
```json
{
  "label": "Zach H (7536918787)",
  "id": "7536918787",
  "name": "Zach H"
}
```

这个倒不用，不过你刚写进 learning里的可以改掉了
assistant: 我不删，改成“已解决”更稳，后面还能看见这个坑是怎么收掉的。
assistant: [[reply_to_current]] 改好了。

我把那条 learning 从 `pending` 改成 `resolved` 了，并补了：
- 这次其实是**先假设有 `rg`，后面已安装解决**
- `Reproducible` 改成了 `no`
- 加了 resolution，写明已经用 Homebrew 装好并验证

这样比直接删掉更干净，也更符合记录习惯。
