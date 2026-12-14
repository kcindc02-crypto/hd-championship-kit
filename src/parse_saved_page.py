"""
Parse saved WhatIfSports HTML file (Ctrl+S) -> JSON for evaluators.
Preserves potential colors which clipboard loses.
Usage: python src/parse_saved_page.py teams/firefox-team/Ratings.html --out teams/firefox-team/my_team.json
"""
import re, json, sys, pathlib
from html.parser import HTMLParser

class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.in_td=False; self.cur_text=""; self.cur_color=""
        self.cur_row=[]; self.rows=[]
        self.stack_colors=[]
    def handle_starttag(self, tag, attrs):
        d=dict(attrs)
        if tag in ("td","th"):
            self.in_td=True; self.cur_text=""
            # color from <font color=...> handled in nested tag, also style
            style=d.get("style","")
            # look for color:xxx in style
            m=re.search(r"color\s*:\s*([^;]+)",style,re.I)
            self.cur_color=m.group(1).strip() if m else ""
        if tag=="font":
            c=d.get("color","")
            if c: self.stack_colors.append(c)
        if tag=="span":
            s=d.get("style","")
            m=re.search(r"color\s*:\s*([^;]+)",s,re.I)
            if m: self.stack_colors.append(m.group(1).strip())
    def handle_endtag(self, tag):
        if tag in ("td","th"):
            c=self.stack_colors[-1] if self.stack_colors else self.cur_color
            self.cur_row.append({"t":self.cur_text.strip(),"c":c})
            self.in_td=False
        if tag=="tr":
            if self.cur_row:
                self.rows.append(self.cur_row); self.cur_row=[]
        if tag in ("font","span") and self.stack_colors:
            # pop on close (approx)
            pass
    def handle_data(self, data):
        if self.in_td: self.cur_text+=data
    def handle_startendtag(self, tag, attrs): pass

def parse_file(path):
    html=pathlib.Path(path).read_text(errors="ignore")
    p=TableParser(); p.feed(html)
    # filter to rows that look like player rows (contain numbers)
    players=[]
    for r in p.rows:
        texts=[c["t"] for c in r]
        if len(texts)>10 and any(x in ("PG","SG","SF","PF","C") for x in texts):
            players.append([{"t":c["t"],"c":c["c"]} for c in r])
    return {"rows":[[c for c in r] for r in p.rows], "player_rows":players}

if __name__=="__main__":
    src=sys.argv[1] if len(sys.argv)>1 else "page.html"
    out=sys.argv[3] if len(sys.argv)>3 and sys.argv[2]=="--out" else "out.json"
    data=parse_file(src)
    # also try simple regex for font colors as backup
    html=open(src,errors="ignore").read()
    data["color_hits"]=re.findall(r'<font[^>]*color=["\']?([^"\'>\s]+)',html,re.I)[:20]
    json.dump(data,open(out,"w"),indent=2)
    print(f"Found {len(data['rows'])} rows, {len(data['player_rows'])} player-like rows -> {out}")
