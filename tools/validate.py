#!/usr/bin/env python3
"""Verifie l'integrite de l'addon FR genere (tools/build_fr.py).

Controles :
 1. meme nombre de lignes que la source
 2. meme sequence de balises ; identifiants, objectifs, coordonnees et noms de zones inchanges
 3. nombre de separateurs \\\\ et de marqueurs * identiques
 4. aucun placeholder {N} residuel, aucun nom de balise inconnu
 5. balises [N]/[NX]/[LI] coherentes entre elles (chaque NX/LI pointe vers un guide existant)
 6. structure Lua des fichiers (une seule chaine longue par fichier)
 7. reste d'anglais sur une liste de tournures frequentes
 8. registre : aucune instruction au vouvoiement en tete de segment (le glossaire est la source)
"""
import glob
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from addon import OUT, TOC, DIRS  # noqa: E402
from build_fr import merge_trad  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "upstream", "Guidelime_ResurrectedXP_Forever_Alliance")
GL = os.path.join(ROOT, "glossaire")
# dossiers de l'amont : les cinq sont construits, DIRS en est la seule source ; un dossier ajoute
# a l'amont sans etre dans DIRS fait echouer le controle du .toc
EN_DIRS = DIRS
SEP = "\\" * 2
TAG = re.compile(r"\[([^\]]*)\]")
SEGMENT = re.compile(r"(\. |; |! |\? |: | et | puis )")
VOUVOIEMENT = re.compile(
    r"^\(?(?:(?:Ne\s+|N')(?:vous\s+)?)?([a-zà-ÿ]{2,}ez|faites|dites|soyez|veuillez)"
    r"(?:-[a-zà-ÿ]+)?(?=[\s,.)]|$)", re.I)
# mots en -ez qui ne sont pas des verbes d'instruction : preposition, nom propre, fin de condition
PAS_UN_VERBE = {"chez", "assez", "marez", "voulez", "avez", "devez", "devrez", "pourrez",
                "pouvez", "possédez", "connaissez"}
QUEST_TAG = re.compile(r"^(Q[AATCS])([0-9/?]+)((?:,[0-9]*)?)")
GUIDE_TAG = re.compile(r"^(NX|LI|N)\s*(\d*\.?\d*)\s*-?\s*(\d*\.?\d*)\s*(.*)$")
XP_TAG = re.compile(r"^(XP)\s*(\d+)([+\-.]?)(\d*)\s*(.*)$")
ENGLISH = ["Talk to ", "Turn in", "Accept ", "Loot them", "Vendor trash", "Kill ", "Train ",
           "Fly to", "Hearth to", "Buy ", "Grind ", "Equip the", "Click the", "Skip this",
           "Only if you", "Travel to", "Take the", "Cast ", "Use the", "Go to the", "Collect "]
STOP_EN = re.compile(r"(?<![A-Za-z])(the|you|your|this|that|any|if|it|not|of|and|with|from|into|"
                     r"his|her|they|when|which|have|has|does|was|were)(?![A-Za-z])")

errors = []
warnings = []


def norm_tag(content):
    """Cle de comparaison d'une balise : ignore les titres traduisibles."""
    if content.startswith("D "):
        return "DETAILS"
    if content[:2] == "F ":
        return "F :nom"
    m = XP_TAG.match(content)
    if m:
        return "XP:%s%s%s" % (m.group(2), m.group(3), m.group(4))
    m = QUEST_TAG.match(content)
    if m:
        return "QUEST:" + m.group(1) + m.group(2) + m.group(3)
    m = GUIDE_TAG.match(content)
    if m and m.group(1) in ("N", "NX", "LI"):
        return "%s:%s-%s" % (m.group(1), m.group(2), m.group(3))
    return content


