# Studio.grane promo tools (branch `promo-tools`, not deployed)
Tools used by the shared chat to make the social films (Dec 2026).
- `tools/cap_*.cjs`: Playwright captures of each game (filming the page by stepping its clock). `tools/lib.cjs` and `shim.js` are shared.
- `tools/compose.py` + `cfg/*.json`: build a vertical film from captures (text cards, end card with App Store text, music).
- `tools/music.py` / `music2.py`: generated music (env NB = bars). `tools/cover.py`: cover image.
- Finished films are in `site/media/` on `main` (game-<game>-<n>.mp4 + cover-*.jpg).
Rules: show films to Ørjan before posting; do not say a game is on Android/Google Play before its Play Store page is live.
