"""
Hoops Dynasty Matchup Engine (CubCub-style, simplified)
- Input: two team JSONs from extractor (ratings + IQ + depth chart)
- Computes OFF / DEF / REB / BH per player by position/system, vs = OFF - DEF
- Net REB, BH, O/D edge -> win% via logistic (placeholder coeffs - tune with your 200 games)
Usage: python src/matchup_engine.py --team examples/my_team.json --opp examples/opp_team.json --offense 2 --defense 1
Offense: 1 Motion 2 Flex 3 Triangle 4 FB | Defense: 1 Man 2 Zone23 3 Zone32 4 Press
"""
import json, argparse, math

def off_rating(p, pos, off=2):
    r=p["ratings"]
    if pos in ("PG","SG","SF"):
        base=r["PER"]*0.4+r["BH"]*0.25+r["P"]*0.15+r["SPD"]*0.1+r["LP"]*0.1
    else:
        base=r["LP"]*0.4+r["A"]*0.25+r["PER"]*0.15+r["BH"]*0.1+r["SPD"]*0.1
    iq=p.get("iq_off",85)/100
    return base*(0.9+0.1*iq/0.85)

def def_rating(p, pos, defense=1):
    r=p["ratings"]
    if pos in ("PG","SG"):
        base=r["DEF"]*0.6+r["SPD"]*0.2+r["A"]*0.2
    else:
        base=r["DEF"]*0.5+r["A"]*0.25+r.get("BLK",30)*0.15+r.get("REB",40)*0.1
    iq=p.get("iq_def",85)/100
    return base*(0.9+0.1*iq/0.85)

def team_scores(team, off, defense):
    tot_o=tot_d=tot_r=tot_bh=0
    rows=[]
    for p in team["players"][:10]:
        pos=p.get("pos","SG")
        o=off_rating(p,pos,off); d=def_rating(p,pos,defense)
        rows.append({"name":p["name"],"pos":pos,"OFF":round(o,1),"DEF":round(d,1)})
        tot_o+=o; tot_d+=d; tot_r+=p["ratings"].get("REB",40); tot_bh+=p["ratings"].get("BH",40)
    n=len(rows) or 1
    return rows, tot_o/n, tot_d/n, tot_r/n, tot_bh/n

def win_prob(net_od, net_reb, net_bh):
    # tune these with your history; directionally correct per CubCub regression idea
    z=0.25*net_od+0.08*net_reb+0.08*net_bh
    return 1/(1+math.exp(-z))

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--team",required=True); ap.add_argument("--opp",required=True)
    ap.add_argument("--offense",type=int,default=2); ap.add_argument("--defense",type=int,default=1)
    ap.add_argument("--opp-offense",type=int,default=2); ap.add_argument("--opp-defense",type=int,default=1)
    a=ap.parse_args()
    t=json.load(open(a.team)); o=json.load(open(a.opp))
    trows,to,td,tr,tbh=team_scores(t,a.offense,a.defense)
    orows,oo,od,orr,obh=team_scores(o,a.opp_offense,a.opp_defense)
    # simple vs: avg OFF vs avg opp DEF
    print("MY OFF vs OPP DEF:")
    for r in sorted(trows,key=lambda x:-x["OFF"])[:5]:
        print(f"  {r['name']} ({r['pos']}) OFF {r['OFF']} vs {od:.1f} = {r['OFF']-od:+.1f}")
    print("OPP OFF vs MY DEF:")
    for r in sorted(orows,key=lambda x:-x["OFF"])[:5]:
        print(f"  {r['name']} ({r['pos']}) OFF {r['OFF']} vs {td:.1f} = {r['OFF']-td:+.1f}")
    net_od=(to-od)-(oo-td); net_reb=tr-orr; net_bh=tbh-obh
    p=win_prob(net_od,net_reb,net_bh)
    print(f"\nNet O/D {net_od:+.1f} Reb {net_reb:+.1f} BH {net_bh:+.1f} => Win% {p:.1%} Spread ~ {(p-0.5)*20:+.1f}")
    print("\nTips: max your +vs, hide weak defender, 3FGA 20-40%, doubles only on high-usage+efficient.")

if __name__=="__main__": main()
