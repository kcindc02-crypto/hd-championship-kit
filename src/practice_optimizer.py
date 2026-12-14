"""Practice allocator: greens/blues cores first, cap <=25, team IQ 22-25."""
import json
PRIORITY = ["DEF","LP","PER","BH","P","REB","A","SPD","BLK","STA"]
def allocate(players, team_minutes=44):
    out=[]
    for p in players:
        pot=p.get("potential",{})
        # rank categories by potential then core-ness
        def key(k):
            color=pot.get(k,"black").lower()
            rank={"green":0,"blue":1,"black":2,"yellow":3,"red":4}.get(color,2)
            core=0 if k in PRIORITY[:6] else 1
            return (rank,core)
        cats=sorted([k for k in PRIORITY if k in p["ratings"]],key=key)
        alloc={}; budget=100  # example total player-practice pool
        for c in cats[:4]:
            alloc[c]=25 if budget>=25 else budget
            budget-=alloc[c]
            if budget<=0: break
        out.append({"name":p["name"],"alloc":alloc})
    return out
if __name__=="__main__":
    import sys
    data=json.load(open(sys.argv[1] if len(sys.argv)>1 else "examples/my_team.json"))
    print(json.dumps(allocate(data.get("players",[])),indent=2))
