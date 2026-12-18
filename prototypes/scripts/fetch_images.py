#!/usr/bin/env python3
"""Télécharge une photo Wikidata/Wikipédia/Wikimedia Commons par lieu dans images/ et note les crédits dans images.json.

Les lieux déjà présents dans images.json sont sautés : une correction à la main y reste.
Usage : python3 fetch_images.py
"""
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request

import build

IMG_DIR = build.DATA / "images"
INDEX = build.DATA / "images.json"
UA = {"User-Agent": "TravelGuideBuilder/0.1 (personal offline guide)"}
WIDTH = 640

# Fiches sans lieu précis : pas de photo plutôt qu'une photo au hasard.
SKIP = {"tout le lac", "autour du lac", "villages du lac", "", "Partout : Überlingen", "Ascension", "Säntispark",
        # cherchées sans résultat (Wikipédia et Commons)
        "ADAC Fahrsicherheitszentrum Kempten",
        "ADAC Fahrsicherheitszentrum Steißlingen",
        "Aquastaad Immenstaad",
        "Bodensee ADAC Kartbahn",
        "FSMC Konstanz e.V.",
        "Fin de la saison des asperges",
        "Luftsportgruppe Ravensburg",
        "MFC Wangen/Kißlegg",
        "Modellclub Bregenz, terrain de Fußach",
        "Modellflugclub (MFC) Friedrichshafen e.V.",
        "Modellfluggruppe Amriswil, terrain de Biessenhofen",
        "Modellfluggruppe Markdorf e.V.",
        "Modellsportgruppe Sipplingen",
        "Naturbad Unteruhldingen",
        "Naturstrandbad Hagnau",
        "Petits lacs plus chauds",
        "Rivage libre Hagnau ↔ Meersburg, plage sauvage Meersburg ↔ Uhldingen",
        "Sonnenhof-Therme",
        "Strandbad Hörnle",
        "TCS Training & Events",
        "Terrain de Bermatingen",
        "Terrain sans nom, nord de Friedrichshafen",
        "Terrain sans nom, nord de Salem/Frickingen",
        "Toutes les attractions ouvertes",
        "presque tous les villages",
        "toute la rive nord",
        "Aérodrome d'Ambri", "ÖAMTC Fahrtechnik Zentrum Röthis", "MFC Pfullendorf"}

