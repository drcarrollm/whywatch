import json
W13=json.load(open('games.json'))
finals={"kc-lar":"Chiefs 17, Rams 10","buf-ne":"Patriots 26, Bills 24","lac-tb":"Buccaneers 20, Chargers 12","was-ten":"Titans 27, Commanders 20","cin-cle":"Browns 27, Bengals 10","dal-sea":"Seahawks 36, Cowboys 10"}
for g in W13["games"]:
    if g["id"] in finals: g["final"]=finals[g["id"]]
    g["id"]="w13-"+g["id"]
W13.update(n=13,status="scored")
json.dump(W13,open('data/week-13.json','w'),indent=1)
def prev(n,dates,games,note=""):
    out=[]
    for a,h,ko,tv in games:
        out.append({"id":f"w{n}-{a.lower()}-{h.lower()}","away":a,"home":h,"kickoff":ko,"tv":tv})
    json.dump({"week":f"Week {n}","n":n,"dates":dates,"status":"preview","note":note,"byes":[],"games":out},open(f'data/week-{n}.json','w'),indent=1)
T=lambda d,t:f"2026-12-{d}T{t}:00-05:00"
prev(15,"Dec 17 to Dec 21, 2026",[
 ("SF","LAC",T(17,"20:15"),"Prime Video"),("SEA","PHI",T(19,"17:00"),""),("CHI","BUF",T(19,"20:20"),""),
 ("CIN","CAR",T(20,"13:00"),""),("MIA","GB",T(20,"13:00"),""),("JAX","HOU",T(20,"13:00"),""),("CLE","NYG",T(20,"13:00"),""),
 ("IND","TEN",T(20,"13:00"),""),("BAL","PIT",T(20,"13:00"),""),("NO","TB",T(20,"13:00"),""),("ATL","WAS",T(20,"13:00"),""),
 ("NYJ","ARI",T(20,"16:05"),""),("DEN","LV",T(20,"16:25"),""),("DAL","LAR",T(20,"16:25"),""),("DET","MIN",T(20,"20:20"),"NBC / Peacock"),
 ("NE","KC",T(21,"20:15"),"ESPN")])
prev(16,"Dec 24 to Dec 28, 2026",[
 ("HOU","PHI",T(24,"20:15"),"Prime Video"),("GB","CHI",T(25,"13:00"),""),("BUF","DEN",T(25,"16:30"),""),("LAR","SEA",T(25,"20:15"),""),
 ("TB","ATL",T(27,"13:00"),""),("CIN","IND",T(27,"13:00"),""),("LAC","MIA",T(27,"13:00"),""),("WAS","MIN",T(27,"13:00"),""),
 ("ARI","NO",T(27,"13:00"),""),("NE","NYJ",T(27,"13:00"),""),("CAR","PIT",T(27,"13:00"),""),("CLE","BAL",T(27,"13:00"),""),
 ("TEN","LV",T(27,"16:05"),""),("SF","KC",T(27,"16:25"),""),("JAX","DAL",T(27,"20:20"),"NBC / Peacock"),("NYG","DET",T(28,"20:15"),"ESPN")],
 "Three games on Christmas Day.")
J=lambda t:f"2027-01-03T{t}:00-05:00"
prev(17,"Dec 31, 2026 to Jan 4, 2027",[
 ("BAL","CIN","2026-12-31T20:15:00-05:00","Prime Video"),("NO","ATL",J("13:00"),""),("SEA","CAR",J("13:00"),""),("IND","CLE",J("13:00"),""),
 ("NYG","DAL",J("13:00"),""),("WAS","JAX",J("13:00"),""),("BUF","MIA",J("13:00"),""),("DEN","NE",J("13:00"),""),("MIN","NYJ",J("13:00"),""),
 ("PIT","TEN",J("13:00"),""),("KC","LAC",J("13:00"),""),("LAR","TB",J("13:00"),""),("LV","ARI",J("16:05"),""),("DET","CHI",J("16:25"),""),
 ("PHI","SF",J("20:20"),"NBC / Peacock"),("HOU","GB","2027-01-04T20:15:00-05:00","ESPN")])
K="2027-01-10T13:00:00-05:00"
prev(18,"Jan 9 to Jan 10, 2027",[(a,h,K,"") for a,h in [("NYJ","BUF"),("ATL","CAR"),("CLE","CIN"),("JAX","IND"),("SF","ARI"),("LAC","DEN"),("DET","GB"),("TEN","HOU"),("LV","KC"),("CHI","MIN"),("TB","NO"),("MIA","NE"),("PHI","NYG"),("SEA","LAR"),("PIT","BAL"),("DAL","WAS")]],
 "The league sets Week 18 days and times after Week 17, so every game is listed for Sunday until then.")
idx={"current_hint":14,"weeks":[
 {"n":13,"label":"Week 13","dates":"Dec 3 to 7","file":"data/week-13.json","start":"2026-12-03","end":"2026-12-08","status":"scored"},
 {"n":14,"label":"Week 14","dates":"Dec 10 to 14","file":"data/week-14.json","start":"2026-12-09","end":"2026-12-15","status":"scored"},
 {"n":15,"label":"Week 15","dates":"Dec 17 to 21","file":"data/week-15.json","start":"2026-12-16","end":"2026-12-22","status":"preview"},
 {"n":16,"label":"Week 16","dates":"Dec 24 to 28","file":"data/week-16.json","start":"2026-12-23","end":"2026-12-29","status":"preview"},
 {"n":17,"label":"Week 17","dates":"Dec 31 to Jan 4","file":"data/week-17.json","start":"2026-12-30","end":"2027-01-05","status":"preview"},
 {"n":18,"label":"Week 18","dates":"Jan 9 to 10","file":"data/week-18.json","start":"2027-01-06","end":"2027-01-12","status":"preview"}]}
json.dump(idx,open('data/weeks.json','w'),indent=1)
print("ok")
