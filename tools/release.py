#!/usr/bin/env python3
"""Envoie l'archive de l'addon sur CurseForge et Wago Addons.

Usage :
    python3 tools/release.py --dry-run     # affiche ce qui serait envoye, sans reseau
    python3 tools/release.py               # envoie vraiment

Variables d'environnement (requises hors --dry-run) :
    CF_PROJECT_ID, CF_API_TOKEN       CurseForge (jeton : projet > API Tokens)
    WAGO_PROJECT_ID, WAGO_API_TOKEN   Wago Addons (jeton : developer dashboard)

L'archive doit exister (python3 tools/package.py). Le texte du changelog vient de CHANGELOG.md.
"""
import json
import os
import re
import sys
import urllib.request
import uuid

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from addon import ADDON, OUT, TOC as ADDON_TOC  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ZIP = os.path.join(ROOT, "dist", ADDON + ".zip")
TOC = os.path.join(OUT, ADDON_TOC)
CHANGELOG = os.path.join(ROOT, "CHANGELOG.md")
INTERNES = ("glossaire/", "tools/", "CI ", "RAPPORT-")
CURSE_URL = "https://wow.curseforge.com/api/projects/%s/upload-file"
WAGO_URL = "https://addons.wago.io/api/projects/%s/version"
CURSE_PUBLIC = "https://www.curseforge.com/api/v1/mods/%s/files"
WAGO_PUBLIC = "https://addons.wago.io/addons/%s/versions?stability=%s"


def _get(url, accept="application/json"):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": accept})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read().decode("utf-8", "replace")


def curse_status(want):
    """(etat, detail) : fichier public du projet CurseForge portant cette version."""
    pid = os.environ.get("CF_PROJECT_ID", "1829310")
    files = json.loads(_get(CURSE_PUBLIC % pid)).get("data") or []
    for f in files:
        name = f.get("displayName") or f.get("fileName") or ""
        if want in name:
            return "publie", "%s | type %s | versions %s" % (
                name, f.get("releaseType"), ", ".join(str(v) for v in f.get("gameVersions") or []))
    return "attente", "aucun fichier %s (%d fichier(s) public(s))" % (want, len(files))


def wago_releases(body):
    """(label, date) des releases d'une page Wago, lue en Inertia : depuis 2026 le JSON est dans un
    <script data-page="app"> (page AddonDetails, `metadata.recent_releases`), avant dans l'attribut
    data-page="…" echappe (`releases.data`)."""
    import html as html_mod

    m = re.search(r'<script[^>]*data-page="app"[^>]*>(.*?)</script>', body, re.S)
    if m:
        props = json.loads(m.group(1)).get("props", {})
        out = [(rel.get("label") or "", rel.get("created_at") or "")
               for rel in (props.get("releases") or {}).get("data") or []]
        for rel in ((props.get("metadata") or {}).get("recent_releases") or {}).values():
            out.append((rel.get("label") or "", rel.get("created_at") or ""))
        return out
    m = re.search(r'data-page="([^"]+)"', body)
    if not m:
        return []
    props = json.loads(html_mod.unescape(m.group(1))).get("props", {})
    return [(rel.get("label") or "", rel.get("created_at") or "")
            for rel in (props.get("releases") or {}).get("data") or []]


def wago_status(want):
    """(etat, detail) : release Wago de cette version, tous canaux confondus."""
    slug = os.environ.get("WAGO_SLUG", ADDON.lower().replace("_", "-"))
    seen = []
    for stability in ("stable", "beta", "alpha"):
        body = _get(WAGO_PUBLIC % (slug, stability), accept="text/html")
        for label, date in wago_releases(body):
            seen.append(label)
            if want in label:
                return "publie", "%s | canal %s%s" % (
                    label, stability, " | " + date[:10] if date else "")
    return "attente", "aucune release %s (%s)" % (want, ", ".join(seen) or "aucune")


def publication_status():
    """Etat de publication de la version courante sur CurseForge et Wago (public, sans jeton).

    Un fichier depose sur un projet neuf reste invisible tant que la moderation ne l'a pas approuve.
    Code de sortie : 0 publie partout, 2 en attente quelque part, 1 erreur.
    """
    want = version()
    codes = []
    for name, check in (("CurseForge", curse_status), ("Wago", wago_status)):
        try:
            state, detail = check(want)
        except Exception as exc:  # noqa: BLE001 - message brut de l'API
            print("%-11s ERREUR : etat illisible (%s)" % (name, exc), file=sys.stderr)
            codes.append(1)
            continue
        print("%-11s %s : %s" % (name, state, detail))
        codes.append(0 if state == "publie" else 2)
    if 1 in codes:
        return 1
    return 0 if all(c == 0 for c in codes) else 2


def version():
    for line in open(TOC, encoding="utf-8"):
        if line.startswith("## Version:"):
            return line.split(":", 1)[1].strip()
    raise SystemExit("## Version introuvable dans %s" % TOC)


def internes(notes):
    """Marqueurs d'outillage presents dans les notes : elles sont lues par les joueurs."""
    return [x for x in INTERNES if x in notes]


