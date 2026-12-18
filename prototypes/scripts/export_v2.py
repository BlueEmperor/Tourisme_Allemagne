#!/usr/bin/env python3
"""Ajoute toutes les fiches de ../../sections/*.md au prototype V2 (../fiches.js).

Les 37 lieux rédigés à la main dans data.js restent prioritaires. Usage : python3 export_v2.py
"""
import html
import json
import re
import unicodedata

import build

OUT = build.DATA / "fiches.js"
MONTH = re.compile(r"\b(janv|f[ée]v|mars|avr|mai(?!\w)|juin|juil|ao[ûu]t|sept|oct|nov|d[ée]c)[a-zéû]*\.?", re.I)
NUM = {"jan": 1, "fev": 2, "mar": 3, "avr": 4, "mai": 5, "jui": 6, "juil": 7, "aou": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12}


def norm(s):
    return unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode().lower()


def months(text):
    """Statut de février à juillet d'après un texte libre ; None si aucun mois n'y figure."""
    if "toute l'annee" in norm(text).replace("’", "'"):
        return ["ok"] * 6
    found, prev_end, last = set(), None, None
    text = re.sub(r"\b\d{1,2}[/.](0[1-9]|1[0-2])\b",
                  lambda m: " " + "janv févr mars avr mai juin juil août sept oct nov déc".split()[int(m[1]) - 1] + " ", text)
    for m in MONTH.finditer(text):
        w = norm(m[0])
        n = NUM["juil"] if w.startswith("juil") else NUM[w[:3]]
        gap = text[prev_end:m.start()] if prev_end is not None else ""
        if last and re.fullmatch(r"[\s\d]*(–|—|-|→|à|au)[\s\d]*(fin |début |mi-)?", gap):
            found.update((last - 1 + i) % 12 + 1 for i in range((n - last) % 12 + 1))
        found.add(n)
        prev_end, last = m.end(), n
    return ["ok" if n in found else "closed" for n in range(2, 8)] if found else None


def short(name):
    return norm(re.split(r"[(+&,:·–]", name)[0]).strip()


def collect():
    fiches, real_card = [], build.card

    def spy(tab, key, **kw):
        fiches.append((tab, key, kw))
        return real_card(tab, key, **kw)

    build.card = spy
    build.collect()
    build.card = real_card
    return fiches


def place(tab, key, kw):
    title = build.clean(kw["title"])
    trajet, date = build.clean(kw.get("trajet", "")), build.clean(kw.get("date", ""))
    body = " ".join(filter(None, (kw.get("sub", ""), date, kw.get("fort", ""))))
    chips, more = kw.get("chips", ""), kw.get("more", "")
    chip_months = re.search(r'<span class="chip months"><span class="chip-k">.*?</span>(.*?)</span>(?=<span class="chip|$)', chips)
    when = date or (re.sub("<[^>]+>", " ", chip_months[1]) if chip_months else "")
    countries = list(kw.get("countries", ()))
    cc = "/".join(countries)
    text = build.clean(kw["text"])
    if tab == "activites":
        cat = "eau" if re.search(r"therme|baignade|plage|nautique", norm(title)) else "fetes" if date else "activites"
    else:
        cat = tab
    free = countries in ([], ["DE"])
    pos = build.COORDS.get(key)
    img = build.IMAGES.get(key)
    mins = build.minutes(trajet)
    fort = build.clean(html.unescape(kw.get("fort", "")))
    detail = "".join((f"<p>{build.inline(kw['sub'])}</p>" if kw.get("sub") else "",
                      f"<p>📅 {build.inline(kw['date'])}</p>" if date else "",
                      f"<p>{build.inline(kw['fort'])}</p>" if kw.get("fort") and tab != "villes" else "",  # villes : le détail reprend déjà ce texte
                      f'<div class="chips">{chips}</div>' if chips else "",
                      more.replace("<details>", "<details open>")))
    return {
        "title": title, "cat": cat, "tier": 3 if "incontournable" in kw.get("badge", "") else 1,
        "country": cc, "vignette": "0 €" if free else f"{cc} : vignette à vérifier", "vignetteType": "free" if free else "check",
        "driveMin": mins, "driveLabel": trajet if len(trajet) <= 14 else (f"~{mins} min" if mins < 999 else ""),
        "rain": bool(re.search(r"musee|museum|therme", norm(title))), "months": months(when),
        "lat": pos[0] if pos else None, "lng": pos[1] if pos else None,
        "image": img["file"] if img else "",
        "credit": f"{img['artist']} · {img['license']}" if img else "", "creditUrl": img["source"] if img else "",
        "hook": fort or build.clean(" · ".join(filter(None, (date, kw.get("sub", ""))))) or body[:150],
        "text": text, "html": detail,
    }


def export():
    curated = (build.DATA / "data.js").read_text(encoding="utf-8")
    block = curated[curated.index('"places"'):curated.index('"pricesVerifiedAt"')]
    known = {short(t) for t in re.findall(r'"title": "(.*?)"', block)}
    places, ids, seen, dupes = [], {}, set(), 0
    for tab, key, kw in collect():
        p = place(tab, key, kw)
        if short(p["title"]) in known:
            dupes += 1
            continue
        if (tab, key, kw.get("date")) in seen:
            continue
        seen.add((tab, key, kw.get("date")))
        slug = re.sub(r"[^a-z0-9]+", "-", norm(f"{tab}-{key}")).strip("-")
        ids[slug] = ids.get(slug, 0) + 1
        p["id"] = slug if ids[slug] == 1 else f"{slug}-{ids[slug]}"
        places.append(p)
    OUT.write_text("// Généré par scripts/export_v2.py — ne pas éditer.\n"
                   f"window.GUIDE_DATA.places.push(...{json.dumps(places, ensure_ascii=False, indent=1)});\n", encoding="utf-8")
    print(f"{len(places)} fiches ajoutées, {dupes} déjà dans data.js, "
          f"{sum(p['lat'] is None for p in places)} sans position, {sum(not p['image'] for p in places)} sans photo, "
          f"{sum(p['months'] is None for p in places)} sans mois")


if __name__ == "__main__":
    assert months("fév.–avril, oct.") == ["ok", "ok", "ok", "closed", "closed", "closed"]
    assert months("toute l'année") == ["ok"] * 6 and months("samedi") is None
    assert months("12/06") == ["closed"] * 4 + ["ok", "closed"]
    export()
