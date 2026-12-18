#!/usr/bin/env python3
"""Lit ../../sections/*.md et en tire une fiche par lieu ou événement (META), utilisée par export_v2.py,
geocode.py et fetch_images.py.

Positions : ../coords.json (geocode.py). Photos : ../images.json (fetch_images.py).
Usage : python3 build.py (lance seulement les auto-tests)
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
DATA = ROOT.parent  # prototypes/ : coords.json, images.json, images/ et fiches.js
SECTIONS = ROOT.parent.parent / "sections"  # le contenu markdown reste à la racine du projet
COORDS = json.loads((DATA / "coords.json").read_text(encoding="utf-8"))
IMAGES = json.loads((DATA / "images.json").read_text(encoding="utf-8")) if (DATA / "images.json").exists() else {}

# --- Markdown inline -------------------------------------------------------

LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)|(https?://[^\s)<>·]+)")


def inline(text):
    out, pos = [], 0
    for m in LINK.finditer(text):
        out.append(_fmt(text[pos:m.start()]))
        url = m.group(2) or m.group(3)
        label = m.group(1) or re.sub(r"^https?://(www\.)?", "", url).split("/")[0]
        out.append(f'<a href="{html.escape(url)}" target="_blank" rel="noopener">{_fmt(label)}</a>')
        pos = m.end()
    out.append(_fmt(text[pos:]))
    return "".join(out)


def _fmt(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    # Statuts de fiabilité de la légende du guide
    t = t.replace("✅", '<span class="st st-ok" title="Confirmé pour 2027">✓ confirmé</span>')
    t = re.sub("🔁|🟡", '<span class="st st-maybe" title="Date habituelle, à reconfirmer">↻ habituel</span>', t)
    t = re.sub(r"(?i)\bà vérifier\b", '<span class="st st-check">à vérifier</span>', t)
    return t


# --- Markdown blocs ----------------------------------------------------------

def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_blocks(lines):
    """Liste de blocs : (type, données)."""
    blocks, i = [], 0
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if not s:
            i += 1
        elif m := re.match(r"(#{1,4})\s+(.*)", s):
            blocks.append(("h", (len(m.group(1)), m.group(2))))
            i += 1
        elif s == "---":
            i += 1
        elif s.startswith(">"):
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(re.sub(r"^\s*>\s?", "", lines[i]))
                i += 1
            blocks.append(("quote", parse_blocks(quote)))
        elif s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(cells(lines[i]))
                i += 1
            blocks.append(("table", (rows[0], [r for r in rows[2:]])))
        elif re.match(r"(-|\d+\.)\s", s):
            items = []
            while i < len(lines) and (re.match(r"\s*(-|\d+\.)\s", lines[i]) or lines[i].startswith("  ")) and lines[i].strip():
                items.append(lines[i])
                i += 1
            blocks.append(("list", items))
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"\s*(#|\||>|-\s|\d+\.\s|---)", lines[i]):
                para.append(lines[i].strip())
                i += 1
            blocks.append(("p", " ".join(para)))
    return blocks


def render_list(items):
    """Liste imbriquée d'après l'indentation."""
    ordered = bool(re.match(r"\s*\d+\.", items[0]))
    tag = "ol" if ordered else "ul"
    base = len(items[0]) - len(items[0].lstrip())
    out, cur = [f"<{tag}>"], None
    children = []

    def flush():
        if cur is not None:
            sub = render_list(children) if children else ""
            out.append(f"<li>{inline(cur)}{sub}</li>")

    for ln in items:
        ind = len(ln) - len(ln.lstrip())
        if ind <= base:
            flush()
            cur, children = re.sub(r"^\s*(-|\d+\.)\s+", "", ln), []
        else:
            children.append(ln)
    flush()
    out.append(f"</{tag}>")
    return "".join(out)


def render(blocks):
    out = []
    for kind, d in blocks:
        if kind == "h":
            lvl, txt = d
            out.append(f"<h{lvl + 1}>{inline(txt)}</h{lvl + 1}>")
        elif kind == "p":
            out.append(f"<p>{inline(d)}</p>")
        elif kind == "list":
            out.append(render_list(d))
        elif kind == "quote":
            out.append(f"<blockquote>{render(d)}</blockquote>")
        elif kind == "table":
            head, rows = d
            th = "".join(f"<th>{inline(c)}</th>" for c in head)
            trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows)
            out.append(f'<div class="tablewrap"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>')
    return "\n".join(out)


# --- Cartes de randonnée -----------------------------------------------------

TIME = re.compile(r"(\d+)\s*h(?:\s*(\d{2}))?|(\d+)\s*min")


def minutes(trajet):
    if "sur place" in trajet.lower():
        return 0
    m = TIME.search(trajet)
    if not m:
        return 999
    if m.group(3):
        return int(m.group(3))
    return int(m.group(1)) * 60 + int(m.group(2) or 0)


def level(niveau):
    n = niveau.lower()
    return "difficile" if "difficile" in n else "moyen" if "moyen" in n else "facile"


def name_parts(cell):
    """'**Gehrenberg** (754 m) + tour' -> ('Gehrenberg', '(754 m) + tour')."""
    m = re.match(r"\*\*(.+?)\*\*\s*(.*)", cell)
    return (m.group(1), m.group(2)) if m else (cell, "")


TABS = [  # (clé, fichier, libellé de l'onglet)
    ("accueil", "00-intro.md", "Accueil"),
    ("rando", "01-randonnees.md", "🥾 Randonnées"),
    ("villes", "04-villes.md", "🏛 Villes"),
    ("activites", "05-calendrier.md", "📅 Activités"),
    ("auto", "03-auto.md", "🚗 Auto"),
    ("fpv", "02-fpv.md", "🎮 FPV"),
    ("ski", "07-ski.md", "⛷ Ski"),
    ("pratique", "06-logistique.md", "🧭 Pratique"),
]
META = []  # une entrée par carte, lue par geocode.py et fetch_images.py
KNOWN_CC = {"DE", "AT", "CH", "LI", "FR", "IT"}


def clean(t):
    """Texte brut : sans liens markdown, gras, italique."""
    return re.sub(r"[*_`]", "", re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)).strip()


def geo(key):
    """Attributs de position pour la carte ; vide si le lieu n'a pas de coordonnées."""
    pos = COORDS.get(key)
    return f' data-lat="{pos[0]}" data-lon="{pos[1]}"' if pos else ""


