"""Assemble CARTOGRAPHIC_SPEC.md from src/part*.md and the generated fragments; fail on any unresolved placeholder."""
import re

doc = ''.join(open(f'src/part{i}.md', encoding='utf-8').read() for i in (1, 2, 3, 4))
sym = open('out/symbol_tables.md', encoding='utf-8').read()
blocks = dict(re.findall(r'<!-- (\w+) -->\n(.*?)(?=\n<!-- |\Z)', sym, re.S))


def symrep(m):
    name = m.group(1)
    return f'**`{name}`**\n\n' + blocks[name].strip() + '\n'


doc = re.sub(r'<<SYM:(\w+)>>', symrep, doc)
doc = doc.replace('<<COLOR_TABLES>>', open('tables.md', encoding='utf-8').read().strip())
doc = doc.replace('<<TYPO_TABLE>>', open('out/typo_table.md', encoding='utf-8').read().strip())
doc = doc.replace('<<FONTSET>>', open('out/fontset.txt', encoding='utf-8').read())
doc = doc.replace('<<MAPFILE>>', open('out/cartospec_example.map', encoding='utf-8').read())
doc = doc.replace('<<SYMBOLS>>', open('out/symbols.sym', encoding='utf-8').read())
doc = doc.replace('<<TOKENS_JSON>>', open('tokens.json', encoding='utf-8').read().strip())
left = re.findall(r'<<[A-Z_:a-z]+>>', doc)
assert not left, left
open('CARTOGRAPHIC_SPEC.md', 'w', encoding='utf-8').write(doc)
print(len(doc.splitlines()), 'lines,', len(doc), 'chars')
