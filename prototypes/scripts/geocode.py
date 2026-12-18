#!/usr/bin/env python3
"""Ajoute dans coords.json la position [lat, lon, pays] de chaque fiche qui n'en a pas (OpenStreetMap Nominatim).

Les entrées déjà présentes ne sont jamais modifiées : une correction à la main y reste.
Usage : python3 geocode.py        (1 requête par seconde, règle de Nominatim)
        python3 geocode.py --check (liste les positions incohérentes avec le temps de trajet)
        python3 geocode.py --drop-suspicious (retire les positions géocodées incohérentes)
"""
import json
import math
import re
import sys
import time
import urllib.parse
import urllib.request

import build

COORDS_FILE = build.DATA / "coords.json"
UA = {"User-Agent": "TravelGuideBuilder/0.1 (personal offline guide)"}
HOME = (47.677, 9.318)
# Zone de préférence (sud de l'Allemagne, Suisse, Vorarlberg/Tyrol), sans exclure le reste.
VIEWBOX = "5.9,49.6,12.6,45.8"


def coords_in_text(q):
    """Coordonnées écrites dans le guide : « 47°42'39" N, 9°19'54" E » ou « 47,741 N / 9,328 E »."""
    m = re.search(r"(\d+)°(\d+)'(\d+)\"\s*N,?\s*(\d+)°(\d+)'(\d+)\"\s*E", q)
    if m:
        a = [int(x) for x in m.groups()]
        return [round(a[0] + a[1] / 60 + a[2] / 3600, 4), round(a[3] + a[4] / 60 + a[5] / 3600, 4), "DE"]
    m = re.search(r"(\d+)[,.](\d+)\s*N\s*/\s*(\d+)[,.](\d+)\s*E", q)
    if m:
        return [float(f"{m.group(1)}.{m.group(2)}"), float(f"{m.group(3)}.{m.group(4)}"), "DE"]
    return None


def search(q):
    if pos := coords_in_text(q):
        return pos
    res = []
    for extra in ({"countrycodes": "de,at,ch,li"}, {}):  # d'abord la région, puis partout
        url = "https://nominatim.openstreetmap.org/search?" + urllib.parse.urlencode(
            {"q": q, "format": "jsonv2", "limit": 1, "addressdetails": 1, "viewbox": VIEWBOX,
             "accept-language": "de", **extra})
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
            res = json.load(r)
        time.sleep(1.1)
        if res:
            break
    if not res:
        return None
    hit = res[0]
    return [round(float(hit["lat"]), 4), round(float(hit["lon"]), 4), hit["address"].get("country_code", "").upper()]


def km(a, b):
    """Distance à vol d'oiseau (km)."""
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(h))


def suspicious(pos, minutes):
    """Vrai si la distance ne colle pas avec le trajet annoncé (~0,3 à 1,4 km par minute de route)."""
    if minutes >= 999:
        return km(HOME, pos) > 400
    d = km(HOME, pos)
    return d > minutes * 1.4 + 15 or (minutes > 60 and d < minutes * 0.15)


def main():
    coords = json.loads(COORDS_FILE.read_text(encoding="utf-8"))
    build.collect()
    if "--drop-suspicious" in sys.argv:  # retire les positions incohérentes pour les recalculer
        for m in build.META:
            pos = coords.get(m["key"])
            if pos and len(pos) > 2 and suspicious(pos, m["min"]):
                del coords[m["key"]]
                print("retiré :", m["key"])
        COORDS_FILE.write_text(json.dumps(coords, ensure_ascii=False, indent=1), encoding="utf-8")
        return
    if "--check" in sys.argv:
        for m in build.META:
            pos = coords.get(m["key"])
            if pos and suspicious(pos, m["min"]):
                print(f"? {m['tab']:9} {m['key'][:60]:60} {km(HOME, pos):5.0f} km pour {m['min']} min")
        return
    for m in build.META:
        if m["key"] in coords or not m["geo"]:
            continue
        pos = None
        for q in m["geo"]:
            hit = search(q)
            if hit and not suspicious(hit, m["min"]):
                pos = hit
                break
        if pos:
            coords[m["key"]] = pos
            COORDS_FILE.write_text(json.dumps(coords, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"✓ {m['key'][:60]} → {pos}")
        else:
            print(f"✗ {m['key'][:60]}")


if __name__ == "__main__":
    assert round(km((47.677, 9.318), (47.6779, 8.615))) == 53
    assert coords_in_text("47°42'39\" N, 9°19'54\" E") == [47.7108, 9.3317, "DE"]
    assert coords_in_text("≈ 47,741 N / 9,328 E")[:2] == [47.741, 9.328]
    assert not suspicious((47.6592, 9.1751), 55)
    assert suspicious((53.08, 8.8, "DE"), 60) and not suspicious((47.66, 9.17, "DE"), 40)
    main()
