# 更新日志

本文件记录 proxy-filter-rules 的重要变更，格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)。

## [未发布] - 2026-12-31

### 修复

- 新增的 `*.qx.list` 也会自动核对同名规则文件。校验器同时识别逗号两侧空白不同的重复项。

### 新增

- 增加完整双语目录与六组可重复生成的纯域名配对，修正 CDN 的 7 条策略缺失，校验空表、标志误作策略和同文件混用策略。

## [未发布] - 2026-08-30

### 新增
- 新增 `CHANGELOG.md` 与 `ROADMAP.md`。
- README 增加文档索引（含 MIGRATIONS.md 链接）。

### 说明
- 本次为文档整理，规则文件与校验脚本未改动。

## 历史概要

- 2026-08-05 `chore: validate proxy rule formats` — 通过校验脚本核对规则格式。
- 2026-07-28 `record quantumultX_filter migration` — 记录 Quantumult X 规则迁移，形成 7 组成对规则（Surge / QX 双格式）。
