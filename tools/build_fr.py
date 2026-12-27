#!/usr/bin/env python3
"""Genere l'addon FR a partir des guides EN + du glossaire.

Usage : python3 tools/build_fr.py
Sortie : Guidelime_ResurrectedXP_Forever_Alliance_FR/ + RAPPORT-traduction.md
"""
import contextlib
import glob
import io
import json
import os
import re
import shutil
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from addon import ADDON, OUT, TOC, DIRS  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GL = os.path.join(ROOT, "glossaire")
# paliers fusionnes dans cet ordre : une cle du palier suivant ecrase celle du precedent. Le nom du
# fichier ne porte donc aucune priorite — seule la section, pour retrouver un lot dans un `ls`.
MANUEL = "manuel"          # traductions ecrites a la main
MACHINE = "machine"        # bases Guidelime, Wowhead, dump client : la reference d'affichage
CORRECTION = "correction"  # corrections assumees d'une source machine (chemin documente)
# la main de l'homme passe avant la machine, qui passe avant les bases Guidelime (hors paliers) :
# une valeur machine n'efface une decision manuelle que par correction/, qui le dit
PALIERS = (MACHINE, MANUEL, CORRECTION)
# ordre des sources machine : la derniere fait foi. Le client voit le jeu, il bat Wowhead ; les
# titres de quetes memorises par d'autres addons battent le dump du client. QuestieDB vient en
# dernier recours : sa l10n Forever garde parfois les noms propres anglais (« Continuer vers
# Stormwind »), elle ne doit jamais passer devant une source verifiee. Pas de numero dans ces
# noms : la priorite est ici, pas dans un tri alphabetique.
MACHINE_ORDRE = ("questie.json", "wowhead.json", "wowhead-quetes.json", "client.json", "sv.json")
EN = os.path.join(ROOT, "upstream", "Guidelime_ResurrectedXP_Forever_Alliance")
SEP = "\\" * 2
TAG = re.compile(r"\[([^\]]*)\]")
NAME = re.compile(r"\*([^*]+)\*")
QUEST_TAG = re.compile(r"^(Q[AATCS])([0-9/?]+)((?:,[0-9]*)?)(\s*)(.*)$")
XP_TAG = re.compile(r"^(XP)\s*(\d+)([+\-.]?)(\d*)\s*(.*)$")
GUIDE_TAG = re.compile(r"^(NX|LI|N)(\s*)(.*)$")
FR_SUFFIX = "-fr.3"  # suffixe de la version FR, a bumper avec le guide
# projets : CurseForge https://www.curseforge.com/wow/addons/guidelime-resurrectedxp-forever-alliance-fr
#            Wago      https://addons.wago.io/addons/guidelime-resurrectedxp-forever-alliance-fr
WEBSITE = "https://github.com/ImAReplicant/Guidelime_ResurrectedXP_Forever_FR"
CURSE_ID = "1829310"
WAGO_ID = "mKOalZNx"
FOOTER = re.compile(r'^\]==\], "([^"]*)"\)(\.title = "([^"]*)")?$')
HEADER = "Guidelime.registerGuide([==["
FR_STOP = {"de", "du", "des", "d'", "la", "le", "les", "l'", "en", "et", "à", "au", "aux", "the",
           "santé", "état", "par", "sur", "sans", "avec", "pour", "dans", "sous", "vers", "chez",
           "contre", "près", "non", "ne", "pas", "plus", "moins", "très", "trop", "peu", "bien",
           "mal"}
# prepositions : ce qui suit ne s'accorde pas avec le nom qu'on met au pluriel
FR_PREP = {"de", "du", "des", "d'", "en", "à", "au", "aux", "par", "sur", "sans", "avec", "pour",
           "dans", "sous", "vers", "chez", "contre", "près"}
# mots en -al qui font leur pluriel en -s, pas en -aux
FR_AL = {"bal", "carnaval", "festival", "récital", "recital", "régal", "regal", "chacal",
         "naval", "bancal", "fatal", "final", "glacial", "natal", "tonal", "vocal"}
# determinants : le mot qui les suit est un nom, il ne s'accorde pas comme un adjectif
FR_DET = {"le", "la", "les", "l'", "l’", "un", "une", "des", "du", "de", "d'", "d’", "au", "aux"}
# tetes de compose invariables : le pluriel porte sur la fin (« bien-née » -> « bien-nées »)
FR_PREFIXE = {"bien", "mal", "non", "demi", "mi", "semi", "quasi", "tout", "contre", "entre",
              "avant", "sous", "sur", "plus", "moins", "mieux", "vice", "ex"}
# pluriels anglais irreguliers, du plus long au plus court : la premiere correspondance gagne
# (le code s'arrete dessus, donc « women » doit passer avant « men »)
IRREGULIERS = (("children", "child"), ("women", "woman"), ("geese", "goose"), ("teeth", "tooth"),
               ("feet", "foot"), ("mice", "mouse"), ("men", "man"))
# mots en « -men » qui ne sont pas des pluriels
IRREG_SAUF = {"specimen", "regimen", "acumen", "hymen", "abdomen", "stamen", "gravamen", "bitumen"}
RANK = re.compile(r"^(.*) \(Rank (\d+)\)$")
# titre de guide cite dans la prose : « 16-19 Darkshore » (niveau + titre de la section guides)
GUIDE_CITE = re.compile(r"^(\d+-\d+(?: [0-9]+)? )(.+)$")
ABANDON = re.compile(r"^Abandon (.+)$")
# titres des groupes de guides, utilises au footer de l'addon et cites dans la prose ; une seule
# source, sinon les deux divergent en silence
GROUPS = {
    "RestedXP Forever Dungeon Route (A)": "RestedXP Forever Donjons (A)",
    "RestedXP Forever Dungeon Quests (A)": "RestedXP Forever Quêtes de donjons (A)",
    "RestedXP Forever Speedrun (A)": "RestedXP Forever Speedrun (A)",
    "RestedXP Forever Riverglades (A)": "RestedXP Forever Riverglades (A)",
    "RestedXP Forever Mage AoE (A)": "RestedXP Forever Mage AoE (A)",
    "RestedXP Forever ADV Mage AoE (A)": "RestedXP Forever Mage AoE avancé (A)",
}

PATTERNS = [
    # conditions monetaires et de niveau : traduction mecanique, sans nom propre
    (re.compile(r"^\(Only if you have at least (\d+)s (\d+)c\)$"),
     r"(uniquement si vous avez au moins \1 pièces d'argent et \2 de cuivre)"),
    (re.compile(r"^\(Only if you have at least (\d+)s\)$"),
     r"(uniquement si vous avez au moins \1 pièces d'argent)"),
    (re.compile(r"^\(Only if you have at least (\d+)c\)$"),
     r"(uniquement si vous avez au moins \1 pièces de cuivre)"),
    (re.compile(r"^\(Only if you have less than (\d+)s (\d+)c\)$"),
     r"(uniquement si vous avez moins de \1 pièces d'argent et \2 de cuivre)"),
    (re.compile(r"^\(Only if you have less than (\d+)s\)$"),
     r"(uniquement si vous avez moins de \1 pièces d'argent)"),
    (re.compile(r"^\(From level ([\d.]+)\)$"), r"(à partir du niveau \1)"),
    (re.compile(r"^\(Skip if you are already level (\d+) or higher\)$"),
     r"(ignorer si vous êtes déjà niveau \1 ou plus)"),
    (re.compile(r"^\(Skip if you are above level (\d+)\)$"),
     r"(ignorer si vous êtes au-dessus du niveau \1)"),
    (re.compile(r"^\(Skip if you are above level (\d+): tick it off\)$"),
     r"(ignorer si vous êtes au-dessus du niveau \1 : cocher l'étape)"),
    (re.compile(r"^\(choose reward (\d+)\)$"), r"(choisir la récompense \1)"),
    (re.compile(r"^\(Tick this off if you do not learn (.+)\)$"),
     r"(cocher si vous n'apprenez pas \1)"),
    (re.compile(r"^\(Skip this if you already know (.+?) \(Rank (\d+)\): tick it off\)$"),
     r"(ignorer si vous connaissez déjà \1 (rang \2) : cocher l'étape)"),
    (re.compile(r"^\(Skip this if you already know (.+?) \(Rank (\d+)\)\)$"),
     r"(ignorer si vous connaissez déjà \1 (rang \2))"),
    (re.compile(r"^\(Skip this if you already know this rank of (.+?)\)$"),
     r"(ignorer si vous connaissez déjà ce rang de \1)"),
    (re.compile(r"^\(Skip this if you already know (.+?): tick it off\)$"),
     r"(ignorer si vous connaissez déjà \1 : cocher l'étape)"),
    (re.compile(r"^\(Skip this if you already know (.+?)\)$"),
     r"(ignorer si vous connaissez déjà \1)"),
    (re.compile(r"^Abandon (.+)$"), r"Abandonner \1"),
    # textes des balises [XP ...]
    (re.compile(r"^Grind to level (\d+)$"), r"Farmer jusqu'au niveau \1"),
    (re.compile(r"^Grind to (\d+)$"), r"Farmer jusqu'au niveau \1"),
    (re.compile(r"^Grind until you are level (\d+)$"), r"Farmer jusqu'au niveau \1"),
    (re.compile(r"^Grind until you are (\d+) ?xp (?:away from|off) level (\d+)( \(.*\))?$"),
     r"Farmer jusqu'à être à \1 xp du niveau \2\3"),
    (re.compile(r"^Grind until you are (\d+)xp into level (\d+)$"),
     r"Farmer jusqu'à \1 xp dans le niveau \2"),
    (re.compile(r"^Grind until you are (\d+)/(\d+) xp into level (\d+)$"),
     r"Farmer jusqu'à \1/\2 xp dans le niveau \3"),
    (re.compile(r"^Grind until (\d+)/(\d+) xp into level (\d+)$"),
     r"Farmer jusqu'à \1/\2 xp dans le niveau \3"),
    (re.compile(r"^Grind until you are (\d+) XP away from (\d+)$"),
     r"Farmer jusqu'à être à \1 xp du niveau \2"),
    (re.compile(r"^Grind to (\d+)\+/(\d+)xp$"), r"Farmer jusqu'à \1+/\2 xp"),
    (re.compile(r"^Grind en route to (\d+)\+/(\d+)xp$"), r"Farmer en chemin jusqu'à \1+/\2 xp"),
    # liens des videos de la route Mage AoE : seul le libelle change, l'URL reste intacte
    (re.compile(r"^CLICK HERE: (https?://\S+)$"), r"CLIQUER ICI : \1"),
    (re.compile(r"^CLICK HERE If you're struggling: (https?://\S+)$"),
     r"CLIQUER ICI si vous galérez : \1"),
    (re.compile(r"^CLICK HERE for reference: (https?://\S+)$"),
     r"CLIQUER ICI pour la référence : \1"),
    (re.compile(r"^Shortcut video: (https?://\S+)$"), r"Vidéo du raccourci : \1"),
    (re.compile(r"^Reference video at (https?://\S+)$"), r"Vidéo de référence : \1"),
    (re.compile(r"^Video reference: (https?://\S+)$"), r"Vidéo de référence : \1"),
    (re.compile(r"^Kiting video: (https?://\S+)$"), r"Vidéo du kite : \1"),
    # prix et budget : un nombre ou une somme, rien a traduire autour
    (re.compile(r"^Total Cost: (.+)$"), r"Coût total : \1"),
    (re.compile(r"^(?:DON'T|Do NOT) go below (.+)$"), r"NE PAS descendre sous \1"),
]


