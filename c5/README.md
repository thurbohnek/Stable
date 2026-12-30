# crusher-teeth (30.12.2026)
Crusher Run film, 26 s: new teeth against worn ones. Needs c4 files in /home/claude/f28 too.
`f5.cjs a c new worn d e` records, `make5.py` builds, `mus5.py` adds sound and music.
The wear in scenes c, d and e is set by script; tonnes and gap are what the game counts.

Important: the game repaints worn teeth at most every 12 s. For scenes c and e, change `if (S && S.key !== key && S.look === Look.on) {` to `if (0 && ...` in the film copy of index.html, or the picture lags behind the wear.

film-copy.patch: changes for the film copy of index.html only (teeth repainted every frame, more detail when zoomed in). Never for the game. Record scene a with WAIT=10000.
