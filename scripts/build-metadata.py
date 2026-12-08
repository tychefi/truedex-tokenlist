"""Build the runtime catalog from current-market bilingual source profiles."""
import json
from pathlib import Path
root = Path(__file__).resolve().parent.parent
symbols = 'SING FLON BTC ETH BNB LTC BCH XRP ADA DOT SOL TRX AVAX UNI FIL FTT USDT'.split()
fields = 'symbol name precision total_supply blockchain token_contract issue_date whitepaper description contacts'.split()
tokens = {}
for symbol in symbols:
    record = {'symbol': symbol, 'available': True}
    for locale, suffix in [('en', ''), ('zh', '.zh')]:
        data = json.loads((root / 'listed' / symbol.lower() / f'token.meta{suffix}.json').read_text())
        assert data['symbol'] == symbol and data['description'], (symbol, locale)
        record[locale] = {key: data[key] for key in fields if key in data}
    tokens[symbol] = record
catalog = {'repository': 'tychefi/truedex-tokenlist', 'releaseVersion': (root / 'VERSION').read_text().strip(), 'tokens': tokens}
(root / 'metadata.json').write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + '\n')
print(f'Built {len(tokens)} bilingual profiles for {catalog["releaseVersion"]}')
