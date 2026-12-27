#!/usr/bin/env python3
"""Ajoute la base QuestieDB (l10n frFR Forever) comme source machine, hors reseau au build.

QuestieDB sert ses donnees en Lua brut sur son depot, au tag epingle ci-dessous :
  l10n/Forever/lookup{Npcs,Items,Objects,Quests}/frFR.lua  -> noms FR, par identifiant
  data/Forever/forever{Npc,Item,Object,Quest}DB.lua        -> noms EN, par identifiant
La jointure par identifiant donne un dictionnaire nom anglais -> nom frFR, filtre sur les noms
et les titres cites par les guides. La l10n Forever de Questie garde parfois les noms propres
anglais (« Continuer vers Stormwind », « Garde de Stormwind ») : ce fichier est la source machine
la moins prioritaire (MACHINE_ORDRE dans build_fr.py) et ne remplace jamais le dump client.

Usage : python3 tools/questie_names.py [--cache DOSSIER]
Sortie : glossaire/trad/machine/questie.json (sections "noms" et "quetes")
"""
import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_fr import MACHINE_ORDRE  # noqa: E402

GL = os.path.join(ROOT, "glossaire")
OUT = os.path.join(GL, "trad", "machine", "questie.json")
TAG = "v1.1.16"
BASE = "https://raw.githubusercontent.com/Questie/QuestieDB/%s/" % TAG
AGENT = "Mozilla/5.0 (X11; Linux x86_64)"
ENTITES = (("lookupNpcs", "foreverNpcDB"), ("lookupItems", "foreverItemDB"),
           ("lookupObjects", "foreverObjectDB"))
QUETES = ("lookupQuests", "foreverQuestDB")


def fetch(url, tries=3):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": AGENT})
            return urllib.request.urlopen(req, timeout=60).read().decode("utf-8", "replace")
        except (urllib.error.URLError, OSError):
            if i + 1 == tries:
                raise
            time.sleep(2)


def lire_table(texte):
    """{identifiant: premier champ texte} d'une table Lua de QuestieDB : `[12] = {"Nom", ...}`
    cote l10n, `[12] = {'Nom', ...}` cote anglais, `[12] = "Nom"` pour les objets."""
    out = {}
    for ligne in texte.splitlines():
        ligne = ligne.strip()
        if not ligne.startswith("["):
            continue
        try:
            ident = int(ligne[1:ligne.index("]")])
            reste = ligne.split("=", 1)[1].strip()
        except (ValueError, IndexError):
            continue
        if reste.startswith("{"):
            reste = reste[1:].strip()
        if not reste or reste[0] not in "\"'":
            continue
        quote, buf, i = reste[0], [], 1
        while i < len(reste):
            c = reste[i]
            if c == "\\":
                buf.append(reste[i + 1] if i + 1 < len(reste) else "")
                i += 2
                continue
            if c == quote:
                break
            buf.append(c)
            i += 1
        out[ident] = "".join(buf)
    return out


def apparier(en, fr):
    """{nom anglais minuscule: nom frFR} par identifiant. Un nom porte par deux identifiants
    aux traductions differentes est ecarte : l'appariement serait arbitraire."""
    out, conflits = {}, 0
    for ident, nom in en.items():
        fr_nom = fr.get(ident)
        if not fr_nom:
            continue
        cle = nom.lower()
        if cle in out and out[cle] != fr_nom:
            conflits += 1
            out[cle] = None
        elif cle not in out:
            out[cle] = fr_nom
    return {k: v for k, v in out.items() if v}, conflits


def trouver(nom, dico):
    """Nom frFR d'un nom anglais, ou None. Correspondance exacte seulement : le pluriel d'un nom
    que la base n'a qu'au singulier est accorde par build_fr.py, apres les bases Guidelime (la
    valeur singuliere de Questie peut etre fausse : « Montagnard d'Ironforge » au lieu de
    « Montagnard de Forgefer », que le dump client porte)."""
    return dico.get(nom.lower())


def cles_verifiees():
    """Cles (minuscules) que les sources machine plus prioritaires portent deja : le dump client
    garde parfois une casse differente (« faded photograph »), et une cle Questie ecrite comme le
    guide la masquerait (build_fr.py ne retombe sur la casse ignoree qu'apres)."""
    out = set()
    for nom in MACHINE_ORDRE[1:]:
        chemin = os.path.join(GL, "trad", "machine", nom)
        if os.path.exists(chemin):
            data = json.load(open(chemin, encoding="utf-8"))
            for section in ("noms", "quetes"):
                out |= {k.lower() for k in data.get(section) or {}}
    return out


def filtrer(cles, dico_noms, dico_quetes, prises=frozenset()):
    noms = {}
    for nom in cles["noms"]:
        if nom.lower() in prises:
            continue
        fr = trouver(nom, dico_noms)
        if fr:
            noms[nom] = fr
    quetes = {}
    for titre in cles["quetes"]:
        if titre.lower() in prises:
            continue
        fr = dico_quetes.get(titre.lower())
        if fr:
            quetes[titre] = fr
    return noms, quetes