def photo(key):
    """Photo Wikimedia + crédit (auteur, licence, lien), ou rien si le lieu n'en a pas."""
    img = IMAGES.get(key)
    if not img:
        return ""
    credit = html.escape(f"{img['artist']} · {img['license']}")
    return (f'<figure class="ph"><img src="{html.escape(img["file"])}" alt="" loading="lazy">'
            f'<figcaption><a href="{html.escape(img["source"])}" target="_blank" rel="noopener">© {credit}</a></figcaption></figure>')


def countries_of(key, hint=""):
    """Pays écrit dans le guide (« DE – … », « (CH) »), sinon celui trouvé au géocodage."""
    h = clean(hint)
    m = re.match(r"([A-Z]{2}(?:/[A-Z]{2})*)\b", h) or re.search(r"\((CH|AT|DE|LI)\b", h)
    if m and set(m.group(1).split("/")) <= KNOWN_CC:
        return m.group(1).split("/")
    pos = COORDS.get(key)
    return [pos[2]] if pos and len(pos) > 2 else []


def chip(label, value, cls=""):
    return f'<span class="chip {cls}"><span class="chip-k">{label}</span> {inline(value)}</span>' if value else ""


def card(tab, key, *, title, text, sub="", trajet="", date="", countries=(), fort="", chips="", more="",
         badge="", attrs="", geo_q=(), img_q=None):
    """Carte commune à toutes les parties ; enregistre aussi ce qu'il faut géocoder et illustrer."""
    META.append({"key": key, "geo": [q for q in geo_q if q], "img": img_q or key, "tab": tab, "min": minutes(trajet)})
    top = badge or " ".join(f'<span class="cc cc-{c}">{c}</span>' for c in countries)
    return f"""
<article class="card" data-tab="{tab}"{geo(key)} data-min="{minutes(trajet)}" data-country="{' '.join(countries)}"{attrs}
  data-text="{html.escape(clean(text).lower())}">
  {photo(key)}
  <header>
    <div class="card-top"><span class="flags">{top}</span>{f'<span class="time">🚗 {inline(trajet)}</span>' if trajet else ''}</div>
    {f'<p class="date">📅 {inline(date)}</p>' if date else ''}
    <h4>{inline(title)}</h4>
    {f'<p class="sub">{inline(sub)}</p>' if sub else ''}
  </header>
  {f'<p class="fort">{inline(fort)}</p>' if fort else ''}
  {f'<div class="chips">{chips}</div>' if chips else ''}
  {more}
</article>"""


