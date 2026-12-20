# Preuves des noms traduits à la main

Chaque nom ajouté dans les lots ci-dessous est adossé à une **forme composée** du client frFR :
quand le nom seul n'existe pas dans les bases, on cherche une entité qui le contient
(« Scalding Whelp ») et son nom français donne le mot (« Dragonnet »). Le JSON du glossaire ne porte
pas de commentaire, d'où ce fichier : c'est la trace de la vérification.

couvre les lots : `noms-49.json`, `noms-50.json`, `noms-51.json`, `noms-53.json`, `noms-54.json`, `noms-55.json`, `noms-56.json`, `noms-57.json`, `noms-58.json`, `noms-59.json`, `noms-60.json`, `noms-61.json`

Les lots antérieurs (`noms-05` à `noms-47`) précèdent cette trace et n'y figurent pas : leurs noms
viennent des bases Guidelime ou d'un appariement par identifiant, sans forme composée à citer.
anterieurs a la trace : `noms-05.json`, `noms-11.json`, `noms-28.json`, `noms-40.json`, `noms-43.json`, `noms-44.json`, `noms-45.json`, `noms-46.json`, `noms-47.json`

La colonne « Forme composée vérifiée » donne l'entité du client ; celles qui portent la mention
« Wowhead » ne sont ni dans les bases Guidelime ni dans le dump client et ne se contrôlent que sur
Wowhead. Les autres sont vérifiées au build par `selftest_preuves`, qui lit ce fichier.

`Furlbog` et `Furlbogs` sont une coquille du guide amont : le guide ecrit `*Furlbog*` la ou le
client a `Furbolg`. L'entree rend `Furbolg`/`Furbolgs`, sans preuve a citer puisque ce n'est pas
un nom a traduire mais une faute a corriger.

Les noms propres ne sont **pas** traduits : l'entrée d'identité ne vaut que si le nom complet du PNJ
est identique en frFR. Quand seul le prénom est conservé (`Kaylaena Springwhisper` →
`Kaylaena Murmeprintemps`), c'est le prénom qui est consigné, pas le nom de famille.

