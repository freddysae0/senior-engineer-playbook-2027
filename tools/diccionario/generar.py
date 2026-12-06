import json, glob, os, re, sys, unicodedata
from collections import defaultdict

"""Genera DICCIONARIO/ (un archivo por letra) a partir de tools/diccionario/entradas/*.jsonl.

Uso: python tools/diccionario/generar.py
Cada línea de un .jsonl: {"term", "aka", "expansion", "def", "files"}.
"""
HERE = os.path.dirname(os.path.abspath(__file__))
DIC = os.path.join(HERE, "entradas")
REPO = os.path.dirname(os.path.dirname(HERE))

def norm(s):
    s = s.replace('`', '').strip().lower()
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
    return re.sub(r'\s+', ' ', s)

def sortkey(s):
    n = norm(s)
    n = re.sub(r'^[^a-z0-9]+', '', n)
    return n

# títulos de archivo para los enlaces
titles = {}
for f in glob.glob(os.path.join(REPO, '[0-9]*', '*.md')):
    rel = os.path.relpath(f, REPO).replace(os.sep, '/')
    first = open(f, encoding='utf-8').readline().strip().lstrip('# ').strip()
    first = re.sub(r'^\d+\s*·\s*', '', first)
    titles[rel] = f"{rel[:2]} · {first}"

entries, bad = [], 0
for f in sorted(glob.glob(os.path.join(DIC, '[0-9][0-9].jsonl'))):
    for i, line in enumerate(open(f, encoding='utf-8')):
        line = line.strip()
        if not line:
            continue
        try:
            e = json.loads(line)
            e['term'] = e['term'].strip()
            entries.append(e)
        except Exception:
            bad += 1
            print('JSON inválido', os.path.basename(f), i + 1, file=sys.stderr)

raw = defaultdict(list)
for e in entries:
    raw[norm(e['term'])].append(e)
alias = {k: {norm(a) for e in es for a in e.get('aka', [])} for k, es in raw.items()}
parent = {k: k for k in raw}
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
mutual = 0
for k in sorted(raw):
    for a in sorted(alias[k]):
        if a in raw and a != k and k in alias[a]:
            ra, rb = find(k), find(a)
            if ra != rb:
                ra, rb = min(ra, rb), max(ra, rb)
                parent[rb] = ra; mutual += 1
groups = defaultdict(list)
for k, es in raw.items():
    groups[find(k)].extend(es)
print('sinonimos mutuos fusionados', mutual)

# plurales simples: "feature flags" -> "feature flag"
for k in list(groups):
    for suf in ('es', 's'):
        if k.endswith(suf) and k[:-len(suf)] in groups and k in groups:
            groups[k[:-len(suf)]].extend(groups.pop(k))
            break

merged = []
for k, es in groups.items():
    # término: el más frecuente; definición: la más completa sin pasar de ~70 palabras
    terms = [e['term'] for e in es]
    term = max(sorted(set(terms)), key=terms.count)
    defs = sorted((e['def'].strip() for e in es if e.get('def')), key=lambda d: len(d.split()))
    ok = [d for d in defs if len(d.split()) <= 70] or defs
    d = ok[-1]
    exp = next((e['expansion'] for e in es if e.get('expansion')), '')
    aka = []
    for e in es:
        for a in e.get('aka', []):
            if norm(a) != k and norm(a) not in [norm(x) for x in aka] and norm(a) != norm(term) and norm(a) != norm(exp):
                aka.append(a)
    files = []
    for e in es:
        for fl in e.get('files', []):
            fl = fl.replace('\\', '/')
            if fl in titles and fl not in files:
                files.append(fl)
    files.sort()
    merged.append(dict(term=term, exp=exp, aka=aka, d=d, files=files, n=len(es)))

