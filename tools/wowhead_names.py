#!/usr/bin/env python3
"""Complete les noms restants avec la base Wowhead Forever (locale frFR).

Wowhead n'expose pas d'API publique : on utilise les deux endpoints JSON que sert son site.
  https://www.wowhead.com/forever/search/suggestions-template?q=<nom>  -> id + type (JSON)
  https://nether.wowhead.com/forever/tooltip/<type>/<id>?locale=frFR   -> nom localise
Le nom anglais du tooltip sert de verification (search renvoie aussi des homonymes).

Usage : python3 tools/wowhead_names.py [--limit N] [--delay S] [--check [--limit N]]
Sortie : glossaire/trad/machine/wowhead.json (section "noms"), fusionne par build_fr.py.
         --quetes : glossaire/trad/machine/wowhead-quetes.json (section "quetes")
"""
import argparse
import contextlib
import io
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_fr import RANK, Translator, meme_nom, pluralize_fr, singular_candidates  # noqa: E402

GL = os.path.join(ROOT, "glossaire")
OUT = os.path.join(GL, "trad", "machine", "wowhead.json")
OUT_QUETES = os.path.join(GL, "trad", "machine", "wowhead-quetes.json")
SEARCH = "https://www.wowhead.com/forever/search/suggestions-template?q=%s"
TOOLTIP = "https://nether.wowhead.com/forever/tooltip/%s/%s?locale=%s"
AGENT = "Mozilla/5.0 (X11; Linux x86_64)"
KINDS = {"NPC": "npc", "Item": "item", "Quest": "quest", "Spell": "spell", "Object": "object"}
DELAY = 0.3
PAUSE = 90


class Blocked(Exception):
    """Wowhead a renvoye 403 : on s'arrete et on reprend plus tard (les noms resolus sont gardes)."""


def fetch(url, tries=2):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": AGENT})
            return urllib.request.urlopen(req, timeout=25).read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code == 403:
                raise Blocked(url)
            if i + 1 == tries:
                return None
            time.sleep(1.5)
        except (urllib.error.URLError, OSError):
            if i + 1 == tries:
                return None
            time.sleep(1.5)
    return None


def suggest(name):
    """Candidats (type tooltip, id, nom anglais) renvoyes par la recherche Wowhead."""
    body = fetch(SEARCH % urllib.parse.quote(name))
    time.sleep(DELAY)
    if not body:
        return []
    try:
        results = (json.loads(body) or {}).get("results", [])
    except ValueError:
        return []
    return [(KINDS[r["typeName"]], str(r["id"]), r.get("name", ""))
            for r in results if r.get("typeName") in KINDS]


def tooltip(kind, ident, locale):
    body = fetch(TOOLTIP % (kind, ident, locale))
    time.sleep(DELAY)
    if not body:
        return None
    try:
        name = (json.loads(body) or {}).get("name") or None
    except ValueError:
        return None
    # Wowhead entoure de crochets les objets interactifs ([Brazier of Embersight]) : un crochet
    # dans la traduction casserait les balises du guide
    return name.strip("[]").strip() if name else None


def resolve(name, known, keys, en_ids):
    """Nom FR d'un nom anglais, ou None. `known` = identifiant deja apparie (name_ids.json)."""
    # "Fireball (Rank 2)" : Wowhead ne connait que le sort de base, le client ajoute le rang
    m = RANK.match(name)
    if m:
        fr = resolve(m.group(1), None, keys, en_ids)
        return None if fr is None else "%s (rang %s)" % (fr, m.group(2))
    if known:
        kind, ident = known.split(":")
        tkind = {"creature": "npc", "item": "item"}.get(kind)
        # le nom anglais de la base Guidelime (en_ids.json) suffit a verifier, sans requete
        if tkind and meme_nom(en_ids.get(known, ""), name):
            fr = tooltip(tkind, ident, "frFR")
            if fr:
                return fr
    # 3 candidats au plus : chaque essai est une requete reseau
    for cand in ([name] + singular_candidates(name))[:3]:
        hits = [c for c in suggest(cand) if meme_nom(c[2], cand)]
        for kind, ident, _ in hits[:3]:
            fr = tooltip(kind, ident, "frFR")
            if fr:
                return pluralize_fr(fr) if cand != name else fr
    return None


def retenus(resultats, titre):
    """(type, id) des resultats dont le nom anglais est bien le titre cherche : la recherche
    renvoie aussi des homonymes et des titres voisins, un titre faux vaut mieux qu'un titre
    invente."""
    return [(kind, ident) for kind, ident, nom in resultats
            if kind == "quest" and meme_nom(nom, titre)]


def resolve_quest(titre):
    """Titre de quete FR, ou None. Meme garde-fou que pour les noms : le titre anglais renvoye
    doit etre celui cherche."""
    for cand in ([titre] + singular_candidates(titre))[:2]:
        for kind, ident in retenus(suggest(cand), cand)[:3]:
            fr = tooltip(kind, ident, "frFR")
            if fr:
                return fr
    return None


