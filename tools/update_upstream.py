#!/usr/bin/env python3
"""Met a jour les guides anglais d'origine (upstream/) depuis CurseForge.

Modes :
    --check           compare la version locale a la derniere publiee (0 = a jour, 2 = mise a jour dispo) ;
                      telecharge l'archive quand le nom du fichier ne porte pas de numero, pour lire
                      son ## Version
    --apply           telecharge la derniere version et remplace upstream/<addon>/
    --from-zip ZIP    meme chose depuis une archive locale (ni reseau ni cle)
    --selftest        verifie le parsing d'une reponse factice, sans reseau

Aucune cle n'est necessaire : les metadonnees viennent de cfwidget (service tiers qui expose
l'API CurseForge) et l'archive du CDN mediafilez. La variable CF_API_KEY reste optionnelle :
elle sert de repli sur edge.forgecdn.net, qui exige un x-api-key depuis juillet 2026.
"""
import json
import os
import re
import shutil
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EN_ADDON = "Guidelime_ResurrectedXP_Forever_Alliance"
UPSTREAM = os.path.join(ROOT, "upstream", EN_ADDON)
TOC = os.path.join(UPSTREAM, EN_ADDON + ".toc")
SLUG = "guidelime-resurrectedxp-alliance-forever"
CFWIDGET = "https://api.cfwidget.com/wow/addons/%s"
CDN_MEDIA = "https://mediafilez.forgecdn.net/files/%d/%d/%s"
CDN_EDGE = "https://edge.forgecdn.net/files/%d/%d/%s"
AGENT = "GuidelimeFR-upstream/1.0"


def fetch_bytes(url, key=None):
    headers = {"User-Agent": AGENT}
    if key:
        headers["x-api-key"] = key
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=120) as resp:
        return resp.read()