def hike_card(tab, row, season):
    row += [""] * (10 - len(row))
    nom, zone, trajet, dist, dplus, duree, niveau, mois, fort, depart = row[:10]
    title, sub = name_parts(nom)
    key = clean(title)
    countries = countries_of(key, zone)
    lvl = level(niveau)
    alert = "vignette" in (trajet + depart).lower() and "AT" in countries
    place = re.sub(r"^[A-Z/]+\s*–\s*", "", zone)
    return card(tab, key, title=title, text=" ".join(row), trajet=trajet, countries=countries, fort=fort,
                sub=" · ".join(x for x in (sub, place) if x),
                chips=f'<span class="chip lvl lvl-{lvl}">{inline(niveau)}</span>'
                      f"{chip('↔', dist)}{chip('↗', dplus)}{chip('⏱', duree)}{chip('📅', mois, 'months')}",
                more=('<p class="warn">Vignette autrichienne nécessaire</p>' if alert else '')
                     + f'<details><summary>Départ, parking, astuces</summary><p>{inline(depart)}</p></details>',
                attrs=f' data-season="{season}" data-level="{lvl}"', geo_q=[key])


def bonus_card(tab, row, season):
    row += [""] * (6 - len(row))
    nom, pourquoi, trajet, chiffres, quand, astuce = row[:6]
    title, sub = name_parts(nom)
    key = clean(title)
    return card(tab, key, title=title, text=" ".join(row), sub=sub, trajet=trajet, fort=pourquoi,
                countries=countries_of(key), badge='<span class="cc cc-bonus">★ incontournable</span>',
                chips=f"{chip('📊', chiffres)}{chip('📅', quand, 'months')}",
                more=f'<details><summary>Astuce</summary><p>{inline(astuce)}</p></details>',
                attrs=f' data-season="{season}" data-level=""', geo_q=[key])


TITLE_COLS = ("nom", "incontournable", "terrain", "rendez-vous", "événement", "épreuve", "col", "station",
              "glacier", "thermes", "spot", "site", "lieu")


def is_card_table(head):
    """Tableau de lieux (a une colonne de trajet) ou d'événements (événement + date)."""
    h = [x.lower() for x in head]
    return any("trajet" in x for x in h) or (
        any(x.startswith(("événement", "épreuve")) for x in h) and any("date" in x for x in h))


def split_title(cell):
    """Titre court + complément : la partie en gras, sinon ce qui précède la parenthèse."""
    m = re.match(r"\*\*(.+?)\*\*", cell)  # gras en tête seulement : ailleurs c'est une mise en valeur
    if m:
        return m.group(1), (cell[:m.start()] + cell[m.end():]).strip(" ,:–-")
    m = re.match(r"(.+?)\s*(\(.*|:.*)$", cell)
    return (m.group(1), m.group(2).strip(" :")) if m else (cell, "")


