#!/usr/bin/env python3
"""Importe le dump de noms localises produit par l'addon Guidelime_FR_Dump.

Usage : python3 tools/import_dump.py <SavedVariables/Guidelime_FR_Dump.lua>
        python3 tools/import_dump.py --selftest
Sortie : glossaire/trad/machine/client.json (fusionne comme les autres glossaires)
         sections "noms" (objets/PNJ) et "quetes" (titres de quetes)
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_fr import meme_nom  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GL = os.path.join(ROOT, "glossaire")


def nom_libre(name, fr, rev):
    """La valeur FR peut-elle revenir a ce nom ? Un appariement par identifiant rate fait porter a
    une bete le nom de l'objet qu'elle lache (« murlocs » -> « Aileron de murloc », « ornery
    galestrider » -> « Bâtonnet de domptage »). Plusieurs entites des bases peuvent partager une
    meme valeur FR : une seule qui porte notre nom suffit a valider la paire."""
    ens = rev.get(fr)
    return not ens or any(meme_nom(en, name) for en in ens)


def rivaux(name_ids):
    """Identifiant -> noms qui le revendiquent (voir partage())."""
    out = {}
    for name, key in name_ids.items():
        out.setdefault(key, []).append(name)
    return out


def partage(name, key, known, claims):
    """Un identifiant revendique par plusieurs noms n'en designe qu'un : sans nom anglais des bases
    pour trancher, aucun ne l'emporte (« Tephri Thriceforged » prenait le nom de « Bâton de marche »).
    Le singulier et le pluriel d'un meme nom ne sont pas deux rivaux."""
    if known:
        return False
    return any(not meme_nom(autre, name) for autre in claims.get(key, ()))


def pnj_nomme(name, fr):
    """Un PNJ sans nom anglais dans les bases ne se verifie que par son nom : il garde son prenom
    ou son nom (« Belandiel Farflight » -> « Belandiel Longvol »). Un vote de ligne qui accroche
    un objet a une creature (« apprentice's herb pouch » -> « Uualia Solcrête ») n'en partage
    aucun et tombe."""
    mots = lambda s: {m.lower() for m in re.findall(r"[A-Za-zÀ-ÿœŒ']{3,}", s)}
    return bool(mots(name) & mots(fr))


def propre(fr):
    """Le client prefixe les objets inutilises par « [INUTILISÉ] » : le crochet ouvrirait une
    balise dans le guide (« utiliser *[INUTILISÉ] Fiole rayée* » casse le fichier Lua). Un nom
    vide (« » pour un objectif non renseigne) masquerait la valeur des bases."""
    fr = re.sub(r"^\s*\[[^\]]*\]\s*", "", fr or "").strip()
    return "" if "[" in fr or "]" in fr else fr


def titre_de_quete(name, key, titres):
    """Le nom du guide est aussi un titre de quete connu, et l'identifiant n'est pas celui d'une
    quete : le dump accroche ce nom a un objet (« Saving Sunnyglade » -> « Souvenirs des
    fermiers »), alors que les dictionnaires de quetes donnent « Sauver Clairsoleil »."""
    return not key.startswith("quest:") and name.lower() in titres


