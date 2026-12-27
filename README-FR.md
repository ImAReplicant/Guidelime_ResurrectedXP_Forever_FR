# Traduction française — Guidelime RestedXP Forever (Alliance)

Addon séparé : `Guidelime_ResurrectedXP_Forever_Alliance_FR/`. Les guides anglais d'origine (dossier
`upstream/Guidelime_ResurrectedXP_Forever_Alliance/`) servent d'entrée de build et ne sont pas distribués
ici ; les deux addons peuvent être installés en même temps (groupes de guides distincts, suffixés « FR »).

**Périmètre traduit : `Speedrun/` (63 guides), `Dungeon Route/` (58), `Riverglades/` (4),
`Dungeon Quests/` (27) et `Mage AoE/` (20), soit 172 guides** — les cinq dossiers de l'amont. Pour en
ajouter un autre : l'ajouter à `DIRS` dans `tools/addon.py` (seul endroit à éditer : build, extraction,
dump et validation le lisent là), relancer la chaîne, puis traduire les nouvelles chaînes listées dans
`RAPPORT-traduction.md`.

## Installation

L'addon est prêt à copier, à la racine du dépôt :

```
Guidelime_ResurrectedXP_Forever_Alliance_FR/   <- guides français (l'addon à installer)
upstream/                                      <- guides anglais d'origine (entrée de build)
```

Copier `Guidelime_ResurrectedXP_Forever_Alliance_FR/` dans
`World of Warcraft/_classic_era_/Interface/AddOns/` (ou le dossier AddOns de votre client), puis `/lime`
en jeu : les guides apparaissent dans le groupe « RestedXP Forever … FR ». Rien à renommer, aucun zip à
construire ; un « Download ZIP » de GitHub donne un dossier `<dépôt>-main` qui **contient** l'addon — copier
le dossier `Guidelime_ResurrectedXP_Forever_Alliance_FR/`, pas `<dépôt>-main` (WoW charge
`<dossier>/<dossier>.toc`).

## Ce qui est traduit

Les pourcentages exacts sont régénérés à chaque build dans **[RAPPORT-traduction.md](RAPPORT-traduction.md)** ;
le tableau ci-dessous indique seulement la source de chaque type de texte.

| Élément | Source de la traduction |
|---|---|
| Instructions hors balises | glossaire manuel (`glossaire/trad/manuel/`) — 100 % des occurrences |
| Titres de quêtes | base `questsDB_frFR` + `import_sv.py` + `import_dump.py` |
| Noms de PNJ / objets / objets interactifs | bases frFR de Guidelime + résolution par identifiant + Wowhead Forever + dump client + QuestieDB + glossaire |
| Titres de guides, détails de guides | glossaire manuel — 100 % |

Tous les textes des guides sont en français : instructions, titres de quêtes, noms de PNJ et d'objets.
Là où le client français n'a **pas** de nom français — une partie du contenu ajouté par WoW Forever —, le
guide affiche la chaîne du client, exactement telle qu'elle apparaît en jeu (`Power Crystals`,
`Skullsplitter`). Les noms viennent des bases frFR de Guidelime, de Wowhead Forever, du dump client et du
glossaire manuel (`glossaire/trad/manuel/noms-*.json`, chaque entrée justifiée dans
`glossaire/PREUVES-noms.md`). `RAPPORT-traduction.md` publie le compte exact des restes.

**Ne sont jamais modifiés** : les codes de balises, les identifiants de quêtes/objectifs, les coordonnées,
les noms de zones dans `[G …]`/`[L …]` (comparés par Guidelime à sa table de noms anglais), les classes/races
dans `[A …]`/`[GA …]`. La progression automatique est donc strictement identique à la version anglaise.

## Chaîne de production

```
python3 tools/extract.py        # 1. extrait les unités à traduire + les noms FR des bases Guidelime
python3 tools/wowhead_names.py  # 1b. complète les noms restants via la base Wowhead Forever (réseau)
python3 tools/questie_names.py  # 1c. noms FR de la base QuestieDB Forever (réseau, tag épinglé)
python3 tools/build_fr.py       # 2. génère l'addon FR + RAPPORT-traduction.md
python3 tools/build_fr.py --selftest   #    auto-contrôle des heuristiques (pluriel, registre, rangs)
python3 tools/validate.py       # 3. vérifie l'intégrité (code de sortie 1 si erreur)
```

