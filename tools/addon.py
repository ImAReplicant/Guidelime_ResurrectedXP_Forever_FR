"""Nom, chemins et dossiers de guides de l'addon FR construit par la chaine.

Aujourd'hui un seul addon (Alliance). La version Horde se construira avec
`ADDON_NAME=Guidelime_ResurrectedXP_Forever_Horde_FR` sans editer les outils.
`DIRS` liste les dossiers de guides traduits : c'est le seul endroit a editer
pour en ajouter un (build, extraction, dump, archive et validation le lisent ici).
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ADDON = os.environ.get("ADDON_NAME", "Guidelime_ResurrectedXP_Forever_Alliance_FR")
OUT = os.path.join(ROOT, ADDON)
TOC = ADDON + ".toc"
# dossiers de guides construits ; les autres dossiers de l'amont restent en anglais
DIRS = ["Speedrun", "Dungeon Route", "Riverglades", "Dungeon Quests", "Mage AoE"]
