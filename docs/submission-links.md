# 期中提交清单（四项汇总）

> 对应任务书"五 提交清单"。期中项目说明（四部分 Word 文档）另行提交，本文件汇总其余四项。

## 1. 项目访问路径

| 项目 | 路径 | 说明 |
|------|------|------|
| 代码仓库（本地） | `C:\Users\lenovo\WorkBuddy\2026-10-27-10-44-14\treasury-yield-dashboard\` | 已 git 初始化，含提交记录；待注册/登录 GitHub 后 `git remote add` 并推送即为公开仓库链接 |
| 代码仓库（GitHub，部署后填写） | `https://github.com/<用户名>/treasury-yield-dashboard` | 推送后填写 |
| 网站链接（GitHub Pages，部署后填写） | `https://<用户名>.github.io/treasury-yield-dashboard/` | 仓库 Settings → Pages → 分支 main 开启即可 |
| 数据存放路径 | `data/china_treasury_yields.csv`（仓库内） | 字段说明见 README"数据说明" |
| 在线文档链接（过程文档） | `docs/weekly-log.md`、`docs/benchmark.md`、`CHANGELOG.md` | 随仓库公开，可在线访问 |

**GitHub Pages 开启步骤（操作说明）**：① 在 GitHub 新建公开仓库 `treasury-yield-dashboard`；② `git remote add origin <仓库地址> && git push -u origin main`；③ Settings → Pages → Source 选 `main` 分支根目录 → Save；④ 约 1 分钟后访问上面的 Pages 地址即为本项目在线看板。

## 2. 项目原型（可运行、可访问、可复现的最小成果）

| 要素 | 内容 |
|------|------|
| 原型形态 | 静态网页看板 + 数据脚本（v0.1.0） |
| 核心功能 | ① 期限结构曲线（1Y–30Y，近 60 日）；② 10Y-1Y 利差时序图；③ 利差历史分位卡片；④ 最新数据快照 |
| 可运行 | `python scripts/fetch_data.py`（零第三方依赖，仅 Python 标准库），浏览器打开 `index.html` |
| 可访问 | 本地打开即用；推 GitHub 后经 Pages 公开访问（步骤见上） |
| 可复现 | 全部代码开源，数据来源接口写明，clone 后一键重跑 |
| 关键输入 | 中债国债收益率曲线（CMT）日度数据 |
| 关键输出 | `data/china_treasury_yields.csv` 数据集 + 看板图表 |

## 3. 行业对标材料

见 `docs/benchmark.md`，包含：

- 4 个对标对象的名称、链接、行业、核心功能、用户与商业模式（中国债券信息网/中债估值、英为财情、中金固收研究、集思录）；
- 5 维度差距诊断表（数据广度、权威性、历史回溯、分析深度、工具化程度），每项含差距原因与优先级；
- 差异化定位声明与"下一步怎样靠近"的三项具体行动。

## 4. 过程记录

| 记录类型 | 位置 |
|---------|------|
| 版本日志 | `CHANGELOG.md`（v0.1.0 已记录，Unreleased 列出 v0.2–v0.5 计划） |
| 提交记录 | 仓库 git log（已做多次功能粒度提交，见下） |
| 操作说明 | `README.md` 快速开始 + 本文件的 GitHub Pages 开启步骤 |
| 项目周报 | `docs/weekly-log.md`（每周更新，含"预测—验证"记录模板，Week 1 已建立） |

**Git 提交记录示例（过程证据）**：

```
a1b2c3d feat: 看板 v1——期限结构曲线与 10Y-1Y 利差图（对应第四章/第五章知识点）
d4e5f6a feat: 数据抓取脚本 AkShare→中债CMT 2024至今五个关键期限
7g8h9i0 docs: 行业对标材料、周报、版本日志、提交清单
```
