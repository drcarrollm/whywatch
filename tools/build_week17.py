"""Week 17 build (Tuesday, Dec 29, 2026).
Adds the Week 16 Monday final, assembles data/week-17.json as a scored week from per-game JSON files
(one researched game object per file, w17-*.json, in the folder given as the first argument),
updates weeks.json and games.json. Also upgrades college round 4 (c4-*.json in the same folder).
Usage: python3 tools/build_week17.py <folder-with-game-json>"""
import json, copy, glob, os, sys
SRC=sys.argv[1]
UPD="Tuesday, Dec 29, 2026, 5:10 PM"

# ---- NFL Week 16 final ----
W16=json.load(open('data/week-16.json'))
for g in W16["games"]:
    if g["id"]=="w16-nyg-det": g["final"]="Lions 17, Giants 10"
W16["teams"]["DET"].update(w=12,l=3,t=0); W16["teams"]["NYG"].update(w=8,l=6,t=1)
W16["updated"]=UPD
json.dump(W16,open('data/week-16.json','w'),indent=1)

# ---- NFL Week 17 ----
KEYS=["id","away","home","kickoff","tv","fav","line","total","qAdj","stakes","draft","stakesWhy","headline","three","stories","watch",
      "players","injuries","coaches","matchups","fantasy","reading","film"]
G=[]
for f in sorted(glob.glob(os.path.join(SRC,'w17-*.json'))):
    g=json.load(open(f)); assert len(g["three"])==3, f
    G.append({k:g.get(k,[] if k in ("coaches","matchups","fantasy") else 0) for k in KEYS})
assert len(G)==16, len(G)
G.sort(key=lambda g:(g['kickoff'],g['id']))
wk={"week":"Week 17","n":17,"dates":"Dec 31, 2026 to Jan 4, 2027","updated":UPD,"byes":[],"status":"scored",
    "note":"Thursday night on New Year's Eve, two games Saturday, Lions at Bears for the NFC North on Sunday, Monday night in Green Bay.",
    "teams":copy.deepcopy(W16["teams"]),"games":G}
json.dump(wk,open('data/week-17.json','w'),indent=1)
idx=json.load(open('data/weeks.json'))
for w in idx['weeks']:
    if w['n']==17: w['status']='scored'
idx['current_hint']=17
json.dump(idx,open('data/weeks.json','w'),indent=1)
json.dump(wk,open('games.json','w'),indent=1)

# ---- College round 3 finals ----
R3=json.load(open('data/cfb/round-3.json'))
fin=json.load(open(os.path.join(SRC,'round3-finals.json')))
for g in R3["games"]:
    if g["id"] in fin: g["final"]=fin[g["id"]]
R3["updated"]=UPD
json.dump(R3,open('data/cfb/round-3.json','w'),indent=1)

# ---- College round 4 -> scored ----
R4=json.load(open('data/cfb/round-4.json'))
new=[]
for g in R4["games"]:
    f=os.path.join(SRC,g["id"]+'.json')
    if os.path.exists(f):
        n=json.load(open(f)); assert len(n["three"])==3, f
        n.pop("lineEst",None); new.append(n)
    else: new.append(g)
R4["games"]=new; R4["status"]="scored"; R4["updated"]=UPD; R4["asof"]=UPD
json.dump(R4,open('data/cfb/round-4.json','w'),indent=1)
ri=json.load(open('data/cfb/rounds.json'))
for w in ri['weeks']:
    if w['n']==4: w['status']='scored'
json.dump(ri,open('data/cfb/rounds.json','w'),indent=1)

T=json.load(open('data/cfb/teams.json'))
T['teams']['ARMY'].update(w=8,l=5); T['teams']['VIRGINIATE'].update(w=6,l=7)
for fn in ('cfb-teams-update-qf.json','cfb-teams-update-bowls.json'):
    for code,v in json.load(open(os.path.join(SRC,fn))).items():
        if code in T['teams']: T['teams'][code].update({k:x for k,x in v.items()})
json.dump(T,open('data/cfb/teams.json','w'),indent=1)
print(len(G),"NFL games; film:",sum(g['film'] for g in G),"links:",sum(len(g['reading']) for g in G),
      "| CFB round 4 links:",sum(len(g.get('reading') or []) for g in new))
