# Preuves des noms traduits à la main

Chaque nom ajouté dans les lots ci-dessous est adossé à une **forme composée** du client frFR :
quand le nom seul n'existe pas dans les bases, on cherche une entité qui le contient
(« Scalding Whelp ») et son nom français donne le mot (« Dragonnet »). Le JSON du glossaire ne porte
pas de commentaire, d'où ce fichier : c'est la trace de la vérification.

couvre les lots : `noms-49.json`, `noms-50.json`, `noms-51.json`, `noms-53.json`, `noms-54.json`, `noms-55.json`, `noms-56.json`, `noms-57.json`, `noms-58.json`, `noms-59.json`, `noms-60.json`, `noms-61.json`, `noms-62.json`, `noms-63.json`, `noms-64.json`, `noms-65.json`, `noms-66.json`, `noms-67.json`, `noms-68.json`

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

`16-19 Darkshore` -> « 16-19 Sombrivage » et `46-48 Feralas/Zul'Farrak` -> « 46-48
Feralas/Zul'Farrak » (nom de zone déjà en français) : `resolve_name()` reconnaît le préfixe de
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

## Contenu Forever 1.10.2 vérifié sur Wowhead (noms-62)

77 des 78 noms de ce lot portent sur du contenu Forever absent des bases Guidelime et du dump
client ; `Infernal Sentry` y figure déjà (`Infernal Sentinelle`), sa ligne ne porte donc pas la
mention Wowhead. Chacun est vérifié sur la base Wowhead Forever (locale frFR), la même source que
`tools/wowhead_names.py`. La colonne « Forme composée vérifiée » donne l'entité du client et son
identifiant Wowhead ; « pluriel de … » signale que le guide cite le pluriel, dont le singulier
donne la forme frFR.

