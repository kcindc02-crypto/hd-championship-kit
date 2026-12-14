# hd-championship-kit
Tools to win WhatIfSports Hoops Dynasty (whatifsports.com/hd) national championships.

No-paste workflow — WIS tables lose potential colors on copy. Use the extractor, not clipboard paste.

## What we learned (sources)
- [Full 3.0 New Player Guide - cubcub113](https://www.whatifsports.com/forums/Posts.aspx?topicID=526595&page=1)
- [TexasHick's D1 Rebuild Manifesto](https://www.whatifsports.com/forums/Posts.aspx?topicID=530292&page=1)
- [CubCub's HD Spreadsheet v1.1](https://www.whatifsports.com/forums/Posts.aspx?topicID=516057&page=1) - OFF/DEF vs-matchup + win% regression
- Related GitHub searched: `hdreports/hdreports` (2014, README-only, no engine). This repo replaces it.

## Championship formula (short)
1. **Recruit ATH+DEF+WE first.** Guards 120 SPD+ATH (D3), +10 for D2. Bigs PF 70 ATH / C 60 ATH. WE 50+ caps by JR, <30 avoid.
2. **Potential = caps:** Red 0-3, Yellow 4-7, Black 8-19, Blue 20-27, Green 28+.
3. **One defense forever.** Man=flexible/8-10, Press=11-12 + 70-80 STA, Zone=8-9 + gameplan edge, HCP/Zone=10 but 2x IQ cost.
4. **Practice:** team 22/22-25/25, individual <=25, greens/blues cores first. Playing time develops.
5. **Gameplan daily:** `vs = OFF - DEF`, keep 3FGA 20-40% (Flex ~35%), -4 to +3, doubles only on high-usage+efficient.
6. **D1 rebuild:** +2/3 to 1 letter per 4-5 seasons. Location > roster. Avoid east-coast bloodbath.

## Tools in this repo
- `extractor/hd_extract.js` - bookmarklet: extracts Ratings/IQ/stats WITH colors -> JSON. No login sharing.
- `src/recruit_evaluator.py` - scores recruits by position/system, projects caps
- `src/matchup_engine.py` - vs-matrix + spread/win% (CubCub-style)
- `src/practice_optimizer.py` - practice minutes allocator
- `examples/` - sample JSON from extractor

## Quickstart
```bash
pip install -r requirements.txt
python src/recruit_evaluator.py --input examples/recruits_sample.json
python src/matchup_engine.py --team examples/my_team.json --opp examples/opp_team.json
```

## No-paste workflow
1. Open Ratings page logged in
2. Click `HD Extract` bookmark (see `extractor/README.md`)
3. Save JSON to `examples/` or paste into tool
4. Run evaluators