Les unités restant à traduire sont listées par `RAPPORT-traduction.md`, régénéré à chaque build.

### Résolution automatique des noms

`extract.py` résout les noms de la prose sans intervention manuelle, dans cet ordre :

1. **correspondance exacte** avec les bases frFR de Guidelime (créatures, objets, objets interactifs) ;
2. **singulier automatique** (`Sacks of Oats` → `Sack of Oats` → « Sac d'avoine », re-pluralisé) ;
3. **via l'identifiant de la balise** : le nom est apparié aux `[CI…]`/`[UI…]`/`[TAR…]` de la même ligne
   (`*Vulture Meat*` + `[CI729,3]` → item 729 → « Viande filandreuse de vautour »). Les appariements
   ambigus (votes contradictoires) sont ignorés ;
4. **titre abrégé** (`Sunfish` pour `Spotted Sunfish`, `Fins` pour `Murloc Fins`) : si une seule
   entrée des bases se termine par ce nom, elle fait foi ; un pluriel du guide rapproche aussi les
   bases au singulier (`Wings` / `Buzzard Wing`), et plusieurs candidats valent l'anglais. Chaque
   résolution par cette règle est publiée en tableau dans `RAPPORT-traduction.md`, section « Noms
   abrégés résolus par suffixe », parce que c'est la règle la plus heuristique de la chaîne ;
5. **titres de quêtes** cités dans la prose, via `questsDB_frFR` puis les dictionnaires de quêtes
   importés (`machine/client.json`, `machine/sv.json`, `manuel/quetes-31.json`).

Le résultat est écrit dans `glossaire/auto_noms_ids.json` (nom → nom FR), `glossaire/name_ids.json`
(nom → identifiant), `glossaire/quest_ids.json` (titre de quête → id) et `glossaire/en_ids.json`
(identifiant → nom anglais), tous régénérés par `extract.py`.

**Ce que le joueur lit fait foi** : les noms du dump client (`machine/client.json`) et de Wowhead
`/forever/` (`machine/wowhead.json`) passent devant les bases Guidelime frFR, qui viennent d'une
localisation plus ancienne (elles traduisent des noms de famille que Forever garde en anglais :
`Dungar Longdrink`, `Tinkee Steamboil`, `Thundris Windweaver`…). Une valeur au singulier (machine,
manuelle ou de `correction/`) est mise au pluriel quand le guide écrit un pluriel (`Black Broodlings`
→ « Rejetons noirs »), sauf si le nom n'en est pas un (`Capitaine Aransas`, `Le Minage pour les
nuls`). Le dump est apparié par identifiant : son nom anglais doit être adossé à un identifiant des
bases (`en_ids.json`), sinon l'appariement est douteux et la base reste ; Wowhead, lui, est vérifié
par nom et passe toujours. La base QuestieDB (`machine/questie.json`) est appariée par identifiant
elle aussi, mais elle vient **en dernier recours** : sa l10n Forever garde parfois les noms propres
anglais (`Continuer vers Stormwind`, `Garde de Stormwind`), elle ne remplace donc que la base
Guidelime, jamais une source vérifiée.

**La main de l'homme passe avant la machine** : une entrée de `manuel/` l'emporte sur une valeur
machine, et le build l'annonce sans échouer. Une correction manuelle de nom va dans le palier
**`correction/`** (`correction/noms-verifies.json`) : elle gagne sur tout le reste, sans message — c'est
là que vont les noms que le client confirme contre une entrée `manuel/` plus ancienne (`Crawler
Spittle` → « Bave de clampant », `Croaky's Head` → « Tête de Coassie »). Le build échoue si deux
fichiers du palier `manuel/` donnent deux valeurs pour la même clé.

### Compléter les noms restants via Wowhead (sans lancer WoW)

Le contenu ajouté par WoW Forever est absent des bases frFR de Guidelime, mais **Wowhead le référence sous
son espace `/forever/`, localisé en français**. Wowhead n'expose aucune API publique (pas de clé, pas
d'inscription, pas de programme partenaire accessible) : le tool s'appuie sur les deux endpoints JSON que
sert son propre site, qui ne demandent aucun jeton.

| Endpoint | Rôle |
|---|---|
| `https://www.wowhead.com/forever/search/suggestions-template?q=<nom>` | nom anglais → id, type (`NPC`, `Item`, `Quest`, `Spell`, `Object`) et nom anglais du résultat |
| `https://nether.wowhead.com/forever/tooltip/<type>/<id>?locale=frFR` | nom localisé |

`tools/wowhead_names.py` interroge les noms que la chaîne n'arrive pas à résoudre : correspondance exacte
sur le nom anglais, puis repli sur le singulier (`Al'Aketh Healers` → `Al'Aketh Healer` → « Soigneur
al'aketh », re-pluralisé). Le nom anglais renvoyé par la recherche est comparé au nom cherché avant
d'appeler le tooltip (la recherche renvoie aussi des homonymes) ; pour un identifiant déjà apparié
(`name_ids.json`), c'est `en_ids.json` qui sert de contrôle, sans requête. Sortie :
`glossaire/trad/machine/wowhead.json`, dans le palier machine : les fichiers du client et des
SavedVariables y sont fusionnés **après** lui, donc ils restent prioritaires. Le tool est reprenable
(les noms déjà résolus ne sont pas réinterrogés) et limitable : `--limit N`, `--delay S` ; sur un 403 de
Wowhead il patiente puis reprend là où il s'était arrêté. `--tous` interroge aussi les noms que les
bases Guidelime résolvent déjà (c'est ce qui a montré que Forever garde `Tinkee Steamboil`,
`Wizbang Cranktoggle`…). `--liste <fichier>` restreint la passe aux noms du fichier (un par ligne),
dans cet ordre — il vérifie donc aussi les noms déjà résolus, sans `--tous`.

`--quetes` applique la même mécanique aux **titres de quêtes** et écrit
`glossaire/trad/machine/wowhead-quetes.json` (même palier, juste après `wowhead.json`) ; `--check` et
`--quetes` ensemble lancent la comparaison, `--check` passant en premier.

`python3 tools/wowhead_names.py --check` compare, lui, les noms Wowhead aux noms lus dans le client
(`machine/client.json`) et liste les divergences : écarts de capitalisation (`Une Note chiffonnée` côté
Wowhead) et entrées client douteuses, où un objectif de quête a été pris pour un nom propre.

`tools/questie_names.py` ajoute la base [QuestieDB](https://github.com/Questie/QuestieDB) comme source
machine **hors ligne au build** : il télécharge au tag épinglé (`TAG`) la l10n frFR Forever
(`l10n/Forever/lookup{Quests,Npcs,Items,Objects}/frFR.lua`) et les noms anglais correspondants
(`data/Forever/forever*DB.lua`), joint par identifiant, garde les seuls noms et titres cités par les
guides — hors clés déjà portées par une source plus prioritaire — et écrit
`glossaire/trad/machine/questie.json`. C'est la source la moins prioritaire (première de
`MACHINE_ORDRE`) : elle ne remplace que la base Guidelime frFR. Sa l10n Forever garde parfois les noms
propres anglais : 8 noms où elle contredit le client sont écrasés par
`correction/noms-verifies.json` ; là où elle contredit la base, Wowhead `/forever/` lui donne raison
295 fois sur 297 (`glossaire/PREUVES-noms.md`). `--cache <dossier>` réutilise les fichiers téléchargés
(défaut `/tmp/questiedb-fr`).

Le client reste la référence d'affichage ; il reste nécessaire pour les sorts et les quelques PNJ absents
de Wowhead (`Read Ley Line`, `Jenna`, `Glyx`). Deux imports complémentaires :

```
# 1. noms de quetes deja mis en cache par d'autres addons (hors ligne, ex. Darnassus47)
python3 tools/import_sv.py ~/.../WTF/Account/<COMPTE>/SavedVariables

# 2. dump complet depuis le client (objets, PNJ, quetes)
python3 tools/gen_dump.py                       # génère l'addon Guidelime_FR_Dump/
# copier Guidelime_FR_Dump/ dans Interface/AddOns/, lancer WoW avec QuestieDB (seule source des noms de
# PNJ : le client n'expose aucune API de nom de créature), attendre le message de fin, se déconnecter
python3 tools/import_dump.py ~/.../WTF/Account/<COMPTE>/SavedVariables/Guidelime_FR_Dump.lua
python3 tools/build_fr.py && python3 tools/validate.py
```

`import_dump.py` écrit `glossaire/trad/machine/client.json` (sections `noms` et `quetes`) et `import_sv.py`
`glossaire/trad/machine/sv.json`, fusionnés comme les autres fichiers de glossaire. À relancer après chaque
ajout de guide.

`import_dump.py` écarte cinq familles de paires et compte chaque cause dans sa sortie
(`ecartes : N identifiant, N partage, N nom vole, N vote, N titre`) : un identifiant dont la base Guidelime donne un
autre nom anglais, un identifiant revendiqué par plusieurs noms différents que les bases ne départagent
pas, un nom français déjà porté par une autre entrée des bases (une bête qui prendrait le nom de
l'objet qu'elle lâche, `murlocs` → « Aileron de murloc »), un PNJ sans nom anglais dans les bases dont
le nom ne partage aucun mot avec le guide (vote de ligne qui accroche un objet à une créature) et un
nom du guide qui est aussi un titre de quête connu (`Saving Sunnyglade`). Un nom manquant après un import vient souvent
de là ; son garde-fou se contrôle avec `python3 tools/import_dump.py --selftest`.

`tools/extract.py` lit les bases de Guidelime ; par défaut dans `/tmp/gl/Guidelime`, sinon :
`GUIDELIME_DIR=/chemin/vers/Guidelime python3 tools/extract.py`.

`validate.py` lit Guidelime pour les contrôles de codes de balises et de noms de zones (`GuideParser.lua`,
`Data/MapDB.lua`) ; s'il ne le trouve pas, il **affiche un avertissement, saute ces deux contrôles et sort
en 0** — les autres vérifications (nombre de lignes, séquence de balises, identifiants, coordonnées,
séparateurs, `.toc` ↔ disque, liens entre guides) restent faites. Il vérifie aussi la ligne finale de
chaque fichier (`]==], "…")`, un `)` manquant rendant le fichier entier inchargeable par WoW), l'absence de
code WoW non évalué (`|4…;`), et, si `luac` est présent dans le `PATH`, compile chaque fichier avec `luac -p`.

`glossaire/cles.json`, `glossaire/auto_noms.json` et `glossaire/auto_quetes.json` sont **générés** par
`extract.py` (ne pas les éditer à la main) : ce sont des instantanés des bases de Guidelime, donc leur
diff est volumineux à chaque mise à jour de l'addon. Ils sont versionnés pour pouvoir régénérer la
traduction sans Guidelime installé.

### Mettre à jour après une nouvelle version du guide anglais

1. Remplacer les fichiers de `Speedrun/`, `Dungeon Route/`, `Riverglades/` par la nouvelle version.
2. Relancer les trois commandes ci-dessus.
3. Les chaînes déjà traduites sont conservées (mémoire de traduction) ; `RAPPORT-traduction.md` liste
   uniquement ce qui reste à traduire, à ajouter dans un nouveau fichier de `glossaire/trad/manuel/`.

### Format du glossaire

`glossaire/trad/` contient trois paliers, fusionnés dans cet ordre — une clé du palier suivant écrase
celle du précédent :

| Palier | Contenu | Fusionné |
|---|---|---|
| `machine/` | `questie.json`, puis `wowhead.json`, `wowhead-quetes.json`, puis `client.json`, puis `sv.json` : la référence d'affichage | en premier |
| `manuel/` | traductions écrites à la main (`clauses-00.json`, `noms-05.json`…) — la main de l'homme passe avant la machine | au milieu |
| `correction/` | `noms-verifies.json` : corrections assumées — écrase **tout**, machine comme manuel | en dernier |

Le nom d'un fichier ne porte donc **aucune priorité** : `<section>-<lot>.json` sert seulement à retrouver
un lot dans un `ls`. Pour ajouter une traduction, créer un fichier dans `manuel/` (ou compléter un lot
existant) : elle l'emporte sur la machine, qui l'annonce sans échouer. Pour imposer une valeur contre une
entrée déjà écrite à la main, ou contre un nom que la machine voit autrement, passer par `correction/`.
Chaque fichier porte une ou plusieurs sections :

```json
{
  "clauses": { "Talk to {N}": "Parler à {N}" },
  "noms":    { "Small Eggs": "Petits œufs" },
  "quetes":  { "The Balance of Nature": "L'équilibre de la nature" },
  "guides":  { "Westfall": "Marche de l'Ouest" },
  "details": { "<texte [D …] anglais>": "<texte français>" },
  "vols":    { "Ironforge": "Forgefer" }
}
```

`vols` traduit le nom des balises de vol `[F …]` : la valeur doit être le nom du point de vol tel que
le client l'affiche, sinon la destination ne se coche plus toute seule dans la fenêtre de taxi (voir
`glossaire/PREUVES-noms.md`, section « Noms de vols »).

`{N}` = emplacement d'un nom mis en évidence dans le guide ; le nombre de `{N}` doit être identique
dans la clé et la valeur (sinon la traduction est ignorée et signalée par `build_fr.py`).

### Registre

Le guide s'écrit à l'**infinitif** (« Cocher cette étape », « Le fouiller pour sa *Griffe* »), y compris
après `et`/`puis` : c'est la règle, et elle porte sur la **source**, pas sur une transformation.

- Un verbe suivi d'un pronom met le pronom **devant** l'infinitif : « Fouillez-les » → « Les fouiller »,
  « Utilisez-le » → « L'utiliser », « Parlez-lui » → « Lui parler », « Placez-vous » → « Se placer ».
- Le vouvoiement reste normal dans une **condition** (« Ignorer cette étape si vous ne pouvez pas »).

`validate.py` vérifie la règle au **début de chaque segment** (après `\\`, `.`, `;`, `:`, `et`, `puis`) :
un verbe en `-ez` ou un impératif irrégulier (`Faites`, `Dites`, `Soyez`, `Veuillez`) y fait échouer le
build (`segments encore au vouvoiement`). Il suffit alors de corriger l'entrée de glossaire signalée — il
n'y a plus de table de conversion à maintenir. Le **milieu de phrase** (après une virgule) n'est pas
contrôlé : un impératif y passe inaperçu, à corriger à la lecture.

## Limites connues

- **Toutes les instructions** (texte hors balises, y compris les textes `[XP …]` et `[D …]`) et **tous
  les noms** (PNJ, objets, quêtes) sont traduits : le rapport ne compte plus aucun reste.
  Là où le client français n'a pas de nom français pour du contenu Forever, le guide affiche la chaîne
  du client (`Power Crystals`, `Skullsplitter`), telle que le joueur la voit en jeu.
- Les noms viennent des bases frFR de Guidelime, de Wowhead Forever, du dump client et du glossaire
  manuel. Pour en corriger un, ajouter une entrée dans `noms` (palier `manuel/` pour une proposition,
  `correction/` pour une correction assumée) et la justifier dans `PREUVES-noms.md`.
- Les **noms de lieux dans les balises** `[S …]` (pierre de foyer) et `[H …]` (auberge) restent en anglais :
  Guidelime les affiche tels quels, ils ne sont pas utilisés comme clé de recherche. Les noms des
  balises `[F …]` (vol) portent le nom du point de vol du client, via la section `vols` du glossaire :
  Guidelime les affiche tels quels **et** s'en sert pour retrouver le maître de vol
  (`FM.getFlightmasterByPlace`) — un nom qui ne résout pas fait retomber l'auto-sélection de la
  destination dans la fenêtre de taxi. `[P …]` (point de vol) reste en anglais : le nom s'insère dans
  une phrase (« Prendre le [P …] point de vol »). `[SK Blacksmithing 1 -]` est correct
  tel quel : Guidelime affiche le nom localisé de la compétence (« Forge »).
- Les **titres de quêtes** cités dans la prose (`Abandonner …`) sont résolus dans les bases de quêtes ;
  ceux absents de ces bases restent en anglais et sont listés dans `RAPPORT-traduction.md`
  (ligne « Titres de quetes cites dans la prose »).
- La **ligne d'objectif** affichée sous un `[QC…]` vient de Questie et du client, pas du guide : un gabarit
  de pluriel non évalué comme `|4personnage tué:personnages tués;` est un défaut des données de la quête
  côté serveur (il apparaît aussi dans le guide anglais, avec « character/characters »), impossible à
  corriger ici. En revanche aucun code WoW (`|4…;`, `|c…|r`, `|H…|h`) ne peut sortir de nos fichiers :
  `build_fr.py` les retire de tout texte émis et `validate.py` échoue si un `|` apparaît dans la sortie.
- Aucun test en jeu automatisé : la validation est structurelle (voir `tools/validate.py`).
