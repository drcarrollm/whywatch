"""Build 'projected' (early look) scores for future NFL weeks from the latest scored week's records.
Run after each scored week is updated: python3 tools/project_nfl.py"""
import json, datetime
IDX=json.load(open('data/weeks.json'))
scored=[w for w in IDX['weeks'] if w['status']=='scored']
latest=json.load(open(scored[-1]['file']))
T=latest['teams']; asof=latest['updated']
pct=lambda k:(T[k]['w']+T[k]['t']/2)/max(1,T[k]['w']+T[k]['l']+T[k]['t'])
rec=lambda k:f"{T[k]['w']}-{T[k]['l']}"+(f"-{T[k]['t']}" if T[k]['t'] else "")
def cont(k): return max(0,min(1,(pct(k)-0.38)/0.32))
WF={15:.9,16:.95,17:1,18:1}
S=lambda t,pts,tags=(),pos=(),players=():{"t":t,"pts":pts,"tags":list(tags),"pos":list(pos),"players":list(players)}
EXTRA={
 "w15-chi-buf":[S("Buffalo's toughest stretch of the season: at Green Bay, home against Chicago, then at Denver on Christmas.",10,["race"],[],["Josh Allen","Caleb Williams"])],
 "w16-buf-den":[S("The last leg of Buffalo's brutal three-game stretch, against a Denver team fighting for the AFC West.",10,["race"],[],["Josh Allen"])],
 "w15-ne-kc":[S("New England's wild-card push with backup QB Tommy DeVito, who beat Buffalo in his first start.",8,["drama"],["QB"],["Tommy DeVito","Patrick Mahomes"])],
 "w16-gb-chi":[S("The NFL's oldest rivalry on Christmas Day.",10,["history"],[],["Jordan Love","Caleb Williams"])],
 "w15-det-min":[S("Part of the three-way NFC North race between Chicago, Minnesota and Detroit.",8,["race"],[],["Jahmyr Gibbs","Justin Jefferson"])],
 "w17-det-chi":[S("Part of the three-way NFC North race between Chicago, Minnesota and Detroit.",8,["race"],[],["Jahmyr Gibbs","Caleb Williams"])],
 "w18-chi-min":[S("Could decide the NFC North on the final weekend.",10,["race"],[],["Caleb Williams","Justin Jefferson"])],
 "w16-lar-sea":[S("NFC West rivals, both chasing the last wild-card spots.",6,["race"],[],["Matthew Stafford","Sam Darnold"])],
}
for w in IDX['weeks']:
    if w['status']=='scored': continue
    d=json.load(open(w['file'])); n=d['n']; wf=WF.get(n,1)
    for g in d['games']:
        a,h=g['away'],g['home']; pa,ph=pct(a),pct(h); ca,ch=cont(a),cont(h)
        div=T[a]['div']==T[h]['div']
        st=wf*(20+45*(ca+ch)/2+20*min(ca,ch))+(8 if div else 0)
        if pa>=.7 and ph>=.7: st+=8
        g['stakes']=round(min(95,st))
        worst=min(pa,ph); g['draft']=70 if worst<.2 else 50 if worst<.3 else 30 if worst<.38 else 0
        diff=(ph-pa)*15+1.5
        g['fav']=h if diff>=0 else a; g['line']=max(.5,round(abs(diff)*2)/2); g['total']=44; g['qAdj']=0; g['lineEst']=True
        ko=datetime.datetime.fromisoformat(g['kickoff'])
        stories=list(EXTRA.get(g['id'],[]))
        if div: stories.append(S("Division game, which counts extra in playoff tiebreakers.",7,["race","history"]))
        if pa>=.75 and ph>=.75: stories.append(S("Two of the league's best records. A possible playoff preview.",10,["stars","race"]))
        elif ca>.5 and ch>.5: stories.append(S("Both teams are in the playoff race.",8,["race"]))
        elif max(ca,ch)>.5 and min(pa,ph)<.4: stories.append(S("A must-win for the contender against a team that's out of it.",4,["race"]))
        if pa<.38 and ph<.38: stories.append(S("Two struggling teams. The loser moves up the draft order.",6,["draft"]))
        if ko.month==12 and ko.day==25: stories.append(S("A Christmas Day game.",8,["history"]))
        elif ko.hour>=20 or ko.weekday()==5: stories.append(S("A prime-time game.",4))
        if n==18 and max(ca,ch)>.3: stories.append(S("Final week of the regular season: playoff spots and seeds get settled.",8,["race"]))
        g['stories']=stories
        top=max(stories,key=lambda s:s['pts']) if stories else None
        g['headline']=(top['t'] if top else "A game between two teams with little at stake right now.")
        bits=[f"{T[a]['short']} ({rec(a)}) at {T[h]['short']} ({rec(h)})."]
        if ca>.5 or ch>.5: bits.append("At least one team is in the playoff race right now.")
        if g['draft']>=50: bits.append("Draft position is at stake for the team with the worse record.")
        bits.append(f"Estimated from the standings as of {asof}; this will change as the season plays out.")
        g['stakesWhy']=" ".join(bits)
        g['watch']=[]
    d['status']='projected'; d['asof']=asof; d['teamsFrom']=scored[-1]['n']
    w['status']='projected'
    json.dump(d,open(w['file'],'w'),indent=1)
json.dump(IDX,open('data/weeks.json','w'),indent=1)
print("projected:",[w['n'] for w in IDX['weeks'] if w['status']=='projected'])