def selftest():
    """Auto-controle du garde-fou : python3 tools/import_dump.py --selftest"""
    rev = {"Aileron de murloc": {"murloc fin"}, "Bâtonnet de domptage": {"taming rod"},
           "Bâton": {"staff"}, "Steak de loup": {"lean wolf flank", "lean wolf steak"},
           "Le Preneur d'images FX": {"super snapper fx"}}
    assert not nom_libre("murlocs", "Aileron de murloc", rev), "nom vole non detecte"
    assert not nom_libre("ornery galestrider", "Bâtonnet de domptage", rev)
    assert not nom_libre("quarter staff", "Bâton", rev), "objet voisin non detecte"
    assert nom_libre("Lean Wolf Flank", "Steak de loup", rev), "valeur FR partagee refusee a tort"
    assert nom_libre("Murloc Fin", "Aileron de murloc", rev), "casse/pluriel refuses a tort"
    assert nom_libre("Murloc Fins", "Aileron de murloc", rev), "pluriel refuse a tort"
    assert nom_libre("The Super Snapper FX", "Le Preneur d'images FX", rev), "article refuse a tort"
    assert nom_libre("Nom inconnu", "Une valeur neuve", rev)
    # identifiant revendique par deux noms : rejete, sauf si les bases confirment le nom
    claims = {"item:2495": ["walking stick", "tephri thriceforged"],
              "item:2947": ["small throwing knife", "small throwing knives"]}
    assert partage("tephri thriceforged", "item:2495", None, claims), "rival non detecte"
    assert not partage("tephri thriceforged", "item:2495", "Walking Stick", claims), \
        "confirmation des bases ignoree"
    assert not partage("small throwing knives", "item:2947", None, claims), \
        "singulier et pluriel pris pour deux rivaux"
    assert not partage("small throwing knife", "item:2947", None, claims)
    assert not partage("nom sans rival", "item:1", None, claims), "un nom seul est ecarte a tort"
    # le garde-fou « identifiant » compare avec la meme regle de pluriel que les autres
    assert meme_nom("Small Throwing Knife", "small throwing knives"), "pluriel en -ves non reconnu"
    assert not meme_nom("Walking Stick", "Tephri Thriceforged")
    # un PNJ sans nom anglais dans les bases n'est garde que s'il partage un mot avec le guide
    assert pnj_nomme("Belandiel Farflight", "Belandiel Longvol"), "PNJ renomme refuse a tort"
    assert pnj_nomme("Innkeeper Zizplink", "Aubergiste Zizplink"), "titre traduit refuse a tort"
    assert not pnj_nomme("apprentice's herb pouch", "Uualia Solcrête"), "vote sur une creature accepte"
    assert not pnj_nomme("zephrali greatstaff", "Falfaan Demivent"), "vote sur une creature accepte"
    # un nom du dump garde son crochet ou son vide hors du guide
    assert propre("[INUTILISÉ] Fiole rayée") == "Fiole rayée", "prefixe non retire"
    assert propre("  ") == "", "nom vide garde"
    assert propre("[A] B [C]") == "", "crochet interne garde"
    # un titre de quete connu ne prend pas le nom d'un objet ; une quete garde le sien
    titres = {"saving sunnyglade", "carnage"}
    assert titre_de_quete("Saving Sunnyglade", "item:266148", titres), "titre de quete accepte"
    assert titre_de_quete("Carnage", "item:280331", titres), "titre de quete accepte"
    assert not titre_de_quete("Saving Sunnyglade", "quest:94877", titres), "quete refusee a tort"
    assert not titre_de_quete("Chest", "questobj:95124#2", titres), "mot courant refuse a tort"
    print("selftest : OK")


