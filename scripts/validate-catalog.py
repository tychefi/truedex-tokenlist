"""Verify a publishable, mutually consistent tokenlist release."""
import json
from pathlib import Path
from catalog import validate_markets

root = Path(__file__).resolve().parent.parent
read = lambda name: json.loads((root / name).read_text())
release = (root / 'VERSION').read_text().strip()
markets, metadata, sectors = [read(name) for name in ('markets.json', 'metadata.json', 'ecosystems.json')]
if metadata.get('repository') != 'tychefi/truedex-tokenlist' or metadata.get('releaseVersion') != release:
    raise ValueError('Metadata version/source mismatch')
rows = validate_markets(markets, metadata['tokens'], release)
ids = set()
for sector in sectors['ecosystems']:
    if sector['id'] in ids or type(sector['enabled']) is not bool:
        raise ValueError('Duplicate sector or invalid enabled flag')
    ids.add(sector['id'])
for symbol, membership in sectors['tokens'].items():
    if symbol not in metadata['tokens'] or not set(membership['ecosystems']) <= ids:
        raise ValueError('Unknown sector/profile reference: ' + symbol)
# Detect stale generated content, not just a matching release number.
fields = 'symbol name precision total_supply blockchain token_contract issue_date whitepaper description contacts icon_uri'.split()
expected = {symbol for row in rows for symbol in (row['base'], row['quote'])} | set(sectors['tokens'])
if set(metadata['tokens']) != expected:
    raise ValueError('Generated profile set differs from market/sector references')
for symbol, record in metadata['tokens'].items():
    for locale, suffix in [('en', ''), ('zh', '.zh')]:
        source = read(f'listed/{symbol.lower()}/token.meta{suffix}.json')
        projection = {key: source[key] for key in fields if key in source}
        if record[locale] != projection:
            raise ValueError(f'Stale generated profile: {symbol}/{locale}')
print(json.dumps({'releaseVersion': release, 'markets': len(rows), 'enabledMarkets': sum(row['enabled'] for row in rows), 'profiles': len(metadata['tokens']), 'enabledSectors': [s['id'] for s in sorted(sectors['ecosystems'], key=lambda s: s['order']) if s['enabled']], 'passed': True}))