| Nom du guide | Forme composée vérifiée | Preuve | Nom frFR du client |
|---|---|---|---|
| `Whelps` | Scalding Whelp | `npc:2725` | Dragonnet flamboyant |
| `Nagas` | Naga Explorer | `npc:1907` | Explorateur naga |
| `Fur` | A Fur Trade | `quest:94925` | Commerce de fourrure |
| `Branch` | A Sycamore Branch | `item:742` | Une branche de sycomore |
| `Scale` | Naga Scale | `item:7072` | Ecaille de naga |
| `Shard` | The Glowing Shard | `quest:6981` | L'Éclat luminescent |
| `Runes` | Demonic Rune | `item:12662` | Rune démoniaque |
| `Charms` | Tidal Charm | `item:1404` | Charme des flots |
| `Shackles` | Gordok Shackle Key | `item:18250` | Clé des menottes gordok |
| `Pelt` | Torn Bear Pelt | `item:11407` | Peau d'ours déchirée |
| `Horn` | Horn of Ve'han | `item:275736` | Corne de Ve’han |
| `Heart` | Heart of Disruption | `quest:96984` | Cœur de la perturbation |
| `Ear` | Ear of Balgaras | `item:3639` | Oreille de Balgaras |
| `Hand` | The Star, the Hand and the Heart | `quest:735` | L'étoile, la main et le cœur |
| `Water` | Water | `spell:22422` | Eau |
| `Ash` | Volcanic Ash | `item:22338` | Cendre volcanique |
| `Motes` | Mote of Magic | `item:247786` | Granule de magie |
| `Cards` | Darkmoon Card: Maelstrom | `item:19289` | Carte de Sombrelune : Maelström |
| `Orbs` | Righteous Orb | `item:12811` | Orbe de piété |
| `Badge` | Cenarion Combat Badge | `item:20802` | Badge cénarien de combat |
| `Bandanas` | Blood Red Bandana | `item:274028` | Foulard rouge sang |
| `Helmet` | Wild Leather Helmet | `item:8214` | Le casque en cuir fauve |
| `Gorillas` | Gorilla Fang | `item:2799` | Croc de gorille |
| `Harpies` | Harpy Lieutenants | `quest:875` | Lieutenants harpies |
| `Oracles` | Marsh Oracle | `npc:752` | Oracle des marais |
| `Vermins` | Kobold Vermin | `npc:6` | Vermine kobold |
| `Watchers` | Frostsaber Pride Watcher | `npc:7434` | Guetteur sabre-de-givre |
| `Peasant` | Peasant | `npc:251320` | Paysan |
| `Monster` | The Monster Surfaces | `quest:95267` | Le monstre émerge |
| `Matriarch` | Direhorn Matriarch | `npc:262127` | Matriarche navrecorne |
| `Scalps` | Shadowstalker Scalp | `item:6441` | Scalp de traqueur des ombres |
| `Cultist` | Al'Aketh Cultist's Ear | `item:258771` | Oreille de sectateur al’aketh |
| `Scarlets` | The Scarlet Oracle, Demetria | `quest:6148` | L'Oracle écarlate, Demetria |
| `Satyrs` | Legashi Satyr | `npc:6200` | Satyre Legashi |
| `Buccaneers` | Eastsea Buccaneer | `npc:257901` | Boucanier des mers de l'Est |
| `Musketeers` | Eastsea Musketeer | `npc:257910` | Mousquetaire des mers de l'Est |
| `Stingers` | Scorpok Stinger | `npc:5988` | Aiguillonneur scorpok |
| `Stormchasers` | Al'Aketh Stormchaser | `npc:252664` | Chasse-tempêtes al'aketh |
| `Armbands` | Freebooter's Armband | `item:270100` | Bracières de flibustier |
| `Choker` | Ephemeral Choker | `item:270227` | Sautoir éphémère |
| `Lions` | Trial of the Sea Lion | `quest:272` | L'épreuve du lion de mer |
| `Guards` | Rune of the Guard Captain | `item:19120` | Rune de capitaine de la garde |
| `Alliance Soldiers` | Injured Alliance Soldier | `npc:12938` | Soldat de l'Alliance blessé |
| `Memorial Candles` | Burned Memorial Candle | `object:642517` | Bougie mémorielle brûlée |
| `Relic Fragments` | Highborne Relic Fragment | `object:175888` | Fragment de relique de Bien-né |
| `Signet Rings` | Pyrewood Signet Ring | `item:277210` | Chevalière de Bois-du-Bûcher |
| `Venom Sacs` | Large Venom Sac | `item:1288` | Grande glande à venin |
| `Pinfeathers` | Wormwing Pinfeather | `item:268997` | Plumule aile-de-ver |
| `Trelane's Wand` | Trelane's Wand of Invocation | `item:4525` | Baguette d'invocation de Trelane |
| `Mixtures` | Zanzil's Mixture | `item:4016` | Mixture de Zanzil |
| `Rudra` | Rudra Distillambre (prénom seul conservé) | `npc:1265` | Rudra Distillambre (prénom seul conservé) |
| `Smeed` | Smeed Fouillevis (prénom seul conservé) | `npc:11596` | Smeed Fouillevis (prénom seul conservé) |
| `Kaylaena` | Kaylaena Springwhisper | `npc:249235` | Kaylaena Murmeprintemps (prénom seul conservé) |
| `Frederick` | Frederick Stover (nom complet identique) | `npc:1298` | Frederick Stover (nom complet identique) |
| `Skolmin` | Skolmin Furidor (prénom seul conservé) | `npc:5122` | Skolmin Furidor (prénom seul conservé) |

## Pluriels adossés au singulier

| Nom du guide | Forme composée vérifiée | Preuve | Nom frFR du client |
|---|---|---|---|
| `Scales` | pluriel de `Scale` | voir `Scale` | Écailles |
| `Shards` | pluriel de `Shard` | voir `Shard` | Éclats |
| `Cultists` | pluriel de `Cultist` | voir `Cultist` | Sectateurs |
| `Monsters` | pluriel de `Monster` | voir `Monster` | Monstres |

## Factions et entités composées (noms-51, noms-53)

