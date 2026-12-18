#!/usr/bin/env python3
"""Relève une fois la note Google (sur 5) de chaque lieu, dans ratings.json, puis écrit ratings.js pour v2.html.

Les lieux déjà présents dans ratings.json sont sautés : une correction à la main y reste,
et « null » y marque un lieu sans note à ne pas rechercher.
Usage : GOOGLE_PLACES_KEY=... python3 fetch_ratings.py   (sans clé : régénère seulement ratings.js)
"""
import json
import math
import os
import time
import urllib.request

import build

INDEX = build.DATA / "ratings.json"
OUT = build.DATA / "ratings.js"
URL = "https://places.googleapis.com/v1/places:searchText"
FIELDS = "places.displayName,places.location,places.rating,places.userRatingCount,places.googleMapsUri"
MAX_KM = 5  # au-delà, Google a trouvé un homonyme ailleurs : pas de note plutôt qu'une fausse
SKIP_CATS = {"fetes"}  # événements datés : pas de fiche Google


def places():
    """Toutes les fiches de data.js et fiches.js (JSON derrière une affectation JS)."""
    data = (build.DATA / "data.js").read_text(encoding="utf-8")
    out = json.loads(data[data.index("{"):data.rindex("}") + 1])["places"]
    gen = (build.DATA / "fiches.js").read_text(encoding="utf-8")
    return out + json.loads(gen[gen.index("["):gen.rindex("]") + 1])


def km(a, b):
    """Distance à vol d'oiseau, assez précise à cette échelle."""
    dx = (a[1] - b[1]) * 111.32 * math.cos(math.radians(a[0]))
    return math.hypot(dx, (a[0] - b[0]) * 110.57)


def search(key, p):
    body = {"textQuery": p["title"], "languageCode": "fr", "maxResultCount": 1,
            "locationBias": {"circle": {"center": {"latitude": p["lat"], "longitude": p["lng"]}, "radius": MAX_KM * 1000}}}
    req = urllib.request.Request(URL, json.dumps(body).encode(), method="POST", headers={
        "Content-Type": "application/json", "X-Goog-Api-Key": key, "X-Goog-FieldMask": FIELDS})
    with urllib.request.urlopen(req, timeout=30) as r:
        hits = json.loads(r.read()).get("places", [])
    if not hits or "rating" not in hits[0]:
        return None
    h = hits[0]
    if km((p["lat"], p["lng"]), (h["location"]["latitude"], h["location"]["longitude"])) > MAX_KM:
        print(f"  ✗ trop loin : {h['displayName']['text']}")
        return None
    return {"rating": h["rating"], "count": h.get("userRatingCount", 0), "name": h["displayName"]["text"],
            "url": h["googleMapsUri"], "date": time.strftime("%Y-%m")}


def main():
    index = json.loads(INDEX.read_text(encoding="utf-8")) if INDEX.exists() else {}
    key = os.environ.get("GOOGLE_PLACES_KEY")
    if key:
        todo = [p for p in places() if p["id"] not in index and p["cat"] not in SKIP_CATS and p.get("lat") is not None]
        print(f"{len(todo)} lieux à chercher")
        for p in todo:
            index[p["id"]] = search(key, p)
            r = index[p["id"]]
            print(f"{'✓' if r else '✗'} {p['title']}" + (f" ← {r['name']} {r['rating']} ({r['count']})" if r else ""))
            INDEX.write_text(json.dumps(index, ensure_ascii=False, indent=1), encoding="utf-8")
    else:
        print("GOOGLE_PLACES_KEY absent : ratings.js régénéré sans nouvelle recherche")
    found = {k: v for k, v in index.items() if v}
    OUT.write_text("// Généré par scripts/fetch_ratings.py — ne pas éditer.\n"
                   f"window.RATINGS = {json.dumps(found, ensure_ascii=False)};\n", encoding="utf-8")
    print(f"{len(found)} notes dans ratings.js")


if __name__ == "__main__":
    assert round(km((47.677, 9.318), (47.692, 9.271)), 1) == 3.9  # Hagnau → Meersburg
    main()
