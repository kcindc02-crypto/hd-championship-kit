# Extractor - no-paste workflow

Paste loses potential colors. This bookmarklet keeps them.

## Install
1. Bookmark bar -> New bookmark, name `HD Extract`
2. Copy contents of `hd_extract.js` into URL field (prepend `javascript:`)
3. While logged into whatifsports.com/hd on Ratings / IQ / Stats / Box Score, click it
4. It copies JSON `{url, title, rows:[{t,c}]}` with color codes
5. Paste JSON here or save to `examples/my_team.json`

## Why
- `Ratings.aspx?tid=XXXX` public for SIM teams, login-walled for human teams
- `IMPORTHTML` / clipboard strips `<font color>` potential (Very LowCollectors...High)
- Extractor preserves `color` per cell so `recruit_evaluator.py` can project caps