def load(name):
    return json.load(open(os.path.join(GL, name), encoding="utf-8"))


def merge_trad(directory=None, auto=None, en_ids=None):
    """Fusionne les trois paliers de glossaire/trad/ : machine, puis manuel, puis correction.
    Une decision manuelle passe donc devant la machine, qui passe devant les bases Guidelime ;
    deux fichiers du meme palier manuel qui donnent des valeurs differentes pour la meme cle font
    echouer le build ; le palier correction ecrase tout sans rien dire, machine comme manuel —
    c'est le chemin documente pour un nom faux (correction/noms-verifies.json).
    `auto` : noms deja couverts par les bases Guidelime (par defaut auto_noms.json ; le test en
    fournit un). `en_ids` : identifiant -> nom anglais des bases (par defaut en_ids.json)."""
    merged = {"clauses": {}, "noms": {}, "quetes": {}, "guides": {}, "details": {}, "vols": {}}
    auto = load("auto_noms.json") if auto is None else auto
    if en_ids is None:
        chemin = os.path.join(GL, "en_ids.json")
        en_ids = json.load(open(chemin, encoding="utf-8")) if os.path.exists(chemin) else {}
    # noms anglais adosses a un identifiant : seuls ceux-la peuvent ecraser une base Guidelime
    auto_en = {v.lower() for v in en_ids.values()}
    d = directory or os.path.join(GL, "trad")
    origin = {}
    messages = []  # (texte, fatal) : un seul point d'impression, un seul format a retoucher
    # ecrasements non fatals, agreges par (section, fichier, source ecrasee) : une ligne par cle
    # noierait le reste de la sortie (questie.json en produit une quinzaine a chaque build)
    ecrase = {}
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if f.endswith(".json"):
            # un fichier pose a la racine serait ignore en silence : c'est le piege a eviter
            messages.append(("glossaire : %s ignore, a ranger dans un des paliers (%s)"
                             % (f, ", ".join(PALIERS)), False))
    for palier in PALIERS:
        pd = os.path.join(d, palier)
        fichiers = [f for f in sorted(os.listdir(pd)) if f.endswith(".json")] \
            if os.path.isdir(pd) else []
        if palier == MACHINE:
            # un fichier machine inconnu passe apres les trois sources connues
            fichiers.sort(key=lambda f: (MACHINE_ORDRE.index(f) if f in MACHINE_ORDRE
                                         else len(MACHINE_ORDRE), f))
        for f in fichiers:
            nom = palier + "/" + f
            data = json.load(open(os.path.join(pd, f), encoding="utf-8"))
            inconnues = sorted(set(data) - set(merged))
            if inconnues:
                # une faute de frappe sur le nom d'une section perdrait ses traductions en silence
                messages.append(("glossaire : %s ignore la section %s (attendues : %s)"
                                 % (nom, ", ".join(inconnues), ", ".join(merged)), False))
            for key in merged:
                items = data.get(key, {})
                if key == "noms" and palier == MACHINE:
                    # le client (et Wowhead /forever/) dit ce que le joueur lit : sa valeur passe
                    # devant les bases Guidelime. Le dump est apparié par identifiant : son nom
                    # anglais doit etre adosse a un identifiant des bases, sinon l'appariement
                    # est douteux et la base reste. Wowhead est verifie par nom, il passe.
                    # Une valeur vide masquerait la base : elle est ecartee.
                    items = {k: v for k, v in items.items()
                             if str(v).strip()
                             and (f != "client.json" or k.lower() not in auto
                                  or k.lower() in auto_en)}
                for k, v in items.items():
                    if k in merged[key] and merged[key][k] != v:
                        src, src_palier = origin[(key, k)]
                        if palier == MANUEL and src_palier == MANUEL:
                            # deux decisions humaines qui se contredisent : c'est une erreur
                            messages.append(("glossaire : %s de %s contredit %s : %r"
                                             % (key, nom, src, k), True))
                        elif palier == MACHINE and src_palier == MACHINE:
                            # deux sources machine divergent : la derniere gagne, le dire
                            ecrase.setdefault((key, nom, src), []).append(k)
                        elif palier == MANUEL and src_palier == MACHINE:
                            # une entree manuelle ecrase une source machine : le dire, sans echouer
                            ecrase.setdefault((key, nom, src), []).append(k)
                        # une correction ecrase sans rien dire : c'est son role
                    merged[key][k] = v
                    origin[(key, k)] = (nom, palier)
    for (key, nom, src), cles_ecrasees in ecrase.items():
        if len(cles_ecrasees) == 1:
            messages.append(("glossaire : %s de %s ecrase %s : %r"
                             % (key, nom, src, cles_ecrasees[0]), False))
        else:
            messages.append(("glossaire : %s de %s ecrase %s : %d cles (%s, ...)"
                             % (key, nom, src, len(cles_ecrasees),
                                ", ".join(repr(c) for c in sorted(cles_ecrasees)[:3])),
                             False))
    fatales = 0
    for text, fatal in messages:
        print(text)
        fatales += fatal
    if fatales:
        # un message par cle : trois fichiers en desaccord sur une cle comptent deux conflits
        raise SystemExit("glossaire : %d conflit(s) de valeurs dans le palier %s"
                         % (fatales, MANUEL))
    return merged


def sans_article(n):
    n = n.lower().strip()
    for art in ("the ", "a ", "an "):
        if n.startswith(art):
            n = n[len(art):]
    return n


def suffixe_unique(forme, fin_de):
    """Nom des bases dont `forme` est la fin, quand il n'y en a qu'un (« sunfish » ->
    « spotted sunfish »). Un pluriel du guide peut designer une base au singulier (« Wings » /
    « buzzard wing ») : ces variantes comptent comme des rivaux, sinon un candidat unique faux
    passe. Les titres (livres, quetes) sont ecartes : les bases en sont pleines."""
    mots = forme.split()
    if not mots:
        return None
    avant = " ".join(mots[:-1])
    rivaux = []
    for b in fin_de.get(racine(mots[-1]), ()):
        bm = b.split()
        if " - " in b or b.startswith("the ") or len(bm) <= len(mots):
            continue
        if avant and not " ".join(bm[:-1]).endswith(avant):
            continue
        rivaux.append(b)
    exacts = [b for b in rivaux if b.endswith(" " + forme)]
    return exacts[0] if len(exacts) == 1 and len(rivaux) == 1 else None


def racine(n):
    """Forme de comparaison d'un nom anglais : singulier et pluriel se rejoignent, y compris les
    pluriels en « -ves » (knives/knife, wolves/wolf, leaves/leaf)."""
    if n.endswith("ves"):
        return n[:-3] + "f"
    if n.endswith("fe"):
        return n[:-2] + "f"
    if n.endswith(("ses", "xes", "zes", "ches", "shes")):
        return n[:-2]
    if n.endswith("s") and not n.endswith(("ss", "us", "is")):
        return n[:-1]
    return n


def meme_nom(a, b):
    """Deux noms anglais designent-ils la meme chose (article, casse, pluriel) ? Une seule regle pour
    l'import du dump et la recherche Wowhead, qui doivent trancher la meme question."""
    a, b = sans_article(a), sans_article(b)
    if racine(a) == racine(b):
        return True
    return b in [x.lower() for x in singular_candidates(a)] \
        or a in [x.lower() for x in singular_candidates(b)]


def _adjectif(w):
    """Un mot en fin de nom qui reprend la tete : terminaisons adjectivales courantes. Un nom
    (« soleil », « kodo ») n'en fait pas partie, l'adjectif final (« balafre », « mineure ») si."""
    low = w.lower()
    if low.endswith(("s", "x")):
        return False
    return low.endswith(("é", "ée", "és", "eux", "euse", "if", "ive", "aire", "ant", "ante",
                         "ent", "ente", "ier", "ière", "ien", "ienne", "in", "ine", "on", "onne",
                         "u", "ue", "e", "d"))


