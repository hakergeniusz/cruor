#!/usr/bin/env python3
"""Generate src/languages.blood from tokei's languages.json."""
import json
from pathlib import Path

raw = json.loads(Path('data/languages.json').read_text())['languages']

def unescape(tok):
    out = []
    i = 0
    while i < len(tok):
        if tok[i] == '\\' and i + 1 < len(tok) and tok[i + 1] in ('"', '\\'):
            out.append(tok[i + 1])
            i += 2
        else:
            out.append(tok[i])
            i += 1
    return ''.join(out)

def bstr(s):
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('$', '$$').replace('\n', '\\n').replace('\t', '\\t') + '"'

def join_list(vals):
    return '\n'.join(unescape(v) for v in (vals or []))

def join_pairs(vals):
    return '\n'.join(unescape(p[0]) + '\t' + unescape(p[1]) for p in (vals or []))

def emit(out, key, v):
    name = v.get('name', key)
    fields = [
        f'key: {bstr(key)}',
        f'name: {bstr(name)}',
        f'extensions: {bstr(join_list(v.get("extensions")))}',
        f'path_suffixes: {bstr(join_list(v.get("path_suffixes")))}',
        f'filenames: {bstr(join_list(v.get("filenames")))}',
        f'shebangs: {bstr(join_list(v.get("shebangs")))}',
        f'line_comments: {bstr(join_list(v.get("line_comment")))}',
        f'multi_line: {bstr(join_pairs(v.get("multi_line_comments")))}',
        f'nested_comments: {bstr(join_pairs(v.get("nested_comments")))}',
        f'quotes: {bstr(join_pairs(v.get("quotes")))}',
        f'doc_quotes: {bstr(join_pairs(v.get("doc_quotes")))}',
        f'verbatim_quotes: {bstr(join_pairs(v.get("verbatim_quotes")))}',
        f'nested: {"true" if v.get("nested") else "false"}',
        f'literate: {"true" if v.get("literate") else "false"}',
        f'blank: {"true" if v.get("blank") else "false"}',
    ]
    out.append('    out.push(LangDef { ' + ', '.join(fields) + ' })')

items = list(raw.items())
items.append(('Blood', {
    'name': 'Blood',
    'extensions': ['blood'],
    'line_comment': ['//'],
    'quotes': [['"', '"']],
}))
lines = [
    '/// Language metadata generated from tokei data/languages.json (MIT/Apache-2.0).',
    'namespace cruor',
    '',
    'pub struct LangDef {',
    '    pub key: str = ""',
    '    pub name: str = ""',
    '    pub extensions: str = ""',
    '    pub path_suffixes: str = ""',
    '    pub filenames: str = ""',
    '    pub shebangs: str = ""',
    '    pub line_comments: str = ""',
    '    pub multi_line: str = ""',
    '    pub nested_comments: str = ""',
    '    pub quotes: str = ""',
    '    pub doc_quotes: str = ""',
    '    pub verbatim_quotes: str = ""',
    '    pub nested: bool = false',
    '    pub literate: bool = false',
    '    pub blank: bool = false',
    '}',
    '',
]
chunk = 40
parts = []
for idx in range(0, len(items), chunk):
    fn = f'add_part_{idx // chunk}'
    parts.append(fn)
    lines.append(f'priv fn {fn}(mut out: Vec<LangDef>) {{')
    for key, v in items[idx:idx + chunk]:
        emit(lines, key, v)
    lines.append('}')
    lines.append('')
lines.append('pub fn all_languages() -> Vec<LangDef> {')
lines.append('    let out: Vec<LangDef> = []')
for fn in parts:
    lines.append(f'    {fn}(mut out)')
lines.append('    out')
lines.append('}')
lines.append('')
Path('src/languages.blood').write_text('\n'.join(lines))
print('wrote', len(lines), 'lines,', len(items), 'languages')