def check_file(src_path, out_path):
    vols = load_vols()
    src = open(src_path, encoding="utf-8").read().split("\n")
    out = open(out_path, encoding="utf-8").read().split("\n")
    rel = os.path.relpath(out_path, OUT)
    if len(src) != len(out):
        errors.append("%s : %d lignes au lieu de %d" % (rel, len(out), len(src)))
        return []
    if not out[0].startswith("Guidelime.registerGuide([==["):
        errors.append("%s : entete Lua manquant" % rel)
    last = [ln for ln in out if ln.strip()][-1]
    if not re.match(r'^\]==\], "[^"]*"\)(\.title = "[^"]*")?$', last):
        errors.append("%s : ligne finale Lua invalide %r" % (rel, last[:80]))
    body = "\n".join(out[1:])
    if body.count("]==]") != 1:
        errors.append("%s : delimiteur de fin ]==] en nombre inattendu" % rel)
    guides = []
    for i, (a, b) in enumerate(zip(src, out), 1):
        if i == 1:
            continue
        ta, tb = TAG.findall(a), TAG.findall(b)
        na, nb = [norm_tag(t) for t in ta], [norm_tag(t) for t in tb]
        if na != nb:
            errors.append("%s:%d : balises differentes\n  EN %s\n  FR %s" % (rel, i, na, nb))
            continue
        # un nom de vol ne change que s'il vient de la section vols du glossaire
        for t_src, t_fr in zip(ta, tb):
            if t_src.startswith("F "):
                src_name, fr_name = t_src[2:].strip(), t_fr[2:].strip()
                if fr_name != src_name and vols.get(src_name) != fr_name:
                    errors.append("%s:%d : nom de vol hors glossaire (%s -> %s)"
                                  % (rel, i, src_name, fr_name))
        # une description [D …] identique a l'anglaise n'a pas ete traduite : simple reste a
        # traduire (liste par RAPPORT-traduction.md et le corps de la PR upstream), pas un echec
        for t in tb:
            if t.startswith("D ") and t in ta:
                warnings.append("%s:%d : description de guide non traduite" % (rel, i))
                break
        for t in tb:
            m = GUIDE_TAG.match(t)
            if m and m.group(1) == "N":
                guides.append((m.group(2), m.group(3), m.group(4).strip()))
        if a.count(SEP) != b.count(SEP):
            errors.append("%s:%d : nombre de separateurs \\\\ different" % (rel, i))
        if a.count("*") != b.count("*"):
            errors.append("%s:%d : marqueurs * differents (%d vs %d)" % (rel, i, a.count("*"), b.count("*")))
        if "{N}" in b:
            errors.append("%s:%d : placeholder {N} non substitue" % (rel, i))
    return guides


_VOLS = None


def load_vols():
    """Noms de vols traduits, fusionnes par merge_trad (meme ordre de paliers que le build)."""
    global _VOLS
    if _VOLS is None:
        _VOLS = merge_trad()["vols"]
    return _VOLS


def load_vols_names():
    """Noms de points de vol frFR de la table que charge le client (Camelot, interface 16001)."""
    base = os.environ.get("GUIDELIME_DIR", "/tmp/gl/Guidelime")
    p = os.path.join(base, "Data", "FlightmasterDB_Locales-Camelot.lua")
    if not os.path.exists(p):
        return set()
    src = open(p, encoding="utf-8").read()
    i = src.find('["frFR"]')
    if i < 0:
        return set()
    j = src.find("\n}", i)
    blk = src[i:j] if j >= 0 else src[i:]
    return {m.group(2).split(",")[0].strip()
            for m in re.finditer(r'\[(\d+)\] = "([^"]*)"', blk)}


def load_guidelime():
    """Codes de balises et noms de zones connus de Guidelime (pour prouver l'absence d'erreur de parsing)."""
    base = os.environ.get("GUIDELIME_DIR", "/tmp/gl/Guidelime")
    codes, zones = set(), set()
    gp = os.path.join(base, "GuideParser.lua")
    if os.path.exists(gp):
        src = open(gp, encoding="utf-8").read()
        block = src[src.find("GP.codes = {"):]
        block = block[:block.find("\n}")]
        codes = set(re.findall(r'= "([A-Z]+)"', block))
    md = os.path.join(base, "Data", "MapDB.lua")
    if os.path.exists(md):
        src = open(md, encoding="utf-8").read()
        zones = set(re.findall(r'^\s*(?:\[\d+\]\s*=\s*)?"([^"]+)",', src, re.M))
    return codes, zones


def zone_ok(name, zones):
    def norm(s):
        s = s.lower().replace(" ", "").replace("'", "")
        return s[3:] if s.startswith("the") else s
    n = norm(name)
    return any(norm(z) == n for z in zones)


def check_toc(root, toc_name, dirs):
    """Chaque fichier .lua d'un dossier de guides doit etre declare dans le .toc, et inversement."""
    toc = os.path.join(root, toc_name)
    if not os.path.exists(toc):
        errors.append("%s : .toc introuvable" % toc_name)
        return
    listed = {l.strip().replace("\\", "/") for l in open(toc, encoding="utf-8")
              if l.strip() and not l.strip().startswith("##")}
    on_disk = {os.path.join(d, os.path.basename(p)).replace("\\", "/") for d in dirs
               for p in glob.glob(os.path.join(root, d, "*.lua"))}
    for entry in sorted(listed - on_disk):
        errors.append("%s : %s declare mais absent du disque" % (toc_name, entry))
    for entry in sorted(on_disk - listed):
        errors.append("%s : %s absent du .toc (ne sera jamais charge)" % (toc_name, entry))


