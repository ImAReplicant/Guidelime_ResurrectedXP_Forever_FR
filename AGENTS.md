# AGENTS.md — repère pour les agents et les mainteneurs

Dépôt des **traductions françaises** de *Guidelime — ResurrectedXP Forever* (WoW Forever,
client `Interface: 16001`). L'addon **Alliance** est publié aujourd'hui ; la version **Horde** viendra
plus tard (d'où le nom du dépôt sans « Alliance »). Les guides anglais ne sont pas publiés ici : ils sont
l'entrée de build.

## Carte du dépôt

```
Guidelime_ResurrectedXP_Forever_Alliance_FR/   l'addon publié (généré, voir plus bas)
  Speedrun/ Dungeon Route/ Riverglades/        172 guides traduits
  Dungeon Quests/ Mage AoE/                    (les cinq dossiers de l'amont)
  Media/Icon.tga, Media/icon-256.png           icônes (tools/make_icon.sh)
upstream/Guidelime_ResurrectedXP_Forever_Alliance/   guides EN d'origine — entrée de build, jamais publiée
tools/                                         chaîne de production (Python 3, sans dépendance)
glossaire/                                     mémoire de traduction (trad/) + instantanés générés
RAPPORT-traduction.md                          ce qui reste en anglais (généré)
```

Le nom de l'addon est centralisé dans `tools/addon.py` (`ADDON`, surchargeable par la variable
d'environnement `ADDON_NAME`) : c'est le point d'entrée pour une seconde édition.

### Ajouter la version Horde (plus tard)

1. Déposer les guides EN Horde dans `upstream/Guidelime_ResurrectedXP_Forever_Horde/`.
2. Ajouter un glossaire généré par corpus : `cles.json`, `name_ids.json`, `auto_*` décrivent **un** corpus
   de guides, ils ne peuvent pas être partagés entre Alliance et Horde. La mémoire de traduction
   `glossaire/trad/` (clauses, noms, quêtes) reste commune.
3. Construire avec `ADDON_NAME=Guidelime_ResurrectedXP_Forever_Horde_FR` et un dossier de sortie dédié
   (`tools/addon.py` accepte déjà la surcharge ; `build_fr.py` lit `upstream/…_Alliance` en dur, à
   paramétrer à ce moment-là).
4. Ajouter le job correspondant dans `.github/workflows/release.yml` et un second projet CurseForge/Wago
   (un projet par addon, chacun avec son `## X-Curse-Project-ID` / `## X-Wago-ID`).

Projet anglais d'origine : <https://www.curseforge.com/wow/addons/guidelime-resurrectedxp-alliance-forever>.
L'icône est dérivée de celle de [Guidelime](https://github.com/max-ri/Guidelime) (© max-ri) ; elle sera
retirée sur demande de l'auteur.

## Commandes

```bash
python3 tools/extract.py          # unités à traduire + noms FR des bases Guidelime
python3 tools/extract.py --selftest    # auto-contrôle de l'appariement nom → identifiant
python3 tools/wowhead_names.py    # complète les noms restants via Wowhead /forever/ (réseau)
python3 tools/wowhead_names.py --quetes   # idem pour les titres de quêtes (machine/wowhead-quetes.json)
python3 tools/wowhead_names.py --selftest  # auto-contrôle hors réseau
python3 tools/questie_names.py    # noms FR de la base QuestieDB (tag épinglé, réseau) -> machine/questie.json
python3 tools/questie_names.py --selftest  # auto-contrôle hors réseau
python3 tools/import_dump.py --selftest   # auto-contrôle du garde-fou de l'import du dump client
python3 tools/bump_version.py <version>   # version FR -fr.1 + section CHANGELOG (fait par la CI)
python3 tools/bump_version.py --selftest  # auto-contrôle de la remontée de version
python3 tools/build_fr.py         # génère l'addon FR + RAPPORT-traduction.md
python3 tools/build_fr.py --selftest   # auto-contrôle des heuristiques
python3 tools/validate.py         # porte de sortie (code 1 si erreur)
python3 tools/package.py          # dist/Guidelime_ResurrectedXP_Forever_Alliance_FR.zip
python3 tools/release.py --dry-run     # uploads CurseForge + Wago (sans réseau)
python3 tools/update_upstream.py --check   # l'addon anglais a-t-il bougé ? (sans clé)
bash tools/make_icon.sh           # régénère Media/icon-256.png et Media/Icon.tga
```

`extract.py`, `validate.py` et `gen_dump.py` lisent une installation de Guidelime :
`GUIDELIME_DIR=/chemin/vers/Guidelime` (défaut `/tmp/gl/Guidelime`).

## Mettre à jour depuis l'amont

Les guides anglais viennent de [CurseForge](https://www.curseforge.com/wow/addons/guidelime-resurrectedxp-alliance-forever)
et sont recopiés dans `upstream/` par `tools/update_upstream.py` :

| Commande | Effet |
|---|---|
| `--check` | compare la version de `upstream/…/*.toc` à la dernière publiée ; code 0 = à jour, **2 = mise à jour disponible**, 1 = erreur. Quand le nom du fichier publié ne porte pas de numéro (`Guidelime_…_Alliance.zip`), l'archive est téléchargée pour lire le `## Version` de son `.toc` : `--check` peut donc être lent et dépendre du CDN |
| `--apply` | télécharge et remplace `upstream/Guidelime_ResurrectedXP_Forever_Alliance/` (rien d'autre ne bouge) |
| `--from-zip <archive>` | même chose depuis un zip téléchargé à la main — utile si le service tiers tombe |
| `--selftest` | vérifie le parsing d'une réponse factice, hors ligne |

**Aucune clé n'est nécessaire.** Les métadonnées viennent de [cfwidget](https://api.cfwidget.com/wow/addons/guidelime-resurrectedxp-alliance-forever)
(service tiers qui expose les données CurseForge : id du projet, fichiers, `uploaded_at`) et l'archive du
CDN `mediafilez.forgecdn.net`. L'API officielle `api.curseforge.com/v1` demanderait une clé de la console
*CurseForge for Studios*, qui est un programme B2B sur candidature — inutile ici.

`CF_API_KEY` reste **optionnelle** : si elle est fournie, elle sert de repli sur `edge.forgecdn.net`, qui
exige un `x-api-key` depuis juillet 2026. Si cfwidget est injoignable, `--check` échoue avec un message
explicite ; on passe alors par un téléchargement manuel + `--from-zip`. Une version illisible ne vaut
**jamais** « à jour » : sans numéro dans le nom et sans `## Version` lisible dans l'archive, `--check`
sort en code 1.

Enchaînement après une mise à jour (ou laisser la CI le faire) :

```bash
python3 tools/update_upstream.py --apply
python3 tools/extract.py && python3 tools/build_fr.py && python3 tools/validate.py
```

La version FR suit l'amont automatiquement (`1.7.6` → `1.8.0-fr.1`) : `FR_SUFFIX` ne se bump que pour un
changement **de traduction** à version amont identique. Le workflow `upstream.yml` fait cette vérification
chaque mercredi (sans aucun secret) et ouvre une pull request intitulée `Upstream <version>` avec les guides
modifiés et les restes à traduire ; si l'amont n'a pas bougé, il ne produit rien. Il remet lui-même
`FR_SUFFIX` à `-fr.1` et ouvre la section `CHANGELOG.md` de la nouvelle version, sans quoi la PR serait
rouge (`release.py --selftest` exige cette section). La section créée est un **gabarit** : la compléter
(ce que la nouvelle version amont apporte aux joueurs) avant de publier.

## Règles dures

- **Ne jamais éditer un fichier généré** : `Guidelime_ResurrectedXP_Forever_Alliance_FR/`,
  `RAPPORT-traduction.md`, `glossaire/{cles,name_ids,quest_ids,en_ids,auto_*}.json`,
  `glossaire/trad/machine/`, `Guidelime_FR_Dump/`. On édite la source, puis on relance la
  chaîne.
- **Toute modification d'un guide sous `upstream/` exige `build_fr.py` + `validate.py` dans le même
  commit** : la CI échoue sinon (« fichiers générés non à jour »).
- Le français du guide est à l'**infinitif** en début d'instruction (« Parler à », « Cocher »), et le
  pronom passe **devant** l'infinitif (« Les fouiller », « L'utiliser », « Se placer »). La règle porte sur
  la **source** (le glossaire), pas sur une transformation : `validate.py` échoue si un segment commence
  par un verbe en `-ez` ou un impératif irrégulier (`Faites`, `Dites`, `Soyez`, `Veuillez`), hors condition
  « si vous … ». Le milieu de phrase (après une virgule) n'est pas contrôlé. Les possessifs suivent le
  genre **et le nombre** du nom (`sa *Tête*`, `ses *Documents scellés*`, `votre *Viande d'ours*` ; listes
  `FEMININE`, `INVARIABLES`, `PLURIEL`/`SINGULIER` dans `build_fr.py`).
- Dans le glossaire, une clé et sa valeur doivent avoir **le même nombre de `{N}`** (sinon la traduction
  est ignorée et le build échoue).
- **Ne jamais traduire** les noms de zones dans `[G …]`/`[L …]`, ni les classes/races de
  `[A …]`/`[GA …]` (clés de recherche de Guidelime). Le nom des balises `[F …]` s'affiche tel quel en
  jeu : il se traduit par la section `vols` du glossaire, et seulement quand le nom est vérifié.
  `[P …]` reste en anglais (le nom s'insère dans une phrase : « Prendre le [P …] point de vol »).
  `[S …]`/`[H …]` restent en anglais par choix.
- Pas de commentaire dans le code Python/Lua produit ; les commentaires existants expliquent un « pourquoi ».
  Le JSON du glossaire n'en porte pas non plus : la justification d'un nom ajouté à la main va dans
  `glossaire/PREUVES-noms.md` (nom → forme composée du client → preuve → nom frFR). Le fichier est lu par
  `build_fr.py --selftest` : un lot de noms absent de sa ligne « couvre les lots », ou une preuve qui
  contredit les bases, fait échouer le build.
- `glossaire/trad/` est fusionné **par paliers**, pas par nom de fichier : `machine/`
  (`wowhead.json`, `wowhead-quetes.json`, `client.json`, `sv.json`), puis `manuel/`, puis `correction/`.
  Une clé du palier suivant écrase celle du précédent : la main de l'homme passe avant la machine, qui
  passe avant les bases Guidelime (hors paliers). Le nom d'un fichier ne porte aucune priorité.
  `merge_trad()` **fait échouer le build** dès que deux fichiers du palier `manuel/` donnent des valeurs
  différentes pour la même clé (une clé recopiée à l'identique passe). Une entrée de `manuel/` qui écrase
  une source machine est annoncée sans échouer ; le palier `correction/` écrase **tout** sans rien dire,
  machine comme manuel — c'est son rôle, et le chemin documenté pour un nom que la machine voit autrement
  (`correction/noms-verifies.json`). Un `.json` posé à la racine de `trad/` n'est **pas** fusionné : le
  build l'annonce et l'ignore, comme une section mal nommée (un `"guide"` au lieu de `"guides"`).
- **Le client fait foi sur les noms** : une valeur de `machine/` passe devant les bases Guidelime frFR
  (localisation plus ancienne, qui traduit des noms de famille que Forever garde en anglais). Le dump
  `client.json` n'écrase une base que si son nom anglais est adossé à un identifiant des bases
  (`en_ids.json`) ; `wowhead.json`, vérifié par nom, passe toujours. Une valeur machine au singulier est
  accordée au pluriel quand le guide écrit un pluriel (`Black Broodlings` → « Rejetons noirs »). Les
  noms de PNJ du dump viennent de QuestieDB, qui suit le client (contre-vérifié sur Wowhead `/forever/`,
  cf. `glossaire/PREUVES-noms.md`).
- `machine/questie.json` (`tools/questie_names.py`, tag QuestieDB épinglé, `l10n/Forever` joint aux
  noms anglais de `data/Forever`) est la source machine **la moins prioritaire** : `MACHINE_ORDRE` la
  place en premier, elle ne remplace donc que la base Guidelime frFR, jamais `wowhead*`, `client.json`,
  `sv.json`, `manuel/` ni `correction/`. Le tool écarte les clés déjà portées par ces sources (même sous
  une autre casse : `client.json` garde `faded photograph`) et n'apparie que la casse ignorée : le
  pluriel d'un nom absent de la base reste à `build_fr.py`. Sa l10n Forever garde parfois les noms
  propres anglais (« Continuer vers Stormwind », « Garde de Stormwind », « Requête de Stormpike ») :
  8 noms où elle contredit le client sont écrasés par `correction/noms-verifies.json`. Là où elle
  contredit la base (297 noms : noms de famille et titres que Forever garde en anglais), Wowhead
  `/forever/` lui donne raison 295 fois sur 297, cf. `glossaire/PREUVES-noms.md`.
- La section de `CHANGELOG.md` d'une version est **lue par les joueurs** : les détails d'outillage
  (`glossaire/`, `tools/`, `CI`, `RAPPORT-`) vont dans le corps du commit, pas dans le journal.
  `release.py` échoue si la section de la version courante manque et avertit si elle cite de l'outillage.

## Version et publication

1. Bumper `## Version` dans `upstream/Guidelime_ResurrectedXP_Forever_Alliance/Guidelime_ResurrectedXP_Forever_Alliance.toc`
   (version amont) et `FR_SUFFIX` (`-fr.1` → `-fr.2`) dans `tools/build_fr.py` si seule la traduction change.
2. Ajouter la section correspondante dans `CHANGELOG.md` (contenu joueur uniquement, cf. « Règles dures ») :
   sans elle, `release.py` échoue.
3. `extract` → `build_fr` → `validate` → `package`, puis commit.
4. Tag `v<version>` (ex. `v1.7.6-fr.2`) et push : la CI reconstruit, vérifie, publie la release GitHub
   et envoie l'archive sur CurseForge et Wago.

Premier envoi manuel (avant tout tag) : `release.py` envoie en **beta** par défaut, pour ne pas publier une
version `release` sur un projet tout neuf ; le workflow de tag force `release`.

```bash
python3 tools/package.py
CF_PROJECT_ID=1829310 CF_API_TOKEN=… python3 tools/release.py
```

`CF_GAME_VERSION_ID` (défaut `17053` = Forever 1.60.1) doit correspondre à la version de jeu du client :
sans elle, le fichier s'affiche « no game version » et n'est pas proposé par l'application CurseForge.

Un fichier envoyé sur un projet neuf reste **en attente de modération** avant d'être listé publiquement.
`python3 tools/release.py --status` interroge les pages publiques des deux plateformes et affiche l'état de
la version courante (`publie : 1.8.0-fr.1 | type 2 | versions 1.60.1` / `canal beta`) ; code **0** publié
partout, **2** en attente, **1** illisible. Le workflow `upstream` (hebdomadaire) lance cette vérification
et émet un avertissement tant qu'une plateforme manque.

Attention au contrôle manuel côté Wago : les releases ne sont **pas** dans la page du projet
(`/addons/<slug>` n'a pas de champ `releases`), mais dans
`https://addons.wago.io/addons/<slug>/versions?stability=beta` (puis `stable`, `alpha`).

Corriger le type, la version de jeu ou le changelog d'un fichier **déjà envoyé** (sans ré-uploader) :
`POST https://wow.curseforge.com/api/projects/1829310/update-file`, en-tête `X-Api-Token`, champ `metadata`
= `{"fileID": <id>, "displayName": …, "releaseType": "beta|release|alpha", "gameVersions": [17053],
"changelog": …, "changelogType": "markdown"}`. La réponse `{"id": <fileID>}` confirme que le fichier
appartient bien au projet.

### Checklist de première publication (à faire une fois)

- [x] Dépôt distant et `WEBSITE` renseignés.
- [x] Projet CurseForge créé (id **1829310**, version **Forever**) et `CURSE_ID` renseigné.
- [x] Projet Wago créé (id **mKOalZNx**) et `WAGO_ID` renseigné.
- [x] Secrets GitHub : `CF_API_TOKEN`, `WAGO_API_TOKEN`, `CF_PROJECT_ID`, `WAGO_PROJECT_ID`.
- [ ] Avatar de la page : **`Media/avatar-400.png`** (400×400, imposé par la charte CurseForge). La charte
      interdit l'imagerie sous copyright : l'actuel dérive de l'icône Guidelime, à remplacer par un visuel
      original si la modération le refuse.

**État au 2026-11-25** : `1.8.0-fr.1` est publié en **beta** sur les deux plateformes — CurseForge fichier
`9801543`, Wago release `kQA5gB3Q` (`python3 tools/release.py --status` → code 0). Le **tag `v*` est
volontairement reporté** à la prochaine version (traduction des 21 clauses restantes ou montée amont) :
il publiera alors des fichiers de type `release` et la release GitHub avec les notes de la section
courante.

## Pièges connus

- Le texte d'objectif sous un `[QC…]` vient de Questie et du client : un `|4personnage tué:personnages
  tués;` affiché en jeu est un défaut des données de la quête, pas du guide (identique en anglais).
- `glossaire/trad/machine/client.json` ne peut être régénéré qu'avec un dump client (`gen_dump.py` +
  `import_dump.py`) ; sinon on corrige à la main dans `correction/` et `validate.py` signale les entrées
  douteuses.
- Le dump des **PNJ** passe par QuestieDB (`NpcDB.name(id)`) : le client Forever n'expose aucune API de
  nom de créature (`C_CreatureInfo.GetCreatureInfo` absent, `C_TooltipInfo.GetCreatureByID` absent,
  `GetHyperlink("npc:…")` muet). QuestieDB suit le client : les 98 noms de PNJ que Wowhead `/forever/`
  a permis de confronter rendent tous la même valeur anglaise que lui (`glossaire/PREUVES-noms.md`).
  Sans QuestieDB installé, le dump annonce « collecté : … 0 PNJ » (367 attendus) ; la ligne
  « INCOMPLET » ne signale que le délai de 5 min atteint.
- `wowhead_names.py` est limité par le débit de Wowhead : lancer par lots (`--limit`, `--delay`), il
  reprend là où il s'est arrêté et patiente sur un 403.
- Le contrôle de syntaxe Lua de `validate.py` n'a lieu **qu'en CI** (le workflow installe `lua5.1`) ou
  avec `luac` dans le `PATH` ; sinon il affiche « controle ignore » et sort en 0. Un « RESULTAT : OK »
  en local ne dit donc rien des fichiers Lua.
- Les icônes ne sont pas vérifiées par la CI (elle ne lance pas ImageMagick) : après un changement de
  `Media/icon-source.png`, relancer `bash tools/make_icon.sh` et committer les deux sorties. Le script
  échoue si le format n'est plus celui attendu par WoW (TGA 64×64, 32 bits, alpha).
- Le dossier racine du dépôt porte le nom de l'addon : ne pas le renommer sans mettre à jour les READMEs.
