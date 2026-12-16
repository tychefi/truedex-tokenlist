# Changelog

## 1.0.13 — 2026-12-16

- Identify the Armonia centralized exchange as the reference data source for AMAX/USDT in English and Chinese. Remove the trading and deposit disclaimer from both descriptions.
- Keep market definitions, asset precision, logos and network permissions unchanged.

## 1.0.12 — 2026-12-11

- Add enabled AMAX/USDT reference market (amax.usdt), with Armonia venue provenance; trading and cross-chain deposits remain outside this display catalog.
- Refresh AMAX bilingual metadata, official project/social links and logo; correct native AMC precision to 8 from official documentation and isolate old undated financial fields.
- Classify AMAX under the existing disabled AMC sector; preserve all other market definitions, sector flags and memberships.
- Include optional registry icon_uri values in generated runtime profiles.

## 1.0.11 — 2026-12-08

- Add an authoritative display-market catalog with explicit IDs, base/quote, enabled flags and ordering.
- Enable the 15 reviewed existing pairs; keep seven metadata-only candidate pairs disabled. FTT is absent.
- Generate profile coverage from the market catalog and sector membership instead of a hardcoded base list.
- Add strict cross-file validation and consumer integration guidance for cache-first asynchronous loading.
- Trading authorization and price data remain backend-owned. Frontend/backend adoption and deployment are separate.

## 1.0.10 — 2026-12-08

- Remove FTT English/Chinese profiles and exclude FTT from the generated runtime metadata catalog.
- Preserve historical verification records. Sector visibility and other token profiles are unchanged.

## 1.0.9 — 2026-12-08

- Enable only Mainstream, FullOn and Spark sectors; disable all other sector entries.
- Preserve sector definitions, ordering, token memberships and metadata.

## 1.0.8 — 2026-12-08

- Add FullOn X account @fullonlabs as provided by the project owner.
- Add reviewed project, issuer or foundation X links for ADA, ARB, LTC, OP, UNI, USDC, USDT and XRP.
- Correct BNB social link from Binance exchange to BNB Chain.
- Synchronize both locales and the runtime metadata aggregate, with source records for each account.

## 1.0.7 — 2026-12-08

- Cover all 12 live HuFu network groups with explicitly reviewed representative assets and mainnet group provenance.
- Add Bitcoin, Ethereum, TRON, BNB Chain, Solana, Base, Avalanche, NEAR, Optimism and Arbitrum sectors; preserve FullOn/Spark order and disabled AMC.
- Add bilingual OP/ARB profiles and correct the distinction between native NEAR and its historical Armonia profile.
- Include CISUM, MUSE, WBNB, NEAR, OP and ARB in runtime metadata; preserve existing current-market coverage.
- Keep governance tokens, gas assets, settlement assets and multi-chain stablecoins distinct. No trading or on-chain configuration is changed.

## 1.0.6 — 2026-12-08

- Expand SING Global and FullOn bilingual introductions with official websites and the FullOn whitepaper.
- Publish a release-versioned metadata aggregate for asynchronous runtime loading and persistent client caching.

## 1.0.5 — 2026-12-08

- Add English and Chinese profiles for LTC, BCH, XRP, ADA, TRX, UNI and FTT using primary-source descriptions.
- Complete bilingual metadata coverage for all 16 current TrueDEX base assets and USDT.
- Verify FullOn mapped-token contracts and precision for the seven new assets, AVAX and FIL using fresh stat-table evidence.
- Move historical AVAX/FIL supply strings to legacy metadata; no circulating supply or live market cap is inferred.

## 1.0.4 — 2026-12-08

- Shorten English sector names to Spark and FullOn.
- Preserve Chinese names, ordering, memberships and enabled flags.

## 1.0.3 — 2026-12-08

- Swap FullOn and Spark ecosystem positions: enabled sectors now appear as Mainstream, FullOn, Spark.
- Preserve all memberships and enabled flags.

## 1.0.2 — 2026-12-08

- Synchronize bilingual metadata for 16 assets and 25 network representations from the FullOn HuFu registry snapshot.
- Add 10 token profiles, registry icons, source provenance and verified FullOn contract precision metadata.
- Preserve historical supply values under legacy metadata and document their limitations for market-cap calculations.
- Record six reviewed CoinGecko identity mappings; live market data remains unconnected.
- Include registry verification evidence and market-data integration guidance.
- Keep ecosystem classifications unchanged. This data-only release does not deploy frontend, backend or contracts.

## 1.0.1 — 2026-12-08

- Classify SING into FullOn.
- Add the reviewed Mainstream sector and its selected token memberships.
- Disable the AMC entry while preserving its catalog definition.
- Keep asset contract metadata and trading permissions unchanged.

## 1.0.0 — 2026-12-07

First versioned TrueDEX tokenlist release.

- Include the existing reviewed FullOn asset contract and precision metadata.
- Add a version 1 ecosystem catalog with Spark, AMC and FullOn sections.
- Use explicit `enabled` flags to list/delist ecosystem sections without deleting token memberships or changing trading permissions.
- Support localized names, ordering, optional local icons, multiple ecosystem memberships and token tags.
- Initially classify FLON as native to FullOn. Spark and AMC memberships remain unassigned pending review.
- Document the frontend snapshot synchronization and release process in ECOSYSTEMS.md.

This is a data-only release. It does not deploy frontend, backend or contracts and does not enable production market making.