| Nom du guide | Forme composée vérifiée | Preuve | Nom frFR du client |
|---|---|---|---|
| `Aanders` | Skypriest Aanders (Wowhead Forever, absent des bases) | `npc:256966` | Aanders |
| `Al'Aketh Guardians` | pluriel de Al'Aketh Guardian (Wowhead Forever, absent des bases) | `npc:252762` | Gardiens al'aketh |
| `Al'Akeths` | Al'Aketh Pillager (Wowhead Forever, absent des bases) | `npc:253511` | Al'aketh |
| `Attuned` | Attuned (Wowhead Forever, absent des bases) | `spell:1259691` | Harmonisation |
| `Belandiel Farflight` | Belandiel Farflight (Wowhead Forever, absent des bases) | `npc:254360` | Belandiel Longvol |
| `Blackrock Supplies` | Blackrock Supplies (Wowhead Forever, absent des bases) | `item:280839` | Fournitures de Rochenoire |
| `Blazeroar` | Blazeroar (Wowhead Forever, absent des bases) | `npc:255702` | Rugiflamme |
| `Brilliantly Polished Bangle` | Brilliantly Polished Bangle (Wowhead Forever, absent des bases) | `item:278186` | Bracelet brillamment poli |
| `Ca'zass's Head` | Ca'zass's Head (Wowhead Forever, absent des bases) | `item:273883` | Tête de Ca'zass |
| `Connery's Trunk` | Connery's Trunk (Wowhead Forever, absent des bases) | `object:611086` | Malle de Connery |
| `Converted Farmer` | Converted Farmer (Wowhead Forever, absent des bases) | `npc:259258` | Fermière convertie |
| `Crate of Radioactive Refuse` | Crate of Radioactive Refuse (Wowhead Forever, absent des bases) | `item:278194` | Caisse de déchets radioactifs |
| `Daewyn Songblade` | Daewyn Songblade (Wowhead Forever, absent des bases) | `npc:262465` | Daewyn Lame-chantante |
| `Duke Anvillaxx` | Duke Anvillaxx (Wowhead Forever, absent des bases) | `npc:256617` | Duc Anvillaxx |
| `Dunemaul Dues` | Dunemaul Dues (Wowhead Forever, absent des bases) | `quest:97530` | Collecte chez les Cognedunes |
| `Ekkal` | Ekkal (Wowhead Forever, absent des bases) | `npc:235903` | Ekkal |
| `Eldarath Relic` | Eldarath Relic (Wowhead Forever, absent des bases) | `item:280608` | Relique d'Eldarath |
| `Eldarath Relics` | pluriel de Eldarath Relic (Wowhead Forever, absent des bases) | `item:280608` | Reliques d'Eldarath |
| `Embroidered Scabbard` | Embroidered Scabbard (Wowhead Forever, absent des bases) | `item:274795` | Fourreau brodé |
| `Farseer Maret Firetend` | Farseer Maret Firetend (Wowhead Forever, absent des bases) | `npc:270263` | Long-voyante Maret Gardefeu |
| `Genn Fairweather` | Genn Fairweather (Wowhead Forever, absent des bases) | `npc:265756` | Genn Beautemps |
| `Halaan Hawk-Eye` | Halaan Hawk-Eye (Wowhead Forever, absent des bases) | `npc:257554` | Halaan Oeil-de-Faucon |
| `Highborne Tablet` | Highborne Tablet (Wowhead Forever, absent des bases) | `object:524260` | Tablette de Bien-né |
| `Highborne Tablets` | pluriel de Highborne Tablets (Wowhead Forever, absent des bases) | `quest:88884` | Tablettes de Bien-nés |
| `Hyusaa Quickbreeze` | Hyusaa Quickbreeze (Wowhead Forever, absent des bases) | `npc:253576` | Hyusaa Vivebrise |
| `Infernal Sentries` | pluriel de Infernal Sentry | `npc:7136` | Infernal Sentinelle |
| `Krellian's Head` | Krellian's Head (Wowhead Forever, absent des bases) | `item:238057` | Tête de Krellian |
| `Lady Sesspira's Key` | Lady Sesspira's Key (Wowhead Forever, absent des bases) | `item:238345` | Clé de dame Sesspira |
| `Legashi Horns` | Legashi Horns (Wowhead Forever, absent des bases) | `quest:86747` | Cornes legashi |
| `Limited Invulnerability Potion` | Limited Invulnerability Potion (Wowhead Forever, absent des bases) | `item:3387` | Potion d'invulnérabilité limitée |
| `Loose Floorboard` | Loose Floorboard (Wowhead Forever, absent des bases) | `object:653847` | Plancher mal fixé |
| `Lord Sarthiss` | Lord Sarthiss (Wowhead Forever, absent des bases) | `npc:239939` | Seigneur Sarthiss |
| `Lord Sarthiss' Head` | Lord Sarthiss' Head (Wowhead Forever, absent des bases) | `item:280610` | Tête du seigneur Sarthiss |
| `Lorthuna` | High Priestess Lorthuna (Wowhead Forever, absent des bases) | `npc:264712` | Lorthuna |
| `Lost Gryphon Eggs` | pluriel de Lost Gryphon Egg (Wowhead Forever, absent des bases) | `item:279229` | Œufs de griffon perdus |
| `Malevolent Storms` | pluriel de Malevolent Storm (Wowhead Forever, absent des bases) | `npc:255830` | Tempêtes malveillantes |
| `Mammoth Shark` | Mammoth Shark (Wowhead Forever, absent des bases) | `npc:12125` | Requin mammouth |
| `Mammoth Shark Steak` | Mammoth Shark Steak (Wowhead Forever, absent des bases) | `item:238507` | Steak de requin mammouth |
| `Mana Echoes` | pluriel de Mana Echo (Wowhead Forever, absent des bases) | `npc:246600` | Echos de mana |
| `Mark of the Queen` | Mark of the Queen (Wowhead Forever, absent des bases) | `item:238517` | Marque de la reine |
| `Marla Bell` | Marla Bell (Wowhead Forever, absent des bases) | `npc:272437` | Marla Bell |
| `Mason Connery` | Mason Connery (Wowhead Forever, absent des bases) | `npc:264770` | Mason Connery |
| `Memory Crystal` | Memory Crystal (Wowhead Forever, absent des bases) | `item:238385` | Cristal de mémoire |
| `Mosshoof Hides` | pluriel de Mosshoof Hide (Wowhead Forever, absent des bases) | `item:238463` | Peaux de sabot-de-mousse |
| `Nullifying Ward` | Nullifying Ward (Wowhead Forever, absent des bases) | `item:238449` | Protection neutralisante |
| `Ornate Shackle Key` | Ornate Shackle Key (Wowhead Forever, absent des bases) | `item:274029` | Clé de menottes ouvragée |
| `Paige Armstrong` | Paige Armstrong (Wowhead Forever, absent des bases) | `npc:259861` | Paige Lapoigne |
| `Perfumed Note` | Perfumed Note (Wowhead Forever, absent des bases) | `object:630604` | Note parfumée |
| `Putrescent Bear Organs` | Putrescent Bear Organs (Wowhead Forever, absent des bases) | `item:277958` | Organes d'ours putrides |
| `Putrescent Wolf Organs` | Putrescent Wolf Organs (Wowhead Forever, absent des bases) | `item:277959` | Organes de loup putrides |
| `Razorgill` | Razorgill (Wowhead Forever, absent des bases) | `npc:239971` | Tranche-branchie |
| `Rod of Deep Dominion` | Rod of Deep Dominion (Wowhead Forever, absent des bases) | `item:280686` | Bâtonnet de domination profonde |
| `SI:7 Disguise Kit` | SI:7 Disguise Kit (Wowhead Forever, absent des bases) | `item:269000` | Déguisement du SI:7 |
| `Saria Fairmoon` | Saria Fairmoon (Wowhead Forever, absent des bases) | `npc:239831` | Saria Lunepâle |
| `Saria's Knapsack` | Saria's Knapsack (Wowhead Forever, absent des bases) | `item:239609` | Sac à dos de Saria |
| `Saving Fillion Flamebreeze` | Saving Fillion Flamebreeze (Wowhead Forever, absent des bases) | `spell:1258428` | Sauvetage de Fillion Flammebrise |
| `Sesspira's Hoard` | Sesspira's Hoard (Wowhead Forever, absent des bases) | `object:524759` | Trésor de Sesspira |
| `Silvermoon Shimmerwine` | Silvermoon Shimmerwine (Wowhead Forever, absent des bases) | `item:274966` | Vin chatoyant de Lune-d'Argent |
| `Staff of Archmage Selwyn` | Staff of Archmage Selwyn (Wowhead Forever, absent des bases) | `item:260207` | Bâton de l'archimage Selwyn |
| `Starshards` | Starshards (Wowhead Forever, absent des bases) | `spell:10797` | Eclats stellaires |
| `Stormscale Beastmistress` | Stormscale Beastmistress (Wowhead Forever, absent des bases) | `npc:271903` | Maîtresse des bêtes tempécaille |
| `Strashaz Enchantresses` | pluriel de Strashaz Enchantress (Wowhead Forever, absent des bases) | `npc:255373` | Enchanteresses strashaz |
| `Strashaz Soldiers` | pluriel de Strashaz Soldier (Wowhead Forever, absent des bases) | `npc:255995` | Soldats strashaz |
| `Sully McCleary` | Sully McCleary (Wowhead Forever, absent des bases) | `npc:260271` | Sully McLeary |
| `Tablet of Creation` | Tablet of Creation (Wowhead Forever, absent des bases) | `item:238244` | Tablette de création |
| `Tablet of Manipulation` | Tablet of Manipulation (Wowhead Forever, absent des bases) | `item:238245` | Tablette de manipulation |
| `Tablet of Power` | Tablet of Power (Wowhead Forever, absent des bases) | `item:238246` | Tablette de pouvoir |
| `The Questioner` | The Questioner (Wowhead Forever, absent des bases) | `npc:256236` | L'Interrogateur |
| `Tidemistress Ca'zass` | Tidemistress Ca'zass (Wowhead Forever, absent des bases) | `npc:255997` | Maîtresse des marées Ca'zass |
| `Twilight Charm` | Twilight Charm (Wowhead Forever, absent des bases) | `item:266425` | Charme du Crépuscule |
| `Twilight Ritualist` | Twilight Ritualist (Wowhead Forever, absent des bases) | `npc:262169` | Ritualiste du Crépuscule |
| `Unmarked Grave` | Unmarked Grave (Wowhead Forever, absent des bases) | `object:651262` | Tombe sans nom |
| `Vilebranch Totem` | Vilebranch Totem (Wowhead Forever, absent des bases) | `item:279225` | Totem vilebranche |
| `Vilebranch Totems` | pluriel de Vilebranch Totem (Wowhead Forever, absent des bases) | `item:279225` | Totems vilebranche |
| `Wasp Nests` | pluriel de Wasp Nest (Wowhead Forever, absent des bases) | `spell:1225486` | Nids de guêpes |
| `Witherbark Mallet` | Witherbark Mallet (Wowhead Forever, absent des bases) | `item:216483` | Massette fânécorce |
| `Your First Riding Galestrider` | Your First Riding Galestrider (Wowhead Forever, absent des bases) | `quest:96996` | Première virée à dos de trotteur des trombes |
| `Zarla's Journal` | Zarla's Journal (Wowhead Forever, absent des bases) | `item:276890` | Journal de Zarla |