def selftest():
    """Auto-controle du garde-fou de registre : python3 tools/validate.py --selftest"""
    assert VOUVOIEMENT.match("Ignorez cette étape").group(1) == "Ignorez"
    assert VOUVOIEMENT.match("(ignorez si vous êtes déjà niveau 10)").group(1) == "ignorez"
    assert VOUVOIEMENT.match("Ne vous téléportez pas avant").group(1) == "téléportez"
    assert VOUVOIEMENT.match("N'oubliez pas la quête").group(1) == "oubliez"
    for irr in ("Faites-le", "Dites-lui", "Soyez prudent", "Veuillez noter"):
        assert VOUVOIEMENT.match(irr), irr
    assert VOUVOIEMENT.match("Tuer les loups") is None
    assert VOUVOIEMENT.match("Ne pas se soucier des rendus") is None
    assert VOUVOIEMENT.match("Chez Marez").group(1).lower() in PAS_UN_VERBE
    assert VOUVOIEMENT.match("Si vous avez fini") is None
    assert SEGMENT.split("Tuer X et Parlez à Y")[2] == "Parlez à Y"
    assert SEGMENT.split("Acheter puis Parlez à Y")[2] == "Parlez à Y"
    # noms de points de vol : la table du client est lue par locale, et un bloc sans fin ne
    # deborde pas sur le reste du fichier
    tmp = tempfile.mkdtemp(prefix="vols-")
    try:
        os.makedirs(os.path.join(tmp, "Data"))
        with open(os.path.join(tmp, "Data", "FlightmasterDB_Locales-Camelot.lua"), "w",
                  encoding="utf-8") as f:
            f.write('addon.FM.flightmasterDB_Locales = {\n["deDE"] = {\n\t[4] = "Wächterhügel, Westfall",\n}\n'
                    '["frFR"] = {\n\t[4] = "Colline des sentinelles, marche de l\'Ouest",\n}\n}\n'
                    'autre = {\n\t[9] = "Pas un point de vol",\n}\n')
        old = os.environ.get("GUIDELIME_DIR")
        os.environ["GUIDELIME_DIR"] = tmp
        assert load_vols_names() == {"Colline des sentinelles"}, load_vols_names()
        if old is None:
            del os.environ["GUIDELIME_DIR"]
        else:
            os.environ["GUIDELIME_DIR"] = old
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print("selftest : OK")


