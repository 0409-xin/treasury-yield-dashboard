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

## [Unreleased] 计划中
- v0.2.0：利差历史分位数模块、GitHub Pages 部署
- v0.3.0：宏观指标联动图（CPI/社融/政策利率）
- v0.4.0：期限结构理论检验专题
- v0.5.0：简易预测模型与命中率统计