Cinq noms de ce lot ne sont pas des entités : `Crosshair` -> **Réticule** (icône du curseur en
jeu), `Demons` -> **Démons** (nom commun), `Flight Master` -> **Maître des gryphons** (titre des
PNJ de vol de l'Alliance, cf. `Le Maître des gryphons Talonaxe`), `Guardians` -> **Gardiens**
(forme courte de `Al'Aketh Guardians`) et `Power Stone` -> **Pierre de puissance** (cf.
`Pierre de puissance Dentrium` et `Pierre de puissance An'Alleum` des bases).

`Sully McCleary` devient **Sully McLeary** : le client écrit `McLeary`, comme `Benny Blaanco` et
`Daewyn Lame-chantante` corrigent deux fautes du guide amont.

## Noms des quetes de donjon (noms-63, noms-64)

Formes abregées par le guide ; la forme composée dit la valeur retenue. Forever garde le prénom
(`Bath'rah`, `Tinkee`, `Leonid`, `Tirion`) ou le nom anglais, là où les bases frFR de Guidelime
traduisent (`Tinkee Steamboil` -> « Brikolette Toutevapeur » sur Wowhead /forever/ : **Tinkee**).

| Nom du guide | Forme composée vérifiée | Preuve | Nom frFR du client |
|---|---|---|---|
| `Bath'rah` | Bath'rah the Windwatcher (prénom seul) | `creature` des bases Guidelime | Bath'rah la Vigie des vents |
| `Tinkee` | Tinkee Steamboil (Wowhead Forever) | `wowhead.json` | Tinkee |
| `Leonid` | Leonid Barthalomew the Revered (prénom seul) | `creature` des bases Guidelime | Leonid Barthalomew le Révéré |
| `Tirion` | Tirion Fordring (prénom seul) | `creature` des bases Guidelime | Tirion Fordring |
| `Risen Sentries` | Risen Sentry (Wowhead Forever) | `npc:258792` | Factionnaire ressuscité |
| `Saltseer pirates` | Saltseer Coroner (Wowhead Forever) | `npc:260353` | Légiste sel-augure |
| `Darkmaster Gandling's` | Darkmaster Gandling (nom seul) | `npc:1853` | Sombre Maître Gandling |
| `Ras Frostwhisper's` | Ras Frostwhisper (nom seul) | `creature` des bases Guidelime | Ras Murmegivre |
| `Archivist Galford's` | Archivist Galford (nom seul) | `creature` des bases Guidelime | Archiviste Galford |
| `Krastinov's` | Doctor Theolen Krastinov (nom seul) | `creature` des bases Guidelime | Docteur Theolen Krastinov |
| `Deeds` | The Deed to Southshore (pluriel du guide) | `item` des bases Guidelime | Titre de propriété d’Austrivage |
| `(Balnazzar)` | Head of Balnazzar (nom entre parentheses) | `item` des bases Guidelime | Tête de Balnazzar |
| `Gopher` | Snufflenose Gopher (Wowhead Forever) | `npc:4781` | Ecureuil Sniffetarin |
| `Mebok` | Mebok Mizzyrix (prénom seul) | `creature` des bases Guidelime | Mebok Mizzyrix |
| `Timbermaw Hold` | Timbermaw Shaman (faction) | `creature` des bases Guidelime | Chaman Grumegueule |
| `Auctioneer` | Auctioneer Beardo (titre seul) | `creature` des bases Guidelime | Commissaire-priseur Beardo |
| `Lorgalis' Manuscript` | Lorgalis Manuscript (apostrophe du guide) | `item` des bases Guidelime | Manuscrit de Lorgalis |
| `Willix` | Willix the Importer (prénom seul) | `creature` des bases Guidelime | Willix l’Importateur |

Les 56 prenoms du lot `noms-65.json` sont traces dans la section « Formes composees des prenoms »
plus bas, qui donne la valeur livree.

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
| `Moonglade` | Reflet-de-Lune | `FlightmasterDB_Locales-Camelot.lua` frFR[49] : « Reflet-de-Lune » |
| `Ratchet` | Ratchet | `FlightmasterDB_Locales-Camelot.lua` frFR[80] : « Ratchet, les Tarides » |
| `Refuge Pointe` | Refuge de l'Ornière | `FlightmasterDB_Locales-Camelot.lua` frFR[16] : « Refuge de l'Ornière, Arathi » |
| `Rut'theran Village` | Rut'theran | `FlightmasterDB_Locales-Camelot.lua` frFR[27] : « Rut'theran, Teldrassil » |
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

Les 37 noms sont vérifiés de la même façon : chacun résout vers le maître de vol Alliance que la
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
| `Astranaar` | Astranaar, Orneval | Astranaar |
| `Chillwind Camp` | Camp du Noroît, Maleterres de l'Ouest | Camp du Noroît |
| `Menethil Harbor` | Port de Menethil, les Paluns | Port de Menethil |
| `Thelsamar` | Thelsamar, Loch Modan | Thelsamar |

C'est le nom du taxi qui est retenu : c'est celui que le joueur lit et clique dans la fenêtre de vol,
et lui seul résout vers le maître de vol (`getFlightmasterByPlace`, puis `isFlightmasterMatch`
comparé au nom du nœud du client). « Sombre-Comté » ne résout rien et ferait retomber l'auto-sélection
de la destination. La prose du guide, elle, garde le nom de la carte (« Sombre-Comté »).

## Noms communs sans forme composée

`Hair` → **Cheveux** et `Feared` → **Effrayé** : aucun composé du client ne porte ces mots seuls, la
traduction ne prête pas à confusion (état pour `Feared`, comme `Polymorphed`).

## Libellés de quêtes de donjon (contenu Forever, sans entité)

Ces noms de la prose des quêtes de donjon n'ont aucune entité côté client frFR (Wowhead ne renvoie
que des `[DNT]` pour les lieux de Shaper's Terrace) : la traduction est descriptive, comme pour les
noms communs ci-dessus. `Hibernated` → **Hiberné** est un état, `Orcs` → **Orcs** et
`Hunter trainer` → **maître des chasseurs** sont des noms communs (cf. « maître démoniste »).

- `Western Gates` → **Portes de l'Ouest**
- `Unearthed Stone Watcher` → **Gardien de pierre déterré**
- `Regrowth Vestibule` → **Vestibule de la repousse**
- `Pillar of Assimilation` → **Pilier d'assimilation**
- `Challenge to Urok` → **Défi d'Urok** (tas cliquable des vagues d'ogres de LBRS)
- `Buckets of Grapes` → **Seaux de raisins** : seau de vendanges de la quête « Les vendanges de Milly », absent des bases
- `Timbermaw Hold` → **Tribu des Grumegueules** : la faction de l'onglet de réputation, le client
  nomme ses membres « Chaman Grumegueule » et la zone « Repaire des Grumegueules »

