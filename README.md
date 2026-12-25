# 中国国债收益率曲线看板（China Treasury Yield Curve Dashboard）

> 《金融市场与金融机构》（第十版）期中持续项目 · v1.0.0（2026-10-28）

把教材第四章「利率为什么会变动」、第五章「利率的风险结构与期限结构」的分析框架，做成一个每天可更新、可自己下结论的看板：展示 1Y/2Y/5Y/10Y 国债收益率、期限结构曲线、10Y−1Y 利差及其历史分位数。

**核心结论（截至 2026-10-27）**：10Y = 2.0406%，1Y = 1.2403%，10Y−1Y 利差 80.0bp，处于 2002 年以来 **18.2% 分位**——曲线偏平坦；10Y 绝对水平处于历史 2.9% 分位。

## 在线访问

| 用途 | 地址 |
|---|---|
| 看板（数据页） | `https://0409-xin.github.io/treasury-yield-dashboard/`（在线）；本地双击 `index.html` |
| 仓库 | `https://github.com/0409-xin/treasury-yield-dashboard`（公开，含完整提交历史） |
| 数据集 | `data/china_treasury_yields.csv` |
| 过程证据 | `evidence.html` / `docs/process-evidence.md` |

## 五个部分（各自独立成页）

| 导航 | 文件 | 内容 |
|---|---|---|
| 代码 | `code.html` | 仓库结构、运行命令、核心脚本片段、技术决策、提交记录 |
| README | `readme.html` | 项目简介、快速开始、数据字典、知识点依据、文档索引 |
| 数据 | `index.html` | 快照卡片、期限结构曲线、利差走势、数据集概览、CSV 下载 |
| 链接 | `links.html` | 访问路径、GitHub Pages 发布步骤、4 个对标对象、差距诊断 |
| 嵌套包 | `package.html` | 五部分逐文件下载入口、分层目录结构、文件清单 |

## 快速开始

```bash
# 1. 抓取并清洗数据（Python 3.8+，无需 pip install）
python scripts/fetch_data.py

# 2. 打开看板
start index.html        # Windows；macOS 用 open index.html

# 3. 可选：本地起服务
python -m http.server 8000   →   http://localhost:8000
```

脚本输出示例：

```
总记录 9375 行，共 19 页
已写入 china_treasury_yields.csv（6197 行）；最新日期 2026-10-27，10Y=2.0406%，利差=80.0bp
```

## 数据说明

| 字段 | 含义 | 单位 |
|---|---|---|
| 日期 | 交易日 YYYY-MM-DD | — |
| 1Y / 2Y / 5Y / 10Y | 对应期限国债到期收益率（中债 CMT 口径） | % |
| 10Y-1Y利差(bp) | (10Y − 1Y) × 100，曲线形态代理 | bp |

- **来源**：东方财富公开接口 `RPTA_WEB_TREASURYYIELD`，字段口径为中债国债收益率曲线（CMT）。
- **样本**：2002-01-04 — 2026-10-27，6197 个有效交易日（原始 9375 条中剔除 1Y/10Y 缺失行）。
- **清洗**：利差在脚本内重算，不沿用接口字段；保留 2002–2005 年极端值（含 39 个倒挂交易日），因其是真实市场状态。
- **更新**：每日运行 `fetch_data.py` 覆盖写入。
- **边界**：日频收盘估值，非实时；仅 4 个期限；仅用于学习研究，**不构成投资建议**；权威值以[中国债券信息网](https://yield.chinabond.com.cn)为准。

## 课程知识点依据

| 编号 | 教材位置 | 知识点 | 项目用法 |
|---|---|---|---|
| E1-1 | 第四章 第一节 | 资产需求理论 | 解释 10Y 日间变动（预期收益 → 需求曲线移动） |
| E1-2 | 第四章 第二节 | 债券供求与均衡利率 | 供给节奏与配置需求作为利差解释变量 |
| E1-3 | 第四章 第三节 | 费雪效应 | v0.3 引入 CPI 同比，检验长端通胀预期 |
| E1-4 | 第五章 第三节 | 期限结构三理论 | 10Y−1Y 作形态代理，检验平坦化含义 |
| E1-5 | 第一章 1.5 节 | 数据实操（均值、标准差） | 手工 Excel 步骤自动化为日更脚本 |

## 目录结构

```
treasury-yield-dashboard/
├── index.html / code.html / readme.html / links.html / package.html   五个独立页面
├── evidence.html                 过程证据页
├── assets/style.css              站点样式
├── scripts/fetch_data.py         抓取与清洗脚本（零第三方依赖）
├── data/                         china_treasury_yields.csv、data.js
├── docs/                         benchmark / weekly-log / process-evidence / submission-links
├── CHANGELOG.md                  版本日志
└── requirements.txt              依赖清单（无第三方依赖）
```

## 文档索引

- 行业对标：[`docs/benchmark.md`](docs/benchmark.md)
- 项目周报（预测—验证）：[`docs/weekly-log.md`](docs/weekly-log.md)
- 过程证据：[`docs/process-evidence.md`](docs/process-evidence.md)
- 提交清单：[`docs/submission-links.md`](docs/submission-links.md)
- 版本日志：[`CHANGELOG.md`](CHANGELOG.md)

## 许可与免责

课程作业用途。数据版权归原始提供方；本项目仅做展示与学习，不构成投资建议，不对数据准确性作担保。
