# 交易对生态分类

`ecosystems.json` 是审核后的生态目录与币种归属配置。前端发布时同步此文件，运行时不会根据行情来源、钱包网络或代币映射链推断分类。

每个生态包含稳定的 `id`、多语言 `name`、排序 `order`、布尔值 `enabled`，以及可选的 `icon`（前端本地 `/ecosystems/<id>.svg`）。`enabled: true` 上架分类入口，`false` 下架入口。下架不删除归属关系、不隐藏“全部生态”中的币种，也不暂停交易；重新上架保留原归属。

`tokens` 按币种符号维护 `ecosystems` 数组与 `tags` 数组，一个币种可属于多个生态。新增生态先注册目录，再标注经过审核的币种。未配置的币种仍出现在“全部生态”。不得仅因 BTC 在 Spark 流通就自动归为 Spark 原生币，也不得将所有 FullOn 映射资产归为 FullOn 原生资产。

初始注册 Spark、AMC、FullOn 三个已启用入口；只确认 FLON 的 FullOn 原生归属。Spark、AMC 尚未审核币种，因此初始筛选为空；SING 等币种等待审核后补充。

前端同步：在 `truedex-webui` 运行 `node scripts/sync-ecosystems.mjs [ecosystems.json路径]`，默认读取相邻 `truedex.tokenlist/ecosystems.json`。同步后需要重新构建、发布前端。分类文件不存放资产合约、行情源或交易权限；这些配置独立管理。