def _pluriel_mot(w, prev=None):
    """Pluriel d'un mot seul : « -al » -> « -aux », « -eau » -> « -eaux », invariables preserves.
    Un compose introduit par un mot invariable (« bien-née », « non-joueur ») voit sa fin
    s'accorder ; un nom propre du complement est gele par pluralize_fr()."""
    low = w.lower()
    if low in ("œil", "oeil", "œils", "oeils"):
        return "Yeux" if w[:1].isupper() else "yeux"
    if low in FR_STOP or "'" in w or "\u2019" in w \
            or (prev is not None and prev.lower() in FR_PREP) or low.endswith(("s", "x")):
        return w
    if "-" in w:
        head, rest = w.split("-", 1)
        if head.lower() in FR_PREFIXE:
            return head + "-" + _pluriel_mot(rest)
        return head + ("-" if head.lower().endswith(("s", "x")) else "s-") + rest
    if low.endswith(("eau", "au")):
        return w + "x"
    if low.endswith("al") and low not in FR_AL:
        return w[:-2] + "aux"
    return w + "s"


def pluralize_fr(name):
    """Pluriel d'un nom frFR : la tete s'accorde, le complement apres une preposition reste au
    singulier (« Os blanchi par le soleil »). Un adjectif en fin de nom reprend la tete et
    s'accorde donc aussi (« Sangliers des rochers balafres », « Potions de mana mineures ») —
    sauf s'il suit un nom propre du complement (« Adeptes de la Lame ardente ») ou un
    determinant (« Traqueurs de la jungle »)."""
    mots = name.split(" ")
    coupe = next((i for i, w in enumerate(mots) if w.lower() in FR_PREP), len(mots))
    # un nom propre dans le complement : l'adjectif final s'accorde avec lui, pas avec la tete
    propre = any(w[:1].isupper() for w in mots[coupe:])
    out = []
    for i, w in enumerate(mots):
        dernier = i == len(mots) - 1
        adjectif = dernier and coupe < len(mots) and _adjectif(w) and not propre \
            and mots[i - 1].lower() not in FR_DET
        # apres la preposition tout est gele, sauf l'adjectif final qui reprend la tete
        if i < coupe or adjectif:
            out.append(_pluriel_mot(w, mots[i - 1] if i else None))
        else:
            out.append(w)
    return " ".join(out)


def singular_candidates(name):
    """Formes singulieres plausibles d'un nom anglais pluriel (tete ou queue de groupe) : les deux
    coupes sont proposees, « -s » d'abord (la plus frequente), puis « -es » (« Boxes » -> Boxe, Box),
    et les deux formes en « -ves » (« Wolves » -> Wolf, « Thieves » -> Thief), comme racine().
    Les pluriels irreguliers (« Lost One Fishermen ») sont traites par leur terminaison."""
    words = name.split(" ")
    out = []
    for i, w in enumerate(words):
        low = w.lower()
        for cut in ("s", "es"):
            if low.endswith(cut) and len(w) > len(cut) + 1:
                out.append(" ".join(words[:i] + [w[:-len(cut)]] + words[i + 1:]))
        if low.endswith("ves") and len(w) > 4:
            for fin in ("f", "fe"):
                out.append(" ".join(words[:i] + [w[:-3] + fin] + words[i + 1:]))
        for fin, remplacement in IRREGULIERS:
            if low in IRREG_SAUF:
                break
            if low.endswith(fin) and len(w) >= len(fin):
                tete = w[:-len(fin)]
                # la majuscule ne vaut que si le mot commence par l'irregulier (« Feet » -> Foot,
                # mais « Fishermen » -> Fisherman)
                mot = remplacement[:1].upper() + remplacement[1:] \
                    if not tete and w[:1].isupper() else remplacement
                out.append(" ".join(words[:i] + [tete + mot] + words[i + 1:]))
                break  # la liste va du plus long au plus court : une seule correspondance
    return out


class Translator:
    def __init__(self):
        cles = load("cles.json")
        trad = merge_trad()
        self.clauses = trad["clauses"]
        self.auto_noms = load("auto_noms.json")
        self.noms = trad["noms"]
        self.noms_lower = {k.lower(): v for k, v in self.noms.items()}
        self.auto_quetes = load("auto_quetes.json")
        ids_path = os.path.join(GL, "auto_noms_ids.json")
        self.auto_ids = json.load(open(ids_path, encoding="utf-8")) if os.path.exists(ids_path) else {}
        self.quetes = trad["quetes"]
        self.guides = trad["guides"]
        self.details = trad.get("details", {})
        self.vols = trad.get("vols", {})
        self.details_occ = 0  # occurrences de [D …] rencontrees, traduites ou non
        self.details_seen = set()  # descriptions distinctes effectivement utilisees
        self.cles = cles
        self.missing = {"clauses": {}, "noms": {}, "quetes": {}, "guides": {}, "details": {}, "vols": {}}
        self.vols_seen = set()  # noms de vols [F …] rencontres
        self.vols_occ = 0
        self.prose_quetes = {}  # titres de quetes cites dans la prose (Abandonner …)
        # titres de quetes laisses en anglais dans une clause traduite (glossaire manuel) :
        # bases Guidelime + dictionnaires importes du client (meme ordre que resolve_quest)
        self.quest_all = dict(self.auto_quetes)
        self.quest_all.update(self.quetes)
        titles = [t for t in self.quest_all if len(t) > 3]
        self.quest_rx = re.compile(r"(?<![\w*])(%s)(?![\w*])" % "|".join(
            re.escape(t) for t in sorted(titles, key=len, reverse=True))) if titles else None
        self.bad = []
        self.suffixe = {}  # nom du guide -> (nom des bases, traduction) : publie dans le rapport
        # racine du dernier mot -> noms des bases : index pour suffixe_unique(), sans rescanner
        # 12 000 cles ; la racine rapproche « wings » de « buzzard wing » pour voir les rivaux
        self.fin_de = {}
        for base in self.auto_noms:
            self.fin_de.setdefault(racine(base.split()[-1]), []).append(base)

    def resolve_name(self, n):
        fr = self._resolve_name(n)
        # "Fireball (Rank 2)" absent des bases : on resout le sort de base, le client ajoute le rang
        m = RANK.match(n)
        if fr is None and m:
            base = self._resolve_name(m.group(1))
            if base is not None:
                return "%s (rang %s)" % (base, m.group(2))
        # « 16-19 Darkshore » : un titre de guide cite dans la prose, resolu par la section guides
        # (une seule source pour le nom de zone, sinon les deux divergent en silence)
        m = GUIDE_CITE.match(n)
        if fr is None and m and m.group(2) in self.guides:
            return m.group(1) + self.guides[m.group(2)]
        # titre de guide ou de groupe cite seul (« Hall of Thanes », « RestedXP Forever … (A) »)
        if fr is None and n in self.guides:
            return self.guides[n]
        if fr is None and n in GROUPS:
            return GROUPS[n]
        return fr

    def _resolve_name(self, n):
        if n in self.noms:
            return accorde(n, self.noms[n], self._base(n), self._singulier_connu(n))
        low = n.lower()
        # le dump client et Wowhead /forever/ disent ce que le joueur lit : leur valeur passe
        # devant les bases Guidelime (« Black Broodlings » -> « Rejetons noirs »). Le singulier
        # d'un nom machine n'est essaye qu'apres les bases : « Dagger » du dump est un objet
        # sans rapport avec le pluriel « Daggers » du guide
        if low in self.noms_lower:
            return accorde(n, self.noms_lower[low], self._base(n), self._singulier_connu(n))
        if low in self.auto_noms:
            return self.auto_noms[low]
        # pluriel : les bases Guidelime sont plus fiables que l'appariement heuristique
        for cand in singular_candidates(n):
            fr = self.auto_noms.get(cand.lower())
            if fr is not None:
                return pluralize_fr(fr)
        if low in self.auto_ids:
            return self.auto_ids[low]
        for cand in singular_candidates(n):
            fr = self.noms_lower.get(cand.lower()) or self.auto_ids.get(cand.lower())
            if fr is not None:
                return pluralize_fr(fr)
        # nom court dont les bases ne connaissent que la forme longue : « Sunfish » pour
        # « Spotted Sunfish », « Fins » pour « Murloc Fins »
        fr = self._resolve_suffixe(n)
        if fr is not None:
            return fr
        # noms de quetes cites dans le texte libre (memes bases frFR)
        fr = self.auto_quetes.get(n) or self.quetes.get(n)
        if fr is not None:
            return fr
        return None

    def _base(self, n):
        """Valeur des bases Guidelime pour ce nom (singulier ou pluriel) : sert a savoir si le
        nom est un pluriel avant d'accorder une valeur machine."""
        fr = self.auto_noms.get(n.lower())
        if fr is None:
            for cand in singular_candidates(n):
                fr = self.auto_noms.get(cand.lower())
                if fr is not None:
                    break
        return fr

    def _singulier_connu(self, n):
        """Les bases connaissent-elles le singulier de ce nom ? (« Black Broodlings » ->
        « Black Broodling ») : c'est ce qui distingue un vrai pluriel d'un nom propre qui finit
        par « s » (« Capitaine Aransas »)."""
        return any(c.lower() in self.auto_noms or c.lower() in self.noms_lower
                   for c in singular_candidates(n))

    def _resolve_suffixe(self, n):
        """Traduction d'un nom que le guide abrège : la seule entree des bases qui se termine par
        lui fait foi. Le singulier est essaye aussi (« Fins » -> « fin » -> « murloc fin »)."""
        for forme in [n.lower()] + [c.lower() for c in singular_candidates(n)]:
            base = suffixe_unique(forme, self.fin_de)
            if base is not None:
                fr = self.auto_noms[base]
                if forme != n.lower():
                    fr = pluralize_fr(fr)
                self.suffixe[n] = (base, fr)  # la valeur publiee, pas celle des bases
                return fr
        return None

    def name(self, n):
        fr = self.resolve_name(n)
        if fr is None:
            self.missing["noms"][n] = self.cles["noms"].get(n, 1)
            return n
        return fr

    def resolve_quest(self, title):
        if title in self.quetes:
            return self.quetes[title]
        return self.auto_quetes.get(title)

    def quest(self, title):
        fr = self.resolve_quest(title)
        if fr is None:
            self.missing["quetes"][title] = self.cles["quetes"].get(title, 1)
            return title
        return fr

    def guide(self, title):
        if title in self.guides:
            return self.guides[title]
        self.missing["guides"][title] = self.cles["guides"].get(title, 1)
        return title

    def clause(self, core):
        tpl = NAME.sub("{N}", re.sub(r"\s+", " ", core))
        fr = self.clauses.get(tpl)
        if fr is None:
            key = tpl.rstrip(".").strip()
            fr = self.clauses.get(key)
            if fr is not None and tpl.endswith("."):
                fr = fr + "."
        # "Abandon <titre de quete>" : le titre est une quete, on le resout dans la base
        # (le glossaire le recopiait tel quel, le joueur lisait un titre absent de son journal)
        m = ABANDON.match(tpl)
        if m and "{N}" not in tpl and (fr is None or fr == "Abandonner " + m.group(1)):
            self.prose_quetes[m.group(1)] = self.prose_quetes.get(m.group(1), 0) + 1
            fr = "Abandonner " + self.quest(m.group(1))
        if fr is None:
            for rx, rep in PATTERNS:
                m = rx.match(tpl)
                if m:
                    fr = m.expand(rep)
                    break
        if fr is None:
            self.missing["clauses"][tpl] = self.cles["clauses"].get(tpl, 1)
            return core
        # un titre de quete reste en anglais dans une clause traduite -> version FR de la base
        if self.quest_rx is not None:
            def to_fr(m):
                self.prose_quetes[m.group(1)] = self.prose_quetes.get(m.group(1), 0) + 1
                return self.quest_all.get(m.group(1), m.group(1))
            fr = self.quest_rx.sub(to_fr, fr)
        names = NAME.findall(core)
        if fr.count("{N}") != len(names):
            self.bad.append(tpl)
            return core
        it = iter(names)
        possessive = re.compile(r"\b(?:leurs?|vos|votre|les|des|ces|ses|son|sa|du|de la|la|le|l')$", re.I)

        seen = {}

        def repl(m):
            en = next(it)
            value = self.name(en)
            # "leurs *Les masques en cuir rouge*" -> "leurs *masques en cuir rouge*"
            if possessive.search(fr[:m.start()].rstrip()):
                value = re.sub(r"^(?:Les|Le|La|L')\s*", "", value)
            seen[value] = en
            return "*" + value + "*"

        out = re.sub(r"\{N\}", repl, fr)

        # le nom FR est connu ici, son original EN sert d'arbitre quand le nom n'est pas traduit
        def fix(m):
            return _possessive(m.group(1), m.group(2), seen.get(m.group(2)))

        return POSSESSIVE.sub(fix, out)

    def text(self, s):
        parts = []
        for raw in s.split(SEP):
            if not raw.strip():
                parts.append(raw)
                continue
            core = raw.strip()
            lead = raw[:len(raw) - len(raw.lstrip())]
            trail = raw[len(raw.rstrip()):]
            parts.append(lead + self.clause(core) + trail)
        return SEP.join(parts)

    def tag(self, content):
        m = QUEST_TAG.match(content)
        if m and m.group(5) and m.group(5) != "-":
            return m.group(1) + m.group(2) + m.group(3) + m.group(4) + self.quest(m.group(5).strip())
        if content.startswith("D ") and len(content) > 2:
            src = content[2:].strip()
            self.details_occ += 1
            self.details_seen.add(src)
            fr = self.details.get(src)
            if fr is None:
                self.missing["details"][src] = self.missing["details"].get(src, 0) + 1
                return "D " + src
            return "D " + fr
        m = XP_TAG.match(content)
        if m and m.group(5).strip():
            return "XP" + m.group(2) + m.group(3) + m.group(4) + " " + self.clause(m.group(5))
        m = GUIDE_TAG.match(content)
        if m:
            code, sp, rest = m.group(1), m.group(2), m.group(3)
            tm = re.match(r"\s*(\d*\.?\d*)\s*-?\s*(\d*\.?\d*)\s*(.*)$", rest)
            if tm and (tm.group(1) or tm.group(2)):
                prefix = tm.group(1) + "-" + tm.group(2) + " "
                title = tm.group(3).strip()
                return code + sp + prefix + self.guide(title)
        if content[:2] == "F ":
            name = content[2:].strip()
            self.vols_occ += 1
            self.vols_seen.add(name)
            fr = self.vols.get(name)
            if fr is None:
                self.missing["vols"][name] = self.missing["vols"].get(name, 0) + 1
                return content
            return "F " + fr
        return content

    def line(self, line):
        out, pos = [], 0
        for m in TAG.finditer(line):
            if m.start() > pos:
                out.append(self.text(line[pos:m.start()]))
            out.append("[" + self.tag(m.group(1)) + "]")
            pos = m.end()
        if pos < len(line):
            out.append(self.text(line[pos:]))
        return "".join(out)


