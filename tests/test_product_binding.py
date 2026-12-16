# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'services'))
from dsh.product_binding import rebind_product

OLD = '/old app/adapters/dsh-product/index.mjs'
NEW = '/usr/lib/augmentor/adapters/dsh-product/index.mjs'
BLOCK = f'- insert:\r\n    - id: augmentor-product\r\n      name: {OLD} # keep\r\n'.encode()
FLOW = f'- insert: [{{"id": "augmentor-product", "name": "{OLD}"}}]\n'.encode()


class BindingTests(unittest.TestCase):
    def test_roundtrip_keeps_other_settings_and_subsequent_edits(self):
        for entry in (BLOCK, FLOW):
            raw = '# naïve\n'.encode() + entry + f'- note: {OLD}\n'.encode()
            changed = rebind_product(raw, OLD, NEW)
            self.assertEqual(changed, raw.replace(OLD.encode(), NEW.encode(), 1))
            later = b'- note: edited\n'
            self.assertEqual(rebind_product(changed+later, NEW, OLD), raw+later)

    def test_unrecognized_registration_refused(self):
        for raw in (BLOCK+BLOCK, BLOCK.replace(b'insert', b'other'), BLOCK+b'- alias: &x 7\n',
                    BLOCK+b'      name: other\n', BLOCK.replace(b'old app',b'changed')):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                rebind_product(raw, OLD, NEW)

    def test_no_unsafe_path_or_reformatting(self):
        for path in ('relative', '/other/plugin.js', NEW.replace('lib','..'),
                     NEW.replace('lib','lib # comment'), NEW.replace('lib','a\nb')):
            with self.assertRaises(ValueError):
                rebind_product(BLOCK, OLD, path)


if __name__ == '__main__':
    unittest.main()