def main():
    if "--selftest" in sys.argv:
        selftest()
        return 0
    if len(sys.argv) < 2:
        raise SystemExit("usage : python3 tools/import_dump.py <SavedVariables/Guidelime_FR_Dump.lua>")
    src = open(sys.argv[1], encoding="utf-8", errors="replace").read()
    dump = {"%s:%s" % (kind, ident): name for kind, ident, name in
            re.findall(r'\["(item|creature|quest):(\d+)"\] = "((?:[^"\\]|\\.)*)"', src)}
    for ident, name in re.findall(r'\["(questobj:\d+#\d+)"\] = "((?:[^"\\]|\\.)*)"', src):
        dump[ident] = name

    noms = {}
    name_ids = json.load(open(os.path.join(GL, "name_ids.json"), encoding="utf-8"))
    # les noms deja couverts par les bases Guidelime ne passent pas par l'appariement heuristique
    auto_noms = json.load(open(os.path.join(GL, "auto_noms.json"), encoding="utf-8"))
    auto_ids_path = os.path.join(GL, "auto_noms_ids.json")
    auto_ids = json.load(open(auto_ids_path, encoding="utf-8")) if os.path.exists(auto_ids_path) else {}
    en_ids_path = os.path.join(GL, "en_ids.json")
    en_ids = json.load(open(en_ids_path, encoding="utf-8")) if os.path.exists(en_ids_path) else {}
    # nom FR -> noms anglais des bases qui le portent, pour reperer une paire qui vole un nom
    rev = {}
    for en, fr in auto_noms.items():
        rev.setdefault(fr, set()).add(en)
    dirty = re.compile(r"[0-9:/|;]")
    # un objectif de quete rend parfois une consigne (« Parler a l'ouvrier ») la ou le guide
    # attend un nom : on la refuse plutot que de l'afficher a la place du nom
    verbe = re.compile(r"^(Parler|Tuer|Utiliser|Récupérer|Recuperer|Apporter|Rendre|Aller|"
                       r"Chercher|Trouver|Détruire|Detruire|Ouvrir|Cliquer|Collecter|Récolter|"
                       r"Lire|Suivre|Escorter|Sauver|Aider|Ramener|Livrer|Attendre|Voir)\b")
    claims = rivaux(name_ids)
    quest_ids = json.load(open(os.path.join(GL, "quest_ids.json"), encoding="utf-8"))
    titres = {t.lower() for t in quest_ids}
    # un compteur par cause : un nom reste en anglais pour trois raisons differentes, et la
    # correction n'est pas la meme
    ecartes = {"identifiant": 0, "partage": 0, "nom vole": 0, "vote": 0, "titre": 0}
    details = []  # (cause, nom, identifiant, valeur FR) : le compteur seul ne dit pas quoi corriger
    for name, key in name_ids.items():
        if name.lower() in auto_noms:
            continue
        # l'identifiant courant donne deja le nom FR par les bases Guidelime : le dump n'apporte
        # qu'une valeur d'un appariement plus ancien (« Khardan » -> « Bâton court »)
        if name in auto_ids:
            continue
        fr = propre(dump.get(key))
        if not fr:
            continue
        # un objectif de quete ne doit fournir qu'un nom propre, pas "Tuer X: 20/20" ni
        # une phrase entiere ("Aider le Puant a recolter les Feuilles de Haricots des marais"),
        # ni une consigne ("Parler a l'ouvrier" pour « Peasant »)
        if key.startswith("questobj:"):
            if dirty.search(fr) or verbe.search(fr) \
                    or abs(len(fr.split()) - len(name.split())) > 2:
                continue
        # l'identifiant porte un autre nom anglais dans les bases : la paire est fausse
        known = en_ids.get(key)
        if known and not meme_nom(known, name):
            ecartes["identifiant"] += 1
            details.append(("identifiant", name, key, fr))
            continue
        # plusieurs noms se disputent cet identifiant et les bases ne tranchent pas
        if partage(name, key, known, claims):
            ecartes["partage"] += 1
            details.append(("partage", name, key, fr))
            continue
        # la valeur FR appartient deja a un autre nom des bases : la paire est fausse
        if not nom_libre(name, fr, rev):
            ecartes["nom vole"] += 1
            details.append(("nom vole", name, key, fr))
            continue
        # un PNJ dont l'identifiant n'a pas de nom anglais dans les bases ne peut etre verifie
        # que par son nom : un PNJ garde son prenom ou son nom (« Belandiel Farflight » ->
        # « Belandiel Longvol »), un vote de ligne qui accroche un objet a une creature non
        # (« apprentice's herb pouch » -> « Uualia Solcrête »)
        if key.startswith("creature:") and not known:
            if not pnj_nomme(name, fr):
                ecartes["vote"] += 1
                details.append(("vote", name, key, fr))
                continue
        # un nom du guide qui est aussi un titre de quete connu ne prend pas le nom d'un objet :
        # le titre est deja traduit par les dictionnaires de quetes (« Saving Sunnyglade » ->
        # « Sauver Clairsoleil », pas « Souvenirs des fermiers »)
        if titre_de_quete(name, key, titres):
            ecartes["titre"] += 1
            details.append(("titre", name, key, fr))
            continue
        noms[name] = fr

    # tout identifiant dumpe dont on connait le nom anglais (base Guidelime) devient une paire EN->FR
    if en_ids:
        for key, en in en_ids.items():
            fr = propre(dump.get(key))
            if fr and en not in noms:
                noms[en] = fr

    quetes = {}
    for title, qid in quest_ids.items():
        fr = (dump.get("quest:%d" % qid) or "").strip()
        if fr:
            quetes[title] = fr

    path = os.path.join(GL, "trad", "machine", "client.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump({"noms": noms, "quetes": quetes}, open(path, "w", encoding="utf-8"),
              ensure_ascii=False, indent=0, sort_keys=True)
    print("importes depuis le client : %d noms, %d titres de quetes | ecartes : %d identifiant,"
          " %d partage, %d nom vole, %d vote, %d titre -> %s"
          % (len(noms), len(quetes), ecartes["identifiant"], ecartes["partage"],
             ecartes["nom vole"], ecartes["vote"], ecartes["titre"], path))
    # une paire ecartee est peut-etre juste : nommer les 20 premieres, comme build_fr.py
    for cause, nom, key, fr in details[:20]:
        print("  ecarte (%s) %-30r %-16s %r" % (cause, nom, key, fr))
    if len(details) > 20:
        print("  ... et %d autre(s)" % (len(details) - 20))


if __name__ == "__main__":
    main()