def toc_field(name):
    """Champ du toc de l'addon EN (source unique, evite toute derive)."""
    toc = os.path.join(EN, "Guidelime_ResurrectedXP_Forever_Alliance.toc")
    for line in open(toc, encoding="utf-8"):
        if line.startswith("## %s:" % name):
            return line.split(":", 1)[1].strip()
    raise SystemExit("## %s introuvable dans %s" % (name, toc))


FEMININE = {"tête", "patte", "serre", "griffe", "amulette", "clé", "peau", "main", "dent", "épaule",
            "branche", "corne", "oreille", "écaille"}
POSSESSIVE = re.compile(r"\b(son|sa|ses|leurs?|votre|vos|notre|nos) \*([^*]+)\*")
# possessif au pluriel : le nom commande le nombre, le possessif suit
PLURIEL = {"son": "ses", "sa": "ses", "ses": "ses", "leur": "leurs", "leurs": "leurs",
           "votre": "vos", "vos": "vos", "notre": "nos", "nos": "nos"}
# retour au singulier ; None = le genre du nom decide (ses -> son/sa)
SINGULIER = {"ses": None, "leurs": "leur", "vos": "votre", "nos": "notre"}
# mots FR identiques au singulier et au pluriel : le nombre est ambigu, l'anglais d'origine tranche
INVARIABLES = {"avis", "bois", "bras", "brebis", "choix", "colis", "corps", "cours", "croix", "fils",
               "gaz", "héros", "mois", "nez", "noix", "os", "paix", "palais", "pays", "permis",
               "poids", "pouls", "prix", "repas", "riz", "secours", "souris", "tapis", "tas",
               "temps", "toux", "voix"}
IRREGULAR = {"teeth", "feet", "geese", "mice", "men", "women", "children", "lice", "oxen"}


def en_plural(en):
    """Nombre d'un nom anglais : le dernier mot le porte (« Rotting Wood » singulier,
    « Dinosaur Bones » pluriel), avec les pluriels irreguliers courants des guides."""
    last = en.split()[-1].strip("*«»\"'").lower()
    return last in IRREGULAR or (last.endswith("s") and not last.endswith(("ss", "us", "ous")))


def _plural(name, head, en):
    """Nombre du nom mis en avant : l'anglais tranche quand le FR est ambigu (invariable) ou
    non traduit ; sinon la terminaison FR fait foi (ensemble clos, comme FEMININE)."""
    if en is None:
        return head.endswith(("s", "x")) and head not in INVARIABLES
    if en == name or head in INVARIABLES:
        return en_plural(en)
    return head.endswith(("s", "x"))


def accorde(en, fr, base=None, singulier_connu=False):
    """Valeur d'un nom anglais pluriel qui ne l'est pas encore en francais : le dump client et
    Wowhead nomment les entites au singulier (« Black Broodlings » -> « Rejeton noir »). Le
    pluriel n'est applique que si le nom est vraiment un pluriel : la base le voit au pluriel ou
    connait son singulier. « Capitaine Aransas », « Book of the Ancients » ou « Le Minage pour
    les nuls » restent donc au singulier. S'applique a toute valeur (machine, manuelle ou
    correction) : une valeur ecrite au singulier pour un nom anglais pluriel est accordee."""
    if not fr or not en_plural(en) or _plural(fr, fr.split()[0], en):
        return fr
    pluriel = singulier_connu or (base is not None and _plural(base, base.split()[0], en))
    if not pluriel:
        return fr
    return pluralize_fr(fr)


def _possessive(poss, name, en):
    """« son *Tête* » -> « sa *Tête* » (genre) ; « son *Documents scellés* » -> « ses … »,
    « leurs *Viande d'ours* » -> « leur … », « vos *Elixir* » -> « votre … » (nombre, sans
    pluraliser le nom lui-meme). Devant une voyelle, « sa » redevient « son » (son *Écaille*)."""
    head = name.split()[0].strip("*«»\"'").lower()
    if _plural(name, head, en):
        return PLURIEL[poss] + " *%s*" % name
    if poss in SINGULIER:
        base = SINGULIER[poss]
        if base is None:
            base = "sa" if head in FEMININE else "son"
    elif poss in ("son", "sa"):
        base = "sa" if head in FEMININE else "son"
    else:
        return poss + " *%s*" % name
    if base == "sa" and head[:1] in "aeiouyâàäéèêëîïôöûüù":
        base = "son"
    return base + " *%s*" % name