def avertir_internes(notes):
    marques = internes(notes)
    if marques:
        print("ATTENTION : la section %s cite de l'outillage (%s) ; elle est lue par les joueurs,"
              " ces details vont dans le corps du commit" % (version(), ", ".join(marques)), file=sys.stderr)


def changelog(text=None):
    """Section de CHANGELOG.md de la version courante ; absente = erreur, jamais de repli."""
    ver = version()
    text = open(CHANGELOG, encoding="utf-8").read() if text is None else text
    m = re.search(r"^## \[?%s\]?(?=[\s—]|$).*?$(.*?)(?=^## |\Z)" % re.escape(ver), text, re.M | re.S)
    if not m:
        raise SystemExit("section %s absente de CHANGELOG.md" % ver)
    return m.group(1).strip()


def multipart(fields, path):
    """Corps multipart/form-data minimal (une seule piece : le fichier)."""
    boundary = uuid.uuid4().hex
    body = b""
    for name, value in fields.items():
        body += ("--%s\r\nContent-Disposition: form-data; name=\"%s\"\r\n\r\n%s\r\n"
                 % (boundary, name, value)).encode("utf-8")
    body += ("--%s\r\nContent-Disposition: form-data; name=\"file\"; filename=\"%s\"\r\n"
             "Content-Type: application/zip\r\n\r\n" % (boundary, os.path.basename(path))).encode("utf-8")
    body += open(path, "rb").read() + ("\r\n--%s--\r\n" % boundary).encode("utf-8")
    return body, "multipart/form-data; boundary=%s" % boundary


def post(url, headers, body, content_type):
    req = urllib.request.Request(url, data=body, headers=dict(headers, **{"Content-Type": content_type}))
    with urllib.request.urlopen(req, timeout=120) as resp:
        return resp.status, resp.read().decode("utf-8", "replace")


def file_id(text):
    """Identifiant du fichier CurseForge dans la reponse : sans lui, un 200 ne prouve pas que
    l'envoi a abouti. Le corps renvoye par Wago n'est pas documente : ne pas l'exiger."""
    try:
        body = json.loads(text)
    except ValueError:
        return None
    return body.get("id") if isinstance(body, dict) else None


def notes_file():
    """--notes <fichier> : ecrit la section du CHANGELOG de la version courante (notes de release)."""
    if "--notes" not in sys.argv:
        return None
    path = sys.argv[sys.argv.index("--notes") + 1]
    notes = changelog()
    avertir_internes(notes)
    open(path, "w", encoding="utf-8").write(notes + "\n")
    print("notes de version ecrites dans %s" % path)
    return 0


def selected_targets(targets):
    """--only curse|wago : restreint l'envoi a une plateforme (defaut : les deux)."""
    if "--only" not in sys.argv:
        return targets
    want = sys.argv[sys.argv.index("--only") + 1].strip().lower()
    alias = {"curse": "CurseForge", "curseforge": "CurseForge", "wago": "Wago Addons"}
    if want not in alias:
        raise SystemExit("cible inconnue : %s (attendu : curse ou wago)" % want)
    return [t for t in targets if t[0] == alias[want]]


def release_types():
    """(type CurseForge, stabilite Wago) : envoi manuel = beta, tag = release/stable.

    Un fichier `release` depose sur un projet neuf part en moderation ; le workflow de tag force
    CF_RELEASE_TYPE=release, et Wago suit (stable), sauf WAGO_STABILITY explicite.
    """
    cf = os.environ.get("CF_RELEASE_TYPE", "beta")
    wago = os.environ.get("WAGO_STABILITY", "stable" if cf == "release" else "beta")
    return cf, wago


def selftest():
    """Verifie hors reseau la logique de publication : notes, types, cibles, URLs."""
    ver = version()
    assert ver.count("-fr.") == 1, ver
    notes = changelog()
    assert notes, "section vide"
    assert not [ln for ln in notes.split("\n") if ln.startswith("## ")], "les notes ne doivent contenir qu'une version"

    try:
        changelog(text="## [0.0.0-fr.1] — 2000-01-01\n\n- rien\n")
    except SystemExit:
        pass
    else:
        raise AssertionError("section absente : SystemExit attendu")
    try:
        changelog(text="## [%s0] — 2000-01-01\n\n- rien\n" % ver)
    except SystemExit:
        pass
    else:
        raise AssertionError("section %s0 : SystemExit attendu (pas de prefixe commun)" % ver)
    assert internes("- `glossaire/` regenere"), "marqueur d'outillage non detecte"
    assert not internes("- Les instructions du guide sont a l'infinitif"), "faux positif d'outillage"

    os.environ.pop("CF_RELEASE_TYPE", None)
    os.environ.pop("WAGO_STABILITY", None)
    assert release_types() == ("beta", "beta")
    os.environ["CF_RELEASE_TYPE"] = "release"
    assert release_types() == ("release", "stable")
    os.environ["WAGO_STABILITY"] = "alpha"
    assert release_types() == ("release", "alpha")
    os.environ.pop("CF_RELEASE_TYPE", None)
    os.environ.pop("WAGO_STABILITY", None)

    assert CURSE_URL % "1829310" == "https://wow.curseforge.com/api/projects/1829310/upload-file"
    assert WAGO_URL % "mKOalZNx" == "https://addons.wago.io/api/projects/mKOalZNx/version"

    names = [t[0] for t in _targets("x", "x", "beta", "beta", "1.60.1")]
    assert names == ["CurseForge", "Wago Addons"], names
    # un 200 sans id n'est pas un envoi confirme
    assert file_id('{"id": 9801543}') == 9801543
    assert file_id('{"error": "invalid game version"}') is None
    assert file_id("") is None
    assert file_id("[1, 2]") is None
    page = ('<script data-page="app" type="application/json">'
            '{"props": {"metadata": {"recent_releases": {"forever": {"label": "1.2.3-fr.4"}}}}}</script>')
    assert wago_releases(page) == [("1.2.3-fr.4", "")], wago_releases(page)
    vieille = ('<div data-page="{&quot;props&quot;:{&quot;releases&quot;:'
               '{&quot;data&quot;:[{&quot;label&quot;:&quot;1.2.3-fr.4&quot;}]}}}"></div>')
    assert wago_releases(vieille) == [("1.2.3-fr.4", "")], wago_releases(vieille)
    assert wago_releases("<html></html>") == []
    print("selftest : OK")


