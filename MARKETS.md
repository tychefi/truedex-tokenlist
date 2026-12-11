# 币对列表 / Market catalog

`markets.json` 是前端币对显示与排序的唯一配置来源。`listed/` 和 `metadata.json` 是币种资料；收录资料不自动上架币对。`ecosystems.json` 管理版块显示及币种归属；禁用版块不自动下架其币对。

## 格式

```json
{
  "version": 1,
  "releaseVersion": "1.0.11",
  "markets": [
    {"id": "btc.usdt", "base": "BTC", "quote": "USDT", "enabled": true, "order": 30}
  ]
}
```

- `version` 是数据结构版本；`releaseVersion` 必须与根目录 `VERSION` 相同。
- `id` 为小写 `base.quote`，与后端现有行情键 `t` 对接；禁止重复币对或 ID。
- `base` / `quote` 必须有双语资料。`enabled` 为布尔值；缺失、删除或 false 的币对不显示。
- `order` 是唯一非负整数，默认升序。用户主动选择涨跌幅或成交量排序时，只改变显示顺序，不改变候选集合。
- 不包含 `tradingEnabled`、资产路由、合约地址或行情源配置。实际可交易能力以经过验证的后端/合约结果为准，不能从 enabled 推断。

当前清单启用 16 个币对；其中保留原有 15 个币对顺序：SING、FLON、BTC、ETH、BNB、LTC、BCH、XRP、ADA、DOT、SOL、TRX、AVAX、UNI、FIL，报价币均为 USDT。AMAX/USDT 在 FIL 后以 order=155 加入，仅展示 Armonia 来源参考行情，不开放交易或跨链充值。ARB、CISUM、MUSE、NEAR、OP、USDC、WBNB 对 USDT 是禁用候选。FTT 不收录。

## 前端动态加载约定（需前端对话实施）

1. 首屏同步读取已校验的本地缓存，立即渲染旧版可用列表；后台异步检查公开 `VERSION`。版本未变则不重复下载清单。
2. 版本变化时，从不可变的同一标签读取 `markets.json`、`metadata.json`、`ecosystems.json`：
   `https://raw.githubusercontent.com/tychefi/truedex-tokenlist/refs/tags/v<VERSION>/<file>`。
   VERSION 入口为 `https://raw.githubusercontent.com/tychefi/truedex-tokenlist/refs/heads/main/VERSION`。
3. 校验 markets/metadata 的 releaseVersion 等于所请求版本，校验所有市场的 base/quote 双语资料，以及生态 ID 引用。三个文件全部验证成功后，整体替换内存及持久缓存，避免混合不同版本。ecosystems.version 是结构版本，不是发布版本；不可变标签保证它来自同一发布。
4. 缓存按仓库来源和格式版本隔离。合并并发刷新，设置超时；打开选择器、窗口重新获得焦点、页面重新可见时检查，选择器打开且页面可见期间每 60 秒检查。不要对 GitHub 高频轮询。
5. 网络、格式或存储错误不清空已有可用缓存。首次无缓存且请求失败时显示加载失败/重试，不回退到后端旧列表，也不回退到构建期列表。
6. 本地缓存可能在离线时保留已删除项目；这是缓存状态，不能宣称已经应用最新下架。成功刷新后必须去掉删除/禁用的币对。

## 合并后端行情

以 `markets.filter(enabled)` 为候选集合，按 `id` 匹配后端行情键 `t`；不得将后端额外返回的币对并入列表。只有显示清单属于 tokenlist：最新价、涨跌幅、成交量、时间戳及可交易能力继续来自后端订阅。

- tokenlist 启用但后端没有行情：保留该行，显示暂无行情，禁用交易；不得造价格或默认可交易。
- 后端返回 FTT 等未收录币对：忽略其列表入口，已有行情订阅不能让它重新出现。
- 搜索、自选、分类和交易入口都取当前 enabled 清单的交集。资料缺失不能用于绕过清单过滤。
- 分类通过 `ecosystems.tokens[base].ecosystems` 关联；仅展示 enabled 版块。当前仅主流、FullOn、Spark 启用。
- 本地收藏可保留已下架 ID，便于未来恢复，但不能显示为可选行。当前路由币对被下架时显示不可用状态并提供可用币对入口；不要悄悄切换用户已有的下单输入或自动提交。
- 合约和后端交易风控始终有效；前端 enabled 不是授权。历史成交记录不因币对下架而删除。

## 发布与验收

修改 `markets.json` 时同步提升 `VERSION`、markets.releaseVersion，并重新生成 metadata：

```sh
python3 scripts/build-metadata.py
python3 scripts/validate-catalog.py
python3 -m unittest discover -s scripts -p 'test_*.py'
```

VERSION、三个目录文件及对应标签必须同批发布。若 VERSION 先被看到、标签尚不可用，消费者保留缓存并允许重试。新版本有效后，后续上/下架不需要重建前端。

接入首次仍需前端改造部署。验收至少覆盖：冷缓存、暖缓存、版本不变、版本更新、无效响应、离线保留；后端仍返回 FTT 时不出现 FTT；禁用/删除项目从列表/搜索/自选消失；启用但无行情的项目显示暂无行情且不可交易。此仓库发布不表示这些消费者改造已经部署。

## AMAX/USDT 参考行情（1.0.12）

`amax.usdt`（AMAX / USDT，enabled=true，order=155）只表示行情入口。消费者应使用 **Source=Armonia**，不是 Binance。对接任务已核实的场所标识为 `exchangeId=888`、`symbol=888.AMAXUSDT`，价格步长为 `0.001`；这些行情路由仍由后端配置，本仓库不增加交易授权字段。参考入口：https://www.armonia.asia/exchange/AMAX/USDT 。

AMAX 为 AMC 原生资产，资料中的 `amax.token` 与 8 位精度描述该原生资产，不是 FullOn 映射资产配置，也不是价格小数位数。官方白皮书定义与原资料的精度 6 不一致，旧值保存在 legacy_metadata；本次未完成新的主网 stat 查询。

AMAX 归属 `amc`，该版块仍为 disabled，不加入主流、FullOn 或 Spark。因此 AMAX 可出现在“全部”列表，AMC 筛选入口保持隐藏。More info 可读取双语资料、官网、白皮书、X、Telegram 及 icon_uri。原 .png 后缀图标实际是 JPEG；保留原文件以兼容旧消费者，新增相同字节的 .jpg 并通过不可变标签提供正确扩展名的图标地址。