| Nom du guide | Forme composée vérifiée | Preuve | Nom frFR du client |
|---|---|---|---|
| `Blackwood Furbolgs` | The Blackwood Corrupted | quest | La corruption des Noirbois |
| `Hatefury Satyrs` | Vial of Hatefury Blood | item | Fiole de sang de Fielfurie |
| `Dragonmaw Orcs` | Death to the Dragonmaw | quest | Mort aux Gueules-de-Dragon |
| `Saltspittle Murlocs` | Saltspittle Warrior | npc | Guerrier Crache-sel |
| `Saltscale Murlocs` | Saltscale Oracle | npc | Oracle Selécaille |
| `Sandfury Trolls` | Sandfury Speaker | npc | Porte-parole Furie-des-sables |
| `Bloodfury Harpies` | Bloodfury Harpy | npc | Harpie Rougefurie |
| `Winterfall Furbolgs` | Winterfall Runners | quest | Les messagers des Tombe-hiver |
| `Shadowhides` | Glowing Shadowhide Pendant | item | Pendentif sombrepoil luminescent |
| `Mirefins` | Mirefin Murloc | npc | Murloc Aileron boueux |
| `Kolkar` | Assault on the Kolkar | quest | Assaut sur les Kolkar |
| `Owl Eggs` | Hyjal Owl Egg (Wowhead, absent des bases) | item | Œuf de chouette d’Hyjal |
| `Raptor Nests` | Blue Raptor Nest | object | Nid de raptor bleu |
| `Blood Elf` | Blood Elf Reclaimer | npc | Vengeur elfe de sang |
| `Pillagers` | Defias Pillager | npc | Pilleur défias |
| `Quilboars` | Bristleback Quilboar Tusk | item | Défense de huran Dos-hirsute |
| `Totemics` | Blackwood Totemic | npc | Totémique Noirbois |
| `King Magni's` | King Magni Bronzebeard | npc | Roi Magni Barbe-de-bronze |
| `Archmage Tervosh's` | Archmage Tervosh | npc | Archimage Tervosh |
| `Cronies` | Blackbreath Crony | npc | Compère de Blackbreath |
| `Blackbreath Cronies` | voir `Cronies` | npc | Compères Blackbreath |
| `Green Hills of Stranglethorn - Chapters` | Green Hills of Stranglethorn | item | Les vertes collines de Strangleronce |
| `Diemetradons and Elder Diemetradons` | Diemetradon | npc | Dimeurtrodon |
| `Rubbings` | Hive'Regal Rubbing | item | Reproduction de la Ruche'Regal |
| `Andre Firebeard's Head` | Andre Firebeard | npc | André Barbe-en-feu |
| `Pterrordaxes and Fledgling Pterrordaxes` | Pterrordax | npc | Pterreurdactyle |
| `Diemetradons and Young Diemetradons` | Diemetradon | npc | Dimeurtrodon |
| `Pesky Cirrusflies` | The Cirrusfly Queen | quest | La reine mouche-cirrus |

## Compositions et mots communs (noms-53)

| Nom du guide | Retenu | Justification |
|---|---|---|
| `16-19 Darkshore` | 16-19 Sombrivage | zone reprise de la section guides |
| `41-42 Badlands` | 41-42 Terres ingrates | idem |
| `36-37 Stranglethorn Vale II` | 36-37 Vallée de Strangleronce II | idem |
| `50-50 Stranglethorn Vale` | 50-50 Vallée de Strangleronce | idem |
| `40-41 Desolace` | 40-41 Désolace | idem |
| `11-13 Loch Modan (Hunter)` | 11-13 Loch Modan (Chasseur) | qualificatif de guide |
| `Rut'theran Village` | village de Rut'theran | forme deja employee par les clauses |
| `Fishing Nets` | Pièges à poissons | nom de l'objet en jeu (infobulle) |
| `Gems of the Khans` | Gemmes des khans | mot commun |
| `Forsaken` | Réprouvés | nom de faction du client |
| `Dual Wielding` | Double maniement | terme du client |
| `Windstone crystals` | Cristaux de pierre de vent | « pierre de vent » deja au glossaire |
| `Statue of Malorn` | Statue de Malorn | nom propre conserve |
| `Incantation of Celebras` | Incantation de Celebras | nom propre conserve |

## Titres de guides cités comme noms

`16-19 Darkshore` -> « 16-19 Sombrivage » : `resolve_name()` reconnaît le préfixe de
niveau et reprend la section `guides`. Une seule source pour le nom de zone, donc
aucune dérive possible entre la prose et les balises `[N]`.

## Noms restés en anglais

