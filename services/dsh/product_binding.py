# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Build a reversible offline Cordis product-path edit without dumping user YAML."""
from pathlib import PurePosixPath
import json
import yaml


def _binding(text, identity='augmentor-product'):
    if any(isinstance(t, (yaml.tokens.AnchorToken, yaml.tokens.AliasToken))
           for t in yaml.scan(text, Loader=yaml.SafeLoader)):
        raise ValueError('Shared YAML references require manual review.')
    root = yaml.compose(text, Loader=yaml.SafeLoader)
    matches = []

    def walk(node, inserted=False):
        if isinstance(node, yaml.SequenceNode):
            for entry in node.value:
                walk(entry, inserted)
        elif isinstance(node, yaml.MappingNode):
            fields = {}
            for key, value in node.value:
                if not isinstance(key, yaml.ScalarNode) or key.value in fields or key.value == '<<':
                    raise ValueError('Ambiguous Cordis mapping.')
                fields[key.value] = value
                walk(value, key.value == 'insert' and isinstance(value, yaml.SequenceNode))
            if getattr(fields.get('id'), 'value', None) == identity:
                if identity == 'augmentor-product-browser' and not inserted and 'name' not in fields:
                    return  # A separate enable/disable overlay owns no module path.
                if not inserted:
                    raise ValueError('Unexpected product registration.')
                matches.append(fields.get('name'))

    walk(root)
    if len(matches) != 1 or not isinstance(matches[0], yaml.ScalarNode):
        raise ValueError('Expected exactly one product registration.')
    return matches[0]


def rebind_product(raw, previous, replacement):
    """Only for a stopped profile. Caller owns admission, backup and atomic write."""
    for path in (previous, replacement):
        parsed = PurePosixPath(path)
        if (not parsed.is_absolute() or '..' in parsed.parts or str(parsed) != path or
                parsed.parts[-3:] != ('adapters', 'dsh-product', 'index.mjs') or
                not path.isprintable()):
            raise ValueError('Expected an absolute product module path.')
    return _replace(raw, previous, replacement, 'augmentor-product')


def rebind_browser(raw, previous, replacement):
    for path in (previous, replacement):
        parsed = PurePosixPath(path)
        if (not parsed.is_absolute() or '..' in parsed.parts or str(parsed) != path or
                parsed.parts[-3:] != ('browser','dist','index.js') or not path.isprintable()):
            raise ValueError('Expected an absolute browser module path.')
    return _replace(raw, previous, replacement, 'augmentor-product-browser')


def _replace(raw, previous, replacement, identity):
    text = raw.decode('utf-8')
    node = _binding(text, identity)
    start, end = node.start_mark.index, node.end_mark.index
    if node.value != previous or text[start:end] not in (previous, json.dumps(previous)):
        raise ValueError('The product path differs from the expected binding.')
    value = json.dumps(replacement) if node.style == '"' else replacement
    if node.style is None and any(c in replacement for c in '#:,[]{}'):
        raise ValueError('Cannot preserve plain scalar formatting.')
    result = text[:start] + value + text[end:]
    changed = _binding(result, identity)
    if (changed.value != replacement or changed.start_mark.index != start or
            changed.end_mark.index != start + len(value)):
        raise ValueError('Product migration did not round-trip.')
    return result.encode('utf-8')
