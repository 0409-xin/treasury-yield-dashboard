# 版本日志（CHANGELOG）

所有重要变更记录于此。格式参考 Keep a Changelog。

## [v0.1.0] - 2026-10-28

### Added
- 数据抓取脚本 `scripts/fetch_data.py`：零第三方依赖（仅标准库），直连东方财富公开接口（RPTA_WEB_TREASURYYIELD，中债 CMT 口径），覆盖 1990 年代至今 1Y/2Y/5Y/10Y 全部日度数据（9375 行），自动计算 10Y-1Y 利差（bp）；同步产出看板用 data.js
- 看板 v1 `index.html`：期限结构曲线图（近 60 日）、10Y-1Y 利差时序图、最新数据快照卡片（10Y 收益率、日变动、利差、历史分位数）
- 数据集 `data/china_treasury_yields.csv`（utf-8-sig，Excel 可直接打开）
- 行业对标材料 `docs/benchmark.md`
- 项目周报 `docs/weekly-log.md`（含预测—验证记录模板）
- 提交清单汇总 `docs/submission-links.md`（访问路径 / 原型说明 / 对标 / 过程记录四项）
- README 使用说明与数据字典

### Changed
- 技术选型变更：原计划 AkShare 因网络环境安装不稳定，改为标准库直连接口（依赖更少、可复现性更强）；30Y 期限列为 v0.2 接入计划

### 课程知识点依据
- 第四章：债券供求决定利率、费雪效应、商业周期与利率预测
- 第五章：期限结构三种理论（后续版本增加理论检验模块）
- 第一章 1.5 节：长短端利率数据获取与均值/标准差比较

## [v0.1.1] - 2026-10-28

### Added
- `docs/process-evidence.md`：过程证据说明（六类证据逐项对应任务书要求，含失败记录与可证伪声明）
- `evidence.html`：可在线访问的过程证据页（与 md 同源内容）

### Fixed
- 数据清洗：剔除 1990 年代 1Y/10Y 为空的记录，样本由 9375 条降为 6197 条有效交易日（2002-01-04 起），避免空值污染分位数计算；清洗前后利差分位均为 18.2%，结论未变

## [v0.1.2] - 2026-10-28

### Changed
- 看板升级为五标签页站点：代码 / README / 数据 / 链接 / 证据包（图表移入"数据"标签页，新增数据集统计概览与 CSV 下载）
- "链接"标签页内置 GitHub Pages 开启步骤与对标对象链接；"证据包"标签页为过程证据六类摘要

## [v0.1.3] - 2026-10-28

### Changed
- 站点拆分为**独立页面**，五个部分互不混排：`code.html`（代码）、`readme.html`（README）、`index.html`（数据看板）、`links.html`（链接）、`package.html`（嵌套包），共用 `assets/style.css` 与统一导航
- 新增**嵌套包**：`dist/treasury-yield-dashboard-v0.1.3.zip`，内部分层目录（01-代码 / 02-README / 03-数据 / 04-链接 / 05-嵌套包 / 06-页面 / docs），含 PACKAGE.md 与自动生成的文件清单.txt

### Removed
- 单页五标签结构（原 index.html 的 tab 切换）

## [v0.1.4] - 2026-10-28

### Changed
- **取消压缩包**：五个部分改为独立目录提交（01-代码 / 02-README / 03-数据 / 04-链接 / 05-嵌套包），每个目录内直接放原始文件（.py / .md / .csv / .html），并附 `使用说明.txt`、`字段说明.txt`
- 05-嵌套包 为分层目录（01-代码 / 02-README / 03-数据 / 04-链接 / 06-页面 / docs + PACKAGE.md），不再打包
- `package.html` 下载区改为逐文件直链；移除 `dist/*.zip` 与整包下载面板

### Removed
- `dist/` 下的所有 zip 产物（改用目录形式交付）

## [Unreleased] 计划中
- v0.2.0：利差历史分位数模块、GitHub Pages 部署
- v0.3.0：宏观指标联动图（CPI/社融/政策利率）
- v0.4.0：期限结构理论检验专题
- v0.5.0：简易预测模型与命中率统计