def strip_wow_codes(text):
    """Retire les codes de mise en forme WoW d'un texte : couleur, lien, texture et gabarit de
    pluriel non evalue (|4personnage tué:personnages tués;), qui s'afficherait tel quel en jeu."""
    if "|" not in text:
        return text
    text = re.sub(r"\|c[0-9a-fA-F]{8}", "", text)
    text = re.sub(r"\|H([^|]*)\|h([^|]*)\|h", r"\2", text)
    text = re.sub(r"\|T[^|]*\|t", "", text)
    text = re.sub(r"\|A[^|]*\|a", "", text)
    text = text.replace("|n", " ").replace("|r", "").replace("|h", "")
    # |<chiffre>singulier:pluriel; -> singulier
    text = re.sub(r"\|[0-9]([^:;|]*)(?::[^;|]*)?;", r"\1", text)
    return text.replace("|", "")


# un {N} est substitue par position : l'ordre des {N} du FR doit suivre celui de la cle EN.
# Ces trois signaux d'inversion sont des avertissements, pas des erreurs (voir ordre_suspect).
POSSESSIF_EN = re.compile(r"\{N\}['\u2019]s?\s+(?:[A-Za-z'-]+\s+){0,3}\{N\}")
GENITIF_FIN = re.compile(r"(?:^|\s)(?:de|des|du|d'|de la|de l')\s*$")
VERBES = {"kill": "tuer", "cast": "lancer", "use": "utiliser", "loot": "fouiller",
          "summon": "invoquer", "buy": "acheter", "sell": "vendre", "open": "ouvrir",
          "hunt": "chasser", "accept": "accepter", "click": "cliquer", "abandon": "abandonner",
          "learn": "apprendre", "talk": "parler", "turn": "rendre", "hand": "rendre",
          "escort": "escorter", "collect": "récupérer", "mine": "miner", "delete": "supprimer",
          "equip": "équiper", "bring": "apporter", "take": "prendre", "find": "trouver",
          "finish": "finir", "complete": "terminer", "destroy": "détruire", "wait": "attendre",
          "tick": "cocher", "skip": "ignorer"}
QUETE = {"abandonner", "accepter", "rendre", "terminer", "finir"}
OBJET = {"supprimer", "détruire", "équiper", "acheter", "vendre", "fouiller", "utiliser",
         "ouvrir", "miner", "cliquer"}


def _radical(mot):
    """« lancent », « lancer », « lancé » se rejoignent ; idem « killing » / « kill »,
    « equipping » / « equip », « d'utiliser » / « utiliser »."""
    r = re.sub(r"(ings?|ed|es|s|er|ant|é|ée|és|ez|e)$", "", mot.lower().rsplit("'", 1)[-1])
    r = re.sub(r"(.)\1$", r"\1", r)
    return r or mot.lower()


VERBE_EN = {_radical(k): v for k, v in VERBES.items()}
GROUPE_FR = dict([(_radical(v), "quete") for v in QUETE] +
                 [(_radical(v), "objet") for v in OBJET])
GROUPE_EN = {_radical(k): GROUPE_FR[_radical(v)] for k, v in VERBES.items()
             if _radical(v) in GROUPE_FR}
CONNUS_EN = set(VERBE_EN)
CONNUS_FR = {_radical(v) for v in VERBES.values()}


def _verbe_avant(txt, connus):
    """Verbe connu le plus proche avant un {N} : « qu'apres avoir equipe » se lit « equiper ».
    Fenetre de 6 mots : au-dela, le verbe d'un autre {N} se melangerait a celui-ci."""
    for mot in reversed(re.findall(r"[A-Za-zÀ-ÿ']+", txt)[-6:]):
        r = _radical(mot)
        if r in connus:
            return r
    return ""


def ordre_suspect(cle, fr):
    """L'ordre des {N} du FR a-t-il ete inverse par rapport a la cle EN ? Trois signaux :
    possessif anglais adjacent, role quete/objet croise, verbes croises entre deux {N}.
    Un possessif anglais ne peut pas se rendre par « {N} de {N} » : la substitution par
    position mettrait le possesseur devant, donc toute genitive devant un {N} est suspecte."""
    if cle.count("{N}") < 2 or fr.count("{N}") != cle.count("{N}"):
        return False
    ks = [m.start() for m in re.finditer(r"\{N\}", cle)]
    vs = [m.start() for m in re.finditer(r"\{N\}", fr)]
    if POSSESSIF_EN.search(cle) and any(GENITIF_FIN.search(fr[:v]) for v in vs):
        return True
    en = [_verbe_avant(cle[max(0, k - 45):k], CONNUS_EN) for k in ks]
    tr = [_verbe_avant(fr[max(0, v - 45):v], CONNUS_FR) for v in vs]
    for mot_en, mot_fr in zip(en, tr):
        ge, gf = GROUPE_EN.get(mot_en), GROUPE_FR.get(mot_fr)
        if ge and gf and ge != gf:
            return True
    for i in range(len(en)):
        for j in range(i + 1, len(en)):
            attendu_i, attendu_j = VERBE_EN.get(en[i]), VERBE_EN.get(en[j])
            if attendu_i and attendu_j and _radical(attendu_i) == tr[j] \
                    and _radical(attendu_j) == tr[i] and tr[i] != tr[j]:
                return True
    return False


def selftest_ordre():
    """Le controle d'ordre attrape les inversions connues et laisse passer les autres."""
    for cle, fr in [
        ("Be aware of {N}' {N} damage, they can also heal with {N}",
         "Attention aux dégâts de {N} infligés par {N}, ils peuvent aussi se soigner avec {N}"),
        ("Be aware of {N}' {N} ability. You can take 200 damage instantly from their melee hits",
         "Attention à la capacité {N} de {N}. Leurs coups de mêlée peuvent infliger 200 dégâts "
         "instantanément"),
        ("You can LoS (Line of Sight) the {N}' {N} around the sunken ship to avoid taking its "
         "damage",
         "Vous pouvez LoS {N} de {N} autour du navire coulé pour éviter ses dégâts"),
        ("You can LoS (Line of Sight) the {N}' {N} around the sunken ship to avoid taking its "
         "damage",
         "Vous pouvez LoS les {N} des {N} autour du navire coulé pour éviter leurs dégâts"),
        ("Only after turning in or permanently abandoning {N}, delete {N} from your bags. Keep it "
         "and tick/skip this step if {N} is still in your quest log.",
         "Ne supprimer {N} de vos sacs qu'après avoir rendu ou définitivement abandonné {N}. "
         "Le garder et cocher cette étape si {N} est encore dans votre journal."),
        ("Only after equipping the {N}, delete the {N} from your bags (keep them if you skipped "
         "the purchase)",
         "Ne supprimer {N} de vos sacs qu'après avoir équipé {N} (les garder si vous avez sauté "
         "l'achat)"),
        # faux positif assume : les deux verbes sont volontairement croises par « qu'apres avoir »
        ("Only after equipping the {N}, delete the {N} from your bags (keep them if you skipped "
         "the purchase)",
         "Supprimer {N} de vos sacs après avoir équipé {N} (les garder si vous avez sauté "
         "l'achat)"),
    ]:
        assert ordre_suspect(cle, fr), cle
    for cle, fr in [
        ("Wait for {N}'s diversion roleplay to finish if the plans are still guarded, then click "
         "{N} on the ground",
         "Attendre la fin du roleplay de diversion de {N} si les plans sont encore gardés, puis "
         "cliquer sur {N} au sol"),
        ("Talk to {N} and {N}", "Parler à {N} et {N}"),
        ("Kill {N}. Loot them for {N}", "Tuer {N}. Les fouiller pour {N}"),
        ("Buy {N} from {N}", "Acheter {N} chez {N}"),
        ("Be aware of {N}' {N} damage, they can also heal with {N}",
         "Attention : les {N} infligent des dégâts avec {N} ; ils peuvent aussi se soigner avec "
         "{N}"),
        ("Be aware of {N}' {N} ability. You can take 200 damage instantly from their melee hits",
         "Attention : les {N} peuvent lancer {N}. Leurs coups de mêlée peuvent infliger 200 dégâts "
         "instantanément"),
        ("You can LoS (Line of Sight) the {N}' {N} around the sunken ship to avoid taking its "
         "damage",
         "Vous pouvez LoS les {N} autour du navire coulé pour éviter leurs {N}"),
        ("Only after turning in or permanently abandoning {N}, delete {N} from your bags. Keep it "
         "and tick/skip this step if {N} is still in your quest log.",
         "Après avoir rendu ou définitivement abandonné {N}, supprimer {N} de vos sacs. La garder "
         "et cocher cette étape si {N} est encore dans votre journal."),
        ("Only after equipping the {N}, delete the {N} from your bags (keep them if you skipped "
         "the purchase)",
         "Après avoir équipé {N}, supprimer {N} de vos sacs (les garder si vous avez sauté "
         "l'achat)"),
    ]:
        assert not ordre_suspect(cle, fr), cle