# Requête de recherche quand le nom seul est ambigu ou trop long.
QUERIES = {
    "Premières baignades": "",
    "Hors période, à noter": "",
    "Rechbergrennen · Tulwitz/Fladnitz, Styrie (A)": "",
    "FFA Museum Altenrhein": "",
    "TCS « FPV-Drohnen-Racetraining » · Centres TCS (lieu à confirmer)": "",
    # Contrôle des onglets Activités, Auto, FPV, Ski ("" = pas de photo plutôt qu'une fausse)
    "Loin": "",
    "Autres": "",
    "Baignade dans le Rhin": "commons:Rhybadi Schaffhausen",
    "Château de Salem": "Schloss Salem",
    "Verkehrshaus": "Verkehrshaus der Schweiz",
    "Verkehrshaus Luzern": "Verkehrshaus der Schweiz",
    "RETRO CLASSICS Stuttgart · Messe Stuttgart (aéroport)": "Messe Stuttgart",
    "ADAC Bavaria Historic · Bavière, lieu à préciser": "",
    "ADAC Youngtimer Tour Südbayern · Bavière": "",
    "Solitude Revival · Stuttgart/Leonberg": "Rennstrecke Solitude",
    "ACS Auto-Treff · autobau, Romanshorn": "Romanshorn",
    "Critérium Jurassien · Jura (CH)": "Delémont",
    "St-Ursanne–Les Rangiers · Jura": "Saint-Ursanne",
    "Slalom de Bure · Bure (JU)": "Bure JU",
    "Bergrennen Gurnigel · Berne": "Gurnigelpass",
    "Course de côte Ayent-Anzère · Valais": "Anzère",
    "Anneau du Rhin": "",
    "Autosammlung Steim": "",
    "Albula": "commons:Albulapass",
    "Golm": "Golm (Vorarlberg)",
    "Sonnenkopf": "",
    "Courses FPV DMFV / Swiss FPV Racing / Autriche · —": "",
    "Basilique de Birnau (Uhldingen-Mühlhofen)": "Wallfahrtskirche Birnau",
    "Basilique de Birnau": "Wallfahrtskirche Birnau",
    "Pfahlbauten Unteruhldingen (UNESCO)": "Pfahlbaumuseum Unteruhldingen",
    "Pfahlbauten Unteruhldingen": "Pfahlbaumuseum Unteruhldingen",
    "Internationale Bodenseewoche · port de Konstanz": "Imperia (Konstanz)",
    "Lindau, Lindenhofbad et plages de l'île": "commons:Lindenhofbad Lindau",
    "Wasserburg, Nonnenhorn, Kressbronn, Langenargen": "Wasserburg (Bodensee)",
    "Oberjoch-Iseler": "Iseler",
    "Ofterschwang-Gunzesried": "Ofterschwanger Horn",
    "Davos-Klosters — Parsenn": "Parsenn",
    "Laax-Flims-Falera": "Laax",
    "Engelberg-Titlis": "Titlis",
    "Steibis-Imberg": "Imberg (Allgäu)",
    # Activités : photos fausses retirées au contrôle
    "Début de la saison des asperges · Oberschwaben, Bade": "commons:asparagus field Germany",
    "OpenAir St. Gallen · Saint-Gall (CH)": "St. Gallen",
    "Bodensee-Therme Überlingen": "Überlingen",
    "Bodenseefestival · FN / Ravensburg…": "Friedrichshafen",
    "Schubertiade · Schwarzenberg (Bregenzerwald)": "Schwarzenberg (Vorarlberg)",
    "Kronberg": "Kronberg Appenzell Berg",
    # Villes : fiches qui regroupent plusieurs lieux, ou noms ambigus
    "Heiligenberg": "Schloss Heiligenberg",
    "Füssen et Neuschwanstein": "Schloss Neuschwanstein",
    "Gottlieben et Arenenberg (Thurgovie, Suisse)": "Arenenberg",
    "Isny et Leutkirch": "Isny im Allgäu",
    "Steinhausen, Bad Schussenried et le Federsee": "Wallfahrtskirche Steinhausen",
    "Biberach an der Riß et Ochsenhausen": "Biberach an der Riß",
    "Beuron et la haute vallée du Danube (Donautal)": "Erzabtei Beuron",
    "Meßkirch et Campus Galli": "Campus Galli",
    "Feldkirch": "Feldkirch (Vorarlberg)",
    "Singen et Hohentwiel": "Singen (Hohentwiel)",
    "Bregenzerwald : architecture contemporaine en bois": "Bregenzerwald",
    "Schaffhausen, le Munot et les chutes du Rhin": "Munot",
    "Langenargen et Wasserburg": "Schloss Montfort (Langenargen)",
    "Ulm et le monastère de Wiblingen": "Ulmer Münster",
    "Appenzell, Trogen et Gais": "Appenzell (Ort)",
    "Nebelhorn": "Nebelhorn Allgäuer Alpen Berg",
    "Höchsten": "commons:Höchsten Illmensee",
    "Wutachschlucht": "commons:Wutachschlucht",
    "Heilbronner Weg": "commons:Heilbronner Weg Allgäu",
    "Hausbachklamm": "commons:Hausbach (Rothach)",
    "Mittag – Steineberg": "Steineberg Nagelfluhkette Gipfel",
    "Staufner Haus": "Hochgrat",
    "Grünten": "Grünten Berg",
    "Sipplinger Steilufer – Haldenhof": "commons:Sipplinger Dreieck Rotweilerberg",
    "Aachtobel + tour de Hohenbodman": "commons:Aachtobel Owingen",
    "Rappenlochschlucht – Staufensee – Alplochschlucht": "Rappenlochschlucht",
    "Ebenalp – grottes du Wildkirchli – Äscher – Seealpsee": "Äscher Wildkirchli",
    "Grande boucle Ebenalp – Äscher – Schäfler – Meglisalp – Seealpsee – Wasserauen": "Meglisalp",
    "Saxer Lücke – Fälensee": "Fälensee",
    "Traversée de la Nagelfluhkette": "commons:Nagelfluhkette",
    "Lünersee + Schesaplana": "Schesaplana",
    "Churfirsten : Chäserrugg / Hinterrugg": "Chäserrugg",
    "Walenseeweg": "Quinten SG",
    "Ruinaulta": "Ruinaulta",
    "Schienerberg": "Schienerberg",
    "Hoher Freschen": "Hoher Freschen",
    "Mittagsspitze": "Mittagsspitze Damüls",
    "Biberacher Hütte": "Biberacher Hütte",
    "Rheinfall": "Rheinfall",
    "Pfänder": "Pfänder Berg",
}


