#!/usr/bin/env python3
"""Remonte la version FR apres une mise a jour de l'addon anglais.

Usage : python3 tools/bump_version.py <version amont>
        python3 tools/bump_version.py --selftest

Effet : FR_SUFFIX = "-fr.1" dans tools/build_fr.py, et une section CHANGELOG.md pour
<version amont>-fr.1. Sans elle, release.py --selftest echoue et la PR amont part rouge.
Le workflow upstream.yml appelle ce tool ; il peut se rejouer sans effet.
"""
import datetime
import os
import re
import shutil
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rewrite(path, pattern, repl):
    """Remplace une occurrence ; n'ecrit rien si le fichier ne change pas (rejeu sans effet)."""
    src = open(path, encoding="utf-8").read()
    if not re.search(pattern, src):
        raise SystemExit("%s : motif introuvable (%s)" % (os.path.basename(path), pattern))
    new = re.sub(pattern, repl, src, count=1)
    if new != src:
        open(path, "w", encoding="utf-8").write(new)


def version_amont(texte):
    """Version amont de la premiere section du journal (« ## [1.8.0-fr.5] » -> (1, 8, 0))."""
    m = re.search(r"(?m)^## \[(\d+(?:\.\d+)*)-fr\.", texte)
    return tuple(int(x) for x in m.group(1).split(".")) if m else ()


def bump(root, version, jour):
    """Passe la version FR a <version>-fr.1 et ouvre sa section CHANGELOG ; renvoie la version FR."""
    if not version.strip():
        raise SystemExit("version amont vide")
    ver = version.strip() + "-fr.1"
    chemin = os.path.join(root, "CHANGELOG.md")
    texte = open(chemin, encoding="utf-8").read()
    # deja publiee : ne rien toucher, sinon le suffixe recule et un numero deja envoye ressort
    if re.search(r"(?m)^## \[%s\](?=[\s—]|$)" % re.escape(ver), texte):
        return ver
    # une version anterieure ferait reculer le .toc sans que release.py le voie
    actuelle = version_amont(texte)
    demandee = tuple(int(x) for x in version.strip().split("."))
    if actuelle and demandee <= actuelle:
        raise SystemExit("version %s : le journal est deja a %s, refus d'une regression"
                         % (version.strip(), ".".join(str(x) for x in actuelle)))
    rewrite(os.path.join(root, "tools", "build_fr.py"),
            r'(?m)^FR_SUFFIX = "-fr\.\d+"', 'FR_SUFFIX = "-fr.1"')
    # ancre sur « ## [ » : un titre ajoute au preambule ne doit pas deplacer la section
    rewrite(chemin, r"(?m)^## \[",
            "## [%s] — %s\n\nGuides anglais mis à jour ; traduction française régénérée sur cette"
            " version.\n\n## [" % (ver, jour))
    return ver


def selftest():
    """Auto-controle : python3 tools/bump_version.py --selftest"""
    base = tempfile.mkdtemp(prefix="bump-")
    build = os.path.join(base, "tools", "build_fr.py")
    journal = os.path.join(base, "CHANGELOG.md")
    try:
        os.makedirs(os.path.dirname(build))
        open(build, "w", encoding="utf-8").write('FR_SUFFIX = "-fr.4"  # suffixe\n')
        open(journal, "w", encoding="utf-8").write(
            "# Journal\n\n## Format\n\nBla bla.\n\n## [1.8.0-fr.4] — 2026-11-01\n\n- x\n")

        assert bump(base, "1.9.0", "2026-12-01") == "1.9.0-fr.1"
        assert 'FR_SUFFIX = "-fr.1"' in open(build, encoding="utf-8").read()
        texte = open(journal, encoding="utf-8").read()
        # la section passe avant la premiere section de version, pas apres « ## Format »
        assert texte.index("## [1.9.0-fr.1]") > texte.index("## Format"), texte
        assert texte.index("## [1.9.0-fr.1]") < texte.index("## [1.8.0-fr.4]"), texte

        # rejeu : rien ne bouge
        assert bump(base, "1.9.0", "2026-12-02") == "1.9.0-fr.1"
        assert open(journal, encoding="utf-8").read() == texte, "rejeu non idempotent"

        # version anterieure : refusee, sinon le .toc recule sans que release.py le voie
        try:
            bump(base, "1.7.6", "2026-12-03")
        except SystemExit:
            pass
        else:
            raise AssertionError("version anterieure : SystemExit attendu")
        assert open(journal, encoding="utf-8").read() == texte, "journal modifie par un refus"

        # une version deja presente ne doit pas faire reculer le suffixe (numero deja publie)
        open(build, "w", encoding="utf-8").write('FR_SUFFIX = "-fr.4"  # suffixe\n')
        assert bump(base, "1.9.0", "2026-12-02") == "1.9.0-fr.1"
        assert 'FR_SUFFIX = "-fr.4"' in open(build, encoding="utf-8").read(), "suffixe recule"

        # motif absent : echec explicite plutot qu'une reecriture muette
        open(build, "w", encoding="utf-8").write("autre chose\n")
        try:
            bump(base, "2.0.0", "2026-12-03")
        except SystemExit:
            pass
        else:
            raise AssertionError("FR_SUFFIX absent : SystemExit attendu")

        try:
            bump(base, "", "2026-12-03")
        except SystemExit:
            pass
        else:
            raise AssertionError("version vide : SystemExit attendu")
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print("selftest : OK")


def main():
    if "--selftest" in sys.argv:
        selftest()
        return 0
    if len(sys.argv) < 2:
        raise SystemExit("usage : python3 tools/bump_version.py <version amont>")
    print("version FR :", bump(ROOT, sys.argv[1], datetime.date.today().isoformat()))
    return 0


if __name__ == "__main__":
    sys.exit(main())
