import copy
import json
from pathlib import Path
import unittest
from catalog import validate_markets

ROOT = Path(__file__).resolve().parent.parent


class MarketCatalogTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((ROOT / 'markets.json').read_text())
        self.tokens = json.loads((ROOT / 'metadata.json').read_text())['tokens']
        self.version = (ROOT / 'VERSION').read_text().strip()

    def validate(self):
        return validate_markets(self.data, self.tokens, self.version)

    def test_current_listing_policy_and_candidate_separation(self):
        rows = self.validate()
        self.assertEqual([r['base'] for r in rows if r['enabled']], 'SING FLON BTC ETH BNB LTC BCH XRP ADA DOT SOL TRX AVAX UNI FIL'.split())
        self.assertEqual({r['base'] for r in rows if not r['enabled']}, {'ARB', 'CISUM', 'MUSE', 'NEAR', 'OP', 'USDC', 'WBNB'})
        self.assertNotIn('FTT', {r['base'] for r in rows})

    def test_duplicate_pair_rejected(self):
        self.data['markets'].append(copy.deepcopy(self.data['markets'][0]))
        with self.assertRaises(ValueError): self.validate()

    def test_release_mismatch_rejected(self):
        self.data['releaseVersion'] = '0.0.0'
        with self.assertRaises(ValueError): self.validate()

    def test_missing_quote_metadata_rejected(self):
        del self.tokens['USDT']
        with self.assertRaises(ValueError): self.validate()

    def test_missing_locale_rejected(self):
        del self.tokens['BTC']['zh']
        with self.assertRaises(ValueError): self.validate()

    def test_unsafe_symbol_and_mismatched_id_rejected(self):
        for key, value in [('base', '../BTC'), ('id', 'btc.other')]:
            with self.subTest(key=key):
                original = self.data['markets'][0][key]
                self.data['markets'][0][key] = value
                with self.assertRaises(ValueError): self.validate()
                self.data['markets'][0][key] = original

    def test_boolean_and_order_types_are_strict(self):
        for key, value in [('enabled', 'false'), ('enabled', 1), ('order', True), ('order', -1), ('order', 1.5), ('order', self.data['markets'][1]['order'])]:
            with self.subTest(key=key, value=value):
                original = self.data['markets'][0][key]
                self.data['markets'][0][key] = value
                with self.assertRaises(ValueError): self.validate()
                self.data['markets'][0][key] = original

    def test_display_config_cannot_add_trading_authority(self):
        self.data['markets'][0]['tradingEnabled'] = True
        with self.assertRaises(ValueError): self.validate()

    def test_empty_catalog_and_self_pair_rejected(self):
        original = copy.deepcopy(self.data)
        self.data['markets'] = []
        with self.assertRaises(ValueError): self.validate()
        self.data = original
        self.data['markets'][0]['quote'] = self.data['markets'][0]['base']
        with self.assertRaises(ValueError): self.validate()


if __name__ == '__main__':
    unittest.main()
