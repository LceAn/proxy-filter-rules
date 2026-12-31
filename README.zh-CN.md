# Proxy Filter Rules

> 面向 Surge 和 Quantumult X 的分流规则集合。

[![Validate rules](https://github.com/LceAn/proxy-filter-rules/actions/workflows/validate.yml/badge.svg)](https://github.com/LceAn/proxy-filter-rules/actions/workflows/validate.yml)
[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

[English](README.md) · 简体中文

面向 Surge 和 Quantumult X 的分流规则集合，覆盖 AI 服务、即时通讯与社交、流媒体、游戏、银行、电商和开发者平台。仓库目前包含 65 个 `.list` 文件和 5 个上游 `.conf` 文件。每个文件面向特定的客户端和文件格式，使用前请按客户端和格式选择，不要假定所有文件可跨客户端直接使用。

新增 `*.qx.list` 会自动与同名 `*.list` 比对。十三组仍须齐全。校验器检查重复行时忽略逗号两侧的空白。

## 查找规则集

[完整规则目录](CATALOG.md)列明用途、格式、有效记录数和策略名。仓库内的每个 QX 文件采用同一策略。IP 规则中的 `no-resolve` 是可选的第四个字段。

`python3 scripts/catalog.py` 检查生成物是否最新。六组纯域名规则从源文件派生，修改源文件后运行 `python3 scripts/catalog.py --write` 和 `python3 scripts/validate_rules.py`。遇到不支持的规则类型时生成器会停止。

## 功能特性

- **70 个规则文件、18,483 条有效记录**，全部位于 `rules/`，由内置的 Python 校验脚本和单元测试检查。
- **Surge 规则集**：覆盖 AI、社交与通讯、流媒体、游戏、金融、电商和开发者服务。
- **十三组成对的 Surge / Quantumult X 规则**：校验器在归一化规则类型别名（`HOST`、`HOST-SUFFIX`、`HOST-KEYWORD` 归一为对应的 `DOMAIN*` 类型）后，确认两种格式描述的是同一组规则。
- **可直接用于 Quantumult X**：每个 `.qx.list` 文件都带策略字段，可在 `filter_remote` 中引用。
- **CDN 直连规则**：让图片和媒体 CDN 域名不走代理，微信、钉钉等应用里的图片加载不再绕路。
- **保留来源声明**：来自 `blackmatrix7/ios_rule_script` 和 Sukka's Ruleset 的文件头（来源、更新时间、许可证）原样保留。
- **自动校验**：每次 push 和 pull request 都由 GitHub Actions 运行校验。

## 快速开始

无需安装任何东西。在客户端配置里引用规则文件的 raw 地址即可，并把示例中的 `AI` / `WeChat` 换成你自己客户端里定义的策略名。

### Surge

文件名不带 `.qx` 的规则使用 Surge 规则集格式：

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/LceAn/proxy-filter-rules/main/rules/AI.list,AI
RULE-SET,https://raw.githubusercontent.com/LceAn/proxy-filter-rules/main/rules/WeChat.list,WeChat
```

### Quantumult X

以 `.qx.list` 结尾的文件包含策略字段，可作为 Quantumult X 远程规则引用：

```ini
[filter_remote]
https://raw.githubusercontent.com/LceAn/proxy-filter-rules/main/rules/AI.qx.list, tag=AI, enabled=true
https://raw.githubusercontent.com/LceAn/proxy-filter-rules/main/rules/WeChat.qx.list, tag=WeChat, enabled=true
```

## 使用

### 规则分类

`rules/` 下的 `.list` 文件主要包括（不完全列举）：

- **AI**：`AI.list`、`Claude.list`、`Gemini.list`、`OpenAI.list`
- **通讯与社交**：`WeChat.list`、`TencentQQ.list`、`DingTalk.list`、`Telegram.list`、`Weibo.list`、`XiaoHongShu.list`、`DouYin.list`、`BaiDuTieBa.list`、`Zhihu.list`、`DouBan.list`、`Twitter.list`、`Facebook.list`、`Instagram.list`
- **流媒体与音乐**：`BiliBili.list`、`iQIYI.list`、`Youku.list`、`TencentVideo.list`、`Netflix.list`、`Disney.list`、`YouTube.list`、`Spotify.list`、`NetEaseMusic.list`、`Himalaya.list`
- **游戏**：`Steam.list`、`Epic.list`、`PlayStation.list`、`Nintendo.list`、`Xbox.list`
- **金融与购物**：`AliPay.list`、`ChinaBank.list`、`UnionPay.list`、`PayPal.list`、`Taobao.list`、`JingDong.list`、`Pinduoduo.list`
- **开发者与云服务**：`GitHub.list`、`GitLab.list`、`Docker.list`、`Python.list`、`Microsoft.list`、`Apple.list`、`Google.list`
- **通用与工具**：`China.list`、`115.list`、`Mail.list`、`Kingsoft.list`、`CDN_Direct.list`、`Work_local_filter.list`

此外还保留了 5 个来自 Sukka's Ruleset 的上游 `.conf` 文件：`global.conf`、`download.conf`、`reject.conf`、`speedtest.conf` 和 `telegram.conf`。

### 成对的 Surge / Quantumult X 规则

以下十三组规则同时提供两种格式：

| 规则 | Surge | Quantumult X |
| --- | --- | --- |
| AI | `AI.list` | `AI.qx.list` |
| CDN 直连 | `CDN_Direct.list` | `CDN_Direct.qx.list` |
| 中国银行 | `ChinaBank.list` | `ChinaBank.qx.list` |
| 淘宝 | `Taobao.list` | `Taobao.qx.list` |
| 支付宝 | `AliPay.list` | `AliPay.qx.list` |
| Claude | `Claude.list` | `Claude.qx.list` |
| Gemini | `Gemini.list` | `Gemini.qx.list` |
| 京东 | `JingDong.list` | `JingDong.qx.list` |
| 拼多多 | `Pinduoduo.list` | `Pinduoduo.qx.list` |
| 银联 | `UnionPay.list` | `UnionPay.qx.list` |
| 腾讯 QQ | `TencentQQ.list` | `TencentQQ.qx.list` |
| 微信 | `WeChat.list` | `WeChat.qx.list` |
| 工作环境专用 | `Work_local_filter.list` | `Work_local_filter.qx.list` |

其余 `.list` 文件主要是 Surge 格式或保留的上游格式。其他客户端可能只兼容其中一部分规则类型；本仓库不承诺 Clash、Loon 或 Shadowrocket 的完整兼容性。`.qx.list` 文件请与 Quantumult X 搭配使用。

### 文件格式

| 后缀 | 格式 | 示例行 |
| --- | --- | --- |
| `.list` | Surge 规则集：类型、值，IP 规则可带 `no-resolve` 标志 | `DOMAIN-SUFFIX,atom.io`；`IP-CIDR,139.178.128.0/18,no-resolve` |
| `.qx.list` | Quantumult X 规则：类型、值、策略，IP 规则可带 `no-resolve` 标志 | `HOST-SUFFIX,001dl.cn,TencentQQ` |
| `.conf` | 按原样保留的上游 Sukka's Ruleset 文件：标准规则，或 `speedtest.conf` 中的裸域名条目 | `DOMAIN-SUFFIX,wikisource.org`；`warp.cronon.net` |

校验器支持的规则类型：`DOMAIN`、`DOMAIN-SUFFIX`、`DOMAIN-KEYWORD`、`DOMAIN-WILDCARD`、`HOST`、`HOST-SUFFIX`、`HOST-KEYWORD`、`IP-CIDR`、`IP-CIDR6`、`IP6-CIDR`、`IP-ASN`、`PROCESS-NAME`、`USER-AGENT`、`URL-REGEX` 和 `OR`。

## 校验

提交前运行：

```bash
python3 scripts/validate_rules.py
python3 -m unittest discover -s tests -v
```

校验器检查 UTF-8 解码与 NUL 字节、空字段与空值、未知规则类型、各格式的字段数量（Surge 与 Quantumult X 各不相同，以及 `no-resolve` 标志的位置）、域名语法、CIDR 版本（IPv4 与 IPv6）和 ASN 取值、同文件内的重复有效行，以及十三组成对规则在别名归一化后的语义一致性。在当前仓库上输出为 `validated 70 files and 18483 active records`；单元测试覆盖校验器自身。

GitHub Actions（`.github/workflows/validate.yml`）在每次 push 和 pull request 时用 Python 3.12 运行同样的单元测试与校验。

## 来源与维护

- 文件头标注 `blackmatrix7/ios_rule_script` 的 `.list` 文件（共 57 个，包含 6 个本地生成的衍生文件）来自对应上游项目。其余 `.list` 文件由本仓库维护，其中 8 个（`CDN_Direct`、`ChinaBank`、`Taobao`、`TencentQQ` 及其 `.qx` 版本）在文件头中标注作者为 `LceAn`。
- `rules/*.conf` 来自 Sukka's Ruleset，文件头保留来源、更新时间及 AGPL-3.0 声明；`speedtest.conf` 另记录了一处本地修改（2026-08-05 移除重复条目）。
- 自维护规则与上游数据可能随服务域名变化；更新时应保留来源说明并通过校验器。
- `Work_local_filter` 是工作环境专用规则，公开复用前请先确认其中的域名和网段适用于自己的环境。
- 旧仓库 `quantumultX_filter` 的内容已经迁入本仓库，提交和 SHA-256 证据见 [MIGRATIONS.md](MIGRATIONS.md)。该迁移关系不表示两个仓库仍在并行维护。

## 项目结构

```text
rules/                          规则文件：65 个 .list（Surge / Quantumult X 成对）和 5 个上游 .conf
scripts/validate_rules.py       规则语法与成对一致性校验器
tests/test_validate_rules.py    校验器的单元测试
.github/workflows/validate.yml  CI：单元测试与仓库校验
MIGRATIONS.md                   quantumultX_filter 的迁移记录
CHANGELOG.md                    更新日志
ROADMAP.md                      未来更新计划
```

## 文档

- [CHANGELOG.md](CHANGELOG.md)：重要变更记录。
- [ROADMAP.md](ROADMAP.md)：未来更新计划。
- [MIGRATIONS.md](MIGRATIONS.md)：旧仓库 `quantumultX_filter` 的迁移记录。

## 许可证

仓库自有内容使用 [Apache License 2.0](LICENSE)。带独立来源或许可证头的第三方规则继续受各自声明约束，尤其是 `rules/*.conf` 中标注的 AGPL-3.0；根许可证不会覆盖或替代这些上游条款。
