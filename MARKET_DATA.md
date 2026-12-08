# Token metadata and market capitalization

`listed/*/token.meta*.json` contains identity and registry configuration, not live
market data. HuFu registry synchronization covers enabled mainnet fungible records
in FullOn mainnet `hufu.config::assettokens`, cross-checked against
`hufu.config::tokens` and the native token `stat` tables where available.
See `verification/2026-12-08-hufu-config/` for the read-only snapshot and coverage.

## Added fields

- `icon_uri`: registry icon URL. Existing checked-in logos are preserved.
- `asset_representations`: exact registry record IDs, chain labels/IDs, contracts,
  token IDs and decimals. A representation's decimals are specific to that chain.
  `chain_id` is the registry's native numeric network ID; it is not a FullOn chain
  checksum or a universally interchangeable EVM chain ID.
- `metadata_source`: registry contract, chain checksum, endpoint and read time.
  It covers registry-backed fields, not the existing editorial descriptions,
  issue dates or historical financial information.
- `market_data.coingecko_id`: only the reviewed underlying global asset IDs
  already specified by FullOn HuFu records (BTC, ETH, BNB, SOL, USDT and USDC).
  This is identity configuration; it does not mean a market-data feed is connected.
- `legacy_metadata.total_supply`: old undated supply strings, retained as history
  and excluded from the current supply field. They must not be used to calculate
  capitalization. The old BTC value of 21 million is a maximum, not circulating
  supply. The FullOn supply of a mapped BTC token is not global BTC circulation.

NFT registry records are not promoted to fungible token profiles. Unknown or
wrapper-only market identities stay unmapped: e.g. a BSC Binance-Peg DOT registry
ID must not silently become the global Polkadot market-cap identity. Missing
Chinese editorial copy is not invented. All new profiles have both locale files;
registry-provided copy is used only for its corresponding locale.

DOT's TrueDEX FullOn contract/precision is independently verified in the token
`stat` table as `flon.mtoken`, 8 decimals; HuFu's present DOT representation is BSC.
All ten FullOn-registry coverage gaps, including DOT, are recorded explicitly.

## Why TrueDEX currently shows no market cap

The current frontend reads `ReferenceMarket.marketCap` in `MarketSummary.tsx`.
The Go `referenceSpec` structure in `internal/dex/reference_catalog.go` has no
market-cap field. The live HuFu popular-market endpoint and TrueDEX reference
catalog do not supply it. Binance spot ticker streams provide exchange prices,
volume and changes, not global circulating supply or global capitalization.
Updating these static files alone therefore cannot populate the current UI.

## Recommended service integration (proposal, not implemented here)

1. Batch-read reviewed CoinGecko IDs with `/coins/markets?vs_currency=usd&ids=...`
   in the Go backend, with a configured API key and provider-specific rate limits.
   Use explicit IDs, not symbol-only matching. Cache in the existing shared market
   service (e.g. 5-minute refresh); retain provider update time, fetch time and
   stale/unknown state. Reconnects must reuse the shared cache.
2. Add `marketCapUSD`, `circulatingSupply`, `marketCapSource`, `marketCapAsOf` and
   freshness metadata to the backend reference snapshot and existing WebSocket
   `referenceMarkets` message. Preserve them when merging Binance ticker updates.
   The frontend subscribes to that stream; no additional browser polling.
3. Display a provider's USD capitalization as **USD**, not USDT. If a USDT-valued
   estimate is desired, define it explicitly as Binance USDT reference price ×
   verified global circulating supply, label it estimated, and carry both price
   and supply timestamps. Do not mix this with provider-reported USD market cap.
4. FLON/SING: FullSwap remains the price source. Circulating supply requires a
   documented treatment of locked, treasury and non-circulating balances. Chain
   `stat.supply` is issued supply, not automatically circulating supply. Until
   that policy is available, show unknown; optionally expose a separate,
   clearly-labelled issued-supply valuation. A pool's reserves or TVL are not
   global supply and must not be substituted for market cap.
5. Reject cross-asset identities, invalid or negative values and stale prices.
   Keep an unavailable cap as null/unknown instead of fabricating 0. On upstream
   failure preserve explicitly stale data and expose source/age in the UI.

Primary API references:
- https://docs.coingecko.com/reference/coins-markets
- https://github.com/binance/binance-spot-api-docs/blob/master/web-socket-streams.md

No backend/frontend code, live service configuration, on-chain state or deployment
is changed by this metadata update.
