# universe_label_guide.md

## 用途

定义 `universe_master.csv` 中 4 个核心龙头标签，避免把“核心龙头”和“当前资金关注度龙头”混为一谈。

## 四个标签

### 1. `leader_by_market_cap`
含义：
- 在所属主题 / 子主题里，按市值处于前列

用途：
- 判断行业代表性
- 识别中军 / 核心资产

注意：
- 市值大不等于短期最强
- 适合作为“基本面锚”之一

---

### 2. `leader_by_liquidity`
含义：
- 在所属主题 / 子主题里，按成交额 / 流动性处于前列

用途：
- 判断是否具备持续跟踪与进出能力
- 过滤低流动性噪音标的

注意：
- 这是客观交易属性，不代表逻辑最强
- 对 L1 / L2 入池是硬约束之一

---

### 3. `leader_by_flow`
含义：
- 当前阶段更接近“资金关注度龙头”
- 当前口径为组合打分，不再只看 iFind smart stock

当前组合规则：
1. iFind smart stock 主题命中
2. 当日成交额位居主题前列
3. 当日涨幅位居主题前列且为正
4. `leader_by_liquidity=Y`

总分 ≥ 2，记为 `Y`

用途：
- 辅助识别短期市场共识与资金偏好
- 作为盘前 / 盘后关注顺序的加分项

注意：
- `leader_by_flow` 不是入池充分条件
- 不能替代流动性过滤
- 不能替代基本面与主观龙头判断
- 它会随市场变化，波动最大

---

### 4. `leader_by_subjective_list`
含义：
- 来自主观龙头名单
- 代表行业地位、竞争壁垒、产品能力、长期研究价值

用途：
- 形成研究锚点
- 防止候选池被短期情绪完全带偏

注意：
- 这是主观判断，需要定期复审
- 可以慢于价格和成交变化更新

## 四个标签的关系

### 最常见的 3 类标的

#### A. 核心中军 / 基本面龙头
常见特征：
- `leader_by_market_cap=Y`
- `leader_by_liquidity=Y`
- `leader_by_subjective_list=Y`
- `leader_by_flow` 可能是 Y，也可能不是

这类标的是研究宇宙的底座。

#### B. 短期资金关注度龙头
常见特征：
- `leader_by_flow=Y`
- 但不一定是市值龙头，也不一定在主观龙头名单里

这类标的适合做短期观察，但不能仅凭这一点进入高评级。

#### C. 低噪音长期锚点
常见特征：
- `leader_by_subjective_list=Y`
- `leader_by_market_cap` 或 `leader_by_liquidity` 至少有一个成立
- `leader_by_flow` 可能经常不是 Y

这类标的适合做中期研究卡和稳定跟踪。

## 与 `leader_2of3` 的关系

`leader_2of3` 当前只看：
1. `leader_by_market_cap`
2. `leader_by_liquidity`
3. `leader_by_subjective_list`

**不包含 `leader_by_flow`**。

原因：
- `leader_by_flow` 波动太大
- 更适合做加分项，而不是核心入池规则

## 实务解释

### 为什么某些大龙头 `leader_by_flow=N`
因为它可能：
- 今天并不是资金最集中的方向
- 涨幅不靠前
- iFind 关键词未命中

这不代表它不重要，只代表它**不是当前最强的资金焦点**。

### 为什么某些票 `leader_by_flow=Y` 但不是核心锚
因为它可能只是：
- 当前短期情绪集中
- 但行业地位、规模、长期研究价值不够强

所以它不能单靠 `leader_by_flow` 进入高优先级。

## 一句话原则

- `market_cap` 看地位
- `liquidity` 看可跟踪性
- `flow` 看短期资金偏好
- `subjective` 看长期研究锚

四者分开看，候选池才不会失真。