Lot `noms-66.json` (route Mage AoE) : les prenoms abreges par le guide gardent la forme du client
(`Salma`, `Lewis`, `Beldin`, `Elissa`, `Lamar`, `Loslor`), `Gramma` -> **Mamie** (Gramma Stonefield,
« Mamie Champierreux ») et `Grunts` -> **Grunt** (Blackrock Grunt, « Grunt Rochenoire ») ; les rangs
de sort abreges suivent le nom du sort (« Invocation d'eau » + `r2`/`r3`). Sans entite : `Cloth Belt`
-> **Ceinture en étoffe** (cf. Thin Cloth Belt, « Ceinture en étoffe légère »), `Increased Movespeed`
-> **Vitesse de déplacement accrue** et `Tremor` -> **Secousse** (capacites de monstres), et
`Furlbrow’s Deed` -> **Titre de propriété de Froncebouille** (le guide ecrit l apostrophe
typographique, la base porte l apostrophe ASCII).

Clés du lot `noms-66.json` : `Conjure Water r2`, `Conjure Water r3`, `Mist Veil Lockbox`, `Mountaineers`, `Silver Dawning Lockbox`.

Lot `noms-63.json`, `noms-65.json`, `noms-66.json`, `noms-67.json`, `noms-68.json` : Wowhead /forever/ et le dump client
montrent que Forever garde en anglais les noms de famille que les bases frFR de Guidelime
traduisaient (retail). Les formes courtes suivent donc le client, pas la base :

- `Tinkee` -> **Tinkee** (Wowhead : Tinkee Steamboil -> Tinkee Steamboil)
- `Barleybrew` -> **Barleybrew** (Rejold Barleybrew), `Ironband` -> **Ironband**
  (Prospector Ironband), `Wizbang` -> **Wizbang** (Wizbang Cranktoggle),
  `Grimbooze` -> **Grimbooze** (Grimbooze Thunderbrew), `Remtravel` -> **Remtravel**
  (Prospector Remtravel), `Stonebrow` -> **Stonebrow** (Foreman Stonebrow)
- `Stormpike` -> **Foudrepique**, `Gramma` -> **Mamie** et `Ma` -> **Maman** restent traduits :
  Wowhead /forever/ donne « Montagnard Foudrepique », « Mamie Stonefield », « Maman Stonefield »
- `Gahz'ridian Detector` -> **Détecteur Gahz'ridian** (Wowhead `item:9978`) : le dump le donnait
  aussi, mais son nom anglais n'est adosse a aucun identifiant des bases, le garde-fou du build
  l'ecarte, d'ou l'entree manuelle

## Formes composees des prenoms (lues sur Wowhead /forever/)

Le guide ecrit le prenom seul ; la forme composee tranche la valeur, et elle est lue sur
Wowhead /forever/ (options `--tous` et `--liste` de `wowhead_names.py`). Forever garde le nom
de famille en anglais, sauf `Foudrepique`, `Mamie`, `Maman`, `Stonefield` et `Froncebouille`.

| Nom du guide | Forme composee | Source | Nom frFR du client |
|---|---|---|---|
| `Aldren` | Aldren Cordon (prénom seul) | `creature` des bases Guidelime | Aldren Cordon |
| `Glynda` | Sentinel Glynda Nal'shea (prénom seul) | `creature` des bases Guidelime | Sentinelle Glynda Nal'Shea |
| `Alanndarian` | Alanndarian Nightsong (Wowhead Forever) | `wowhead.json` | Alanndarian Nightsong |
| `Argos` | Argos Nightwhisper (Wowhead Forever) | `wowhead.json` | Argos Nightwhisper |
| `Ariena` | Ariena Stormfeather (Wowhead Forever) | `wowhead.json` | Ariena Stormfeather |
| `Balthule` | Balthule Shadowstrike (Wowhead Forever) | `wowhead.json` | Balthule Shadowstrike |
| `Barin` | Senator Barin Redstone (Wowhead Forever) | `wowhead.json` | Sénateur Barin Redstone |
| `Barithras` | Barithras Moonshade (Wowhead Forever) | `wowhead.json` | Barithras Moonshade |
| `Barleybrew` | Rejold Barleybrew (Wowhead Forever) | `wowhead.json` | Rejold Barleybrew |
| `Baros` | Baros Alexston (Wowhead Forever) | `wowhead.json` | Baros Alexston |
| `Bernice` | "Auntie" Bernice Stonefield (Wowhead Forever) | `wowhead.json` | "Tatie" Bernice Stonefield |
| `Cerellean` | Cerellean Whiteclaw (Wowhead Forever) | `wowhead.json` | Cerellean Whiteclaw |
| `Daryl` | Daryl Riknussun (Wowhead Forever) | `wowhead.json` | Daryl Riknussun |
| `Eagan` | Eagan Peltskinner (Wowhead Forever) | `wowhead.json` | Eagan le tanneur |
| `Elaine` | Elaine Carevin (Wowhead Forever) | `wowhead.json` | Elaine Carevin |
| `Falkhaan` | Falkhaan Isenstrider (Wowhead Forever) | `wowhead.json` | Falkhaan Isenstrider |
| `Furen` | Furen Longbeard (Wowhead Forever) | `wowhead.json` | Furen Longbeard |
| `Gershala` | Gershala Nightwhisper (Wowhead Forever) | `wowhead.json` | Gershala Nightwhisper |
| `Golnir` | Golnir Bouldertoe (Wowhead Forever) | `wowhead.json` | Golnir Bouldertoe |
| `Gramma` | Gramma Stonefield (Wowhead Forever) | `wowhead.json` | Mamie Stonefield |
| `Grimand` | Grimand Elmore (Wowhead Forever) | `wowhead.json` | Grimand Elmore |
| `Gryan` | Gryan Stoutmantle (Wowhead Forever) | `wowhead.json` | Gryan Stoutmantle |
| `Gubber` | Gubber Blump (Wowhead Forever) | `wowhead.json` | Gubber Blump |
| `Gwennyth` | Gwennyth Bly'Leggonde (Wowhead Forever) | `wowhead.json` | Gwennyth Bly'Leggonde |
| `Hegnar` | Hegnar Rumbleshot (Wowhead Forever) | `wowhead.json` | Hegnar Rumbleshot |
| `Ironband` | Prospector Ironband (Wowhead Forever) | `wowhead.json` | Prospecteur Ironband |
| `Jern` | Jern Hornhelm (Wowhead Forever) | `wowhead.json` | Jern Hornhelm |
| `Ma` | Ma Stonefield (Wowhead Forever) | `wowhead.json` | Maman Stonefield |
| `Magmar` | Magmar Fellhew (Wowhead Forever) | `wowhead.json` | Magmar Fellhew |
| `Marleth` | Marleth Barleybrew (Wowhead Forever) | `wowhead.json` | Marleth Barleybrew |
| `Martie` | Martie Jainrose (Wowhead Forever) | `wowhead.json` | Martie Jainrose |
| `Maybell` | Maybell Maclure (Wowhead Forever) | `wowhead.json` | Maybell Maclure |
| `Mehr` | Senator Mehr Stonehallow (Wowhead Forever) | `wowhead.json` | Sénateur Mehr Stonehallow |
| `Milly` | Milly Osworth (Wowhead Forever) | `wowhead.json` | Milly Osworth |
| `Milton` | Milton Sheaf (Wowhead Forever) | `wowhead.json` | Milton Sheaf |
| `Morgan` | Morgan Pestle (Wowhead Forever) | `wowhead.json` | Morgan Pestle |
| `Osric` | Osric Strang (Wowhead Forever) | `wowhead.json` | Osric Strang |
| `Ragnar` | Ragnar Thunderbrew (Wowhead Forever) | `wowhead.json` | Ragnar Thunderbrew |
| `Rejold` | Rejold Barleybrew (Wowhead Forever) | `wowhead.json` | Rejold Barleybrew |
| `Remtravel` | Prospector Remtravel (Wowhead Forever) | `wowhead.json` | Prospecteur Remtravel |
| `Remy` | Remy "Two Times" (Wowhead Forever) | `wowhead.json` | Remy "Deux fois" |
| `Sara` | Sara Timberlain (Wowhead Forever) | `wowhead.json` | Sara Timberlain |
| `Senir` | Senir Whitebeard (Wowhead Forever) | `wowhead.json` | Senir Whitebeard |
| `Stonebrow` | Foreman Stonebrow (Wowhead Forever) | `wowhead.json` | Contremaître Stonebrow |
| `Stormpike` | Mountaineer Stormpike (Wowhead Forever) | `wowhead.json` | Montagnard Foudrepique |
| `Tannok` | Tannok Frosthammer (Wowhead Forever) | `wowhead.json` | Tannok Frosthammer |
| `Tharek` | Tharek Blackstone (Wowhead Forever) | `wowhead.json` | Tharek Blackstone |
| `Tharnariun` | Tharnariun Treetender (Wowhead Forever) | `wowhead.json` | Tharnariun Treetender |
| `Thundris` | Thundris Windweaver (Wowhead Forever) | `wowhead.json` | Thundris Windweaver |
| `Tinkee` | Tinkee Steamboil (Wowhead Forever) | `wowhead.json` | Tinkee Steamboil |
| `Tommy` | Tommy Joe Stonefield (Wowhead Forever) | `wowhead.json` | Tommy Joe Stonefield |
| `Tundra` | Tundra MacGrann (Wowhead Forever) | `wowhead.json` | Tundra MacGrann |
| `Tysha` | Sentinel Tysha Moonblade (Wowhead Forever) | `wowhead.json` | Sentinelle Tysha Moonblade |
| `Verna` | Verna Furlbrow (Wowhead Forever) | `wowhead.json` | Verna Froncebouille |
| `Verner` | Verner Osgood (Wowhead Forever) | `wowhead.json` | Verner Osgood |
| `Vidra` | Vidra Hearthstove (Wowhead Forever) | `wowhead.json` | Vidra Hearthstove |
| `Viktori` | Viktori Prism'Antras (Wowhead Forever) | `wowhead.json` | Viktori Prism'Antras |
| `Wizbang` | Wizbang Cranktoggle (Wowhead Forever) | `wowhead.json` | Wizbang Cranktoggle |
| `Yanni` | Yanni Stoutheart (Wowhead Forever) | `wowhead.json` | Yanni Stoutheart |

Lot `noms-67.json` : deux objectifs de quete de Riverglades (Forever) que le client ne nomme pas
(le dump rend une valeur vide) et que Wowhead ne connait pas comme objets : traduction descriptive,
comme les libelles de Shaper's Terrace. `Crystal` -> **Cristal** (objectif de « Preuve profitable »,
`quest:95934`) et `Volcanic Vents` -> **Évents volcaniques** (objectif de « Du gaz en or »,
`quest:96063`).
## Bilan des noms passes en anglais (dump du 24/12, PNJ compris)

