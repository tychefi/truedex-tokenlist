# FullOn contract-field verification

On 2026-12-07 the FullOn mainnet chain ID and flon.mtoken currency-stat records were checked using read-only RPC. BTC, ETH, BNB and SOL exist with precision 8. Their English and Chinese token_contract and precision fields are synchronized to this verified representation. The native blockchain name and native total supply are reference metadata and are not changed to wrapped-token issuance figures.

Other legacy AMAX records were not automatically replaced because an equivalent flon.mtoken asset was not verified. This does not enable any additional trading pair. No token deployment, account, permission or balance was changed. Raw RPC observations are in fullon-contracts-20261207.json; missing/error entries are not proof of an asset on a different contract.