def main():
    if "--selftest" in sys.argv:
        selftest()
        return 0
    groups = {}
    group_files = {}
    for d in DIRS:
        for path in sorted(glob.glob(os.path.join(SRC, d, "*.lua"))):
            out_path = os.path.join(OUT, d, os.path.basename(path))
            if not os.path.exists(out_path):
                errors.append("%s : fichier FR manquant" % out_path)
                continue
            g = check_file(path, out_path)
            txt = open(out_path, encoding="utf-8").read()
            m = re.search(r'^\]==\], "([^"]*)"', txt, re.M)
            group = m.group(1) if m else "?"
            groups.setdefault(group, set()).update(g)
            group_files.setdefault(group, []).append(out_path)

    check_toc(SRC, "Guidelime_ResurrectedXP_Forever_Alliance.toc", EN_DIRS)
    check_toc(OUT, TOC, DIRS)

    # coherence des liens de guides
    for group, names in groups.items():
        for path in group_files.get(group, []):
            txt = open(path, encoding="utf-8").read()
            for line in txt.split("\n")[1:]:
                for t in TAG.findall(line):
                    m = GUIDE_TAG.match(t)
                    if m and m.group(1) in ("NX", "LI"):
                        key = (m.group(2), m.group(3), m.group(4).strip())
                        if key not in names:
                            errors.append("%s : %s pointe vers un guide inexistant %s" % (
                                os.path.basename(path), m.group(1), key))

    # syntaxe Lua (si luac est disponible)
    luac = shutil.which("luac")
    lua_files = sorted(glob.glob(os.path.join(OUT, "*", "*.lua")))
    if luac:
        bad = [p for p in lua_files if subprocess.run([luac, "-p", p], capture_output=True).returncode]
        for p in bad:
            errors.append("%s : syntaxe Lua invalide (luac -p)" % os.path.relpath(p, OUT))
        print("syntaxe Lua (luac -p) :", "%d/%d fichiers valides" % (len(lua_files) - len(bad), len(lua_files)))
    else:
        print("syntaxe Lua : luac absent, controle ignore")

    # reste d'anglais
    english = 0
    for path in glob.glob(os.path.join(OUT, "*", "*.lua")):
        for i, line in enumerate(open(path, encoding="utf-8"), 1):
            text = TAG.sub("", line)
            text = re.sub(r"\*[^*]*\*", "", text)
            for w in ENGLISH:
                if w in text:
                    english += 1
                    warnings.append("%s:%d : tournure anglaise « %s »" % (
                        os.path.relpath(path, OUT), i, w.strip()))
                    break
            # phrase non traduite : deux mots outils anglais minuscules (les noms propres
            # et titres laisses en anglais sont capitalises, ils ne declenchent pas)
            words = {m.group(1) for m in STOP_EN.finditer(text)}
            if len(words) >= 2:
                english += 1
                warnings.append("%s:%d : mots anglais dans la prose (%s)" % (
                    os.path.relpath(path, OUT), i, ", ".join(sorted(words))))

    # codes de mise en forme WoW non evalues (|4singulier:pluriel;, |c...|r, |H...|h) : ils
    # s'affichent tels quels dans le guide, ils n'ont rien a y faire
    for path in glob.glob(os.path.join(OUT, "*", "*.lua")):
        for i, line in enumerate(open(path, encoding="utf-8"), 1):
            if "|" in line:
                errors.append("%s:%d : code WoW non evalue (%s)" % (
                    os.path.relpath(path, OUT), i, line.strip()[:70]))

    # registre : une instruction commence a l'infinitif (« Parler à », « Tuer »), pas au vouvoiement
    vouvoiement = 0
    for path in glob.glob(os.path.join(OUT, "*", "*.lua")):
        for i, line in enumerate(open(path, encoding="utf-8"), 1):
            if i == 1:
                continue
            for chunk in TAG.sub("", line).split(SEP):
                core = chunk.strip()
                if not core:
                    continue
                for seg in SEGMENT.split(core)[0::2]:
                    m = VOUVOIEMENT.match(seg.strip())
                    if m and m.group(1).lower() not in PAS_UN_VERBE:
                        vouvoiement += 1
                        errors.append("%s:%d : vouvoiement « %s »" % (
                            os.path.relpath(path, OUT), i, m.group(1)))

    # parsing Guidelime : codes de balises et noms de zones connus
    codes, zones = load_guidelime()
    if not codes:
        print("AVERTISSEMENT : Guidelime introuvable (GUIDELIME_DIR ou /tmp/gl/Guidelime).")
        print("                Controles de codes de balises et de zones ignores.")
    if codes:
        for path in glob.glob(os.path.join(OUT, "*", "*.lua")):
            for i, line in enumerate(open(path, encoding="utf-8"), 1):
                if i == 1:
                    continue
                for t in TAG.findall(line):
                    code = t[:3] if t[:3] in codes else t[:2] if t[:2] in codes else t[:1]
                    if code not in codes:
                        errors.append("%s:%d : code de balise inconnu de Guidelime [%s]" % (
                            os.path.relpath(path, OUT), i, t[:20]))
                        continue
                    if code in ("G", "L"):
                        m = re.match(r"^[GL]\s*[\d.]+\s*,\s*[\d.]+\s*,?\s*([\d.]*)\s*(.*)$", t)
                        if m and m.group(2) and zones and not zone_ok(m.group(2), zones):
                            errors.append("%s:%d : zone inconnue de Guidelime [%s]" % (
                                os.path.relpath(path, OUT), i, t[:40]))

    # un nom de vols doit exister dans la table des points de vol du client : une faute de
    # frappe passerait sinon le build en silence (le nom s'afficherait sans jamais resoudre)
    noms_vols = load_vols_names()
    if not noms_vols:
        print("AVERTISSEMENT : noms de points de vol introuvables (GUIDELIME_DIR ou /tmp/gl/Guidelime).")
        print("                Controle des noms de vols ignore.")
    if noms_vols:
        for cle, valeur in sorted(load_vols().items()):
            if valeur not in noms_vols:
                errors.append("glossaire vols : %r -> %r absent des points de vol frFR" % (cle, valeur))

    print("fichiers verifies :", len(glob.glob(os.path.join(OUT, "*", "*.lua"))))
    print("codes de balises Guidelime :", len(codes), "| zones connues :", len(zones))
    print("groupes de guides :", len(groups))
    print("lignes avec reste d'anglais :", english)
    print("segments encore au vouvoiement :", vouvoiement)
    if errors:
        print("\nERREURS (%d) :" % len(errors))
        for e in errors[:40]:
            print(" -", e)
    if warnings:
        print("\nAVERTISSEMENTS : %d (echantillon)" % len(warnings))
        for w in warnings[:10]:
            print(" -", w)
    print("\nRESULTAT :", "ECHEC" if errors else "OK")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
