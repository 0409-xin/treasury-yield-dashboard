# 期中提交清单（四项汇总）

> 对应任务书「五 提交清单」。期中项目说明（四部分 Word 文档）另行提交，本文件汇总其余四项。
> 版本 v2.0.0 · 2026-12-25

## 1. 项目访问路径（仓库链接、网站链接、数据存放路径）

| 类型 | 地址 | 状态 |
|---|---|---|
| 本地仓库 | `C:\Users\lenovo\WorkBuddy\2026-10-27-10-44-14\treasury-yield-dashboard` | ✅ 已就绪（git 已初始化，过程提交完整） |
| GitHub 仓库 | `https://github.com/0409-xin/treasury-yield-dashboard` | ✅ 已上线（公开仓库） |
| 网站链接（Pages） | `https://0409-xin.github.io/treasury-yield-dashboard/` | ✅ 已上线（main / root） |
| 本地看板 | 项目根目录 `index.html`，双击打开 | ✅ 已就绪 |
| 数据存放路径 | `data/china_treasury_yields.csv`（6239 行）、`data/macro.csv`（167 个月）、`data/data.js`、`data/macro.js`、`data/analysis.js` | ✅ 已就绪 |
| 在线文档 | 本仓库 `README.md` / `readme.html` / `docs/*.md` | ✅ 已就绪 |
| 过程证据页 | `evidence.html` | ✅ 已就绪 |

**实际发布记录（已完成）**

1. 通过 GitHub Desktop 登录授权创建公开仓库 `0409-xin/treasury-yield-dashboard`；
2. 配置 `origin` 并 `git push -u origin main`，保留全部过程提交；
3. 开启 Pages（Deploy from a branch → main / (root)），在线地址 `https://0409-xin.github.io/treasury-yield-dashboard/`。

## 2. 项目原型（可运行、可访问、可复现的最小成果）

**可运行**

```bash
python scripts/fetch_data.py     # 国债收益率（零依赖）
python scripts/fetch_macro.py    # 宏观月度数据（零依赖）
python scripts/analysis.py       # 分位/历史/宏观/理论/预测命中率报告
```

输出：`9417 条原始记录 → 6239 条有效样本；最新 2026-12-24，10Y=1.9480%，利差=82.8bp`

**可访问**：在线 `https://0409-xin.github.io/treasury-yield-dashboard/`（六个页面），或本地双击 `index.html`，无需服务器。

**可复现**：脚本 + 数据集 + 样式全部入库，clone 后无需任何配置即可重跑；`requirements.txt` 中无第三方依赖。

**期末完整版能力**：七大看板模块（期限结构 / 多窗口分位 / 历史回溯 / 宏观驱动 / 理论检验 / 预测命中率 / 数据集概览）；10 次滚动预测—验证自动生成报告；宏观 CPI/PPI/PMI/GDP 联动与 OLS 检验。

**能力边界**：4 个期限、日频、仅国债；宏观为月度同期联动；预测为教学用固定规则（命中率 50.0% 低于基准 70.0%）；无自动定时更新与 30Y 期限。

## 3. 行业对标材料（对标对象链接与差距分析）

| 对象 | 链接 |
|---|---|
| 中国债券信息网（中债估值） | https://yield.chinabond.com.cn |
| 英为财情 | https://cn.investing.com/rates-bonds/china-government-bonds |
| 中金固定收益研究 | https://www.cicc.com |
| 集思录 | https://www.jisilu.cn |

差距分析（六维：权威性 / 广度 / 深度 / 交互 / 过程透明 / 自动化）与差异化定位见 `docs/benchmark.md`；网页摘要见 `links.html` 第三、四节。

一句话结论：权威、广度、深度属资源差距不可追平；胜点在"五分钟看懂曲线"与"每一步可检验"。

## 4. 过程记录（版本日志、提交记录、操作说明、项目周报）

| 类型 | 文件 | 内容 |
|---|---|---|
| 版本日志 | `CHANGELOG.md` | v0.1.0 → v2.0.0 每次改动与动机 |
| 提交记录 | `git log --oneline`（完整提交历史），摘要见 `code.html` | 按功能粒度提交，说明写"改了什么" |
| 操作说明 | `README.md` / `readme.html` | 快速开始、数据字典、清洗规则、边界 |
| 项目周报 | `docs/weekly-log.md` | 十周周记 W1–W10、双周可见新增、期末三条标准逐条对照 |
| 预测报告 | `docs/forecast-report.md` | 10 次滚动预测—验证、命中率 50.0% vs 基准 70.0%、偏差归因（自动生成） |
| 过程证据 | `docs/process-evidence.md` / `evidence.html` | 六类证据 + 可证伪声明 |

## 5. 五项材料与目录对应

| 目录 | 对应提交要求 |
|---|---|
| `01-代码` | 项目原型（可运行、可复现） |
| `02-README` | 操作说明 |
| `03-数据` | 数据存放路径与字段说明 |
| `04-链接` | 项目访问路径 |
| `05-嵌套包` | 完整项目（含上述四项 + 页面 + 文档） |

## 6. 提交前自检

- [x] 三个脚本能跑通，输出与文档数值一致（6239 行、82.8bp、20.8% 分位；宏观 167 个月）
- [x] 六个页面均可打开、互相跳转正常
- [x] CHANGELOG 与 git 提交记录一致
- [x] 周记含 10 次有记录的「预测—验证」循环与逐次偏差归因
- [x] 两项关键差距（历史回溯、宏观联动）完成实质弥补
- [x] 对标材料含链接与差距诊断
- [x] GitHub 仓库链接（已上线）
- [x] Pages 网站链接（已上线）