def get(url):
    """GET avec nouvelles tentatives sur 429 (Wikimedia limite le débit)."""
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 5:
                raise
            time.sleep(int(e.headers.get("Retry-After") or 0) or 5 * 2 ** attempt)


def api(lang, **params):
    host = "commons.wikimedia.org" if lang == "commons" else f"{lang}.wikipedia.org"
    url = f"https://{host}/w/api.php?" + urllib.parse.urlencode({"format": "json", **params})
    for attempt in range(6):
        data = json.loads(get(url))
        # Recherche surchargée : erreur dans le JSON, sans 429. Sans ce cas, elle passait pour « aucune image ».
        if data.get("error", {}).get("code") not in ("cirrussearch-too-busy-error", "maxlag", "ratelimited"):
            break
        time.sleep(5 * 2 ** attempt)
    if "error" in data:
        raise RuntimeError(f"{host} : {data['error'].get('info')}")
    return data


# Blasons, cartes, logos : ne montrent pas le paysage.
NOT_PHOTO = re.compile(r"(?i)wappen|coat|arms|karte|map|relief|logo|\.svg$|\.png$")
LANGS = ("de", "en", "fr")


def is_photo(f):
    return bool(f) and bool(re.search(r"(?i)\.jpe?g$", f)) and not NOT_PHOTO.search(f)


def chunks(xs, n=50):
    """L'API accepte 50 titres par requête : on groupe pour limiter les 429."""
    xs = list(xs)
    return [xs[i:i + n] for i in range(0, len(xs), n)]


def follow(q, titles):
    """{titre demandé: page} en suivant normalisations et redirections d'une réponse groupée."""
    alias = {x["from"]: x["to"] for x in q.get("normalized", []) + q.get("redirects", [])}
    pages = {p["title"]: p for p in q.get("pages", {}).values()}
    out = {}
    for t in titles:
        final = t
        for _ in range(3):  # normalisation puis redirection ; borné contre les boucles
            final = alias.get(final, final)
        if final in pages:
            out[t] = pages[final]
    return out


def exact_pages(lang, titles):
    """{requête: (titre, photo principale, id Wikidata)} pour les pages qui portent exactement ce nom."""
    out = {}
    for part in chunks(titles):
        q = api(lang, action="query", titles="|".join(part), redirects=1, prop="pageimages|pageprops",
                piprop="name", ppprop="disambiguation|wikibase_item", pilimit=50).get("query", {})
        for t, p in follow(q, part).items():
            props = p.get("pageprops", {})
            if "missing" not in p and "invalid" not in p and "disambiguation" not in props:
                out[t] = (p["title"], p.get("pageimage"), props.get("wikibase_item"))
    return out


def wikidata_images(qids):
    """{id Wikidata: image P18} : la photo choisie par les contributeurs, rarement un blason ou un portrait."""
    out = {}
    for part in chunks(sorted(qids)):
        ents = json.loads(get("https://www.wikidata.org/w/api.php?" + urllib.parse.urlencode(
            {"action": "wbgetentities", "ids": "|".join(part), "props": "claims", "format": "json"}))).get("entities", {})
        for qid, e in ents.items():
            files = [c["mainsnak"].get("datavalue", {}).get("value") for c in e.get("claims", {}).get("P18", [])]
            f = next((f for f in files if is_photo(f)), None)
            if f:
                out[qid] = f
    return out


def search_image(query):
    """Recherche une par une (lente), pour les requêtes sans page exacte.

    1. Une recherche Wikipédia, mais seulement si le titre trouvé contient le nom cherché :
       la recherche seule renvoyait un rottweiler pour Rottweil ou une footballeuse pour Engen.
    2. Sinon une recherche de photos dans Commons.
    Une requête préfixée « commons: » va directement à l'étape 2.
    """
    if not query.startswith("commons:"):
        word = query.split()[0].lower()
        for lang in ("de", "fr", "en"):
            data = api(lang, action="query", generator="search", gsrsearch=query, gsrlimit=3,
                       prop="pageimages", piprop="name", gsrnamespace=0)
            pages = sorted(data.get("query", {}).get("pages", {}).values(), key=lambda p: p["index"])
            for p in pages:
                if word in p["title"].lower() and is_photo(p.get("pageimage")):
                    return lang, p["title"], p["pageimage"]
    data = api("commons", action="query", list="search", srnamespace=6, srlimit=10,
               srsearch=query.removeprefix("commons:"))
    for hit in data.get("query", {}).get("search", []):
        name = hit["title"].removeprefix("File:")
        if is_photo(name):
            return "commons", hit["title"], name
    return None


