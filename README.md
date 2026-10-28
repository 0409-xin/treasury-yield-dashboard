# 中国国债收益率曲线看板（China Treasury Yield Curve Dashboard）

一个面向学生与初学者的中国国债收益率曲线可视化看板：展示 1Y/2Y/5Y/10Y/30Y 关键期限收益率、期限结构曲线与 10Y-1Y 利差（含历史分位数）。

## 在线访问

- 看板（GitHub Pages）：部署后填写 `https://<你的用户名>/treasury-yield-dashboard/`
- 数据文件：`data/china_treasury_yields.csv`

## 快速开始

```bash
pip install -r requirements.txt
python scripts/fetch_data.py   # 抓取最新数据，写入 data/
# 用浏览器打开 index.html，或：
#   python -m http.server 8000  →  http://localhost:8000
```

## 项目结构

```
treasury-yield-dashboard/
├── index.html                  # 看板（期限结构曲线 + 10Y-1Y 利差 + 分位数）
├── scripts/fetch_data.py       # 数据抓取脚本（AkShare → 中债收益率曲线）
├── data/china_treasury_yields.csv  # 日度收益率数据集
├── docs/
│   ├── benchmark.md            # 行业对标材料（对标链接 + 差距分析）
│   ├── weekly-log.md           # 项目周报（预测—验证记录）
│   └── submission-links.md     # 期中提交清单四项汇总
├── CHANGELOG.md                # 版本日志
└── README.md
```

## 数据说明

- 数据来源：中国债券信息网中债国债收益率曲线（CMT），经 AkShare `bond_china_yield` 接口获取。
- 字段：日期、1Y、2Y、5Y、10Y、30Y（单位 %）、10Y-1Y利差（单位 bp）。
- 更新频率：每日运行 `fetch_data.py` 追加最新数据。
- 使用边界：数据仅用于学习与研究，不构成投资建议；以中债官网为最终权威口径。

## 课程知识点依据

《金融市场与金融机构》（第十版）第四章（债券供求与利率决定、费雪效应）、第五章（利率的期限结构）、第一章 1.5 节（长短端利率数据实操）。
