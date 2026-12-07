"""Genera la web del playbook (estilo cuaderno de estudio) a partir de los markdown del repo.

Uso:  python site/build.py            -> escribe la web en _site/
Requisitos: pip install -r site/requirements.txt
"""
import html
import os
import re
import shutil
import sys
from pathlib import Path

import markdown

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / "_site"
REPO_URL = "https://github.com/freddysae0/senior-engineer-playbook-2027"
FONTS = ("https://fonts.googleapis.com/css2?family=Caveat:wght@500;700&family=IBM+Plex+Mono:wght@400;500"
         "&family=Literata:ital,opsz,wght@0,7..72,400;0,7..72,500;0,7..72,600;1,7..72,400;1,7..72,500"
         "&family=Patrick+Hand&display=swap")

CHAPTER_NAMES = {
    "00": "Mentalidad", "01": "Leer código", "02": "Fundamentos", "03": "Backend",
    "04": "Arquitectura", "05": "Metodologías", "06": "System design",
    "07": "Frontend y design systems", "08": "Ingeniería con IA",
    "09": "Calidad, operaciones y seguridad", "10": "Carrera y entrevistas",
}

# ---------------------------------------------------------------------------
# Inventario de páginas
# ---------------------------------------------------------------------------

def md_title(path):
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return path.stem


def strip_num(title):
    """'01 · Entrar en un repo' -> ('01', 'Entrar en un repo')."""
    m = re.match(r"^(\d+)\s*·\s*(.+)$", title)
    return (m.group(1), m.group(2)) if m else ("", title)


def out_path(rel):
    """Ruta del markdown (posix, relativa al repo) -> ruta del html."""
    p = Path(rel)
    if p.name.lower() == "readme.md":
        return (p.parent / "index.html").as_posix()
    return p.with_suffix(".html").as_posix()


chapters = []  # [{num, dir, name, pages:[{rel, out, title, short}]}]
for d in sorted(ROOT.glob("[0-9][0-9]-*")):
    if not d.is_dir():
        continue
    num = d.name[:2]
    files = [d / "README.md"] + sorted(f for f in d.glob("[0-9][0-9]-*.md"))
    pages = []
    for f in files:
        rel = f.relative_to(ROOT).as_posix()
        title = md_title(f)
        n, short = strip_num(title)
        pages.append({"rel": rel, "out": out_path(rel), "title": title,
                      "short": "Introducción" if f.name == "README.md" else short,
                      "num": "" if f.name == "README.md" else f.name[:2],
                      "chapter": num})
    chapters.append({"num": num, "dir": d.name, "name": CHAPTER_NAMES.get(num, d.name), "pages": pages})

dict_pages = []
DICT = ROOT / "DICCIONARIO"
letters = sorted((p for p in DICT.glob("*.md") if p.name != "README.md"),
                 key=lambda p: (p.stem != "0-9", p.stem))
for f in [DICT / "README.md"] + letters:
    rel = f.relative_to(ROOT).as_posix()
    dict_pages.append({"rel": rel, "out": out_path(rel), "title": md_title(f),
                       "short": "Índice" if f.name == "README.md" else f.stem, "chapter": "dic"})

extra_pages = [{"rel": "CONTRIBUTING.md", "out": "CONTRIBUTING.html",
                "title": md_title(ROOT / "CONTRIBUTING.md"), "short": "Contribuir", "chapter": "extra"}]

book = [p for c in chapters for p in c["pages"]]          # orden de lectura
all_pages = book + dict_pages + extra_pages
by_rel = {p["rel"]: p for p in all_pages}

# ---------------------------------------------------------------------------
# Markdown -> HTML con el lenguaje visual del cuaderno
# ---------------------------------------------------------------------------

def gh_slug(value, separator="-"):
    """Mismo algoritmo que GitHub para los ids de los títulos (las anclas del repo siguen valiendo)."""
    s = re.sub(r"<[^>]+>", "", value)
    s = html.unescape(s).strip().lower()
    s = re.sub(r"[^\w\- ]", "", s)
    return s.replace(" ", "-")


