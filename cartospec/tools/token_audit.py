#!/usr/bin/env python3
"""Fail when a mapfile, QGIS style/project or CSS file uses a colour that is not a CARTOGRAPHIC_SPEC token.

Usage: python3 -I token_audit.py tokens.json FILE [FILE ...]   (.map .qml .qgs .qgz .sld .css .yaml)
Alpha is ignored (opacity is free within the spec's rules); RGB must match a token exactly.
"""
import json
import re
import sys
import zipfile


def walk(o):
    if isinstance(o, dict):
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)
    elif isinstance(o, str) and re.fullmatch(r'#[0-9A-Fa-f]{6}', o):
        yield o.upper()


def colours(text, kind):
    found = []
    if kind == 'map':
        for m in re.finditer(r'\b(?:COLOR|OUTLINECOLOR|IMAGECOLOR|BACKGROUNDCOLOR|SHADOWCOLOR)\s+(\d+)\s+(\d+)\s+(\d+)', text):
            found.append('#%02X%02X%02X' % tuple(int(x) for x in m.groups()))
    if kind in ('qml', 'qgs'):     # QGIS: "r,g,b,a" in v="..." / value="..." / color="..."
        for m in re.finditer(r'(?:v|value|color|outline_color|line_color|fill_color)="(\d{1,3}),(\d{1,3}),(\d{1,3}),\d{1,3}', text):
            found.append('#%02X%02X%02X' % tuple(int(x) for x in m.groups()))
    for m in re.finditer(r'#([0-9A-Fa-f]{6})(?:[0-9A-Fa-f]{2})?\b', text):   # hex everywhere
        found.append('#' + m.group(1).upper())
    return found


def main():
    tok = json.load(open(sys.argv[1]))
    allowed = set(walk(tok)) | {'#000000', '#FFFFFF'}
    bad = 0
    for path in sys.argv[2:]:
        if path.endswith('.qgz'):
            with zipfile.ZipFile(path) as z:
                text = ''.join(z.read(n).decode('utf-8', 'replace') for n in z.namelist() if n.endswith('.qgs'))
            kind = 'qgs'
        else:
            text = open(path, encoding='utf-8', errors='replace').read()
            kind = path.rsplit('.', 1)[-1].lower()
        unknown = sorted(set(colours(text, kind)) - allowed)
        print(f'{path}: {"OK" if not unknown else "NOT IN SPEC: " + " ".join(unknown)}')
        bad += bool(unknown)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