def selftest_heuristiques():
    """Pluriels, possessifs et comparaison des noms anglais."""
    t = Translator()
    # la tete s'accorde, le complement apres une preposition reste au singulier, et l'adjectif
    # final reprend la tete : « Sangliers des rochers balafrés », « Os blanchis par le soleil »
    assert pluralize_fr("Sanglier des rochers balafré") == "Sangliers des rochers balafrés"
    assert pluralize_fr("Os blanchi par le soleil") == "Os blanchis par le soleil"
    assert pluralize_fr("Jeune sanglier des chardons") == "Jeunes sangliers des chardons"
    assert pluralize_fr("Potion de mana mineure") == "Potions de mana mineures"
    assert pluralize_fr("Clou en fer") == "Clous en fer"
    # nom simple : « -al » fait « -aux », les adverbes ne prennent pas d's
    assert pluralize_fr("Artéfact non étudié") == "Artéfacts non étudiés"
    assert pluralize_fr("Cristal") == "Cristaux"
    assert pluralize_fr("Dragonnet") == "Dragonnets"
    assert pluralize_fr("Bottes") == "Bottes"
    # pluriel irregulier : la tete change meme dans un nom compose
    assert pluralize_fr("Œil de Murloc d\u2019eau de mer") == "Yeux de Murloc d\u2019eau de mer"
    assert pluralize_fr("Oeils de Sombrebrume") == "Yeux de Sombrebrume"
    assert "Kobold" in singular_candidates("Kobolds")
    assert "Sack of Oats" in singular_candidates("Sacks of Oats")
    # pluriels irreguliers : « Lost One Fishermen » -> « Lost One Fisherman » (npc 757)
    assert "Lost One Fisherman" in singular_candidates("Lost One Fishermen")
    assert "Foot" in singular_candidates("Feet")
    # « men » ne doit pas s'appliquer a un mot qui n'est pas un pluriel (« Specimen »)
    assert "Speciman" not in singular_candidates("Specimen")
    # pluriels en -ves : sans eux « Timber Wolves » restait en anglais
    assert "Wolf" in singular_candidates("Wolves")
    assert "Timber Wolf" in singular_candidates("Timber Wolves")
    assert "Thief" in singular_candidates("Thieves")
    # les deux coupes sont proposees, « -s » d'abord car c'est la plus frequente
    assert singular_candidates("Hides")[0] == "Hide"
    assert "Box" in singular_candidates("Boxes")
    # un objet achete chez un PNJ ne doit pas heriter du nom du PNJ
    assert t.resolve_name("Agile Boots") != "Kat"
    assert t.resolve_name("Corruption") != "Drusilla La Salle"
    # le rang d'un sort ne bloque pas la resolution du nom de base
    fr = t.resolve_name("Fireball (Rank 2)")
    assert fr is None or fr.endswith("(rang 2)")
    # aucun code de mise en forme WoW ne doit atteindre le guide
    assert strip_wow_codes("|4personnage tué:personnages tués;") == "personnage tué"
    assert strip_wow_codes("|cffff0000rouge|r") == "rouge"
    assert "|" not in strip_wow_codes("|Hitem:1|h[x]|h")
    assert strip_wow_codes("Tuer les ours") == "Tuer les ours"
    # accord du possessif : genre (« son *Tête* » -> « sa *Tête* ») et nombre, y compris quand le
    # nom n'est pas traduit (« Teeth », « Snuffbox ») ou quand le FR et l'EN divergent de nombre
    # (« Sealed Folder » -> « Documents scellés »)
    assert POSSESSIVE.findall("pour leurs *Teeth*") == [("leurs", "Teeth")]
    assert _possessive("son", "Tête", "Head") == "sa *Tête*"
    assert _possessive("son", "Collier", "Collar") == "son *Collier*"
    assert _possessive("son", "Documents scellés", "Sealed Folder") == "ses *Documents scellés*"
    assert _possessive("leurs", "Viande d'ours", "Bear Meat") == "leur *Viande d'ours*"
    assert _possessive("leurs", "Crocs", "Fangs") == "leurs *Crocs*"
    assert _possessive("son", "Snuffbox", "Snuffbox") == "son *Snuffbox*"
    assert _possessive("leurs", "Teeth", "Teeth") == "leurs *Teeth*"
    assert _possessive("leurs", "Skitterer Fangs", "Skitterer Fangs") == "leurs *Skitterer Fangs*"
    assert _possessive("son", "Bras", "Arm") == "son *Bras*"
    # nom FR invariable : le nombre est ambigu, c'est l'anglais qui tranche
    assert not _plural("Bois pourri", "bois", "Rotting Wood")
    assert _plural("Os de dinosaure", "os", "Dinosaur Bones")
    assert not _plural("Bras", "bras", "Arm")
    assert _plural("Crocs", "crocs", "Fangs")
    assert _plural("Teeth", "teeth", "Teeth")
    assert _possessive("leurs", "Bois pourri", "Rotting Wood") == "leur *Bois pourri*"
    # votre / vos : meme regle de nombre
    assert _possessive("vos", "Viande de loup filandreuse", "Stringy Wolf Meat") == "votre *Viande de loup filandreuse*"
    assert _possessive("votre", "Flèches rasoir", "Razor Arrows") == "vos *Flèches rasoir*"
    assert _possessive("vos", "Crocs", "Fangs") == "vos *Crocs*"
    assert _possessive("nos", "Bras", "Arm") == "notre *Bras*"
    # origine inconnue (pas un {N}) : on ne devine pas l'anglais, le FR seul decide
    assert _possessive("son", "Bras", None) == "son *Bras*"
    assert _possessive("ses", "Collier", None) == "son *Collier*"
    # comparaison de noms anglais (import du dump, recherche Wowhead) : article, casse, pluriel
    assert meme_nom("The Barrens", "barrens"), "article non ignore"
    assert meme_nom("Knives", "Knife") and meme_nom("Wolves", "Wolf"), "pluriel en -ves non reconnu"
    assert meme_nom("Murloc Fins", "Murloc Fin"), "pluriel en -s non reconnu"
    assert not meme_nom("Walking Stick", "Tephri Thriceforged"), "homonyme accepte"
    # nom court : une seule entree des bases se termine par lui, sinon on ne devine pas
    bases = {"spotted sunfish": "Poisson-lune", "volcanic ash": "Cendre volcanique",
             "un'goro ash": "Cendre d'Un'Goro", "buzzard wing": "Aile de busard",
             "nether wing": "Aile du Néant"}
    index = {}
    for b in bases:
        index.setdefault(racine(b.split()[-1]), []).append(b)
    assert suffixe_unique("sunfish", index) == "spotted sunfish", "suffixe unique non reconnu"
    assert suffixe_unique("ash", index) is None, "suffixe ambigu accepte"
    # un pluriel du guide ne doit pas masquer les bases au singulier
    assert suffixe_unique("wings", index) is None, "singulier/pluriel non rapproches"
    # valeur machine au singulier pour un nom anglais pluriel : accordee seulement si le nom est
    # vraiment un pluriel (le singulier est connu des bases) ; un nom propre en « -s » reste tel quel
    assert accorde("Black Broodlings", "Rejeton noir", "Rejetons noirs", True) == "Rejetons noirs"
    assert accorde("Black Broodlings", "Rejeton noir", "Rejeton noir", True) == "Rejetons noirs"
    assert accorde("Captain Aransas", "Capitaine Aransas", "Capitaine Aransas", False) \
        == "Capitaine Aransas"
    assert accorde("Book of the Ancients", "Le Livre des Anciens", None, False) \
        == "Le Livre des Anciens"
    # un nom propre en milieu de nom ne s'accorde pas, et un nom precede d'un determinant non plus
    assert pluralize_fr("Chasseur de têtes Frostmane") == "Chasseurs de têtes Frostmane"
    assert pluralize_fr("Traqueur de la jungle") == "Traqueurs de la jungle"
    # un compose introduit par un mot invariable accorde sa fin, pas sa tete
    assert pluralize_fr("Apparition bien-née") == "Apparitions bien-nées"
    assert pluralize_fr("Jeune liche bien-née") == "Jeunes liches bien-nées"
    # l'adjectif final apres une preposition s'accorde avec la tete, sauf nom propre dans le
    # complement (« la Lame ardente », « Varech cristallin ») : il s'accorde alors avec lui
    assert pluralize_fr("Adepte de la Lame ardente") == "Adeptes de la Lame ardente"
    assert pluralize_fr("Feuille de Varech cristallin") == "Feuilles de Varech cristallin"
    assert pluralize_fr("Plume de Chouettard lunaire") == "Plumes de Chouettard lunaire"
    # un nom-tete capitalise apres « Jeune » s'accorde : seule la majuscule du complement gele
    assert pluralize_fr("Jeune Ravageur noir") == "Jeunes Ravageurs noirs"
    # liens et prix de la route Mage AoE : libelle traduit, URL et montant intacts
    assert t.clause("Total Cost: 15s") == "Coût total : 15s"
    assert t.clause("DON'T go below 11s 38c") == "NE PAS descendre sous 11s 38c"
    assert t.clause("CLICK HERE: https://youtu.be/x") == "CLIQUER ICI : https://youtu.be/x"
    assert t.clause("Shortcut video: https://youtu.be/x") == "Vidéo du raccourci : https://youtu.be/x"
    # balises de vol : seul [F …] est traduit, par la section vols ; [P …] reste tel quel
    vols, t.vols = t.vols, {"Westfall": "Colline des sentinelles"}
    assert t.tag("F Westfall") == "F Colline des sentinelles", "vol non traduit"
    assert t.tag("F Stormwind") == "F Stormwind", "vol inconnu modifie"
    assert t.tag("P Westfall") == "P Westfall", "balise [P] traduite"
    assert t.missing["vols"] == {"Stormwind": 1}, t.missing["vols"]
    t.vols = vols


