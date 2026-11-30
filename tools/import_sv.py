#!/usr/bin/env python3
"""Recupere les noms de quetes francais deja memorises par d'autres addons.

Certains addons mettent en cache les titres de quetes lus dans le client, par identifiant
(ex. Darnassus47 : D47DB.observed[id].title). On les réutilise comme source de traduction
hors ligne, en complement du dump Guidelime_FR_Dump.

Usage : python3 tools/import_sv.py <dossier SavedVariables>
Sortie : glossaire/trad/machine/sv.json (section "quetes")
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GL = os.path.join(ROOT, "glossaire")


def main():
    if len(sys.argv) < 2:
        raise SystemExit("usage : python3 tools/import_sv.py <dossier WTF/Account/<COMPTE>/SavedVariables>")
    base = sys.argv[1]
    if not os.path.isdir(base):
        raise SystemExit("dossier introuvable : %s" % base)
    quest_ids = json.load(open(os.path.join(GL, "quest_ids.json"), encoding="utf-8"))
    by_id = {}
    for f in sorted(glob.glob(os.path.join(base, "*.lua"))):
        src = open(f, encoding="utf-8", errors="replace").read()
        for ident, title in re.findall(
                r'\[(\d+)\] = \{[^{}]*?\["title"\] = "((?:[^"\\]|\\.)*)"', src, re.S):
            by_id.setdefault(int(ident), title)
        # tables plates du type ["localizedTitles"]["frFR"][id] = "titre"
        i = src.find('["localizedTitles"]')
        if i >= 0:
            for ident, title in re.findall(r'\[(\d+)\] = "((?:[^"\\]|\\.)*)"', src[i:]):
                by_id.setdefault(int(ident), title)
    quetes = {}
    for title_en, qid in quest_ids.items():
        fr = by_id.get(qid)
        if fr:
            quetes[title_en] = fr

    # pas de section "noms" : les liens |Hitem:| des addons de sacs ne sont pas un appariement
    # fiable (Benedict's Chest -> « Caillou brut ») et les bases Guidelime font foi sur les noms
    path = os.path.join(GL, "trad", "machine", "sv.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump({"quetes": quetes}, open(path, "w", encoding="utf-8"),
              ensure_ascii=False, indent=0, sort_keys=True)
    print("recupere dans les SavedVariables : %d titres de quetes -> %s" % (len(quetes), path))


if __name__ == "__main__":
    main()
