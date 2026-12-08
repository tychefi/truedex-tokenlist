"""Validation shared by registry generation and release checks (stdlib only)."""
import re

SYMBOL = re.compile(r'[A-Z0-9]{2,12}\Z')
VERSION = re.compile(r'\d+\.\d+\.\d+\Z')


def validate_markets(data, tokens, release_version):
    if set(data) != {'version', 'releaseVersion', 'markets'} or type(data['version']) is not int or data['version'] != 1:
        raise ValueError('Invalid market catalog schema')
    if not VERSION.fullmatch(release_version) or data['releaseVersion'] != release_version:
        raise ValueError('Market catalog releaseVersion must match VERSION')
    if not isinstance(data['markets'], list) or not data['markets']:
        raise ValueError('Market list must not be empty')
    ids, pairs, orders = set(), set(), set()
    for row in data['markets']:
        if not isinstance(row, dict) or set(row) != {'id', 'base', 'quote', 'enabled', 'order'}:
            raise ValueError('Invalid market fields; trading/routing authority is not part of this catalog')
        base, quote = row['base'], row['quote']
        if not all(isinstance(s, str) and SYMBOL.fullmatch(s) for s in (base, quote)) or base == quote:
            raise ValueError('Invalid base/quote')
        if row['id'] != f'{base.lower()}.{quote.lower()}' or row['id'] in ids or (base, quote) in pairs:
            raise ValueError('Invalid or duplicate market ID')
        if type(row['enabled']) is not bool or type(row['order']) is not int or row['order'] < 0 or row['order'] in orders:
            raise ValueError('Invalid enabled/order or duplicate order')
        for symbol in (base, quote):
            profile = tokens.get(symbol)
            if not profile or profile.get('symbol') != symbol or profile.get('available') is not True:
                raise ValueError(f'Missing metadata: {symbol}')
            for locale in ('en', 'zh'):
                meta = profile.get(locale, {})
                if meta.get('symbol') != symbol or not isinstance(meta.get('description'), str) or not meta['description'].strip():
                    raise ValueError(f'Missing bilingual metadata: {symbol}/{locale}')
        ids.add(row['id']); pairs.add((base, quote)); orders.add(row['order'])
    return sorted(data['markets'], key=lambda row: (row['order'], row['id']))
