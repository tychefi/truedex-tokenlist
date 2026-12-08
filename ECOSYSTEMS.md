# 交易对版块分类

`ecosystems.json` 是审核后的版块目录与币种归属配置（包含主流及各生态）。前端运行时从 GitHub 读取此文件，并以 VERSION 判断已加载配置是否失效；不会根据行情来源、钱包网络或代币映射链推断分类。

每个版块包含稳定的 `id`、多语言 `name`、排序 `order`、布尔值 `enabled`，以及可选的 `icon`（前端本地 `/ecosystems/<id>.svg`）。`enabled: true` 上架分类入口，`false` 下架入口。下架不删除归属关系、不隐藏“全部版块”中的币种，也不暂停交易；重新上架保留原归属。

`tokens` 按币种符号维护 `ecosystems` 数组与 `tags` 数组，一个币种可属于多个生态。新增版块先注册目录，再标注经过审核的币种。未配置的币种仍出现在“全部版块”。不得仅因 BTC 在 Spark 流通就自动归为 Spark 原生币，也不得将所有 FullOn 映射资产归为 FullOn 原生资产。

目录保留主流、12 个已核验 HuFu 网络组及 AMC 定义。目前仅主流、FullOn、Spark 启用；其余入口均暂停显示（`enabled: false`），保留币种归属。FullOn 包含 FLON、SING、CISUM，Spark 明确将 BTC 收录为结算代表资产，非 Spark 新发行代币。其余版块及代表币见下方 1.0.7 说明。

运行时读取：选择器打开时检查 VERSION；保持打开且页面可见时每 60 秒检查一次，窗口重新获得焦点时也检查。版本未变化时复用内存中的已校验配置；版本变化时下载配置并再次核对 VERSION。每次发布分类变更都必须升级 VERSION。加载失败时保留已加载版本并显示重试提示；首次加载失败不使用构建时旧分类。分类文件不存放资产合约、行情源或交易权限；这些配置独立管理。

`node scripts/sync-ecosystems.mjs [ecosystems.json路径]` 仍可同步发布归档用的静态快照，但不再作为运行时兜底。运行时版块更新不需要重新构建前端；版块图标仍须预先部署为允许的本地资源。

「主流 / Mainstream」是人工维护的知名公链代币版块，当前包含 BTC、ETH、BNB、SOL、LTC、BCH、XRP、ADA、DOT、TRX、AVAX、FIL。它不表示单一生态，也不因代币在某条映射链上流通而推断归属。应用治理币及交易所平台币不自动归入。前端以「全部 / 自选」与「全部版块 / 主流 / 各生态」两个独立维度取交集，交易能力在币对行单独标注。

## HuFu network-group representatives (1.0.7)

The catalog now covers all 12 current mainnet groups in `hufu.config::netgroups`. `source_group_id` links each sector to its reviewed group; the verification directory records actual enabled mainnet network IDs and selected representatives. Multiple RPC entries and testnets do not create duplicate sectors. AMC remains disabled. FullOn and Spark retain their positions.

Membership now explicitly includes reviewed representative roles, not only native issuance: BTC is Spark settlement money; ETH is gas on Base, Optimism and Arbitrum; OP/ARB are governance assets; USDC represents issuer-supported multi-chain stablecoin deployments. This is not a claim that those assets originate on every associated chain. MUSE membership in BNB/Solana follows actual HuFu mainnet representation rows. No unknown Spark token or fictional Base native token is invented.

Native NEAR uses 24 decimals, stored in `native_asset.decimals`; historical Armonia contract/precision/supply are isolated under `legacy_metadata` and excluded from runtime fields. The primary `precision` field remains unset rather than mixing a mapped asset precision with native precision.

The additional profiles and sectors do not add frontend market rows. Market discovery and trading availability remain owned by the backend catalog.

## 币对显示清单

币对列表、搜索及自选的候选集合由 [`markets.json`](markets.json) 中的 enabled 项决定，版块按 base 币种关联本文件的归属。收录资料或增加归属不自动上架；禁用版块不下架币对。详见 [MARKETS.md](MARKETS.md)。
