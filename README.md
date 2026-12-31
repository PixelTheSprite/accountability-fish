# Budget against yourself

A small budgeting game that runs on your phone. Log what you spend each day and race your best, worst and target selves.

**Privacy:** this repository and its website hold only the code. What you type is stored in the browser on your device. A content security policy in the page blocks requests to every other site. Never commit a backup file here.

## Layout
- `index.html`: the one source. Words, characters, rules and lessons are in the data block at the top of the script, and the engine is below it.
- `assets/`: icons and fonts.
- `build.py`: writes `docs/`, which GitHub Pages serves. Run `python3 build.py` after any change.

## Turn on the website
Settings > Pages > Deploy from a branch > `main`, folder `/docs`.

Fonts: Fredoka and Nunito Sans, under the SIL Open Font License (see `docs/OFL-*.txt`).
