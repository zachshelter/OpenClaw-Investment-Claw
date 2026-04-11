# leader_by_flow 升级说明（2026-04-11）

## 新口径
`leader_by_flow` 不再只看 smart stock 命中，而是改为 4 项组合打分：
1. iFind smart stock 主题命中
2. 当日成交额位居主题前列
3. 当日涨幅位居主题前列且为正
4. 原有结构流动性标签 leader_by_liquidity=Y

判定规则：总分 >= 2 记为 `leader_by_flow=Y`。

## 各主题结果
### AI算力
- 300308.SZ 中际旭创 | score=4 | flow=Y | smart=Y | amt=238.43亿 | chg=6.01%
- 300502.SZ 新易盛 | score=4 | flow=Y | smart=Y | amt=225.95亿 | chg=6.63%
- 300394.SZ 天孚通信 | score=3 | flow=Y | smart=Y | amt=172.00亿 | chg=3.46%
- 603986.SH 兆易创新 | score=1 | flow=N | smart=N | amt=140.80亿 | chg=5.83%
- 600487.SH 亨通光电 | score=1 | flow=N | smart=Y | amt=119.24亿 | chg=-5.98%
- 000988.SZ 华工科技 | score=1 | flow=N | smart=Y | amt=116.21亿 | chg=0.86%
- 002281.SZ 光迅科技 | score=1 | flow=N | smart=Y | amt=108.70亿 | chg=-0.25%
- 688256.SH 寒武纪 | score=1 | flow=N | smart=Y | amt=108.40亿 | chg=1.06%
- 601138.SH 工业富联 | score=1 | flow=N | smart=Y | amt=107.91亿 | chg=2.73%
- 601869.SH 长飞光纤 | score=1 | flow=N | smart=Y | amt=95.00亿 | chg=-3.50%
- 688041.SH 海光信息 | score=1 | flow=N | smart=Y | amt=68.73亿 | chg=2.12%
- 688008.SH 澜起科技 | score=0 | flow=N | smart=N | amt=57.81亿 | chg=3.13%
- 600406.SH 国电南瑞 | score=0 | flow=N | smart=N | amt=16.03亿 | chg=1.54%
- 000400.SZ 许继电气 | score=0 | flow=N | smart=N | amt=6.58亿 | chg=1.68%

### 创新药
- 603259.SH 药明康德 | score=4 | flow=Y | smart=Y | amt=34.50亿 | chg=0.13%
- 600276.SH 恒瑞医药 | score=4 | flow=Y | smart=Y | amt=33.72亿 | chg=0.18%
- 688331.SH 荣昌生物 | score=3 | flow=Y | smart=Y | amt=12.28亿 | chg=-1.68%
- 688235.SH 百济神州-U | score=2 | flow=Y | smart=Y | amt=6.02亿 | chg=0.64%
- 002422.SZ 科伦药业 | score=1 | flow=N | smart=Y | amt=8.60亿 | chg=-0.38%
- 688506.SH 百利天恒 | score=1 | flow=N | smart=Y | amt=6.84亿 | chg=-1.43%
- 688180.SH 君实生物-U | score=1 | flow=N | smart=Y | amt=6.53亿 | chg=-1.35%

### 半导体设备
- 300604.SZ 长川科技 | score=4 | flow=Y | smart=Y | amt=26.56亿 | chg=2.87%
- 002371.SZ 北方华创 | score=3 | flow=Y | smart=Y | amt=37.24亿 | chg=0.86%
- 688012.SH 中微公司 | score=3 | flow=Y | smart=Y | amt=30.25亿 | chg=0.84%
- 688072.SH 拓荆科技 | score=2 | flow=Y | smart=Y | amt=19.54亿 | chg=1.58%
- 688082.SH 盛美上海 | score=2 | flow=Y | smart=Y | amt=5.52亿 | chg=1.70%
- 688361.SH 中科飞测 | score=1 | flow=N | smart=Y | amt=8.76亿 | chg=-0.04%
- 688120.SH 华海清科 | score=1 | flow=N | smart=Y | amt=7.53亿 | chg=0.75%

### 商业航天
- 300342.SZ 天银机电 | score=4 | flow=Y | smart=Y | amt=34.35亿 | chg=3.90%
- 600118.SH 中国卫星 | score=3 | flow=Y | smart=Y | amt=22.20亿 | chg=-0.27%
- 600879.SH 航天电子 | score=2 | flow=Y | smart=Y | amt=21.57亿 | chg=-1.07%
- 601698.SH 中国卫通 | score=2 | flow=Y | smart=Y | amt=10.41亿 | chg=0.18%

### 机器人
- 300124.SZ 汇川技术 | score=3 | flow=Y | smart=N | amt=22.65亿 | chg=3.13%
- 601689.SH 拓普集团 | score=3 | flow=Y | smart=N | amt=21.26亿 | chg=3.55%
- 002050.SZ 三花智控 | score=2 | flow=Y | smart=N | amt=47.04亿 | chg=2.49%
- 002472.SZ 双环传动 | score=1 | flow=N | smart=N | amt=5.55亿 | chg=2.97%
- 688017.SH 绿的谐波 | score=0 | flow=N | smart=N | amt=10.32亿 | chg=2.37%
- 002747.SZ 埃斯顿 | score=0 | flow=N | smart=N | amt=2.52亿 | chg=2.15%

## 结论
这个版本比“只看 smart stock”更稳，但仍属于情绪/资金关注度近似口径，不替代正式资金流指标。