# Accountability Fish

A small budgeting game that runs on your phone. Log what you spend each day and keep pace with your best, worst and target selves in a fish tank that fills up with your achievements.

**Privacy:** this repository and its website hold only the code. What you type is stored in the browser on your device. A content security policy in the page blocks requests to every other site. Imported CSV and Excel files are read on the device. Never commit a backup or an exported file here.

## Layout
- `index.html`: the one source. Words, characters, rules and lessons are in the data block at the top of the script, and the engine is below it.
- `assets/`: icons and fonts.
- `build.py`: writes `docs/`, which GitHub Pages serves. Run `python3 build.py` after any change.

## Turn on the website
Settings > Pages > Deploy from a branch > `main`, folder `/docs`.

## License
- **Code:** [PolyForm Noncommercial License 1.0.0](LICENSE). You can use, change and share it for noncommercial purposes.
- **Characters:** all rights reserved. Dim, Humu, Asta, Dredge and Gristle, with their artwork, names and dialogue, are not covered by the code license. See [CHARACTERS.md](CHARACTERS.md).
- **Fonts:** Fredoka and Nunito Sans, under the SIL Open Font License (see `assets/OFL-*.txt`).

Required Notice: Copyright (c) 2026 PixelTheSprite (https://github.com/PixelTheSprite/accountability-fish)
