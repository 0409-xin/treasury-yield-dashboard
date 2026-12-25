# 中国国债收益率曲线看板（China Treasury Yield Curve Dashboard）

> 《金融市场与金融机构》（第十版）期中持续项目 · **v2.0.0 期末拟展示完整版**（2026-12-25）

把教材第四章「利率为什么会变动」、第五章「利率的风险结构与期限结构」的分析框架，做成一个每天可更新、可自己下结论的完整看板：期限结构曲线、多窗口利差分位数、历史回溯、宏观驱动分析、期限结构理论检验、十周滚动「预测—验证」与命中率报告。

**核心结论（截至 2026-12-24）**：10Y = 1.9480%，1Y = 1.1195%，10Y−1Y 利差 82.8bp，处于 2002 年以来 **20.8% 分位**（近 5 年 46.6%、近 1 年 14.1%）——曲线偏平坦；10Y 绝对水平处于历史 2.2% 分位。

## 在线访问

| 用途 | 地址 |
|---|---|
| 看板（数据页，七大模块） | `https://0409-xin.github.io/treasury-yield-dashboard/`（在线）；本地双击 `index.html` |
| 仓库 | `https://github.com/0409-xin/treasury-yield-dashboard`（公开，含完整提交历史） |
| 国债数据集 | `data/china_treasury_yields.csv`（6239 行） |
| 宏观数据集 | `data/macro.csv`（167 个月） |
| 预测命中率报告 | `docs/forecast-report.md`（由 `scripts/analysis.py` 自动生成） |
| 十周周记 / 过程证据 | `docs/weekly-log.md` / `evidence.html` / `docs/process-evidence.md` |

## 五个部分（各自独立成页）

| 导航 | 文件 | 内容 |
|---|---|---|
| 代码 | `code.html` | 仓库结构、运行命令、核心脚本片段、技术决策、提交记录 |
| README | `readme.html` | 项目简介、快速开始、数据字典、知识点依据、文档索引 |
| 数据 | `index.html` | **七大模块**：期限结构、多窗口分位、历史回溯、宏观驱动、理论检验、预测命中率、数据集概览 |
| 链接 | `links.html` | 访问路径、Pages 发布记录、4 个对标对象、差距诊断与弥补进度 |
| 嵌套包 | `package.html` | 五部分逐文件下载入口、分层目录结构、文件清单 |

## 快速开始（零第三方依赖，Python 3.8+）

```bash
python scripts/fetch_data.py     # 抓取并清洗国债收益率（东方财富 RPTA_WEB_TREASURYYIELD）
python scripts/fetch_macro.py    # 抓取月度宏观数据（国家统计局口径：CPI/PPI/PMI/GDP）
python scripts/analysis.py       # 重算分位数、历史阶段、宏观回归、理论检验、10 次预测与命中率报告
start index.html                 # Windows 打开看板；macOS 用 open index.html
```

脚本输出示例：

```
总记录 9417 行，共 19 页
已写入 china_treasury_yields.csv（6239 行）；最新日期 2026-12-24，10Y=1.948%，利差=82.8bp
RPT_ECONOMY_CPI: 227 条 -> CPI同比 / ... 已写入 macro.csv / macro.js，167 个月，2013-01 — 2026-11
```

## 数据说明

| 数据集 | 字段 | 单位 | 来源与区间 |
|---|---|---|---|
| 国债 | 日期、1Y / 2Y / 5Y / 10Y、10Y-1Y利差(bp) | % / bp | 东方财富 `RPTA_WEB_TREASURYYIELD`（中债 CMT 口径），2002-01-04 — 2026-12-24，6239 个有效交易日 |
| 宏观 | 月份、CPI同比、PPI同比、制造业PMI、GDP累计同比 | % / 指数 | 东方财富宏观数据中心（国家统计局口径），2013-01 — 2026-11，167 个月 |

- **清洗**：剔除 1Y/10Y 缺失行；利差在脚本内重算；保留 2002–2005 年极端值（含 39 个倒挂交易日），因其是真实市场状态。
- **边界**：日频收盘估值，非实时；仅 4 个期限；宏观为月度、仅作同期联动检验；仅用于学习研究，**不构成投资建议**；权威值以[中国债券信息网](https://yield.chinabond.com.cn)为准。

## 课程知识点依据

| 编号 | 教材位置 | 知识点 | 项目用法 |
|---|---|---|---|
| E1-1 | 第四章 第一节 | 资产需求理论 | 解释 10Y 日间变动（预期收益 → 需求曲线移动） |
| E1-2 | 第四章 第二节 | 债券供求与均衡利率 | 供给节奏与配置需求作利差解释；预测动量项 |
| E1-3 | 第四章 第三节 | 费雪效应 | 10Y 对 CPI 同比 OLS：β=0.3936，t=8.707 |
| E1-4 | 第四章 第四节 | 商业周期与利率 | 10Y 对制造业 PMI OLS：β=0.1695，t=4.204 |
| E1-5 | 第五章 第三节 | 期限结构三理论 | 预期理论 β=0.00813(t=4.67)；流动性溢价检验 t=179.31 |
| E1-6 | 第一章 1.5 节 | 数据实操（均值、标准差） | 手工 Excel 步骤自动化为日更脚本与分位数计算 |

## 期末三条实质进步标准对照

| 标准 | 证据 |
|---|---|
| 看板功能每两周可见新增或改进，版本日志可查 | `CHANGELOG.md` v1.0.0 → v1.1.0 → v1.2.0 → v2.0.0；`docs/weekly-log.md` 十周总览表 |
| ≥8 次有记录的「预测—验证」循环并解释偏差 | **10 次**循环，`docs/forecast-report.md` 自动生成；命中率 50.0%，诚实报告跑输「始终预测平」基准 70.0% 及三类偏差归因 |
| 至少两项关键差距实质弥补 | ① 历史回溯（任意区间 + 七阶段复盘）；② 宏观联动分析（CPI/PMI 双轴图 + OLS 检验） |

## 目录结构

```
treasury-yield-dashboard/
├── index.html / code.html / readme.html / links.html / package.html   五个独立页面
├── evidence.html                 过程证据页
├── assets/style.css              站点样式
├── scripts/
│   ├── fetch_data.py             国债抓取与清洗（零依赖）
│   ├── fetch_macro.py            宏观数据抓取（零依赖）
│   ├── analysis.py               期末分析引擎 + 命中率报告自动生成
│   └── publish.py                GitHub 发布辅助脚本
├── data/                         china_treasury_yields.csv、macro.csv、data.js、macro.js、analysis.js
├── docs/                         benchmark / weekly-log / forecast-report / process-evidence / submission-links
├── CHANGELOG.md                  版本日志（v0.1.0 → v2.0.0）
└── requirements.txt              依赖清单（无第三方依赖）
```

## 文档索引

- 行业对标与差距弥补：[`docs/benchmark.md`](docs/benchmark.md)
- 十周周记：[`docs/weekly-log.md`](docs/weekly-log.md)
- 预测—验证与命中率报告：[`docs/forecast-report.md`](docs/forecast-report.md)
- 过程证据：[`docs/process-evidence.md`](docs/process-evidence.md)
- 提交清单：[`docs/submission-links.md`](docs/submission-links.md)
- 版本日志：[`CHANGELOG.md`](CHANGELOG.md)

## 许可与免责

课程作业用途。数据版权归原始提供方；本项目仅做展示与学习，不构成投资建议，不对数据准确性作担保。
