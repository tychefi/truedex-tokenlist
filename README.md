# TrueDEX Token Listing
Token Listing on TrueDEX

Current version: **1.0.11**. See [CHANGELOG.md](CHANGELOG.md) and [ecosystem configuration](ECOSYSTEMS.md).

在`TrueDEX`上币

# Mandatory Requirements to List Your Token
1. must get minimum 20 DID users from `TrueDEX DAO community` to vote for listing your token
2. must send `1000 TYCHE` to `amgenesisdao` account

# 上币必要条件
1. 必须获得至少20个TrueDEX DAO社区的DID用户投票通过上币
1. 必须向`amgenesisdao`这个账户打入1000个天赐币

# How to Get listed
1. Fork this project into your own GitHub repo and clone it locally;
2. Add your token project folder under "listed", E.g. `xyzt`;
3. Add copy files from `./listed/hstz` into `./listed/xyzt`;
4. Update file content accordingly inside your project folder;
5. Commit changes and push them to your GitHub remote repo;
6. Make a Pull Request (`PR`) to this project repo;
7. Wait for this project admin to review and approve your `PR`. If need be, make the necessary changes requested by `TrueDEX` project admin.
8. After review, add an explicit entry to `markets.json` to request market visibility on https://truedex.io. A metadata profile alone does not list a market or enable trading.
9. Additionally, the token project owner may be required to send `10K` tokens to `tyche.admin` for airdrops in `TycheFi Earn Pools`

# 如何上币
1. 分叉本项目到您自己的GitHub仓库里面，然后再从您的仓库克隆到本地;
2. 添加您自己的项目代币目录到"listed"目录下面，例: `xyzt` （必须用小写）;
3. 从`./listed/hstz`下面拷贝所有文件进入上面创建的项目代币目录（例: `./listed/xyzt`）;
4. 相应更新所有拷贝过来的文件内容;
5. 提交修改，并且推送到您自己的GitHub远端仓库;
6. 创建一个合并请求(`PR`) 将您的修改可以合并进入到本项目仓库;
7. 等待本项目仓库的管理员评审和批准您的合并请求 `PR`. 如果有必要，根据管理员的反馈做相应内容修改.
8. 资料审核合并后，仍须在 `markets.json` 中显式配置币对是否显示；收录资料不自动上架，也不自动开启交易。


## Example of Listed Tokens
* [TYCHE](listed/TYCHE/token.info.md) | [天赐财富通证](listed/tyche/token.info.zh.md)
* [HSTZ](listed/hstz/token.info.md) | [汇商通证](listed/hstz/token.info.zh.md)
* [AMMX](listed/ammx/token.info.md) | [AMMUP协议通证](listed/ammx/token.info.zh.md)
* [BTCC](listed/btcc/token.info.md) | [比特世纪通证](listed/btcc/token.info.zh.md)
* [ZHJJH](listed/zhjjh/token.info.md) | [中华数字资产基金会通证](listed/zhjjh/token.info.zh.md)
* [LGTZ](listed/lgtz/token.info.md) | [链改通证](listed/lgtz/token.info.zh.md)
* [MBST](listed/mbst/token.info.md) | [百事通证](listed/mbst/token.info.zh.md)
* [WMTZ](listed/wmtz/token.info.md) | [微苠通证](listed/wmtz/token.info.zh.md)

## Metadata registry and market capitalization

See [MARKET_DATA.md](MARKET_DATA.md) for the HuFu mainnet registry synchronization, cross-chain asset identities, supply caveats, and the proposed backend market-cap feed.

## Runtime metadata

`metadata.json` is the versioned aggregate of current-market and reviewed ecosystem-representative bilingual profiles. Regenerate it with `python3 scripts/build-metadata.py` after changing profiles and VERSION. Publish it together with VERSION and the matching `v<VERSION>` tag. Clients show validated local cache first and refresh asynchronously from the tagged aggregate after checking VERSION.

## Market listing authority

[`markets.json`](markets.json) defines reviewed market visibility and ordering. See [MARKETS.md](MARKETS.md) for runtime cache/version behavior, sector joins, backend market-data integration and migration acceptance. Profile collection, sector visibility and trading authorization are separate decisions.
