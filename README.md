# Proxy Filter Rules

> Proxy routing rule sets for Surge and Quantumult X.

[![Validate rules](https://github.com/LceAn/proxy-filter-rules/actions/workflows/validate.yml/badge.svg)](https://github.com/LceAn/proxy-filter-rules/actions/workflows/validate.yml)
[![License: Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

English · [简体中文](README.zh-CN.md)

A collection of routing rule sets for Surge and Quantumult X, covering AI services, messaging and social apps, streaming, gaming, banks, e-commerce and developer platforms. The repository currently holds 65 `.list` files and 5 upstream `.conf` files. Each file targets a specific client and file format, so choose by client rather than assuming every file works everywhere.

The validator checks every new `*.qx.list` against its matching `*.list` automatically. It also checks that all thirteen expected pairs exist and detects duplicate records with different spacing around commas.

## Find a rule set

[Open the full catalog](CATALOG.md) for purpose, file format, active record count and policy label. The repository expects one policy per QX file. `no-resolve` is an optional flag in the fourth field on IP rules.

Run `python3 scripts/catalog.py` to check generated files. After editing one of the six domain-only sources, regenerate with `python3 scripts/catalog.py --write` and run `python3 scripts/validate_rules.py`. The generator stops if it encounters an unsupported type.

## Features

- **70 rule files, 18,483 active records** in `rules/`, checked by a bundled Python validator and unit tests.
- **Surge rule sets** for AI, social and messaging, streaming, gaming, finance, e-commerce and developer services.
- **Thirteen paired Surge / Quantumult X sets**; the validator confirms both formats describe the same rules after normalising rule-type aliases (`HOST`, `HOST-SUFFIX`, `HOST-KEYWORD` to their `DOMAIN*` equivalents).
- **Quantumult X ready**: every `.qx.list` file carries the policy field and can be referenced from `filter_remote`.
- **CDN direct rules** that keep image and media CDN domains out of the proxy, so images in WeChat, DingTalk and similar apps load without a proxy detour.
- **Attribution preserved**: upstream headers from `blackmatrix7/ios_rule_script` and Sukka's Ruleset (source, update time, license) are kept in the files.
- **Automated validation** on every push and pull request through GitHub Actions.

## Quick Start

There is nothing to install. Reference a raw file URL in your client configuration and replace `AI` / `WeChat` with policy names defined in your own client.

### Surge

Files without `.qx` in the name use the Surge rule-set format:

```ini
[Rule]
RULE-SET,https://raw.githubusercontent.com/LceAn/proxy-filter-rules/main/rules/AI.list,AI
RULE-SET,https://raw.githubusercontent.com/LceAn/proxy-filter-rules/main/rules/WeChat.list,WeChat
```

### Quantumult X

Files ending in `.qx.list` include a policy field and can be used as Quantumult X remote rules:

```ini
[filter_remote]
https://raw.githubusercontent.com/LceAn/proxy-filter-rules/main/rules/AI.qx.list, tag=AI, enabled=true
https://raw.githubusercontent.com/LceAn/proxy-filter-rules/main/rules/WeChat.qx.list, tag=WeChat, enabled=true
```

## Usage

### Rule categories

The `.list` files in `rules/` cover, among others:

- **AI**: `AI.list`, `Claude.list`, `Gemini.list`, `OpenAI.list`
- **Messaging and social**: `WeChat.list`, `TencentQQ.list`, `DingTalk.list`, `Telegram.list`, `Weibo.list`, `XiaoHongShu.list`, `DouYin.list`, `BaiDuTieBa.list`, `Zhihu.list`, `DouBan.list`, `Twitter.list`, `Facebook.list`, `Instagram.list`
- **Streaming and music**: `BiliBili.list`, `iQIYI.list`, `Youku.list`, `TencentVideo.list`, `Netflix.list`, `Disney.list`, `YouTube.list`, `Spotify.list`, `NetEaseMusic.list`, `Himalaya.list`
- **Gaming**: `Steam.list`, `Epic.list`, `PlayStation.list`, `Nintendo.list`, `Xbox.list`
- **Finance and shopping**: `AliPay.list`, `ChinaBank.list`, `UnionPay.list`, `PayPal.list`, `Taobao.list`, `JingDong.list`, `Pinduoduo.list`
- **Developer and cloud**: `GitHub.list`, `GitLab.list`, `Docker.list`, `Python.list`, `Microsoft.list`, `Apple.list`, `Google.list`
- **General and utility**: `China.list`, `115.list`, `Mail.list`, `Kingsoft.list`, `CDN_Direct.list`, `Work_local_filter.list`

Five upstream `.conf` files from Sukka's Ruleset are also kept: `global.conf`, `download.conf`, `reject.conf`, `speedtest.conf` and `telegram.conf`.

### Paired Surge / Quantumult X sets

These thirteen rule sets exist in both formats:

| Rule set | Surge | Quantumult X |
| --- | --- | --- |
| AI | `AI.list` | `AI.qx.list` |
| CDN direct | `CDN_Direct.list` | `CDN_Direct.qx.list` |
| China banks | `ChinaBank.list` | `ChinaBank.qx.list` |
| Taobao | `Taobao.list` | `Taobao.qx.list` |
| Alipay | `AliPay.list` | `AliPay.qx.list` |
| Claude | `Claude.list` | `Claude.qx.list` |
| Gemini | `Gemini.list` | `Gemini.qx.list` |
| JD.com | `JingDong.list` | `JingDong.qx.list` |
| Pinduoduo | `Pinduoduo.list` | `Pinduoduo.qx.list` |
| UnionPay | `UnionPay.list` | `UnionPay.qx.list` |
| Tencent QQ | `TencentQQ.list` | `TencentQQ.qx.list` |
| WeChat | `WeChat.list` | `WeChat.qx.list` |
| Work local | `Work_local_filter.list` | `Work_local_filter.qx.list` |

The remaining `.list` files are mainly in Surge format or kept in their upstream format. Other clients may accept only some of the rule types used here; full compatibility with Clash, Loon or Shadowrocket is not promised. Use `.qx.list` files with Quantumult X.

### File formats

| Suffix | Format | Example lines |
| --- | --- | --- |
| `.list` | Surge rule set: type, value, optional `no-resolve` flag on IP rules | `DOMAIN-SUFFIX,atom.io`; `IP-CIDR,139.178.128.0/18,no-resolve` |
| `.qx.list` | Quantumult X rule with policy field: type, value, policy, optional `no-resolve` flag on IP rules | `HOST-SUFFIX,001dl.cn,TencentQQ` |
| `.conf` | Upstream Sukka's Ruleset files kept as published: standard rules, or bare domain entries in `speedtest.conf` | `DOMAIN-SUFFIX,wikisource.org`; `warp.cronon.net` |

Rule types accepted by the validator: `DOMAIN`, `DOMAIN-SUFFIX`, `DOMAIN-KEYWORD`, `DOMAIN-WILDCARD`, `HOST`, `HOST-SUFFIX`, `HOST-KEYWORD`, `IP-CIDR`, `IP-CIDR6`, `IP6-CIDR`, `IP-ASN`, `PROCESS-NAME`, `USER-AGENT`, `URL-REGEX` and `OR`.

## Validation

Run before committing:

```bash
python3 scripts/validate_rules.py
python3 -m unittest discover -s tests -v
```

The validator checks UTF-8 decoding and NUL bytes, empty fields and values, unknown rule types, field counts for each format (Surge vs. Quantumult X, and the position of the `no-resolve` flag), domain syntax, CIDR version (IPv4 vs. IPv6) and ASN values, duplicate active lines within a file, and semantic parity of the thirteen paired sets after alias normalisation. On the current tree it reports `validated 70 files and 18483 active records`; the unit tests cover the validator itself.

GitHub Actions (`.github/workflows/validate.yml`) runs the same unit tests and validation with Python 3.12 on every push and pull request.

## Sources and Maintenance

- `.list` files whose header names `blackmatrix7/ios_rule_script` (57 headers including six local derivatives) come from that upstream project. The other `.list` files are maintained in this repository; eight of them (`CDN_Direct`, `ChinaBank`, `Taobao`, `TencentQQ` and their `.qx` versions) credit `LceAn` as author in the header.
- `rules/*.conf` come from Sukka's Ruleset. Their headers keep the source, update time and the AGPL-3.0 notice; `speedtest.conf` also records a local change (a duplicate entry removed on 2026-08-05).
- Self-maintained rules and upstream data can change as service domains change. When updating, keep the source headers and run the validator.
- `Work_local_filter` is specific to a work environment. Review the domains and IP ranges before reusing it publicly.
- The old repository `quantumultX_filter` has been absorbed into this repository; commit and SHA-256 evidence is recorded in [MIGRATIONS.md](MIGRATIONS.md). This migration does not mean two repositories are still maintained in parallel.

## Project Structure

```text
rules/                          Rule files: 65 .list (Surge / Quantumult X pairs) and 5 upstream .conf
scripts/validate_rules.py       Rule syntax and pair-parity validator
tests/test_validate_rules.py    Unit tests for the validator
.github/workflows/validate.yml  CI: unit tests and repository validation
MIGRATIONS.md                   Migration record for quantumultX_filter
CHANGELOG.md                    Changelog
ROADMAP.md                      Planned work
```

## Documentation

- [CHANGELOG.md](CHANGELOG.md): notable changes.
- [ROADMAP.md](ROADMAP.md): planned work.
- [MIGRATIONS.md](MIGRATIONS.md): migration record for the old `quantumultX_filter` repository.

## License

The repository's own content is licensed under the [Apache License 2.0](LICENSE). Third-party rules with their own source or license headers remain subject to those terms, in particular the AGPL-3.0 notice in `rules/*.conf`; the root license does not override or replace those upstream terms.