terms_norm = {norm(m['term']) for m in merged}
# remisiones: alias que no son ya una entrada y que no son variantes triviales
redirects = []
seen = set()
for m in merged:
    for a in m['aka']:
        na = norm(a)
        if na in terms_norm or na in seen:
            continue
        if na.rstrip('s') == norm(m['term']).rstrip('s'):
            continue
        if sortkey(a)[:1] == sortkey(m['term'])[:1] or len(a.split()) > 4 or len(na) < 2:
            continue
        seen.add(na)
        redirects.append(dict(term=a, to=m['term']))

def disp(t):
    return f'`{t}`' if '<' in t and '`' not in t else t


def anchor_letter(t):
    c = sortkey(t)[:1].upper()
    return c if c.isalpha() else '0-9'

items = [('e', m) for m in merged] + [('r', r) for r in redirects]
items.sort(key=lambda x: sortkey(x[1]['term']))

def slug(t):
    # mismo algoritmo que GitHub para las anclas de los títulos
    s = t.strip().lower().replace('`', '')
    s = re.sub(r'[^\w\- ]', '', s)
    return s.replace(' ', '-')

by_letter = defaultdict(list)
for kind, it in items:
    by_letter[anchor_letter(it['term'])].append((kind, it))
letters = sorted(by_letter, key=lambda l: (l != '0-9', l))


D = os.path.join(REPO, 'DICCIONARIO')
os.makedirs(D, exist_ok=True)
for f in glob.glob(os.path.join(D, '*.md')):
    os.remove(f)
old = os.path.join(REPO, 'DICCIONARIO.md')
if os.path.exists(old):
    os.remove(old)
fname = lambda l: ('0-9' if l == '0-9' else l) + '.md'
nav = ' · '.join(f'[{l}]({fname(l)})' for l in letters)

idx = ['# Diccionario', '',
       'Todos los términos técnicos del playbook, de la A a la Z, explicados en pocas frases. '
       'Si al leer un capítulo te encuentras una palabra que no entiendes, búscala aquí y sigue leyendo.', '',
       '**Cómo se usa:** entra en la letra por la que empieza la palabra y búscala con Ctrl+F (Cmd+F en Mac).', '',
       '- Cada entrada dice qué es el término y, si hace falta, para qué sirve.',
       '- **Aparece en** te lleva a los capítulos donde se explica a fondo.',
       '- Si buscas un término por su nombre en otro idioma o por un sinónimo, una remisión en cursiva (→) te lleva a la entrada principal.', '',
       f'{len(merged)} términos.', '', '| Letra | Términos |', '| --- | --- |']
for l in letters:
    n = sum(1 for k, _ in by_letter[l] if k == 'e')
    idx.append(f'| [{l}]({fname(l)}) | {n} |')
idx += ['', '[Volver al playbook](../README.md)', '']
open(os.path.join(D, 'README.md'), 'w', encoding='utf-8').write('\n'.join(idx))

for l in letters:
    out = [f'# Diccionario · {l}', '', f'[Índice](README.md) · {nav}', '']
    for kind, it in by_letter[l]:
        if kind == 'r':
            tl = anchor_letter(it['to'])
            href = ('' if tl == l else fname(tl)) + '#' + slug(it['to'])
            out.append(f'*{disp(it["term"])}* → [{disp(it["to"])}]({href})\n')
            continue
        out.append(f'### {disp(it["term"])}\n')
        meta = []
        if it['exp']:
            meta.append(f'*{it["exp"]}*')
        if it['aka']:
            meta.append('También: ' + ', '.join(disp(a) for a in it['aka']))
        if meta:
            out.append(' · '.join(meta) + '\n')
        out.append(it['d'] + '\n')
        if it['files']:
            links = ', '.join(f'[{titles[f]}](../{f})' for f in it['files'][:4])
            out.append(f'Aparece en: {links}\n')
    out.append(f'\n[Índice](README.md) · {nav}\n')
    open(os.path.join(D, fname(l)), 'w', encoding='utf-8').write('\n'.join(out))

print('entradas brutas', len(entries), 'inválidas', bad, 'términos', len(merged), 'remisiones', len(redirects))
print('duplicados fusionados', sum(1 for m in merged if m['n'] > 1))