def telecharger(cache):
    """(noms, quetes) : dictionnaires nom anglais minuscule -> nom frFR, par type d'entite."""
    os.makedirs(cache, exist_ok=True)

    def lire(nom):
        chemin = os.path.join(cache, nom)
        if not os.path.exists(chemin):
            texte = fetch(BASE + nom)
            os.makedirs(os.path.dirname(chemin), exist_ok=True)
            open(chemin, "w", encoding="utf-8").write(texte)
        return open(chemin, encoding="utf-8").read()

    noms, conflits = {}, 0
    for dossier_fr, fichier_en in ENTITES:
        d, c = apparier(lire_table(lire("data/Forever/%s.lua" % fichier_en)),
                        lire_table(lire("l10n/Forever/%s/frFR.lua" % dossier_fr)))
        conflits += c
        for k, v in d.items():
            noms.setdefault(k, v)
    dossier_fr, fichier_en = QUETES
    quetes, c = apparier(lire_table(lire("data/Forever/%s.lua" % fichier_en)),
                         lire_table(lire("l10n/Forever/%s/frFR.lua" % dossier_fr)))
    conflits += c
    if conflits:
        print("noms portes par plusieurs identifiants aux traductions differentes, ecartes :",
              conflits)
    return noms, quetes


def selftest():
    """Auto-controle hors reseau : python3 tools/questie_names.py --selftest"""
    table = lire_table("""return {
[3] = {"Devoreur",nil},
[25] = "Vieille epee courte",
[54] = {'Corina Steele','Fabricant d\\'armes'},
[55] = {"Nom \\"cite\\"",nil},
""")
    assert table == {3: "Devoreur", 25: "Vieille epee courte", 54: "Corina Steele",
                     55: 'Nom "cite"'}, table
    # appariement par identifiant : l'anglais porte la cle, le frFR la valeur ; un nom porte par
    # deux identifiants aux traductions differentes est ecarte, pas tranche au hasard
    d, conflits = apparier({1: "Flesh Eater", 2: "Kobold Vermin", 3: "Ambiguous", 4: "Ambiguous"},
                           {1: "Devoreur", 2: "Vermine kobold", 3: "Un", 4: "Deux", 9: "Orphelin"})
    assert d == {"flesh eater": "Devoreur", "kobold vermin": "Vermine kobold"}, d
    assert conflits == 1, conflits
    # correspondance exacte : un pluriel absent de la base reste a build_fr.py
    assert trouver("Kobold Vermin", d) == "Vermine kobold"
    assert trouver("Flesh Eaters", d) is None
    assert trouver("Absent", d) is None
    # le filtre ne garde que ce que les guides citent, et pas une cle que le dump client porte
    # deja sous une autre casse (« faded photograph ») : elle masquerait sa valeur
    noms, quetes = filtrer({"noms": ["Kobold Vermin", "Absent", "Flesh Eater"],
                            "quetes": ["La griffe"]},
                           d, {"la griffe": "La griffe de Serres-tranchantes"},
                           {"flesh eater"})
    assert noms == {"Kobold Vermin": "Vermine kobold"}, noms
    assert quetes == {"La griffe": "La griffe de Serres-tranchantes"}, quetes
    # questie.json reste la premiere source machine, donc la moins prioritaire
    assert MACHINE_ORDRE[0] == "questie.json", MACHINE_ORDRE
    # l'URL pointe le tag epingle, pas la branche mobile
    assert BASE.startswith("https://raw.githubusercontent.com/Questie/QuestieDB/v1.1.16/")
    print("selftest : OK")


def main():
    p = argparse.ArgumentParser(
        description="Ajoute la base QuestieDB (l10n frFR Forever) comme source machine.")
    p.add_argument("--cache", default="/tmp/questiedb-fr",
                   help="dossier des fichiers QuestieDB telecharges (reutilises ensuite)")
    p.add_argument("--selftest", action="store_true", help="auto-controle hors reseau")
    args = p.parse_args()
    if args.selftest:
        selftest()
        return 0
    cles = json.load(open(os.path.join(GL, "cles.json"), encoding="utf-8"))
    dico_noms, dico_quetes = telecharger(args.cache)
    noms, quetes = filtrer(cles, dico_noms, dico_quetes, cles_verifiees())
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump({"noms": noms, "quetes": quetes}, open(OUT, "w", encoding="utf-8"),
              ensure_ascii=False, indent=0, sort_keys=True)
    print("noms apparies : %d / %d | titres apparies : %d / %d -> %s"
          % (len(noms), len(cles["noms"]), len(quetes), len(cles["quetes"]), OUT))


if __name__ == "__main__":
    main()
