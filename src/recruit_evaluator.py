"""
Hoops Dynasty Recruit Evaluator
Based on: aejones / cubcub113 / TexasHick guides
- ATH/DEF first, WE gates development, potential colors = caps
- Position weights from Full 3.0 Guide
Usage: python src/recruit_evaluator.py --input examples/recruits_sample.json
Input JSON: list of {name, pos, ratings:{A,SPD,REB,DEF,BLK,LP,PER,BH,P,WE,STA,DUR,FT}, potential:{A:color,...}}
Colors: red, yellow, black, blue, green
"""
import json, argparse, sys

POT_GAIN = {"red":1.5,"yellow":5.5,"black":13.5,"blue":23.5,"green":32}
# avg gain used for projection

POS_WEIGHTS = {
 "PG": {"DEF":3,"P":3,"BH":3,"SPD":2,"PER":2,"A":2,"LP":2,"REB":0.2,"BLK":0.2},
 "SG": {"DEF":3,"PER":3,"SPD":2,"BH":2,"P":2,"A":2,"LP":2,"REB":0.2,"BLK":0.2},
 "SF": {"DEF":3,"SPD":1.5,"PER":1.5,"LP":1.5,"REB":1.5,"BH":1.5,"P":1.5,"A":1.5},
 "PF": {"DEF":3,"REB":3,"A":3,"LP":3,"BLK":1,"SPD":0.5,"PER":0.5,"BH":0.5,"P":0.5},
 "C":  {"DEF":3,"REB":3,"A":3,"LP":3,"BLK":1,"SPD":0.3,"PER":0.3,"BH":0.3,"P":0.3},
}

def project(rating, color):
    return rating + POT_GAIN.get(color.lower(),13.5)

def evaluate(player, division="D3"):
    r = player["ratings"]; pot = player.get("potential",{})
    pos = player.get("pos","SG")
    w = POS_WEIGHTS.get(pos, POS_WEIGHTS["SG"])
    # projected
    proj = {k: project(v, pot.get(k,"black")) for k,v in r.items() if isinstance(v,(int,float))}
    score = sum(proj.get(k,50)*wt for k,wt in w.items())/sum(w.values())
    flags=[]
    if proj.get("A",0)<30: flags.append("FAIL ATH<30")
    if proj.get("DEF",0)<30: flags.append("FAIL DEF<30")
    we=r.get("WE",30)
    if we<20: flags.append("WE<20 barely develops")
    elif we<30: flags.append("WE risk - needs redshirt/starts")
    # guard speed check
    if pos in ("PG","SG","SF"):
        tot=proj.get("SPD",0)+proj.get("A",0)
        thresh=120 if division=="D3" else 140
        if tot<thresh-10: flags.append(f"SPD+ATH {tot:.0f} < {thresh} ({division})")
    if pos=="PF" and proj.get("A",0)<60: flags.append("PF ATH<60")
    if pos=="C" and proj.get("A",0)<55: flags.append("C ATH soft")
    # WE adjustment: low WE discounts score
    if we<30: score-=5
    elif we>=50: score+=2
    return {"name":player.get("name"),"pos":pos,"score":round(score,1),"proj":proj,"flags":flags}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--input",required=True)
    ap.add_argument("--division",default="D3")
    ap.add_argument("--top",type=int,default=20)
    a=ap.parse_args()
    data=json.load(open(a.input))
    players=data if isinstance(data,list) else data.get("players",[])
    ranked=sorted([evaluate(p,a.division) for p in players],key=lambda x:-x["score"])
    for i,r in enumerate(ranked[:a.top],1):
        fl=" | ".join(r["flags"]) if r["flags"] else "OK"
        print(f"{i:2d}. {r['name']} ({r['pos']}) {r['score']} - {fl}")
    json.dump(ranked,open("ranked.json","w"),indent=2)
    print("\nWrote ranked.json")

if __name__=="__main__": main()
