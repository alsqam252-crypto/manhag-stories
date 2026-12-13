# قصص المنهج
- `index.html` is the whole site (built from a generator; edit the story/vocab there). Audio sprites live in `audio/`.
- Every release: bump `VERSION` in index.html, `version.json`, and the cache name in `sw.js` together, so open copies update themselves.
- Saved words/progress live in each device's localStorage (`t1_*`), keep old data loading.
- Ready-made audio downloads are in `audio/dl/`; after changing any story or audio run `python3 tools/dl.py`.