Forever garde en anglais des noms de famille que les bases frFR de Guidelime traduisent ; le guide
les rend donc en anglais. Le dump client du 24/12 (objets 493/494, quetes 1937/1940, **PNJ 367/367**
via `NpcDB.name` de QuestieDB — le client n'expose aucune API de nom de PNJ) confronte les 131 noms
concernes :

- **105 confirmes par le client** (le nom francais du client est le nom anglais) : Dungar Longdrink,
  Felnok Steelspring, Flint Shadowmore, Hemet Nesingwary, Kayneth Stillwind, Kharan Mighthammer,
  Morbent Fel, Nessa Shadowsong, Rellian Greenspyre, Rhapsody Shindigger, Ribbly Screwspigot,
  Thadius Grimshade, Thundris Windweaver, Vorlus Vilehoof, Evoroot, Thunder Ale, Ariena Stormfeather,
  Yanni Stoutheart, Belandiel Longvol… (liste complete dans `machine/client.json`).
- **0 contredit** : aucune valeur n'a eu a etre corrigee dans `correction/noms-verifies.json`.
- **26 sans valeur client** : les formes composees de prenoms que les guides ne citent jamais avec
  un identifiant (`Gryan Stoutmantle`, `Wizbang Cranktoggle`, `Tinkee Steamboil`, `Rejold Barleybrew`…).
  Elles restent sur Wowhead /forever/ (section « Formes composees des prenoms »).

Le client traduit aussi les titres (« Barkeep Dobbins » -> « Dobbins le tavernier », « Innkeeper
Zizplink » -> « Aubergiste Zizplink ») : le dump les porte, ils passent devant les bases.

Lot `noms-68.json` : mots generiques du guide que le dump avait accroches a un autre objet par un
vote de ligne (`Chest` -> « Butin de Lamora », `Clam` -> « Chapeau de Robbie », `Key` -> « Cle de
Cozzle », `Seeds` -> « Graine de zephyr », `Potions` -> « Manuel : Bandage en tisse-mage »,
`Scrolls` -> « Manuel : Bandage epais en soie », `Scourgestones` -> « Brevet de l'Aube d'argent »,
`Druids` -> « Druides blesses soignes », `Ve'han` -> « Baton de la montagne », `Lunaclaw` ->
« Poussiere de lune cenarienne »). Traduction retenue, verifiee sur Wowhead /forever/ quand
l'entite existe : `Lunaclaw` -> **Lunegriffe** (`npc:12138`), `Scourgestones` -> **Pierres du
Fleau** (`item:12843`, « Pierre du Fleau des corrupteurs »), `Ve'han` -> **Ve'han** (« Corne de
Ve'han », `item:275736`). `Bloodied Insignias` -> **Insignes ensanglantes** : le titre de quete
singulier (`Insigne ensanglante`, `quest:95195`) ne se resout pas au pluriel que le guide ecrit.

### Contre-verification : ces noms anglais sont bien ceux du client

Le dump des PNJ passe par QuestieDB : on a verifie que les 112 noms ou le client rend l'anglais la ou
une base frFR de Guidelime donnait du francais ne sont pas un repli de QuestieDB en anglais. Chacun a
ete interroge sur Wowhead /forever/ frFR (`nether.wowhead.com/forever/tooltip/npc/<id>/frFR`, identifiant
lu dans le dump) : **98 identiques, 0 different, 14 sans reponse** (identifiant absent du dump pour ce
nom). Exemple : `npc:829` -> « Adlin Pridedrift », `npc:5114` -> « Bilban Tosslespanner », `npc:2461`
-> « Bailey Stonemantle », `npc:7823` -> « Bera Stonehammer ».