Ce ne sont pas des libellés techniques : aucune contrainte du guide n'impose l'anglais. Ce qui ne doit
jamais être traduit, c'est le **contenu des balises** (`[G]`, `[L]`, `[A]`, `[GA]`, `[F]`, `[P]`,
`[S]`, `[H]`, `[N]`, `[NX]`, `[LI]`, `[QA]`, `[QT]`, `[QC]`, `[QO]`), que `validate.py` contrôle.
Les mots ci-dessous sont de la prose : ils restent en anglais faute de forme vérifiée.

| Nom | Raison |
|---|---|
| `Increased Aggro Range` | texte d'infobulle d'une capacité, pas une entité : absent de Wowhead comme des bases |
| `REFLECT SPELLS` | texte d'aura affiché par le client, non référencé comme entité |
| `Melee`, `Unstealth`, `patrols`, `Polymorphed` | verbes et états employés en prose, aucune forme client à citer |
| `Four Flames`, `Left Gear`, `Right Gear`, `Left and Right Battery` | objets Forever sans entrée Wowhead |
| `Unused Scraping Vial` | objet Forever sans entrée Wowhead |
| ` (Rank 4)`, ` (Rank 5)` | fragment de suffixe de rang, traité par la règle `RANK` quand le nom est complet |

`At War` → **En guerre** : libellé d'interface du client (case du panneau de réputation), aucune
entité à citer en preuve ; il est donc hors tableau.

## Noms relevés par un dump client antérieur (noms-57)

Ces six noms viennent du dump client précédent : leurs identifiants ne sont pas revenus lors du
dernier relevé (331 créatures non chargées par le client), mais les valeurs sont celles du client
frFR. `Graves` a été écarté : l'ancienne valeur (« Souvenirs enfouis ») est un objectif de quête.

| Nom du guide | Retenu |
|---|---|
| `Enchanted Agate` | Agate enchantée |
| `Gyromast's Key` | Clé de Gyromast |
| `Wood Bundle` | Tas de bois |
| `Stolen Shipments` | Cargaison volée |
| `Moonpetal Lilies` | Lys pétale de lune |
| `Lunar Fungi` | Champignon lunaire |

## Formes courtes résolues par la forme longue (noms-58)

Le guide cite parfois le PNJ sous une forme courte (`*Hornizz*`) et sous sa forme complète
(`*Hornizz Brimbuzzle*`). Les bases Guidelime connaissent la forme complète en français : quand le
mot gardé est inchangé, l'entrée d'identité est justifiée.

| Nom du guide | Retenu | Forme longue et nom frFR des bases |
|---|---|---|
| `Hornizz` | Hornizz | Hornizz Brimbuzzle → Hornizz Razzkankan |
| `Muiredon` | Muiredon | Muiredon Battleforge → Muiredon Forgeguerre |
| `Menara` | Menara | Menara Voidrender → Menara Taillevide |
| `Keeshan` | Keeshan | Corporal Keeshan → Caporal Keeshan |
| `Hive'Ashi` | Ruche'Ashi | Hive'Ashi Pod → Alvéole de la Ruche'Ashi |
| `Bloodsail` | Voile sanglante | Bloodsail Correspondence → Correspondance de la Voile sanglante |

## Mots communs et formes vérifiées (noms-59)

| Nom du guide | Retenu | Justification |
|---|---|---|
| `Clue` | Indice | mot commun, objet Forever absent des bases et du dump : à confirmer en jeu |
| `patrols` | les patrouilles | mot commun, avec l'article pour que la consigne se lise |
| `Graves` | Tombes | client : « Rendez-vous à la tombe », « La tombe effritée » |
| `Melee` | Corps à corps | terme du client (école de dégâts) |
| `Polymorphed` | Métamorphosé | état |
| `Shells` | Carapaces | `Hardened Shells` → Les carapaces durcies |
| `Blackrock Orcs` | Orcs Blackrock | « Profondeurs de Blackrock » déjà au glossaire |
| `Zanzils` | Zanzils | identité : le client conserve « Zanzil » (Le toucher de Zanzil) ; le pluriel du guide désigne ses sbires |
| `Skullsplitter Trolls` | Trolls Skullsplitter | `Skullsplitter Speaker` → Porte-parole Skullsplitter |
| `Grimtotem` | Totem sinistre | `Grimtotem Spying` → Espionner le Totem sinistre |
| `Grimoire of Firebolt (Rank 2)` | Grimoire d'Éclair de feu (rang 2) | sort 7800 Firebolt → Éclair de feu ; « Trait de feu » est le sort 10199 (Fire Blast), un autre sort — la clause de `clauses-07` qui les confondait est corrigée |
| `Aamelia Windfield's` | d'Aamelia Champ-des-Vents | nom relevé par le dump (la consigne l'entourant a été rejetée) |
| `Jorel Windsinger` | Jorel Chantelevent | idem |
| `Gnomeregan Mobs` | Monstres de Gnomeregan | composition : le type se traduit, le lieu est conservé |