def _targets(ver, notes, release_type, wago_stability, wago_patch):
    game_version = int(os.environ.get("CF_GAME_VERSION_ID", "17053"))
    return [
        ("CurseForge", "CF_PROJECT_ID", "CF_API_TOKEN", CURSE_URL,
         {"metadata": json.dumps({"changelog": notes, "changelogType": "markdown",
                                  "displayName": ver, "releaseType": release_type,
                                  "gameVersions": [game_version]})},
         "version de jeu %d, type %s" % (game_version, release_type)),
        ("Wago Addons", "WAGO_PROJECT_ID", "WAGO_API_TOKEN", WAGO_URL,
         {"metadata": json.dumps({"label": ver, "stability": wago_stability, "changelog": notes,
                                  "supported_forever_patch": wago_patch})},
         "canal %s, patch Forever %s" % (wago_stability, wago_patch)),
    ]


def main():
    dry = "--dry-run" in sys.argv
    if "--status" in sys.argv:
        return publication_status()
    if "--notes" in sys.argv:
        return notes_file()
    if "--selftest" in sys.argv:
        selftest()
        return 0
    if not os.path.exists(ZIP):
        raise SystemExit("archive absente : lancer python3 tools/package.py")
    ver, notes = version(), changelog()
    avertir_internes(notes)
    # version de jeu CurseForge : 17053 = Forever 1.60.1. Sans elle, le fichier s'affiche
    # « no game version » et n'est pas propose par l'application.
    game_version = int(os.environ.get("CF_GAME_VERSION_ID", "17053"))
    release_type, wago_stability = release_types()
    # Wago exige un patch de jeu : Forever n'y connait que 1.60.1.
    wago_patch = os.environ.get("WAGO_PATCH", "1.60.1")
    targets = _targets(ver, notes, release_type, wago_stability, wago_patch)
    missing = []
    envoyes = []  # plateformes qui ont accepte le fichier : relancer y creerait un doublon
    for name, id_var, token_var, url, fields, detail in selected_targets(targets):
        pid = os.environ.get(id_var)
        token = os.environ.get(token_var)
        where = url % (pid or "<%s>" % id_var)
        print("%-12s %s  version %s  fichier %s  (%s)"
              % (name, where, ver, os.path.basename(ZIP), detail))
        if dry:
            continue
        if not pid or not token:
            missing.append("%s : %s et %s requis" % (name, id_var, token_var))
            continue
        body, ctype = multipart(fields, ZIP)
        header = ({"X-Api-Token": token} if name == "CurseForge" else {"authorization": "Bearer " + token})
        try:
            status, text = post(url % pid, header, body, ctype)
            print("  -> HTTP %s %s" % (status, text[:120]))
            envoyes.append(name)
            # corps de reponse verifie pour CurseForge seulement ({"id": …} documente) : celui de
            # Wago n'est pas documente, un envoi reussi ne doit pas etre rapporte en echec
            if name == "CurseForge" and file_id(text) is None:
                # un 200 sans corps arrive (proxy, coupure) alors que le fichier est accepte :
                # relancer creerait un doublon sur le projet
                missing.append("%s : envoi non confirme (reponse sans id), verifier la page du"
                               " projet avant de relancer (%s)" % (name, text[:120]))
        except Exception as exc:  # noqa: BLE001 - on remonte le message brut de l'API
            missing.append("%s : %s" % (name, exc))
    if missing:
        for msg in missing:
            print("ERREUR :", msg, file=sys.stderr)
        if envoyes:
            print("ATTENTION : fichier recu par %s ; relancer renverrait la meme version"
                  % ", ".join(envoyes), file=sys.stderr)
        return 1
    print("ok" if not dry else "dry-run : rien n'a ete envoye")
    return 0


if __name__ == "__main__":
    sys.exit(main())
