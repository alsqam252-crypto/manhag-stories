# قصص المنهج
- `index.html` is the whole site (built from a generator; edit the story/vocab there). Audio sprites live in `audio/`.
- Every release: bump `VERSION` in index.html, `version.json`, and the cache name in `sw.js` together, so open copies update themselves.
- Saved words/progress live in each device's localStorage (`t1_*`), keep old data loading.
- Ready-made audio downloads are in `audio/dl/`; after changing any story or audio run `python3 tools/dl.py`.
- 3rd prep lessons live in `pu2p1.js` (`D3`); secondary in `index.html` (`D1`) and `u6p2.js` (`D2`).
- Recorded voices: Kokoro v1.0 `am_fenrir` (speed .93), `am_michael` (.95), `af_heart` (.94); Arabic is Piper `ar_JO-kareem-medium` (length_scale .97/speed) fed fully diacritized text. `tools/record_prep.py` records the prep story (tashkeel in `tools/tash-u2p1.txt`).