def fetch_json(url):
    try:
        return json.loads(fetch_bytes(url).decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise SystemExit("cfwidget injoignable (%s) : %s\n"
                         "         reessayer plus tard, ou telecharger l'archive a la main puis"
                         " --from-zip" % (exc.code, url))
    except (urllib.error.URLError, ValueError) as exc:
        raise SystemExit("cfwidget injoignable (%s) : %s" % (exc, url))


def toc_version(text):
    """Version declaree dans un .toc, ou "" si la ligne manque."""
    for line in text.splitlines():
        if line.startswith("## Version:"):
            return line.split(":", 1)[1].strip()
    return ""


def local_version(path=TOC):
    version = toc_version(open(path, encoding="utf-8").read())
    if not version:
        raise SystemExit("## Version introuvable dans %s" % path)
    return version


def parse_version(text):
    """'1.7.6' -> (1, 7, 6) ; tolere un suffixe ('1.7.7-fr.1' -> (1, 7, 7))."""
    m = re.match(r"(\d+(?:\.\d+)*)", text.strip())
    if not m:
        return ()
    return tuple(int(x) for x in m.group(1).split("."))


def latest_release(payload):
    """Dernier fichier de type release, le plus recent par uploaded_at."""
    rel = [f for f in payload.get("files", []) if f.get("type") == "release"]
    if not rel:
        raise SystemExit("aucun fichier release pour %s" % SLUG)
    return max(rel, key=lambda f: f.get("uploaded_at", ""))


def file_version(f):
    """Version de l'addon : 'Guidelime … 1.8.0.zip' -> 1.8.0. Le champ `version` de cfwidget
    est la version du jeu (1.60.1), pas celle de l'addon."""
    for field in ("display", "name"):
        m = re.search(r"(\d+\.\d+(?:\.\d+)*)", f.get(field) or "")
        if m:
            return m.group(1)
    return ""


def up_to_date(remote, local):
    """Une version illisible ne vaut jamais « a jour » : l'auteur publie souvent des archives
    sans numero dans le nom, et parse_version("") vaut () donc <= a tout."""
    return bool(parse_version(remote)) and parse_version(remote) <= parse_version(local)


def open_addon_zip(path):
    """Zip de l'addon, deja verifie (zip valide et .toc present)."""
    try:
        zf = zipfile.ZipFile(path)
    except zipfile.BadZipFile:
        raise SystemExit("ce n'est pas une archive zip : %s" % path)
    if EN_ADDON + "/" + EN_ADDON + ".toc" not in zf.namelist():
        zf.close()
        raise SystemExit("archive inattendue : %s/%s.toc absent de %s" % (EN_ADDON, EN_ADDON, path))
    return zf


def zip_version(path):
    """Version lue dans le .toc de l'archive, sans extraire (fichier publie sans numero)."""
    with open_addon_zip(path) as zf:
        text = zf.read(EN_ADDON + "/" + EN_ADDON + ".toc").decode("utf-8", "replace")
    version = toc_version(text)
    if not version:
        raise SystemExit("## Version introuvable dans le .toc de %s" % path)
    return version


def save(f, data, tmp):
    """Ecrit l'archive dans un dossier temporaire dont l'appelant garde la propriete."""
    path = os.path.join(tmp, f["name"])
    with open(path, "wb") as fh:
        fh.write(data)
    return path


def remote_version(f, key=None, fetch=None):
    """(version publiee, dossier temporaire de l'archive ou None). Sans numero dans le nom, on
    telecharge l'archive pour lire son .toc ; avec un numero, aucun acces reseau."""
    version = file_version(f)
    if version:
        return version, None
    print("version inconnue dans le nom du fichier (%s), lecture du .toc de l'archive"
          % f["name"], file=sys.stderr)
    tmp = tempfile.mkdtemp(prefix="cf-")
    try:
        version = zip_version(save(f, (fetch or download)(f, key), tmp))
    except BaseException:
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    print("version lue dans l'archive : %s" % version, file=sys.stderr)
    return version, tmp


def cdn_urls(f):
    """URL mediafilez (sans cle) puis edge (repli, x-api-key requis depuis juillet 2026)."""
    ident, name = f["id"], f["name"]
    return (CDN_MEDIA % (ident // 1000, ident % 1000, name),
            CDN_EDGE % (ident // 1000, ident % 1000, name))


def download(f, key=None):
    media, edge = cdn_urls(f)
    try:
        return fetch_bytes(media)
    except urllib.error.HTTPError as exc:
        if not key or exc.code not in (401, 403, 404):
            raise SystemExit("telechargement refuse (%s) : %s" % (exc.code, media))
    except urllib.error.URLError as exc:
        raise SystemExit("CDN injoignable (%s) : %s" % (exc, media))
    try:
        return fetch_bytes(edge, key)
    except urllib.error.HTTPError as exc:
        raise SystemExit("telechargement refuse (%s) : %s (repli edge, x-api-key fourni)"
                         % (exc.code, edge))
    except urllib.error.URLError as exc:
        raise SystemExit("CDN injoignable (%s) : %s (repli edge)" % (exc, edge))


def install_zip(path, target=None):
    """Remplace upstream/<addon>/ par le contenu du zip ; renvoie la version installee."""
    if not os.path.exists(path):
        raise SystemExit("archive introuvable : %s" % path)
    # version lue avant tout : une archive sans ## Version: ne doit pas remplacer l'arbre
    zip_version(path)
    target = target or UPSTREAM
    # temporaire sur le meme systeme de fichiers que la cible : le remplacement se fait par
    # renommage, qui echoue d'un disque a l'autre
    parent = os.path.dirname(target)
    old = target + ".old"
    try:
        os.makedirs(parent, exist_ok=True)
        tmp = tempfile.mkdtemp(prefix="upstream-", dir=parent)
    except OSError as exc:
        raise SystemExit("remplacement impossible : %s" % exc)
    try:
        with open_addon_zip(path) as zf:
            zf.extractall(tmp)
        shutil.rmtree(old, ignore_errors=True)
        existed = os.path.isdir(target)
        try:
            if existed:
                os.rename(target, old)
            os.rename(os.path.join(tmp, EN_ADDON), target)
        except OSError as exc:
            if existed and os.path.isdir(old) and not os.path.isdir(target):
                os.rename(old, target)
            raise SystemExit("remplacement impossible : %s" % exc)
        shutil.rmtree(old, ignore_errors=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return local_version(os.path.join(target, EN_ADDON + ".toc"))


def selftest():
    payload = {"id": 1802706, "files": [
        {"id": 9742557, "name": "Guidelime_ResurrectedXP_Forever_Alliance-1.8.0.zip",
         "display": "Guidelime_ResurrectedXP_Forever_Alliance 1.8.0.zip", "type": "release",
         "version": "1.60.1", "uploaded_at": "2026-11-22T00:00:47.207Z"},
        {"id": 9717407, "name": "Guidelime_ResurrectedXP_Forever_Alliance.zip",
         "display": "Guidelime_ResurrectedXP_Forever_Alliance.zip", "type": "release",
         "version": "1.60.1", "uploaded_at": "2026-11-20T15:19:48.210Z"},
        {"id": 9999999, "name": "beta-1.9.0.zip", "display": "1.9.0-beta", "type": "beta",
         "version": "1.60.1", "uploaded_at": "2026-11-23T00:00:00Z"},
    ]}
    latest = latest_release(payload)
    assert latest["id"] == 9742557, "un beta plus recent ne doit pas etre retenu"
    assert file_version(latest) == "1.8.0"
    assert file_version({"display": "Guidelime_ResurrectedXP_Forever_Alliance.zip",
                         "name": "Guidelime_ResurrectedXP_Forever_Alliance-1.7.5.zip"}) == "1.7.5"
    media, edge = cdn_urls(latest)
    assert media == ("https://mediafilez.forgecdn.net/files/9742/557/"
                     "Guidelime_ResurrectedXP_Forever_Alliance-1.8.0.zip"), media
    assert edge == ("https://edge.forgecdn.net/files/9742/557/"
                    "Guidelime_ResurrectedXP_Forever_Alliance-1.8.0.zip"), edge
    assert parse_version("1.8.0") > parse_version("1.7.6")
    assert parse_version("1.7.7-fr.2") == (1, 7, 7)

    assert up_to_date("1.8.0", "1.8.0")
    assert not up_to_date("1.9.0", "1.8.0")
    assert not up_to_date("", "1.8.0"), "une version illisible ne doit jamais etre « a jour »"

    nameless = {"id": 9800000, "name": EN_ADDON + ".zip", "display": EN_ADDON + ".zip",
                "type": "release", "version": "1.60.1", "uploaded_at": "2026-12-01T10:00:00Z"}
    assert file_version(nameless) == ""
    tmp = tempfile.mkdtemp(prefix="selftest-")
    try:
        path = os.path.join(tmp, EN_ADDON + ".zip")
        with zipfile.ZipFile(path, "w") as zf:
            zf.writestr(EN_ADDON + "/" + EN_ADDON + ".toc",
                        "## Interface: 16001\n## Version: 1.9.0\n")
        assert zip_version(path) == "1.9.0"

        def fake_fetch(f, key):
            return open(path, "rb").read()

        remote, got = remote_version(nameless, fetch=fake_fetch)
        assert remote == "1.9.0", remote
        assert not up_to_date(remote, "1.8.0")
        assert zip_version(os.path.join(got, nameless["name"])) == "1.9.0"
        shutil.rmtree(got, ignore_errors=True)

        def no_fetch(f, key):
            raise AssertionError("le nom porte une version : aucun telechargement attendu")

        versioned = dict(nameless, name=EN_ADDON + "-1.8.0.zip", display=EN_ADDON + " 1.8.0.zip")
        assert remote_version(versioned, fetch=no_fetch) == ("1.8.0", None)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    with tempfile.NamedTemporaryFile("w", suffix=".toc", delete=False, encoding="utf-8") as tmp:
        tmp.write("## Interface: 16001\n## Version: 1.8.0\n")
    try:
        assert local_version(tmp.name) == "1.8.0"
        assert parse_version(local_version(tmp.name)) > parse_version("1.7.6")
    finally:
        os.unlink(tmp.name)

    # install_zip : archive invalide = cible intacte, archive valide = remplacement par renommage
    base = tempfile.mkdtemp(prefix="inst-")
    try:
        cible = os.path.join(base, EN_ADDON)
        os.makedirs(cible)
        with open(os.path.join(cible, "garde.txt"), "w") as fh:
            fh.write("intact")

        mauvais = os.path.join(base, "mauvais.zip")
        with zipfile.ZipFile(mauvais, "w") as zf:
            zf.writestr(EN_ADDON + "/autre.lua", "-- x")
        try:
            install_zip(mauvais, cible)
        except SystemExit:
            pass
        else:
            raise AssertionError("zip sans .toc : SystemExit attendu")
        assert os.path.exists(os.path.join(cible, "garde.txt")), "cible alteree par une archive invalide"

        sans_version = os.path.join(base, "sans_version.zip")
        with zipfile.ZipFile(sans_version, "w") as zf:
            zf.writestr(EN_ADDON + "/" + EN_ADDON + ".toc", "## Interface: 16001\n")
        try:
            install_zip(sans_version, cible)
        except SystemExit:
            pass
        else:
            raise AssertionError("toc sans ## Version: SystemExit attendu")
        assert os.path.exists(os.path.join(cible, "garde.txt")), "cible alteree par une archive sans version"

        bon = os.path.join(base, "bon.zip")
        with zipfile.ZipFile(bon, "w") as zf:
            zf.writestr(EN_ADDON + "/" + EN_ADDON + ".toc", "## Interface: 16001\n## Version: 1.9.0\n")
        assert install_zip(bon, cible) == "1.9.0", "version installee inattendue"
        assert local_version(os.path.join(cible, EN_ADDON + ".toc")) == "1.9.0", "toc installe illisible"
        assert not os.path.exists(cible + ".old"), "sauvegarde .old laissee derriere"
        assert not os.path.exists(os.path.join(cible, "garde.txt")), "ancien contenu non remplace"

        # premier install : cible inexistante, donc aucun arbre a renommer en .old
        cible2 = os.path.join(base, "neuve")
        assert install_zip(bon, cible2) == "1.9.0", "premier install rate"
        assert os.path.isfile(os.path.join(cible2, EN_ADDON + ".toc")), "toc absent apres premier install"
    finally:
        shutil.rmtree(base, ignore_errors=True)
    print("selftest : OK")


def main():
    args = sys.argv[1:]
    if "--selftest" in args:
        selftest()
        return 0
    if "--from-zip" in args:
        print("upstream mis a jour : version %s" % install_zip(args[args.index("--from-zip") + 1]))
        return 0
    key = os.environ.get("CF_API_KEY")
    latest = latest_release(fetch_json(CFWIDGET % SLUG))
    remote, tmpdir = remote_version(latest, key)
    try:
        local = local_version()
        if up_to_date(remote, local):
            print("a jour : %s (derniere publiee : %s)" % (local, remote))
            return 0
        print("mise a jour disponible : %s -> %s (%s)" % (local, remote, latest["name"]))
        if "--apply" not in args:
            return 2
        if tmpdir is None:
            tmpdir = tempfile.mkdtemp(prefix="cf-")
            save(latest, download(latest, key), tmpdir)
        print("upstream mis a jour : version %s" % install_zip(os.path.join(tmpdir, latest["name"])))
        return 0
    finally:
        if tmpdir:
            shutil.rmtree(tmpdir, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