def filtre_liste(cibles, noms):
    """Noms d'une liste de verification : ceux que les guides utilisent, dans l'ordre du fichier,
    et ceux qu'aucun guide n'utilise — a signaler, sinon la liste les tait."""
    connus = set(noms)
    ordonnes, ignores = [], []
    for n in cibles:
        if n in connus:
            if n not in ordonnes:
                ordonnes.append(n)
        elif n not in ignores:
            ignores.append(n)
    return ordonnes, ignores


def suspect(name, fr, keys):
    """Entree client douteuse : un objectif de quete n'est pas un nom propre."""
    if not keys.get(name.lower(), "").startswith("questobj:"):
        return False
    return abs(len(fr.split()) - len(name.split())) > 2 or any(c in fr for c in "0123456789:/|;")


def check(keys, en_ids, limit):
    """Divergences entre les noms Wowhead FR et le dump client (machine/client.json)."""
    client = json.load(open(os.path.join(GL, "trad", "machine", "client.json"),
                            encoding="utf-8"))["noms"]
    bad = [(n, fr) for n, fr in sorted(client.items()) if suspect(n, fr, keys)]
    print("entrees client suspectes (sans reseau) :", len(bad))
    for n, fr in bad:
        print("   %-32r %r" % (n, fr))
    names = sorted(client)[:limit]
    print("\ncomparaison Wowhead / client sur %d noms :" % len(names))
    same = diff = miss = 0
    for n in names:
        try:
            fr = resolve(n, keys.get(n.lower()), keys, en_ids)
        except Blocked:
            print("  403 de Wowhead : comparaison interrompue")
            break
        if not fr:
            miss += 1
        elif fr == client[n]:
            same += 1
        else:
            diff += 1
            print("   DIFF %-32r client=%r wowhead=%r" % (n, client[n], fr))
    print("identiques : %d | differents : %d | non resolus : %d" % (same, diff, miss))


def parser():
    """Arguments de la ligne de commande ; argparse refuse un argument inconnu ou sans valeur."""
    p = argparse.ArgumentParser(
        description="Complete les noms restants via la base Wowhead Forever (locale frFR).")
    p.add_argument("--delay", type=float, default=DELAY, help="pause entre deux requetes (s)")
    p.add_argument("--limit", type=int, default=0, help="nombre de noms a interroger")
    p.add_argument("--tous", action="store_true",
                   help="interroger aussi les noms deja resolus par les bases Guidelime")
    p.add_argument("--liste",
                   help="fichier de noms (un par ligne) : ne verifier que ceux-la, dans cet ordre")
    p.add_argument("--check", action="store_true", help="comparer Wowhead au dump client")
    p.add_argument("--quetes", action="store_true",
                   help="resoudre les titres de quetes au lieu des noms")
    p.add_argument("--selftest", action="store_true", help="auto-controle hors reseau")
    return p


def selftest():
    """Auto-controle hors reseau : python3 tools/wowhead_names.py --selftest"""
    p = parser()
    assert p.parse_args(["--limit", "5", "--delay", "0.1"]).limit == 5
    assert p.parse_args(["--check"]).check
    assert p.parse_args(["--quetes"]).quetes
    assert p.parse_args(["--tous", "--liste", "x.txt"]).tous
    assert p.parse_args(["--liste", "x.txt"]).liste == "x.txt"
    # une liste de verification garde l'ordre du fichier, sans doublon, et nomme les noms que
    # les guides n'utilisent pas au lieu de les taire
    assert filtre_liste(["B", "X", "A", "B"], {"A", "B"}) == (["B", "A"], ["X"])
    assert filtre_liste(["Z"], {"A"}) == ([], ["Z"])
    # le titre retenu est celui dont le nom anglais est bien celui cherche : un homonyme, un
    # titre voisin ou une autre sorte d'entite sont refuses
    faux = [("quest", "1", "Blight No More"), ("quest", "2", "Something Else"),
            ("npc", "3", "Blight No More")]
    assert retenus(faux, "Blight No More") == [("quest", "1")], retenus(faux, "Blight No More")
    assert retenus(faux, "Blight No") == [], "titre voisin accepte"
    assert retenus(faux, "Something Else") == [("quest", "2")], "titre exact refuse"
    # l'URL de recherche encode le titre
    assert (SEARCH % urllib.parse.quote("Blight No More")).endswith("q=Blight%20No%20More")
    # argparse ecrit son usage sur stderr : on le fait taire, la CI n'a pas a le lire
    with contextlib.redirect_stderr(io.StringIO()):
        for mauvais in (["--bidon"], ["--delay"]):
            try:
                p.parse_args(mauvais)
            except SystemExit:
                pass
            else:
                raise AssertionError("%s : refus attendu" % mauvais)
    print("selftest : OK")


