# 交易对版块分类

`ecosystems.json` 是审核后的版块目录与币种归属配置（包含主流及各生态）。前端发布时同步此文件，运行时不会根据行情来源、钱包网络或代币映射链推断分类。

每个版块包含稳定的 `id`、多语言 `name`、排序 `order`、布尔值 `enabled`，以及可选的 `icon`（前端本地 `/ecosystems/<id>.svg`）。`enabled: true` 上架分类入口，`false` 下架入口。下架不删除归属关系、不隐藏“全部版块”中的币种，也不暂停交易；重新上架保留原归属。

`tokens` 按币种符号维护 `ecosystems` 数组与 `tags` 数组，一个币种可属于多个生态。新增版块先注册目录，再标注经过审核的币种。未配置的币种仍出现在“全部版块”。不得仅因 BTC 在 Spark 流通就自动归为 Spark 原生币，也不得将所有 FullOn 映射资产归为 FullOn 原生资产。

目录包含主流、Spark、AMC、FullOn 四个入口；主流、Spark、FullOn 已启用，AMC 暂停显示（`enabled: false`），保留归属配置。已确认 FLON、SING 的 FullOn 生态归属，Spark 尚未审核币种，筛选为空。

前端同步：在 `truedex-webui` 运行 `node scripts/sync-ecosystems.mjs [ecosystems.json路径]`，默认读取相邻 `truedex.tokenlist/ecosystems.json`。同步后需要重新构建、发布前端。分类文件不存放资产合约、行情源或交易权限；这些配置独立管理。

「主流 / Mainstream」是人工维护的知名公链代币版块，当前包含 BTC、ETH、BNB、SOL、LTC、BCH、XRP、ADA、DOT、TRX、AVAX、FIL。它不表示单一生态，也不因代币在某条映射链上流通而推断归属。应用治理币及交易所平台币不自动归入。前端以「全部 / 自选」与「全部版块 / 主流 / 各生态」两个独立维度取交集，交易能力在币对行单独标注。