def selftest_merge_trad():
    """Fusion du glossaire : conflits dans un palier, priorite entre paliers."""
    tmp = tempfile.mkdtemp(prefix="trad-")
    # base Guidelime simulee : le test ne depend d'aucune donnee du depot (et une cle absente de
    # la vraie base le prouve — si le parametre disparait, la cle survit et le test echoue)
    auto = {"zzz test name": "Nom de base"}
    for palier in PALIERS:
        os.makedirs(os.path.join(tmp, palier))

    def ecrire(palier, nom, data):
        json.dump(data, open(os.path.join(tmp, palier, nom), "w", encoding="utf-8"))

    def fusionne():
        """merge_trad sur le dossier de test : (resultat, sortie). Un SystemExit est renvoye, pas leve."""
        out = io.StringIO()
        try:
            with contextlib.redirect_stdout(out):
                return merge_trad(tmp, auto), out.getvalue()
        except SystemExit as exc:
            return exc, out.getvalue()

    try:
        # deux fichiers du meme palier manuel qui se contredisent : erreur, le message nomme les deux
        ecrire(MANUEL, "clauses-01.json", {"clauses": {"Talk to {N}": "Aller à {N}"}})
        ecrire(MANUEL, "clauses-02.json", {"clauses": {"Talk to {N}": "Voir {N}"}})
        resultat, sortie = fusionne()
        assert isinstance(resultat, SystemExit), "cle en conflit : SystemExit attendu"
        assert "de manuel/clauses-02.json contredit manuel/clauses-01.json" in sortie, sortie
        os.unlink(os.path.join(tmp, MANUEL, "clauses-02.json"))
        os.unlink(os.path.join(tmp, MANUEL, "clauses-01.json"))
        # le client et Wowhead /forever/ disent ce que le joueur lit : leur valeur passe devant la
        # base Guidelime (Wowhead est verifie par nom)
        ecrire(MACHINE, "wowhead.json", {"noms": {"Zzz Test Name": "Faux"}})
        assert fusionne()[0]["noms"]["Zzz Test Name"] == "Faux", "Wowhead n'ecrase pas la base"
        # le dump est apparie par identifiant : un nom anglais que les bases n'adossent a aucun
        # identifiant reste sur la valeur des bases (appariement douteux, cf. « Amulet »)
        ecrire(MACHINE, "wowhead.json", {"noms": {}})
        ecrire(MACHINE, "client.json", {"noms": {"Zzz Test Name": "Dump douteux"}})
        fusion, sortie = fusionne()
        assert fusion["noms"].get("Zzz Test Name", "Nom de base") == "Nom de base", \
            "dump sans identifiant accepte"
        # adosse a un identifiant des bases, le dump fait foi
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            fusion = merge_trad(tmp, auto, {"item:1": "Zzz Test Name"})
        assert fusion["noms"]["Zzz Test Name"] == "Dump douteux", "dump corrobore refuse"
        # une correction ecrase la source machine sans rien dire : c'est son role
        ecrire(MACHINE, "client.json", {"noms": {"Bogus Name": "Nom faux"}})
        ecrire(CORRECTION, "noms-verifies.json", {"noms": {"Bogus Name": "Nom corrigé"}})
        fusion, sortie = fusionne()
        assert fusion["noms"]["Bogus Name"] == "Nom corrigé", "correction refusee"
        assert "Bogus Name" not in sortie, sortie
        # une decision manuelle passe devant la machine, et le dit sans echouer
        ecrire(MANUEL, "noms-05.json", {"noms": {"Manual Name": "Manuel"}})
        ecrire(MACHINE, "wowhead.json", {"noms": {"Manual Name": "Wowhead"}})
        fusion, sortie = fusionne()
        assert fusion["noms"]["Manual Name"] == "Manuel", "la machine ecrase le manuel"
        assert "ecrase machine/wowhead.json" in sortie, sortie
        # une valeur machine vide (objectif de quete sans nom) n'efface pas la base
        ecrire(MACHINE, "wowhead.json", {"noms": {"Zzz Test Name": "  "}})
        fusion, sortie = fusionne()
        assert fusion["noms"].get("Zzz Test Name", "Nom de base") == "Nom de base", \
            "valeur machine vide acceptee"
        ecrire(MACHINE, "wowhead.json", {"noms": {}})
        # correction/ reste le chemin documente pour un nom que la machine voit autrement
        ecrire(CORRECTION, "noms-verifies.json",
               {"noms": {"Bogus Name": "Nom corrigé", "Manual Name": "Corrigé"}})
        fusion, sortie = fusionne()
        assert fusion["noms"]["Manual Name"] == "Corrigé", "correction refusee"
        ecrire(CORRECTION, "noms-verifies.json", {"noms": {"Bogus Name": "Nom corrigé"}})
        # deux sources machine qui divergent : la derniere gagne, mais pas en silence
        ecrire(MACHINE, "wowhead.json", {"noms": {"Zzz Src Name": "Wowhead"}})
        ecrire(MACHINE, "client.json", {"noms": {"Zzz Src Name": "Dump client"}})
        fusion, sortie = fusionne()
        assert fusion["noms"]["Zzz Src Name"] == "Dump client"
        assert "ecrase machine/wowhead.json" in sortie, sortie
        # une balise de vol traduite se range dans la section vols, fusionnee comme les autres
        ecrire(MANUEL, "vols.json", {"vols": {"Westfall": "Marche de l'Ouest"}})
        fusion, sortie = fusionne()
        assert fusion["vols"]["Westfall"] == "Marche de l'Ouest", "section vols non fusionnee"
        # un json laisse a la racine du glossaire n'est pas ignore en silence
        ecrire("", "99.json", {"clauses": {"Orphan": "Orphelin"}})
        fusion, sortie = fusionne()
        assert "Orphan" not in fusion["clauses"], "fichier hors palier fusionne"
        assert "99.json ignore" in sortie, sortie
        # une section mal nommee (guides -> guide) est signalee au lieu de perdre ses traductions
        ecrire(MANUEL, "guides-09.json", {"guide": {"Westfall": "Marche de l'Ouest"}})
        fusion, sortie = fusionne()
        assert "Westfall" not in fusion["guides"]
        assert "manuel/guides-09.json ignore la section guide" in sortie, sortie
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


def selftest_aucune_ecriture():
    """Un build en echec ne doit rien ecrire : la traduction et le controle des {N} precedent."""
    base = tempfile.mkdtemp(prefix="build-")
    garde = {k: globals()[k] for k in ("GL", "EN", "OUT", "ROOT")}
    try:
        gl = os.path.join(base, "gl")
        os.makedirs(os.path.join(gl, "trad", MANUEL))
        json.dump({"clauses": {"Talk to {N}": 1}, "noms": {}, "quetes": {}, "guides": {}},
                  open(os.path.join(gl, "cles.json"), "w", encoding="utf-8"))
        json.dump({}, open(os.path.join(gl, "auto_noms.json"), "w", encoding="utf-8"))
        json.dump({}, open(os.path.join(gl, "auto_quetes.json"), "w", encoding="utf-8"))
        # traduction volontairement sans {N} pour un original qui en porte un
        json.dump({"clauses": {"Talk to {N}": "Parler sans placeholder"}},
                  open(os.path.join(gl, "trad", MANUEL, "clauses-00.json"), "w", encoding="utf-8"))
        for d in DIRS:
            os.makedirs(os.path.join(base, "en", d))
            open(os.path.join(base, "en", d, "01.lua"), "w", encoding="utf-8").write(
                'Guidelime.registerGuide([==[\n[N 1-2 Test]\nTalk to *Murloc*[TAR1-]\n]==], "G")\n')
        globals().update(GL=gl, EN=os.path.join(base, "en"), OUT=os.path.join(base, "out"),
                         ROOT=base)
        with contextlib.redirect_stdout(io.StringIO()):
            assert main() == 1, "un {N} faux doit faire echouer le build"
        assert not os.path.exists(os.path.join(base, "out")), "le build en echec a ecrit des guides"
        assert not os.path.exists(os.path.join(base, "RAPPORT-traduction.md")), "rapport ecrit"
    finally:
        globals().update(garde)
        shutil.rmtree(base, ignore_errors=True)


def selftest_preuves():
    """La trace des noms traduits a la main doit couvrir les fichiers qu'elle annonce couvrir :
    le glossaire JSON ne porte pas de commentaire, c'est PREUVES-noms.md qui justifie chaque
    entree. Un nom ajoute sans ligne passerait sinon inapercu, et une preuve inventee annulerait
    la valeur du fichier : les formes presentes dans les bases Guidelime ou dans le dump client
    sont donc confrontees au nom frFR documente."""
    chemin = os.path.join(GL, "PREUVES-noms.md")
    if not os.path.exists(chemin):
        return
    trace = open(chemin, encoding="utf-8").read()
    # la liste des lots couverts est dans la trace, pas dans le code : ajouter un lot ne demande
    # plus de toucher a build_fr.py, et les lots anterieurs a la trace sont declares une fois
    m = re.search(r"^couvre les lots : (.+)$", trace, re.M)
    assert m, "PREUVES-noms.md : ligne « couvre les lots : … » absente"
    lots = [x.strip().strip("`") for x in m.group(1).split(",")]
    for nom in lots:
        p = os.path.join(GL, "trad", "manuel", nom)
        assert os.path.exists(p), "PREUVES-noms.md annonce %r, absent de manuel/" % nom
        for cle in json.load(open(p, encoding="utf-8"))["noms"]:
            assert "`%s`" % cle in trace, "%s : %r absent de PREUVES-noms.md" % (nom, cle)
    # la section vols ne vit pas dans un lot de noms : ses cles doivent aussi etre tracees
    vols = os.path.join(GL, "trad", "manuel", "vols.json")
    if os.path.exists(vols):
        for cle in json.load(open(vols, encoding="utf-8"))["vols"]:
            assert "`%s`" % cle in trace, "vols.json : %r absent de PREUVES-noms.md" % cle
    # un lot ajoute mais oublie dans la trace passerait inapercu : tout fichier de noms doit etre
    # soit couvert, soit declare anterieur a la trace
    m = re.search(r"^anterieurs a la trace : (.+)$", trace, re.M)
    anterieurs = [x.strip().strip("`") for x in m.group(1).split(",")] if m else []
    dossier = os.path.join(GL, "trad", "manuel")
    presents = {f for f in os.listdir(dossier) if re.match(r"noms-\d+\.json$", f)}
    oublies = presents - set(lots) - set(anterieurs)
    assert not oublies, ("PREUVES-noms.md : lots ni couverts ni declares anterieurs : %s"
                         % ", ".join(sorted(oublies)))
    # preuves verifiables : forme du client -> nom frFR annonce
    connus = dict(load("auto_noms.json"))
    connus.update({k.lower(): v for k, v in load("auto_quetes.json").items()})
    client = os.path.join(GL, "trad", "machine", "client.json")
    if os.path.exists(client):
        for section in ("noms", "quetes"):
            for k, v in (json.load(open(client, encoding="utf-8")).get(section) or {}).items():
                connus.setdefault(k.lower(), v)
    for ligne in trace.splitlines():
        if not ligne.startswith("| `"):
            continue
        cols = [c.strip() for c in ligne.strip().strip("|").split("|")]
        if len(cols) != 4:
            continue
        forme, fr_nom = cols[1], cols[3].split(" (")[0].strip()
        if "Wowhead" in forme or "Wowhead" in cols[2] or forme.startswith("pluriel de"):
            continue  # verifiee sur Wowhead seul, hors depot
        if forme.lower() in connus:
            assert connus[forme.lower()] == fr_nom, \
                "PREUVES-noms.md : %r donne %r, les bases disent %r" % (
                    forme, fr_nom, connus[forme.lower()])