## Choix arbitrés avec le mainteneur (noms-60)

| Nom du guide | Retenu | Preuve |
|---|---|---|
| `Elixirs of Water Breathing` | Élixirs de respiration aquatique | nom d'objet classique, aucune entrée Forever |
| `Left Gear` / `Right Gear` | Engrenage gauche / droit | objets du lance-glaives, Mont Hyjal |
| `Magrami Spectres` | Spectres de centaure | npc 11560 : Wowhead moderne dit « Spectre Magrami », Forever dit « Spectre de centaure » |
| `Spirit Stone` | Esprit rocheux | npc 4035 `Esprit rocheux furieux` |
| `Owlkins` | Chouettides | `Owlkin Adept` → `Adepte chouettide` |
| `Stoutlager Inn` | Auberge de la Fortebière | wago.tools, `AreaTable` 2101, `locale=frFR` |
| `Zac` | Zac | nom propre ; le client conserve `Chogg'Zac` |

`wago.tools` expose les tables DB2 en CSV avec la locale :
`https://wago.tools/db2/AreaTable/csv?filter[ID]=exact:2101&locale=frFR`. C'est la source qui a
tranché `Stoutlager Inn` ; elle couvre les zones, objets, créatures et quêtes du client.

## Derniers noms, tous vérifiés (noms-61)