def table_card(tab, head, row):
    row = row + [""] * (len(head) - len(row))
    h = [x.lower() for x in head]
    ti = next((i for i, x in enumerate(h) if x.startswith(TITLE_COLS)), 0)
    used = {ti}

    def col(*keys):
        i = next((i for i, x in enumerate(h) if i not in used and any(k in x for k in keys)), None)
        if i is None:
            return ""
        used.add(i)
        return row[i]

    trajet, date, place, pays = col("trajet"), col("date", "quand"), col("lieu", "où"), col("pays")
    cc = re.match(r"\((CH|AT|DE)\)\s*", row[ti])  # « (CH) Modellfluggruppe … »
    title, sub = split_title(row[ti][cc.end():] if cc else row[ti])
    # Le lieu distingue deux événements de même nom (« Cortège » à Markdorf et à Tettnang).
    key = clean(title) + (f" · {clean(place)}" if place else "")
    rest = [(head[i], row[i]) for i in range(len(head)) if i not in used and clean(row[i])]
    short = [(k, v) for k, v in rest if len(clean(v)) <= 45]
    long_ = [(k, v) for k, v in rest if len(clean(v)) > 45]
    is_event = bool(date)
    more = "".join(f"<p><b>{inline(k)}</b> : {inline(v)}</p>" for k, v in long_[1:])
    return card(tab, key, title=title, text=" ".join(row), sub=" · ".join(x for x in (sub, place) if x),
                trajet=trajet, date=date, countries=countries_of(key, f"({cc.group(1)})" if cc else pays or place),
                fort=long_[0][1] if long_ else "", chips="".join(chip(k + " :", v) for k, v in short),
                more=f"<details><summary>Plus d'infos</summary>{more}</details>" if more else "",
                geo_q=[clean(place), clean(title)] if is_event else [clean(place) if re.search(r"\d+[°,.]\d+.*N", place) else "",
                                                     f"{clean(title)}, {clean(place)}" if place else "", clean(title), clean(place)],
                img_q=re.split(r"[,;]", re.sub(r"\s*\(.*?\)", "", clean(place)))[0].strip() if is_event and place else clean(title))


TIMED_H3 = re.compile(r"^(.+?)\s+—\s+(~?\s*\d.*)$")


def h3_card(tab, heading, blocks):
    """Fiche de ville : titre « Lieu — ~durée », puis liste « **À voir** : … »."""
    title, trajet = TIMED_H3.match(heading).groups()
    hidden_gem = re.search(r"\*\((.*?)\)\*", trajet)
    trajet = re.sub(r"\s*\*\(.*?\)\*", "", trajet)
    key = clean(title)
    base = re.sub(r"\s*\(.*?\)", "", key)  # « Basilique de Birnau (Uhldingen-Mühlhofen) » → nom seul
    paren = (re.findall(r"\((.*?)\)", key) or [""])[0]
    fields = {}
    for kind, d in blocks:
        if kind == "list":
            for ln in d:
                if m := re.match(r"-\s+\*\*(.+?)\*\*\s*:?\s*(.*)", ln):
                    fields[m.group(1)] = m.group(2)
    voir = clean(fields.get("À voir", ""))
    fort = (voir[:220].rsplit(" ", 1)[0] + "…") if len(voir) > 220 else voir
    raw = " ".join(" ".join(d) if k == "list" else str(d) for k, d in blocks)
    return card(tab, key, title=title, text=heading + " " + raw, trajet=trajet,
                countries=countries_of(key, "(CH)" if "Suisse" in title else "(AT)" if "Autriche" in title else ""),
                fort=html.escape(fort, quote=False),
                chips=chip("⏱", fields.get("Durée", "")[:60]) + (f'<span class="chip gem">💎 {inline(hidden_gem.group(1))}</span>' if hidden_gem else ""),
                more=f"<details><summary>À voir, pièges, parking</summary>{render(blocks)}</details>",
                geo_q=[base, re.split(r",| et | : ", base)[0], paren], img_q=re.split(r",| et | : ", base)[0])


def alert_cards(head, rows):
    if head and head[0] == "#":  # « Les 13 infos » de l'accueil : Info | Conséquence
        rows = [(r[1], r[2]) for r in rows]
        return '<div class="alerts">' + "".join(
            f'<div class="alert"><p>{inline(a)}</p><p class="then">→ {inline(b)}</p></div>' for a, b in rows) + "</div>"
    return '<div class="alerts">' + "".join(
        f'<div class="alert"><h4>{inline(a)}</h4><p>{inline(b)}</p></div>' for a, b, *_ in rows) + "</div>"


# --- Assemblage --------------------------------------------------------------