def find_images(queries):
    """{requête: (source, titre, fichier)} : pages exactes et Wikidata en requêtes groupées, puis recherche."""
    plain = [q for q in queries if not q.startswith("commons:")]
    pages = {lang: exact_pages(lang, plain) for lang in LANGS}
    print(f"pages exactes : {sum(map(len, pages.values()))} (de/en/fr)")
    wd = wikidata_images({p[2] for found in pages.values() for p in found.values() if p[2]})
    found = {}
    for q in plain:
        for lang in LANGS:
            if q in pages[lang]:
                title, image, qid = pages[lang][q]
                f = wd.get(qid) or (image if is_photo(image) else None)
                if f:
                    found[q] = (lang, title, f)
                    break
    rest = [q for q in queries if q not in found]
    print(f"trouvées d'un coup : {len(found)} ; recherche une par une : {len(rest)}")
    for q in rest:
        try:
            hit = search_image(q)
        except RuntimeError as e:  # recherche toujours surchargée : on garde les autres, à relancer plus tard
            print(f"  ! {q} : {e}")
            continue
        print(f"  {'✓' if hit else '✗'} {q}" + (f" ← {hit[0]}:{hit[1]}" if hit else ""))
        if hit:
            found[q] = hit
    return found


def file_infos(filenames):
    """{fichier: (vignette, page source, auteur, licence)}, 50 fichiers par requête sur Commons."""
    out = {}
    strip = lambda meta, k: re.sub(r"<[^>]+>", "", meta.get(k, {}).get("value", "")).strip()
    for part in chunks(filenames):
        titles = [f"File:{f}" for f in part]
        q = api("commons", action="query", titles="|".join(titles), prop="imageinfo",
                iiprop="url|extmetadata", iiurlwidth=WIDTH).get("query", {})
        for f, t in zip(part, titles):
            p = follow(q, [t]).get(t, {})
            if p.get("imageinfo"):
                info = p["imageinfo"][0]
                meta = info.get("extmetadata", {})
                out[f] = (info["thumburl"], info["descriptionurl"], strip(meta, "Artist") or "inconnu",
                          strip(meta, "LicenseShortName") or "?")
    return out


def shrink(path):
    """Recompresse en JPEG léger (~70 Ko) pour garder le guide transportable."""
    from PIL import Image
    im = Image.open(path).convert("RGB")
    im.thumbnail((WIDTH, WIDTH))
    im.save(path, "JPEG", quality=78, optimize=True, progressive=True)


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower().translate(str.maketrans("äöüßéèà", "aouseea"))).strip("-")


def main():
    IMG_DIR.mkdir(exist_ok=True)
    index = json.loads(INDEX.read_text(encoding="utf-8")) if INDEX.exists() else {}
    build.collect()
    by_query = {}  # même requête (ex. la ville d'un événement) → même photo, téléchargée une fois
    for v in index.values():
        by_query.setdefault(v.get("query"), v)
    todo = {}  # requête → fiches
    for m in build.META:
        name = m["key"]
        query = QUERIES.get(name, m["img"])
        if name in index or query in SKIP:
            continue
        if query in by_query:
            index[name] = by_query[query]
        else:
            todo.setdefault(query, []).append(name)
    INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{sum(map(len, todo.values()))} fiches, {len(todo)} requêtes")
    found = find_images(list(todo))
    infos = file_infos({f for _, _, f in found.values()})
    for query, names in todo.items():
        if query not in found or found[query][2] not in infos:
            print(f"✗ {', '.join(names)} : aucune image")
            continue
        lang, page, filename = found[query]
        thumb, source, artist, lic = infos[filename]
        out = IMG_DIR / f"{slug(names[0])}.jpg"
        out.write_bytes(get(thumb))
        shrink(out)
        entry = {"file": f"images/{out.name}", "page": f"{lang}:{page}", "query": query,
                 "source": source, "artist": artist[:80], "license": lic}
        for name in names:
            index[name] = entry
            print(f"✓ {name} ← {lang}:{page}")
        INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
        time.sleep(1)


if __name__ == "__main__":
    assert slug("Höchsten") == "hochsten" and slug("Lünersee + Schesaplana") == "lunersee-schesaplana"
    assert follow({"normalized": [{"from": "a b", "to": "A b"}], "redirects": [{"from": "A b", "to": "C"}],
                   "pages": {"1": {"title": "C"}}}, ["a b"]) == {"a b": {"title": "C"}}
    main()