def rewrite_links(body, src_rel):
    src_dir = Path(src_rel).parent

    def fix(m):
        attr, url = m.group(1), m.group(2)
        if re.match(r"^(https?:|mailto:|#|data:)", url):
            return m.group(0)
        path, _, frag = url.partition("#")
        target = (src_dir / path).as_posix() if path else src_rel
        target = os.path.normpath(target).replace("\\", "/")
        fs = ROOT / target
        if fs.is_dir():
            target = target.rstrip("/") + "/README.md"
        if target == "README.md":
            new = "index.html"
        elif target.endswith(".md") and target in by_rel:
            new = by_rel[target]["out"]
        elif target.endswith(".md"):
            return f'{attr}="{REPO_URL}/blob/main/{target}' + (f"#{frag}" if frag else "") + '"'
        else:
            return f'{attr}="{REPO_URL}/blob/main/{target}"'
        rel = os.path.relpath(new, Path(src_rel).parent.as_posix() or ".").replace("\\", "/")
        return f'{attr}="{rel}' + (f"#{frag}" if frag else "") + '"'

    return re.sub(r'(href)="([^"]+)"', fix, body)


LABELS = {
    "Qué es": "", "Por qué importa": "hl--orange",
    "Cómo reconocerlo en el código": "hl--blue", "Cómo reconocerlo en el repo": "hl--blue",
    "Cómo reconocerlo en un equipo": "hl--blue", "Cómo reconocerlo": "hl--blue",
    "Dónde estudiarlo": "hl--green", "Cuándo sí y cuándo no": "hl--pink",
    "Cuándo sí": "hl--green", "Cuándo no": "hl--pink", "El flujo genérico": "hl--blue",
    "El flujo": "hl--blue", "Con agentes de IA": "hl--orange", "Cómo hacerlo": "hl--blue",
}
STICKIES = ["", " sticky--pink", " sticky--blue"]


def notebookify(body, kind):
    # Separadores de tema: línea roja ondulada.
    body = body.replace("<hr />", '<hr class="topic-divider">')

    # Etiquetas de nivel en los títulos.
    def levels(m):
        tag, attrs, inner = m.group(1), m.group(2), m.group(3)
        has = re.search(r"<code>(Junior|Mid|Senior)</code>", inner)
        inner = re.sub(r"\s*\|\s*(?=<code>(?:Junior|Mid|Senior))", " ", inner)
        inner = re.sub(r"<code>(Junior|Mid|Senior)</code>",
                       lambda x: f'<span class="level level--{x.group(1).lower()}">{x.group(1)}</span>', inner)
        if has and tag == "h3":
            attrs += ' class="topic"'
        return f"<{tag}{attrs}>{inner}</{tag}>"
    body = re.sub(r"<(h[23])([^>]*)>(.*?)</\1>", levels, body)

    # "Lo que te preguntan" -> nota adhesiva con preguntas y respuestas.
    counter = {"n": 0}

    def asked(m):
        inline, ul = m.group(1).strip(), m.group(2) or ""
        items = re.findall(r"<li>(.*?)</li>", ul, flags=re.S) if ul else []
        parts = []
        if inline:
            parts.append(f"<p>{inline}</p>")
        for it in items:
            it = it.strip()
            it = re.sub(r"^<p>(.*)</p>$", r"\1", it, flags=re.S)
            if "→" in it:
                q, a = it.split("→", 1)
                parts.append(f'<p><span class="q">{q.strip()}</span><span class="a">{a.strip()}</span></p>')
            else:
                parts.append(f"<p>{it}</p>")
        cls = STICKIES[counter["n"] % 3]
        counter["n"] += 1
        return (f'<div class="sticky taped asked{cls}"><h4>Lo que te preguntan</h4>'
                + "".join(parts) + "</div>")
    body = re.sub(r"<p><strong>Lo que te preguntan\.?</strong>(.*?)</p>\s*(<ul>(?:(?!<ul>).)*?</ul>)?",
                  asked, body, flags=re.S)

    # Apartados de cada tema -> títulos con rotulador.
    def label(m):
        name, rest = m.group(1), m.group(2).strip()
        cls = LABELS[name]
        h = f'<h4><span class="hl {cls}">{name}</span></h4>'.replace('class="hl "', 'class="hl"')
        return h + (f"\n<p>{rest}</p>" if rest else "")
    names = "|".join(re.escape(k) for k in sorted(LABELS, key=len, reverse=True))
    body = re.sub(rf"<p><strong>({names})\.?</strong>(.*?)</p>", label, body, flags=re.S)

    # Lista de fuentes tras "Dónde estudiarlo".
    body = re.sub(r'(Dónde estudiarlo</span></h4>\s*)<ul>', r'\1<ul class="sources">', body)
    body = body.replace("(gratis)", '<span class="price price--free">gratis</span>')
    body = body.replace("(de pago)", '<span class="price price--paid">de pago</span>')

    # Código: la pizarra.
    def chalk(m):
        lang = m.group(1)
        cap = f'<figcaption class="chalkboard__label">{lang}</figcaption>' if lang else ""
        return f'<figure class="chalkboard">{cap}<pre tabindex="0"><code>'
    body = re.sub(r'<pre><code(?: class="language-([\w+-]+)")?>', chalk, body)
    body = body.replace("</code></pre>", "</code></pre></figure>")

    # Tablas con desplazamiento propio en móvil.
    body = body.replace("<table>", '<div class="table-wrap"><table class="nb-table">').replace("</table>", "</table></div>")

    # Citas como nota a lápiz.
    body = body.replace("<blockquote>", '<blockquote class="pencil-note">')
    return body


LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+")


def gfm_lists(text):
    """Python-Markdown exige una línea en blanco antes de una lista y 4 espacios por nivel;
    GitHub no. Adapta el markdown del repo sin tocar los bloques de código."""
    out, in_code, prev = [], False, ""
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            in_code = not in_code
            out.append(line)
            prev = line
            continue
        if not in_code:
            m = LIST_RE.match(line)
            if m:
                indent = len(m.group(1).replace("\t", "    "))
                line = " " * ((indent + 1) // 2 * 4) + line.lstrip()
                if prev.strip() and not LIST_RE.match(prev) and not prev.startswith(" "):
                    out.append("")
            elif prev and LIST_RE.match(prev) and line.startswith("  ") and not line.startswith("    "):
                line = "    " + line.lstrip()        # continuación de un elemento de lista
        out.append(line)
        prev = line
    return "\n".join(out)


def render_md(page):
    text = (ROOT / page["rel"]).read_text(encoding="utf-8")
    text = re.sub(r"^# .+\n", "", text, count=1)          # el h1 lo pone la plantilla
    text = gfm_lists(text)
    md = markdown.Markdown(extensions=["tables", "fenced_code", "sane_lists", "toc"],
                           extension_configs={"toc": {"slugify": gh_slug}})
    body = md.convert(text)
    body = rewrite_links(body, page["rel"])
    body = notebookify(body, page["chapter"])
    if page["chapter"] == "dic":
        # La barra de letras del markdown sobra: la web la tiene en el lateral.
        body = re.sub(r'<p>(?:(?!</p>).)*?>Índice</a> ·.*?</p>', "", body, flags=re.S)
        body = body.replace('<p><a href="../README.html">Volver al playbook</a></p>', "")
    # Primer párrafo: entradilla.
    body = re.sub(r"^\s*<p>", '<p class="intro">', body, count=1)
    return body

# ---------------------------------------------------------------------------
# Plantillas
# ---------------------------------------------------------------------------

def up(page_out):
    depth = page_out.count("/")
    return "../" * depth


def head(title, desc, root):
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <meta name="description" content="{html.escape(desc)}">
  <link rel="icon" href="{root}assets/favicon.svg" type="image/svg+xml">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="{FONTS}" rel="stylesheet">
  <link rel="stylesheet" href="{root}assets/cuaderno.css">
  <link rel="stylesheet" href="{root}assets/site.css">
</head>"""


def header(root, current):
    def item(href, label, key):
        cur = ' aria-current="page"' if key == current else ""
        return f'<li><a href="{href}"{cur}>{label}</a></li>'
    return f"""<body>
  <a class="skip-link" href="#main">Saltar al contenido</a>
  <header class="site-header">
    <div class="site-header__inner">
      <a class="brand" href="{root}index.html" aria-label="Playbook Software Engineer Senior en 2027, inicio">
        Playbook senior <span class="brand__year" aria-hidden="true">2027</span>
      </a>
      <nav class="site-nav" aria-label="Principal">
        <ul>
          {item(root + "index.html", "Inicio", "home")}
          {item(root + "index.html#capitulos", "Capítulos", "chapters")}
          {item(root + "00-mentalidad/01-ruta-de-estudio.html", "Rutas", "routes")}
          {item(root + "ejercicios/index.html", "Ejercicios", "exercises")}
          {item(root + "DICCIONARIO/index.html", "Diccionario", "dict")}
          {item(REPO_URL, "GitHub", "gh")}
        </ul>
      </nav>
    </div>
  </header>"""


def footer(root):
    return f"""  <footer class="site-footer">
    <div class="site-footer__inner">
      <p>Playbook: Software Engineer Senior en 2027. Actualizado a diciembre de 2026.</p>
      <ul>
        <li><a href="{root}index.html">Inicio</a></li>
        <li><a href="{root}ejercicios/index.html">Ejercicios</a></li>
        <li><a href="{root}DICCIONARIO/index.html">Diccionario</a></li>
        <li><a href="{REPO_URL}">GitHub</a></li>
        <li><a href="{root}CONTRIBUTING.html">Contribuir</a></li>
      </ul>
    </div>
  </footer>"""


SIDEBAR_JS = """  <script>
    (function () {
      var d = document.getElementById('chapter-index');
      if (!d) return;
      var mq = window.matchMedia('(max-width: 1000px)');
      function sync() { d.open = !mq.matches; }
      sync();
      mq.addEventListener('change', sync);
    })();
  </script>"""


def link(from_out, to_out):
    return os.path.relpath(to_out, Path(from_out).parent.as_posix() or ".").replace("\\", "/")


def sidebar(page):
    me = page["out"]
    if page["chapter"] == "dic":
        title = "Diccionario A-Z"
        items = dict_pages
        label = "Letras del diccionario"
    elif page["chapter"] == "extra":
        title, items, label = "Playbook", [], ""
    else:
        ch = next(c for c in chapters if c["num"] == page["chapter"])
        title = f"Capítulo {ch['num']} · {ch['name']}"
        items = ch["pages"]
        label = f"Archivos del capítulo {ch['num']}"

    lis = []
    for it in items:
        cur = it["out"] == me
        here = ' <span class="chapter-nav__here">estás aquí</span>' if cur else ""
        num = it.get("num", "") or ("·" if it["short"] in ("Introducción", "Índice") else "")
        lis.append(f'<li><a href="{link(me, it["out"])}"' + (' aria-current="page"' if cur else "")
                   + f'><span>{num}</span><span>{html.escape(it["short"])}{here}</span></a></li>')
    own = (f'<p class="chapter-nav__title">{title}</p><nav aria-label="{label}"><ol>' + "".join(lis) + "</ol></nav>") if lis else ""

    others = []
    for c in chapters:
        cur = ' aria-current="page"' if c["num"] == page["chapter"] else ""
        others.append(f'<li><a href="{link(me, c["pages"][0]["out"])}"{cur}><span>{c["num"]}</span><span>{c["name"]}</span></a></li>')
    dcur = ' aria-current="page"' if page["chapter"] == "dic" else ""
    others.append(f'<li><a href="{link(me, "DICCIONARIO/index.html")}"{dcur}><span>A-Z</span><span>Diccionario</span></a></li>')

    toggle = f"Índice · {title}"
    return f"""    <aside class="chapter-nav" aria-label="Navegación">
      <details id="chapter-index" open>
        <summary class="chapter-nav__toggle">{toggle}</summary>
        {own}
        <p class="chapter-nav__sub">Capítulos</p>
        <nav aria-label="Capítulos del playbook"><ol class="others">{''.join(others)}</ol></nav>
      </details>
    </aside>"""


def pager(page):
    seq = dict_pages if page["chapter"] == "dic" else book
    if page not in seq:
        return ""
    i = seq.index(page)
    out = ['<nav class="pager" aria-label="Anterior y siguiente">']
    if i > 0:
        p = seq[i - 1]
        out.append(f'<a class="pager__prev" href="{link(page["out"], p["out"])}"><span class="pager__dir">&larr; Anterior</span>'
                   f'<span class="pager__title">{html.escape(label_of(p))}</span></a>')
    if i < len(seq) - 1:
        p = seq[i + 1]
        out.append(f'<a class="pager__next" href="{link(page["out"], p["out"])}"><span class="pager__dir">Siguiente &rarr;</span>'
                   f'<span class="pager__title">{html.escape(label_of(p))}</span></a>')
    out.append("</nav>")
    return "".join(out)


def label_of(p):
    if p["chapter"] in CHAPTER_NAMES:
        return f"{p['chapter']} · {p['short'] if p['short'] != 'Introducción' else CHAPTER_NAMES[p['chapter']]}"
    return p["title"]


def content_page(page):
    root = up(page["out"])
    body = render_md(page)
    num, title = strip_num(page["title"])
    if page["chapter"] in CHAPTER_NAMES:
        ch = CHAPTER_NAMES[page["chapter"]]
        kicker = f"Capítulo {page['chapter']}" if page["short"] == "Introducción" else f"{page['chapter']} · {ch}"
        crumbs = [("Playbook", root + "index.html"),
                  (f"Capítulo {page['chapter']} · {ch}", link(page["out"], f"{page['out'].split('/')[0]}/index.html"))]
        current = "routes" if page["rel"].endswith("01-ruta-de-estudio.md") else "chapters"
    elif page["chapter"] == "dic":
        kicker = "Diccionario"
        crumbs = [("Playbook", root + "index.html"), ("Diccionario", link(page["out"], "DICCIONARIO/index.html"))]
        current = "dict"
        title = title.replace("Diccionario · ", "Letra ")
    else:
        kicker, crumbs, current = "Playbook", [("Playbook", root + "index.html")], ""
    crumb_html = "".join(f'<li><a href="{h}">{html.escape(t)}</a></li>' for t, h in crumbs)
    crumb_html += f'<li aria-current="page">{html.escape(title)}</li>'
    desc = re.sub(r"<[^>]+>", "", re.search(r"<p[^>]*>(.*?)</p>", body, re.S).group(1))[:155] if "<p" in body else title
    kind = {"dic": "page--dict", "extra": "page--extra"}.get(page["chapter"], "page--lesson")
    edit = f'{REPO_URL}/blob/main/{page["rel"]}'

    return f"""{head(f"{title} · {kicker} · Playbook senior 2027", desc, root)}
{header(root, current)}
  <div class="lesson-layout {kind}">
{sidebar(page)}
    <main id="main">
      <article class="lesson">
        <nav class="breadcrumbs" aria-label="Estás en"><ol>{crumb_html}</ol></nav>
        <h1><span class="chapter-no">{html.escape(kicker)}</span>{html.escape(title)}</h1>
        {body}
        <p class="edit-link"><a href="{edit}">Corregir esta página en GitHub</a></p>
        {pager(page)}
      </article>
    </main>
  </div>
{footer(root)}
{SIDEBAR_JS}
</body>
</html>
"""


def landing():
    s = (SITE / "landing.html").read_text(encoding="utf-8")
    first = "00-mentalidad/index.html"
    s = s.replace('href="styles.css"', 'href="assets/cuaderno.css">\n  <link rel="stylesheet" href="assets/site.css"')
    s = s.replace('href="leccion.html"', f'href="{first}"')
    s = s.replace(f'<li><a href="{REPO_URL}">GitHub</a></li>',
                  f'<li><a href="ejercicios/index.html">Ejercicios</a></li>\n          '
                  f'<li><a href="DICCIONARIO/index.html">Diccionario</a></li>\n          <li><a href="{REPO_URL}">GitHub</a></li>', 1)
    s = re.sub(re.escape(REPO_URL) + r"/tree/main/([\w-]+)", r"\1/index.html", s)
    s = re.sub(re.escape(REPO_URL) + r"/blob/main/([\w/-]+)\.md", r"\1.html", s)
    # Diccionario: las pestañas A-Z pasan a ser enlaces reales.
    tabs = "".join(f'<li><a href="DICCIONARIO/{p.stem}.html">{p.stem}</a></li>' for p in letters if p.stem != "0-9")
    s = re.sub(r'<ul class="az-tabs" aria-hidden="true">.*?</ul>',
               f'<ul class="az-tabs az-tabs--links" aria-label="Letras del diccionario">{tabs}</ul>', s, flags=re.S)
    n_terms = sum(len(re.findall(r"^### ", p.read_text(encoding="utf-8"), re.M)) for p in letters)
    s = s.replace('<p class="dictionary__quote">',
                  f'<p class="dictionary__count"><a href="DICCIONARIO/index.html">{n_terms:,} términos</a>'.replace(",", ".")
                  + ', de la A a la Z.</p>\n        <p class="dictionary__quote">', 1)
    s = s.replace("<head>", '<head>\n  <link rel="icon" href="assets/favicon.svg" type="image/svg+xml">', 1)
    return s


# ---------------------------------------------------------------------------
# Ejercicios de lectura de código (quiz con progreso en el navegador)
# ---------------------------------------------------------------------------

import json

TIPOS = {
    "salida": "¿Qué imprime?", "rendimiento": "Rendimiento", "bug": "Bug",
    "seguridad": "Seguridad", "concurrencia": "Concurrencia", "diseño": "Diseño", "tipos": "Tipos",
}
LANG_ORDER = ["JavaScript", "TypeScript", "Python", "Java", "C#", "Go", "Rust", "SQL", "Bash", "PHP"]


def load_exercises():
    items = []
    for f in sorted((ROOT / "ejercicios" / "datos").glob("*.json")):
        items.extend(json.loads(f.read_text(encoding="utf-8")))
    ids = [e["id"] for e in items]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        raise SystemExit(f"Ejercicios con id repetido: {sorted(dup)}")
    for e in items:
        assert len(e["opciones"]) == 4 and 0 <= e["correcta"] <= 3, e["id"]
        assert e["tipo"] in TIPOS and e["nivel"] in ("Junior", "Mid", "Senior"), e["id"]
    items.sort(key=lambda e: (LANG_ORDER.index(e["lang"]) if e["lang"] in LANG_ORDER else 99,
                              int(re.sub(r"\D", "", e["id"]) or 0)))
    return items


def inline_md(text):
    """Escapa el texto y convierte `código` en <code>."""
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", html.escape(text))


def exercise_card(e, n):
    esc = html.escape
    opts = []
    for i, o in enumerate(e["opciones"]):
        opts.append(f'<li><label><input type="radio" name="q-{esc(e["id"])}" value="{i}"> '
                    f'<span class="quiz__opt">{inline_md(o)}</span></label></li>')
    tema = ""
    if e.get("tema") and e["tema"] in by_rel:
        href = link("ejercicios/index.html", by_rel[e["tema"]]["out"])
        tema = f' <a class="quiz__tema" href="{href}">Repasar el tema</a>'
    lvl = e["nivel"]
    return f"""<form class="quiz" id="{esc(e['id'])}" data-id="{esc(e['id'])}" data-correct="{e['correcta']}"
      data-lang="{esc(e['lang'])}" data-tipo="{esc(e['tipo'])}" data-nivel="{lvl}">
  <fieldset>
    <legend>
      <span class="quiz__num">{n}</span>
      <span class="quiz__title">{esc(e['titulo'])}</span>
      <span class="quiz__tags"><span class="quiz__lang">{esc(e['lang'])}</span> · {TIPOS[e['tipo']]}
        <span class="level level--{lvl.lower()}">{lvl}</span></span>
    </legend>
    <p class="quiz__q">{inline_md(e["pregunta"])}</p>
    <figure class="chalkboard"><figcaption class="chalkboard__label">{esc(e['lang'])}</figcaption>
      <pre tabindex="0"><code>{esc(e['codigo'])}</code></pre></figure>
    <ol class="quiz__opts" type="A">{''.join(opts)}</ol>
    <div class="quiz__actions">
      <button type="submit" class="quiz__check">Comprobar</button>
      <button type="button" class="quiz__retry" hidden>Volver a intentarlo</button>
      <a class="quiz__anchor" href="#{esc(e['id'])}" aria-label="Enlace a esta pregunta">#{esc(e['id'])}</a>
    </div>
    <div class="quiz__result" aria-live="polite"></div>
    <details class="quiz__explain">
      <summary>Ver la respuesta</summary>
      <p><strong>Respuesta {'ABCD'[e['correcta']]}.</strong> {inline_md(e["explicacion"])}{tema}</p>
    </details>
  </fieldset>
</form>"""


QUIZ_JS = r"""<script>
(function () {
  var KEY = 'playbook-ejercicios-v1';
  var state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || '{}'); } catch (e) { state = {}; }
  var forms = Array.prototype.slice.call(document.querySelectorAll('form.quiz'));
  var LETTERS = 'ABCD';

  function save() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }

  function paint(form) {
    var id = form.dataset.id, s = state[id], correct = +form.dataset.correct;
    var labels = form.querySelectorAll('.quiz__opts label');
    var result = form.querySelector('.quiz__result');
    var explain = form.querySelector('.quiz__explain');
    form.classList.remove('is-ok', 'is-ko');
    labels.forEach(function (l) { l.classList.remove('opt--ok', 'opt--ko'); });
    form.querySelectorAll('input').forEach(function (i) { i.disabled = !!s; i.checked = s ? +i.value === s.choice : false; });
    form.querySelector('.quiz__check').hidden = !!s;
    form.querySelector('.quiz__retry').hidden = !s;
    if (!s) { result.textContent = ''; explain.open = false; explain.hidden = true; return; }
    labels[correct].classList.add('opt--ok');
    if (!s.ok) labels[s.choice].classList.add('opt--ko');
    form.classList.add(s.ok ? 'is-ok' : 'is-ko');
    result.textContent = s.ok ? '¡Bien! Es la ' + LETTERS[correct] + '.'
                              : 'No. Elegiste la ' + LETTERS[s.choice] + ', la correcta es la ' + LETTERS[correct] + '.';
    explain.hidden = false; explain.open = true;
  }

  function progress() {
    var visible = forms.filter(function (f) { return !f.hidden; });
    var done = forms.filter(function (f) { return state[f.dataset.id]; });
    var ok = done.filter(function (f) { return state[f.dataset.id].ok; });
    document.getElementById('p-done').textContent = done.length;
    document.getElementById('p-ok').textContent = ok.length;
    document.getElementById('p-total').textContent = forms.length;
    document.getElementById('p-visible').textContent = visible.length;
    var bar = document.getElementById('p-bar');
    bar.value = done.length; bar.max = forms.length;
  }

  function filter() {
    var v = function (n) { return document.getElementById(n).value; };
    var lang = v('f-lang'), tipo = v('f-tipo'), nivel = v('f-nivel'), estado = v('f-estado');
    forms.forEach(function (f) {
      var s = state[f.dataset.id];
      var st = !s ? 'pendientes' : (s.ok ? 'acertadas' : 'falladas');
      f.hidden = (lang && f.dataset.lang !== lang) || (tipo && f.dataset.tipo !== tipo) ||
                 (nivel && f.dataset.nivel !== nivel) || (estado && st !== estado);
    });
    progress();
  }

  forms.forEach(function (form) {
    form.querySelector('.quiz__explain').hidden = true;
    form.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var picked = form.querySelector('input:checked');
      if (!picked) { form.querySelector('.quiz__result').textContent = 'Elige una opción primero.'; return; }
      state[form.dataset.id] = { choice: +picked.value, ok: +picked.value === +form.dataset.correct };
      save(); paint(form); progress();
    });
    form.querySelector('.quiz__retry').addEventListener('click', function () {
      delete state[form.dataset.id]; save(); paint(form); progress();
      form.querySelector('input').focus();
    });
    paint(form);
  });

  ['f-lang', 'f-tipo', 'f-nivel', 'f-estado'].forEach(function (id) {
    document.getElementById(id).addEventListener('change', filter);
  });
  document.getElementById('p-reset').addEventListener('click', function () {
    if (!confirm('¿Borrar todo tu progreso de los ejercicios? No se puede deshacer.')) return;
    state = {}; save(); forms.forEach(paint); filter();
  });
  document.documentElement.classList.add('quiz-js');
  filter();
})();
</script>"""


def exercises_page(items):
    out = "ejercicios/index.html"
    root = up(out)
    langs = [l for l in LANG_ORDER if any(e["lang"] == l for e in items)]
    count = lambda key, val: sum(1 for e in items if e[key] == val)
    opt = lambda val, label, n: f'<option value="{html.escape(val)}">{html.escape(label)} ({n})</option>'
    lang_opts = "".join(opt(l, l, count("lang", l)) for l in langs)
    tipo_opts = "".join(opt(t, lbl, count("tipo", t)) for t, lbl in TIPOS.items() if count("tipo", t))
    nivel_opts = "".join(opt(n, n, count("nivel", n)) for n in ("Junior", "Mid", "Senior"))
    cards = "\n".join(exercise_card(e, i + 1) for i, e in enumerate(items))
    lang_list = ", ".join(langs[:-1]) + " y " + langs[-1]

    sidebar_html = f"""    <aside class="chapter-nav quiz-panel" aria-label="Tu progreso y filtros">
      <p class="chapter-nav__title">Tu progreso</p>
      <p class="quiz-panel__score"><span id="p-done">0</span> de <span id="p-total">{len(items)}</span> hechas
        · <span id="p-ok">0</span> bien</p>
      <progress id="p-bar" value="0" max="{len(items)}" aria-label="Preguntas respondidas"></progress>
      <p class="quiz-panel__note">Se guarda en este navegador.</p>
      <p class="chapter-nav__sub">Filtrar</p>
      <label class="quiz-filter">Lenguaje<select id="f-lang"><option value="">Todos</option>{lang_opts}</select></label>
      <label class="quiz-filter">Tipo<select id="f-tipo"><option value="">Todos</option>{tipo_opts}</select></label>
      <label class="quiz-filter">Nivel<select id="f-nivel"><option value="">Todos</option>{nivel_opts}</select></label>
      <label class="quiz-filter">Estado<select id="f-estado"><option value="">Todas</option>
        <option value="pendientes">Pendientes</option><option value="falladas">Falladas</option>
        <option value="acertadas">Acertadas</option></select></label>
      <p class="quiz-panel__note">Mostrando <span id="p-visible">{len(items)}</span>.</p>
      <button type="button" id="p-reset" class="quiz-panel__reset">Borrar mi progreso</button>
    </aside>"""

    desc = f"{len(items)} ejercicios de lectura de código en {lang_list}: qué imprime, N+1, bugs, seguridad y concurrencia."
    return f"""{head("Ejercicios de lectura de código · Playbook senior 2027", desc, root)}
{header(root, "exercises")}
  <div class="lesson-layout page--quiz">
{sidebar_html}
    <main id="main">
      <article class="lesson">
        <nav class="breadcrumbs" aria-label="Estás en"><ol><li><a href="{root}index.html">Playbook</a></li><li aria-current="page">Ejercicios</li></ol></nav>
        <h1><span class="chapter-no">Practica</span>Ejercicios de lectura de código</h1>
        <p class="intro">{len(items)} preguntas en {lang_list}. Ninguna es de memorizar sintaxis: todas son de <span class="hl">leer código y darte cuenta</span> de qué hace, qué imprime o qué está mal, que es justo lo que tienes que hacer con el código que te entrega un agente.</p>
        <p>Elige una opción y pulsa <strong>Comprobar</strong>. Verás la explicación y un enlace al tema del playbook que la cubre. Tu progreso se guarda en este navegador: puedes cerrar la página y seguir otro día.</p>
        <noscript><p class="pencil-note">Sin JavaScript no se pueden comprobar las respuestas, pero puedes abrir "Ver la respuesta" en cada pregunta.</p></noscript>
        {cards}
      </article>
    </main>
  </div>
{footer(root)}
{QUIZ_JS}
</body>
</html>
"""


FAVICON ="""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="8" fill="#fffdf5"/><path d="M14 0v64" stroke="#c43a3a" stroke-opacity=".6" stroke-width="3"/><path d="M22 40c8-3 16-4 30-5" stroke="#ffe84a" stroke-width="10" stroke-linecap="round"/><text x="22" y="44" font-family="Georgia,serif" font-size="30" font-weight="700" fill="#1a47a3">27</text></svg>"""


def main():
    # Vaciar sin borrar la carpeta (en Windows un servidor de vista previa puede tenerla abierta).
    OUT.mkdir(exist_ok=True)
    for child in OUT.iterdir():
        shutil.rmtree(child) if child.is_dir() else child.unlink()
    (OUT / "assets").mkdir()
    for f in (SITE / "assets").iterdir():
        shutil.copy(f, OUT / "assets" / f.name)
    (OUT / "assets" / "favicon.svg").write_text(FAVICON, encoding="utf-8")
    (OUT / "index.html").write_text(landing(), encoding="utf-8")
    for p in all_pages:
        dest = OUT / p["out"]
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(content_page(p), encoding="utf-8")
    extra = 0
    if (ROOT / "ejercicios" / "datos").exists():
        items = load_exercises()
        if items:
            (OUT / "ejercicios").mkdir(exist_ok=True)
            (OUT / "ejercicios" / "index.html").write_text(exercises_page(items), encoding="utf-8")
            extra = 1
            print(f"{len(items)} ejercicios")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    print(f"{len(all_pages) + 1 + extra} páginas en {OUT}")


if __name__ == "__main__":
    sys.exit(main())
