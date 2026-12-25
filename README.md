# Xenosaga I+II (Nintendo DS) – English translation patch

An unofficial, fan-made English translation of *Xenosaga I+II*, the Japan-only
Nintendo DS retelling of the first two Xenosaga episodes.

**This repository does not contain the game.** There is no ROM, artwork, music,
screenshot or Japanese script here. You need your own backup of the original
Japanese game.

## Status: v0.9.3 (beta)

Translated:

- the story, battle scenes, side stories and chapter titles
- menus, items, skills, ethers, Specials, equipment and shops
- the glossary, sorted from A to Z, including the red words you can open during dialogue
- mail, plug-in cards, battle messages, minigames and label graphics

The main story has been played from start to finish in an emulator, all 20
chapters up to the credits.

The script has been read against the Japanese and compared with the English
PlayStation 2 script wherever the scenes match, to keep the meaning, names and
style of the originals. It has also been proofread by a person.

How it was tested:

- DeSmuME: the whole main story, over several test builds of this version and
  partly with cheats to get through battles, so the difficulty is untested. A few
  late puzzles were skipped in that run and then solved in a separate test.
- melonDS: earlier versions, with the tutorial, the menus, the glossary, mail
  and the start of all seven minigames
- New 3DS with a flashcard: v0.9.1 ran well up to the tutorial, including the
  menus. v0.9.3 has not been tried on real hardware yet.

Side content has been checked less than the main story. If you find a typo or a
line that wraps badly, please open an issue and say where you were.

## How to use

You need the original Japanese ROM (game code AXSJ, 64 MB). Compare yours with
[CHECKSUMS.txt](CHECKSUMS.txt) first.

**With Python 3.8 or newer**

Download this repository, open a terminal in its folder and run:

```
py apply_patch.py "Your original.nds"
```

On macOS or Linux use `python3` instead of `py`. Your original file is not changed.

**With an xdelta tool**

The patch in [`patch/`](patch) is in the standard VCDIFF format that xdelta3 uses:

```
xdelta3 -d -s "Your original.nds" patch/Xenosaga_I-II_DS_English_v0.9.3.xdelta "Xenosaga I+II (English).nds"
```

Start a new game. Saves from the Japanese version can show the wrong glossary
entries as unlocked, because the glossary was re-sorted.

## Known limits

- The glossary list shows the first 16 letters of a name. The opened entry shows all of it.
- The developers' hidden debug menu and unused test scenes are still in Japanese.

## Notes

- Character and place names follow the official English PlayStation 2 releases where they exist.
- This translation was created with the help of Claude.
- Please do not ask for or share the ROM here.

Xenosaga is a trademark of its owners. This is a free, non-commercial fan
project with no connection to Bandai Namco, Monolith Soft or Nintendo.