def selftest():
    """Auto-controle des heuristiques : python3 tools/build_fr.py --selftest"""
    selftest_heuristiques()
    selftest_merge_trad()
    selftest_aucune_ecriture()
    selftest_preuves()
    selftest_ordre()
    print("selftest : OK")


def main():
    t = Translator()
    files_written = []
    plan = {}  # dossier -> [(nom, texte)] : rien n'est ecrit avant le controle des {N}
    for d in DIRS:
        entries = []
        for path in sorted(glob.glob(os.path.join(EN, d, "*.lua"))):
            lines = open(path, encoding="utf-8").read().split("\n")
            res = []
            for line in lines:
                if line.startswith(HEADER):
                    res.append(line)
                    continue
                fm = FOOTER.match(line)
                if fm:
                    group = GROUPS.get(fm.group(1), fm.group(1)) + " FR"
                    tail = (').title = "%s"' % t.guide(fm.group(3))) if fm.group(2) else ""
                    res.append(']==], "%s")%s' % (group, tail[1:]))
                    continue
                res.append(t.line(line))
            name = os.path.basename(path)
            # apostrophe typographique des bases frFR -> apostrophe ASCII, comme le reste du guide ;
            # pas d'espace de bord dans un nom (« *Nom * » s'affichait avec un blanc parasite)
            text = re.sub(r"\*\s*([^*]*?)\s*\*", r"*\1*", "\n".join(res).replace("\u2019", "'"))
            entries.append((name, strip_wow_codes(text)))
        # dossier vide = source renommee ou deplacee : sortir plutot que d'amputer le .toc
        if not entries:
            raise SystemExit("%s : aucun guide produit (dossier source absent ou vide)" % d)
        plan[d] = entries
        files_written.extend(d + "\\" + name for name, _ in entries)

    # un {N} mal place est detecte avant toute ecriture : un build en echec ne touche a rien.
    # invariant : aucun open(..., "w") ne doit passer au-dessus de cette ligne
    if t.bad:
        print("traductions au nombre de {N} incorrect (ignorees) :", len(t.bad))
        for b in t.bad[:20]:
            print("   ", b)
        return 1

    # avertissement seulement : un {N} inverse peut etre une tournure volontaire, la relecture tranche
    suspects = [c for c, fr in t.clauses.items() if ordre_suspect(c, fr)]
    if suspects:
        print("ordre des {N} suspect (avertissement) :", len(suspects))
        for c in suspects[:20]:
            print("   ", c)

    for d, entries in plan.items():
        outdir = os.path.join(OUT, d)
        os.makedirs(outdir, exist_ok=True)
        for name, text in entries:
            open(os.path.join(outdir, name), "w", encoding="utf-8").write(text)
        written = {name for name, _ in entries}
        for stale in glob.glob(os.path.join(outdir, "*.lua")):
            if os.path.basename(stale) not in written:
                os.remove(stale)

    toc = [
        "## Interface: " + toc_field("Interface"),
        "## Title: Guidelime |cff2a9df4ResurrectedXP Forever FR|r (Alliance)",
        "## Author: RestedXP (route), converted for Guidelime, traduction FR non officielle",
        "## Version: " + toc_field("Version") + FR_SUFFIX,
        "## Dependencies: " + toc_field("Dependencies"),
        "## Notes: Traduction francaise du guide RestedXP Forever (Alliance) pour Guidelime.",
        "## IconTexture: Interface\\AddOns\\" + ADDON + "\\Media\\Icon.tga",
        "## X-Website: " + WEBSITE,
        "## X-Curse-Project-ID: " + CURSE_ID,
        "## X-Wago-ID: " + WAGO_ID,
        "",
    ] + files_written
    open(os.path.join(OUT, TOC), "w",
         encoding="utf-8").write("\n".join(toc) + "\n")

    total_occ = sum(t.cles["clauses"].values())
    miss_occ = sum(t.missing["clauses"].values())
    name_occ = sum(t.cles["noms"].values())
    miss_names = {n: c for n, c in t.cles["noms"].items() if t.resolve_name(n) is None}
    miss_name = sum(miss_names.values())
    quest_occ = sum(t.cles["quetes"].values())
    miss_quests = {q: c for q, c in t.cles["quetes"].items() if t.resolve_quest(q) is None}
    miss_quest = sum(miss_quests.values())
    prose_occ = sum(t.prose_quetes.values())
    miss_prose = {q: c for q, c in t.prose_quetes.items() if t.resolve_quest(q) is None}
    miss_prose_occ = sum(miss_prose.values())

    rep = ["# Rapport de traduction FR", "",
           "Genere par `tools/build_fr.py`. Voir `README-FR.md` pour la politique de traduction.", "",
           "Les elements restants sont volontairement laisses en anglais : contenu ajoute par WoW Forever",
           "ou textes absents des bases frFR de Guidelime. Pour les traduire, ajouter une entree dans",
           "`glossaire/trad/manuel/*.json` puis relancer `tools/build_fr.py`.", "",
           "| Element | Distincts | Traduits | Reste | Occurrences restantes |",
           "|---|---|---|---|---|",
           "| Clauses | %d | %d | %d | %d / %d (%.1f%%) |" % (
               len(t.cles["clauses"]), len(t.cles["clauses"]) - len(t.missing["clauses"]),
               len(t.missing["clauses"]), miss_occ, total_occ, 100.0 * miss_occ / total_occ),
           "| Noms | %d | %d | %d | %d / %d (%.1f%%) |" % (
               len(t.cles["noms"]), len(t.cles["noms"]) - len(miss_names),
               len(miss_names), miss_name, name_occ, 100.0 * miss_name / name_occ),
           "| Titres de quetes | %d | %d | %d | %d / %d (%.1f%%) |" % (
               len(t.cles["quetes"]), len(t.cles["quetes"]) - len(miss_quests),
               len(miss_quests), miss_quest, quest_occ, 100.0 * miss_quest / quest_occ),
           "| Titres de quetes cites dans la prose | %d | %d | %d | %d / %d (%.1f%%) |" % (
               len(t.prose_quetes), len(t.prose_quetes) - len(miss_prose),
               len(miss_prose), miss_prose_occ, prose_occ,
               100.0 * miss_prose_occ / prose_occ if prose_occ else 0.0),
           "| Descriptions de guides | %d | %d | %d | %d / %d (%.1f%%) |" % (
               len(t.details_seen), len(t.details_seen) - len(t.missing["details"]),
               len(t.missing["details"]), sum(t.missing["details"].values()), t.details_occ,
               100.0 * sum(t.missing["details"].values()) / t.details_occ if t.details_occ else 0.0),
           "| Vols | %d | %d | %d | %d / %d (%.1f%%) |" % (
               len(t.vols_seen), len(t.vols_seen) - len(t.missing["vols"]),
               len(t.missing["vols"]), sum(t.missing["vols"].values()), t.vols_occ,
               100.0 * sum(t.missing["vols"].values()) / t.vols_occ if t.vols_occ else 0.0),
           ""]
    t.missing["noms"] = miss_names
    t.missing["quetes"] = dict(miss_quests, **miss_prose)
    for key, label in (("guides", "Titres de guides"), ("clauses", "Clauses restees en anglais"),
                       ("noms", "Noms restes en anglais"), ("quetes", "Titres de quetes restes en anglais"),
                       ("details", "Descriptions de guides restees en anglais"),
                       ("vols", "Vols restes en anglais")):
        items = sorted(t.missing[key].items(), key=lambda kv: (-kv[1], kv[0]))
        if not items:
            continue  # section vide : rien a lire, et trois titres « (0) » d'affilee ne disent rien
        rep.append("## %s (%d)" % (label, len(items)))
        rep.append("")
        for k, v in items:
            rep.append("- `%s` (%d)" % (k, v))
        rep.append("")
    # noms abreges resolus par la seule entree des bases qui se termine par eux : a relire,
    # c'est la regle la plus heuristique de la chaine (une base unique mais mal choisie passe)
    rep.append("## Noms abreges resolus par suffixe (%d)" % len(t.suffixe))
    rep.append("")
    rep.append("| Nom du guide | Nom des bases | Traduction retenue |")
    rep.append("|---|---|---|")
    for k, (base, fr) in sorted(t.suffixe.items()):
        rep.append("| `%s` | `%s` | %s |" % (k, base, fr))
    rep.append("")
    open(os.path.join(ROOT, "RAPPORT-traduction.md"), "w", encoding="utf-8").write("\n".join(rep))

    print("fichiers ecrits :", len(files_written))
    print("clauses : %d/%d distinctes traduites, reste %.1f%% des occurrences" % (
        len(t.cles["clauses"]) - len(t.missing["clauses"]), len(t.cles["clauses"]),
        100.0 * miss_occ / total_occ))
    print("noms restants : %d distincts (%.1f%% des occurrences)" % (
        len(t.missing["noms"]), 100.0 * miss_name / name_occ))
    print("quetes restantes : %d distinctes (%.1f%% des occurrences)" % (
        len(t.missing["quetes"]), 100.0 * miss_quest / quest_occ))
    print("guides non traduits :", len(t.missing["guides"]))
    return 0


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        selftest()
    else:
        sys.exit(main())