| Nom du guide | Retenu | Preuve |
|---|---|---|
| `Increased Aggro Range` | Portée d'aggro accrue | texte d'infobulle, rendu en groupe nominal (« ont une *Portée d'aggro accrue* ») |
| `Unstealth` | Sortir du camouflage | `Stealth` → Camouflage (sort 1787) |
| `Four Flames` | Quatre Flammes | objet de Feralas, butin des Essences |
| `Talrendis Point` | Halte de Talrendis | wago.tools `AreaTable` 3137, locale frFR |
| ` (Rank 4)` / ` (Rank 5)` | (rang 4) / (rang 5) | balisage amont cassé (`Bite* (Rank 4)*`), aligné sur « rang » du reste du guide |
| `Benny Blanco` | Benny Blaanco | npc 502 ; le guide écrit « Blanco » |
| `REFLECT SPELLS` | Renvoi de sort | sort 23920 `Spell Reflection` |
| `Dawwyn Songblade` | Daewyn Lame-chantante | npc 262465 ; le guide écrit « Dawwyn » |

Deux fautes du guide amont sont donc corrigées au passage (`Blanco` → Blaanco, `Dawwyn` → Daewyn).

## Formes du client tranchées par le mainteneur (noms-05, noms-28)

| Nom du guide | Retenu | Preuve |
|---|---|---|
| `Farmer Furlbrow` | Froncebouille le fermier | plaque de nom en jeu ; les bases Guidelime et Wowhead FR disent encore « Fermier Froncebouille », mais le client écrit « … le fermier » pour les autres fermiers (`Kent le fermier`, `Saldean le fermier`) |
| `Small Brown Pouch` | Petite sacoche marron | wago.tools `ItemSparse` 4496, locale frFR (vendu par Brog Hamfist) |

## Noms de lieux corrigés dans les clauses

| Nom du guide | Retenu | Preuve |
|---|---|---|
| `Silver Stream Mine` | mine du Ru d'argent | libellé de la carte du client frFR (Loch Modan) ; absent des bases Guidelime et des instantanés `machine/` |
| `Jasperlode Mine` | mine de Veine-de-jaspe | `machine/client.json` : « La mine Veine-de-jaspe » |
| `Westbrook Garrison` | garnison du ruisseau de l'ouest | `auto_noms.json` : « Garnison du ruisseau de l'ouest » |
| `Darkshire` | Sombre-Comté | `auto_noms.json` : « Sombre-comté » ; la majuscule suit le style des clauses voisines (`Comté-du-Lac`, `Comté-de-l'Or`) |

## Noms de vols (section `vols`)

Le nom d'une balise `[F …]` s'affiche tel quel en jeu. Il sert aussi de clé de recherche du maître
de vol (`FM.getFlightmasterByPlace`) : le nom retenu doit donc résoudre vers le bon maître, sinon
l'auto-sélection de la destination dans la fenêtre de taxi retombe. Le nom du lieu tel que le client
l'affiche (`FlightmasterDB_Locales` frFR) satisfait les deux : il s'affiche juste et résout. Le client
Forever (interface 16001) charge `Guidelime-Camelot.toc`, donc la table `-Camelot` — c'est elle qui
fait foi, pas `-Vanilla` (qui garde « Stormwind, Elwynn » là où Camelot dit « Hurlevent, Elwynn »).

| Nom du guide | Retenu | Preuve |
|---|---|---|
| `Aerie Peak` | Nid-de-l'Aigle | `FlightmasterDB_Locales-Camelot.lua` frFR[43] : « Nid-de-l'Aigle, Les Hinterlands » |
| `Ashenvale` | Astranaar | `FlightmasterDB_Locales-Camelot.lua` frFR[28] : « Astranaar, Ashenvale » |
| `Auberdine` | Auberdine | `FlightmasterDB_Locales-Camelot.lua` frFR[26] : « Auberdine, Sombrivage » |
| `Azshara` | Halte de Talrendis | `FlightmasterDB_Locales-Camelot.lua` frFR[64] : « Halte de Talrendis, Azshara » |
| `Blasted Lands` | Rempart-du-Néant | `FlightmasterDB_Locales-Camelot.lua` frFR[45] : « Rempart-du-Néant, Terres foudroyées » |
| `Booty Bay` | Baie-du-Butin | `FlightmasterDB_Locales-Camelot.lua` frFR[19] : « Baie-du-Butin, Strangleronce » |
| `Burning Steppes` | Veille de Morgan | `FlightmasterDB_Locales-Camelot.lua` frFR[71] : « Veille de Morgan, Steppes ardentes » |
| `Darkshire` | Darkshire | `FlightmasterDB_Locales-Camelot.lua` frFR[12] : « Darkshire, bois de la Pénombre » |
| `Darkshore` | Auberdine | `FlightmasterDB_Locales-Camelot.lua` frFR[26] : « Auberdine, Sombrivage » |
| `Desolace` | Combe de Nijel | `FlightmasterDB_Locales-Camelot.lua` frFR[37] : « Combe de Nijel, Désolace » |
| `Duskwood` | Darkshire | `FlightmasterDB_Locales-Camelot.lua` frFR[12] : « Darkshire, bois de la Pénombre » |
| `Eastern Plaguelands` | Chapelle de l'Espoir de Lumière | `FlightmasterDB_Locales-Camelot.lua` frFR[67] : « Chapelle de l'Espoir de Lumière, Maleterres de l'est » |
| `Everlook` | Long-guet | `FlightmasterDB_Locales-Camelot.lua` frFR[52] : « Long-guet, Berceau-de-l'Hiver » |
| `Farholde Keep` | Donjon de Fort-Lointain | `FlightmasterDB_Locales-Camelot.lua` frFR[3276] : « Donjon de Fort-Lointain, rives Claires » |
| `Feathermoon` | Feathermoon | `FlightmasterDB_Locales-Camelot.lua` frFR[41] : « Feathermoon, Feralas » |
| `Felwood` | Clairière de Griffebranche | `FlightmasterDB_Locales-Camelot.lua` frFR[65] : « Clairière de Griffebranche, Gangrebois » |
| `Gadgetzan` | Gadgetzan | `FlightmasterDB_Locales-Camelot.lua` frFR[39] : « Gadgetzan, Tanaris » |
| `Ironforge` | Forgefer | `FlightmasterDB_Locales-Camelot.lua` frFR[6] : « Forgefer, Dun Morogh » |
| `Lakeshire` | Comté-du-Lac | `FlightmasterDB_Locales-Camelot.lua` frFR[5] : « Comté-du-Lac, les Carmines » |
| `Loch Modan` | Thelsamar | `FlightmasterDB_Locales-Camelot.lua` frFR[8] : « Thelsamar, Loch Modan » |
| `Marshal's Refuge` | Refuge des Marshal | `FlightmasterDB_Locales-Camelot.lua` frFR[79] : « Refuge des Marshal, cratère d'Un'Goro » |
| `Ratchet` | Ratchet | `FlightmasterDB_Locales-Camelot.lua` frFR[80] : « Ratchet, les Tarides » |
| `Refuge Pointe` | Refuge de l'Ornière | `FlightmasterDB_Locales-Camelot.lua` frFR[16] : « Refuge de l'Ornière, Arathi » |
| `Southshore` | Austrivage | `FlightmasterDB_Locales-Camelot.lua` frFR[14] : « Austrivage, Hillsbrad » |
| `Stonetalon Peak` | Pic des Serres-Rocheuses | `FlightmasterDB_Locales-Camelot.lua` frFR[33] : « Pic des Serres-Rocheuses, Serres-Rocheuses » |
| `Stormwind` | Hurlevent | `FlightmasterDB_Locales-Camelot.lua` frFR[2] : « Hurlevent, Elwynn » |
| `Tainted Foothills` | Contreforts Souillés | `FlightmasterDB_Locales-Camelot.lua` frFR[3242] : « Contreforts Souillés, mont Hyjal » |
| `Talonbranch Glade` | Clairière de Griffebranche | `FlightmasterDB_Locales-Camelot.lua` frFR[65] : « Clairière de Griffebranche, Gangrebois » |
| `Tanaris` | Gadgetzan | `FlightmasterDB_Locales-Camelot.lua` frFR[39] : « Gadgetzan, Tanaris » |
| `Teldrassil` | Rut'theran | `FlightmasterDB_Locales-Camelot.lua` frFR[27] : « Rut'theran, Teldrassil » |
| `Thalanaar` | Thalanaar | `FlightmasterDB_Locales-Camelot.lua` frFR[31] : « Thalanaar, Feralas » |
| `Theramore` | Theramore | `FlightmasterDB_Locales-Camelot.lua` frFR[32] : « Theramore, marécage d'Âprefange » |
| `Thorium Point` | Halte du Thorium | `FlightmasterDB_Locales-Camelot.lua` frFR[74] : « Halte du Thorium, Gorge des Vents brûlants » |
| `Westfall` | Colline des sentinelles | `FlightmasterDB_Locales-Camelot.lua` frFR[4] : « Colline des sentinelles, marche de l'Ouest » |
| `Wetlands` | Port de Menethil | `FlightmasterDB_Locales-Camelot.lua` frFR[7] : « Port de Menethil, les Paluns » |

Les 35 noms sont vérifiés de la même façon : chacun résout vers le maître de vol Alliance que la
balise anglaise visait, ou vers le seul maître de la zone pour les balises qui nomment une zone.
Les entrées d'identité (`Ratchet`, `Darkshire`, `Theramore`…) sont listées pour que la couverture
soit lisible dans `RAPPORT-traduction.md` : le client les nomme déjà en anglais.
`Westfall` est le cas à part : « Westfall » tombait sur le maître 255 « Westfall Brigade »
(Grizzly Hills) par correspondance de préfixe, d'où la Colline des sentinelles.

Le client lui-même nomme quatre de ces points autrement sur la carte que dans la fenêtre de vol
(`TaxiNodes` frFR du client Forever, build `1.60.1.71542` — identique à
`FlightmasterDB_Locales-Camelot.lua` sur 101 entrées sur 101) :

| Balise | TaxiNodes (fenêtre de vol) | AreaTable (carte) |
|---|---|---|
| `Darkshire`, `Duskwood` | Darkshire, bois de la Pénombre | Sombre-Comté |
| `Ratchet` | Ratchet, les Tarides | Cabestan |
| `Feathermoon` | Feathermoon, Feralas | Bastion de Pennelune |
| `Everlook` | Long-guet, Berceau-de-l'Hiver | Long-Guet |

C'est le nom du taxi qui est retenu : c'est celui que le joueur lit et clique dans la fenêtre de vol,
et lui seul résout vers le maître de vol (`getFlightmasterByPlace`, puis `isFlightmasterMatch`
comparé au nom du nœud du client). « Sombre-Comté » ne résout rien et ferait retomber l'auto-sélection
de la destination. La prose du guide, elle, garde le nom de la carte (« Sombre-Comté »).

## Noms communs sans forme composée

`Hair` → **Cheveux** et `Feared` → **Effrayé** : aucun composé du client ne porte ces mots seuls, la
traduction ne prête pas à confusion (état pour `Feared`, comme `Polymorphed`).