def quetes(limit=0):
    """Complete les titres de quetes restants via Wowhead frFR : meme garde-fou que les noms,
    sortie dans le palier machine (wowhead-quetes.json)."""
    t = Translator()
    done = {}
    if os.path.exists(OUT_QUETES):
        done = json.load(open(OUT_QUETES, encoding="utf-8")).get("quetes", {})
    todo = [q for q in sorted(t.cles["quetes"], key=lambda q: -t.cles["quetes"][q])
            if t.resolve_quest(q) is None and q not in done]
    if limit:
        todo = todo[:limit]
    print("titres a interroger :", len(todo), "| deja resolus par Wowhead :", len(done))

    def save():
        os.makedirs(os.path.dirname(OUT_QUETES), exist_ok=True)
        json.dump({"quetes": done}, open(OUT_QUETES, "w", encoding="utf-8"),
                  ensure_ascii=False, indent=0, sort_keys=True)

    trouve = 0
    for i, titre in enumerate(todo, 1):
        for _ in range(4):
            try:
                fr = resolve_quest(titre)
                break
            except Blocked:
                print("  403 de Wowhead : pause de %d s" % PAUSE)
                save()
                time.sleep(PAUSE)
        else:
            print("  403 persistant apres %d titres : arret, relancer plus tard" % i)
            break
        if fr:
            done[titre] = fr
            trouve += 1
        if i % 25 == 0 or i == len(todo):
            print("  %d/%d | resolus %d | echecs %d" % (i, len(todo), trouve, i - trouve))
            save()
    save()
    print("titres resolus via Wowhead :", len(done), "->", OUT_QUETES)
    return 0


def main():
    global DELAY
    args = parser().parse_args()
    if args.selftest:
        selftest()
        return 0
    DELAY = args.delay
    limit = args.limit
    keys = json.load(open(os.path.join(GL, "name_ids.json"), encoding="utf-8"))
    en_ids = json.load(open(os.path.join(GL, "en_ids.json"), encoding="utf-8"))
    if args.check:
        check(keys, en_ids, limit or 100)
        # « --check --quetes » : la comparaison d'abord, puis les titres, comme le documente
        # README-FR.md ; sans --quetes on s'arrete la
        if not args.quetes:
            return
    if args.quetes:
        return quetes(limit)
    t = Translator()
    done = {}
    if os.path.exists(OUT):
        done = json.load(open(OUT, encoding="utf-8")).get("noms", {})
        # une traduction contenant un crochet casserait les balises du guide
        done = {k: v for k, v in done.items() if "[" not in v and "]" not in v}
    # les noms les plus cites d'abord : un PNJ vu 40 fois compte plus qu'un fragment vu une fois,
    # et un --limit sert alors les noms qui pesent vraiment dans les guides
    todo = [n for n in sorted(t.cles["noms"], key=lambda n: -t.cles["noms"][n])
            if (args.tous or args.liste or t.resolve_name(n) is None) and n not in done]
    if args.liste:
        # verification ciblee : ces noms-la seulement, dans l'ordre du fichier (un nom par ligne)
        cibles = [l.strip() for l in open(args.liste, encoding="utf-8") if l.strip()]
        ordonnes, ignores = filtre_liste(cibles, t.cles["noms"])
        if ignores:
            print("noms du fichier absents des guides, non verifies :", len(ignores))
            for n in ignores:
                print("   ", n)
        ordre = {n: i for i, n in enumerate(ordonnes)}
        todo = sorted([n for n in todo if n in ordre], key=lambda n: ordre[n])
    if limit:
        todo = todo[:limit]
    print("noms a interroger :", len(todo), "| deja resolus par Wowhead :", len(done))

    def save():
        os.makedirs(os.path.dirname(OUT), exist_ok=True)
        json.dump({"noms": done}, open(OUT, "w", encoding="utf-8"),
                  ensure_ascii=False, indent=0, sort_keys=True)

    found = 0
    for i, name in enumerate(todo, 1):
        for attempt in range(4):
            try:
                fr = resolve(name, keys.get(name.lower()), keys, en_ids)
                break
            except Blocked:
                print("  403 de Wowhead : pause de %d s" % PAUSE)
                # sauver avant la pause : une interruption pendant l'attente ne doit rien perdre
                save()
                time.sleep(PAUSE)
        else:
            print("  403 persistant apres %d noms : arret, relancer plus tard" % i)
            break
        if fr:
            done[name] = fr
            found += 1
        if i % 25 == 0 or i == len(todo):
            print("  %d/%d | resolus %d | echecs %d" % (i, len(todo), found, i - found))
            save()
    save()
    print("noms resolus via Wowhead :", len(done), "->", OUT)


if __name__ == "__main__":
    main()
