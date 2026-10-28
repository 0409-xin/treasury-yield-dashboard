# 中国国债收益率曲线看板（China Treasury Yield Curve Dashboard）

一个面向学生与初学者的中国国债收益率曲线可视化看板：展示 1Y/2Y/5Y/10Y/30Y 关键期限收益率、期限结构曲线与 10Y-1Y 利差（含历史分位数）。

## 在线访问

- 看板（GitHub Pages）：部署后填写 `https://<你的用户名>/treasury-yield-dashboard/`
- 数据文件：`data/china_treasury_yields.csv`

## 快速开始

```bash
python scripts/fetch_data.py   # 抓取最新数据（零依赖，仅标准库），写入 data/
# 用浏览器直接打开 index.html 即可（数据经 data.js 加载），或：
#   python -m http.server 8000  →  http://localhost:8000
```

## 项目结构

```
treasury-yield-dashboard/
├── index.html                  # 数据看板（期限结构曲线 + 利差 + 数据集概览）
├── code.html                   # 代码页：结构、核心脚本、Git 提交记录
├── readme.html                 # README 页
├── links.html                  # 链接页：访问路径 + 对标对象
├── package.html                # 嵌套包页（下载完整项目包）
├── assets/style.css            # 站点样式
├── dist/*.zip                  # 嵌套包（分层目录打包）
├── scripts/fetch_data.py       # 数据抓取脚本（AkShare → 中债收益率曲线）
├── data/china_treasury_yields.csv  # 日度收益率数据集
├── evidence.html               # 过程证据页（六类证据，可在线访问）
├── docs/
│   ├── benchmark.md            # 行业对标材料（对标链接 + 差距分析）
│   ├── weekly-log.md           # 项目周报（预测—验证记录）
│   ├── process-evidence.md     # 过程证据说明（六类证据）
│   └── submission-links.md     # 期中提交清单四项汇总
├── CHANGELOG.md                # 版本日志
└── README.md
```

## 数据说明

- 数据来源：东方财富公开数据接口（RPTA_WEB_TREASURYYIELD），字段口径为中债国债收益率曲线（CMT）；最终权威口径以中国债券信息网官网为准。
- 字段：日期、1Y、2Y、5Y、10Y（单位 %）、10Y-1Y利差（单位 bp）；历史覆盖 1990 年代至今全部日度数据（9300+ 行）。
- 技术说明：抓取脚本仅用 Python 标准库（urllib），零第三方依赖，clone 后无需安装任何包即可运行。30Y 期限数据源待接入（v0.2 计划）。
- 使用边界：数据仅用于学习与研究，不构成投资建议。

## 课程知识点依据

《金融市场与金融机构》（第十版）第四章（债券供求与利率决定、费雪效应）、第五章（利率的期限结构）、第一章 1.5 节（长短端利率数据实操）。
