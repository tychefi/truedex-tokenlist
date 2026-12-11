"""Build runtime metadata for current markets and reviewed ecosystem representatives."""
import json
from pathlib import Path
root = Path(__file__).resolve().parent.parent
markets = json.loads((root / 'markets.json').read_text())
symbols = {symbol for row in markets['markets'] for symbol in (row['base'], row['quote'])}
symbols = sorted(symbols | set(json.loads((root / 'ecosystems.json').read_text())['tokens']))
fields = 'symbol name precision total_supply blockchain token_contract issue_date whitepaper description contacts icon_uri'.split()
tokens = {}
for symbol in symbols:
    record = {'symbol': symbol, 'available': True}
    for locale, suffix in [('en', ''), ('zh', '.zh')]:
        data = json.loads((root / 'listed' / symbol.lower() / f'token.meta{suffix}.json').read_text())
        assert data['symbol'] == symbol and data['description'], (symbol, locale)
        record[locale] = {key: data[key] for key in fields if key in data}
    tokens[symbol] = record
catalog = {'repository': 'tychefi/truedex-tokenlist', 'releaseVersion': (root / 'VERSION').read_text().strip(), 'tokens': tokens}
from catalog import validate_markets
validate_markets(markets, tokens, catalog['releaseVersion'])
(root / 'metadata.json').write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + '\n')
print(f'Built {len(tokens)} bilingual profiles for {catalog["releaseVersion"]}')