def split_h2(lines):
    """Découpe le fichier en (titre h2, lignes) ; le préambule a le titre None."""
    parts, title, buf = [], None, []
    for ln in lines:
        if ln.startswith("## "):
            parts.append((title, buf))
            title, buf = ln[3:].strip(), []
        else:
            buf.append(ln)
    parts.append((title, buf))
    return parts


def section_chunks(tab, title, blocks):
    """Blocs de la section dans l'ordre : ('cards', [html]) ou ('html', str)."""
    letter = re.match(r"([A-D])\.", title or "")
    season = letter.group(1) if letter and tab == "rando" else ""
    chunks, i = [], 0

    def add(kind, item):
        if chunks and chunks[-1][0] == kind:
            chunks[-1][1].append(item)
        else:
            chunks.append((kind, [item]))

    while i < len(blocks):
        kind, d = blocks[i]
        if kind == "table" and tab == "rando" and d[0][0].startswith(("Nom", "Incontournable")):
            maker = hike_card if d[0][0].startswith("Nom") else bonus_card
            for r in d[1]:
                add("cards", maker(tab, r, season))
        elif kind == "table" and ("Infos clés" in (title or "") or "13 infos" in (title or "")):
            add("html", alert_cards(d[0], d[1]))
        elif kind == "table" and is_card_table(d[0]):
            for r in d[1]:
                add("cards", table_card(tab, d[0], r))
        elif kind == "h" and d[0] == 3 and (TIMED_H3.match(d[1]) or d[1].lower().startswith("sources")):
            j = i + 1
            while j < len(blocks) and blocks[j][0] != "h":
                j += 1
            if TIMED_H3.match(d[1]):
                add("cards", h3_card(tab, d[1], blocks[i + 1:j]))
            else:
                add("html", f'<details class="sources"><summary>{inline(d[1])}</summary>{render(blocks[i + 1:j])}</details>')
            i = j
            continue
        else:
            add("html", render([blocks[i]]))
        i += 1
    return chunks


def build_tab(tab, path):
    lines = path.read_text(encoding="utf-8").splitlines()
    tab_title = re.sub(r"^#\s+", "", lines[0])
    body, toc = [f'<h1 class="tab-title">{inline(tab_title)}</h1>'], []
    for idx, (title, buf) in enumerate(split_h2(lines[1:])):
        blocks = parse_blocks(buf)
        sid = f"{tab}-{idx}"
        if title is None:
            if blocks:
                body.append(f'<details class="howto" open><summary>À lire d\'abord</summary>{render(blocks)}</details>'
                            if tab != "accueil" else render(blocks))
            continue
        if title.lower().startswith("sources"):
            body.append(f'<details class="sources" id="{sid}"><summary>{inline(title)}</summary>{render(blocks)}</details>')
            continue
        toc.append(f'<a href="#{sid}">{inline(re.sub(r"^(?:[A-D]\.|[0-9.]+)\s*|⚠️\s*", "", title).split(":")[0])}</a>')
        chunks = section_chunks(tab, title, blocks)
        has_cards = any(k == "cards" for k, _ in chunks)
        # Le texte qui suit la dernière grille de cartes se replie en « Notes pratiques ».
        last = max((n for n, (k, _) in enumerate(chunks) if k == "cards"), default=len(chunks))
        parts = []
        for n, (k, items) in enumerate(chunks):
            if k == "cards":
                parts.append(f'<div class="grid">{"".join(items)}</div>')
            elif n > last:
                parts.append(f'<details class="notes"><summary>Notes pratiques</summary>{"".join(items)}</details>')
            else:
                parts.append("".join(items))
        body.append(f'<section class="sec{" has-cards" if has_cards else ""}" id="{sid}"><h2>{inline(title)}</h2>{"".join(parts)}</section>')
    return "\n".join(body), "".join(toc)


def collect():
    """Construit le HTML de chaque onglet (et remplit META)."""
    META.clear()
    return [(tab, label, *build_tab(tab, SECTIONS / fname)) for tab, fname, label in TABS]


if __name__ == "__main__":
    assert minutes("~1 h 05") == 65 and minutes("~45 min (via le bac)") == 45 and minutes("~2 h") == 120
    assert level("moyen-difficile") == "difficile" and level("facile, T1–T2") == "facile"
