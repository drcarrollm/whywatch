"""Adds venue coordinates, three-things, key players, coaches and reading links to college games.
Run after tools/build_cfb.py. Safe to run more than once."""
import json
V={"LaVell Edwards Stadium":(40.2576,-111.6545,"open"),"Neyland Stadium":(35.955,-83.925,"open"),
"Darrell K Royal Stadium":(30.2837,-97.7325,"open"),"Hard Rock Stadium":(25.958,-80.2389,"open"),
"State Farm Stadium":(33.5276,-112.2626,"retractable"),"AT&T Stadium":(32.7473,-97.0945,"retractable"),
"Mercedes-Benz Stadium":(33.7554,-84.4008,"retractable"),"Rose Bowl":(34.1613,-118.1676,"open"),
"Caesars Superdome":(29.9511,-90.0812,"dome"),"Allegiant Stadium":(36.0909,-115.1833,"dome")}
S=lambda t,pts,tags=(),pos=(),players=():{"t":t,"pts":pts,"tags":list(tags),"pos":list(pos),"players":list(players)}
P=lambda name,team,pos,note="":{"name":name,"team":team,"pos":pos,"note":note}
C=lambda name,team,note:{"name":name,"team":team,"note":note}
R=lambda title,source,url:{"title":title,"source":source,"url":url}
HEIS=R("Jeremiah Smith wins the 2026 Heisman; full voting results","Heisman Trust","https://www.heisman.com/heisman-winners/jeremiah-smith/")
X={
"c2-iu-byu":dict(line=2,fav="BYU",total=42.5,tv="ESPN",film=True,
 three=["Defending national champion Indiana opens on the road, at night, in Provo.","BYU is now a slight favorite, by about 2, after Indiana opened as the favorite.","Both quarterbacks have been shaky, so turnovers may decide it."],
 add=[S("Josh Hoover has battled injury and shared snaps with Grant Wilson, and hasn't topped 10 completions in a game since mid-October.",9,["drama"],["QB"],["Josh Hoover","Grant Wilson"]),
      S("BYU's Bear Bachmeier has more turnover-worthy plays (18) than touchdown passes (17) this season.",7,[],["QB"],["Bear Bachmeier"])],
 players=[P("Josh Hoover","IU","QB","2,380 yards, 25 TD, 2 INT"),P("Charlie Becker","IU","WR","1,293 yards, 14 TD"),P("Lee Beebe","IU","RB","1,012 rushing yards"),P("Bear Bachmeier","BYU","QB","2,631 yards, 17 TD, 8 INT")],
 coaches=[C("Curt Cignetti","IU","Chasing back-to-back titles; called the seeding 'corrupted and rigged.'"),C("Kalani Sitake","BYU","Hosting a home playoff game at LaVell Edwards Stadium.")],
 matchups=["Indiana's red-zone defense (10th nationally) vs. a BYU offense that ranks 76th in red-zone scoring.","BYU's run game (about 175 yards a game) vs. Indiana's front."],
 reading=[R("Indiana vs. BYU prediction, odds and key players","Sports Illustrated","https://www.si.com/betting/indiana-vs-byu-prediction-odds-and-key-players-for-college-football-playoff-first-round-2026"),
  R("Indiana's repeat hopes rest on Josh Hoover's right arm","FanSided","https://fansided.com/college-football/indiana-s-hopes-of-a-repeat-national-title-rest-on-the-right-arm-of-josh-hoover"),
  R("BYU players on facing Indiana in the CFP","Deseret News","https://deseret.com/sports/2026/12/08/byu-cougars-players-indiana-cfp-playoffs-football-college-hoosiers-cignetti/"),
  R("BYU players embracing the playoff spotlight","FOX 13 Salt Lake City","https://fox13now.com/sports/byu-cougars/byu-players-embracing-playoff-spotlight-expect-a-bunch-of-haymakers"),
  R("Indiana vs. BYU picks and early odds","Covers","https://www.covers.com/ncaaf/indiana-vs-byu-prediction-picks-odds-early-leans-cfp-first-round-2026"),
  R("CFP first-round preview: Indiana at BYU","The Game Haus","https://thegamehaus.com/college-football/cfp-first-round-preview-indiana-at-byu/2026/12/10/")]),
"c2-iowa-tenn":dict(film=True,
 three=["Two of the best defenses in the country. Points will be hard to come by.","Tennessee has a program-record 51 sacks.","Lowest projected score of the playoff, about 37 points."],
 coaches=[C("Kirk Ferentz","IOWA","Known for field-position football: punt, defend, avoid turnovers."),C("Josh Heupel","TENN","Up-tempo offense coach whose team is winning with defense this year.")],
 players=[P("Xavier Gilliam","TENN","DL"),P("Arion Carter","TENN","LB"),P("TJ Metcalf","IOWA","DB")],
 matchups=["Tennessee's pass rush (51 sacks) vs. Iowa's offensive line.","Iowa's special teams and field position vs. Tennessee's tempo."],
 reading=[HEIS]),
"c2-bsu-tex":dict(film=True,
 three=["Texas is favored by about 21, the biggest first-round gap of the 12-team era.","Arch Manning is the name to know.","Boise State's Dylan Riley ran for 1,500 yards. If he gets going, it gets interesting."],
 players=[P("Arch Manning","TEX","QB"),P("Dylan Riley","BSU","RB","1,500-yard rusher")],
 coaches=[C("Steve Sarkisian","TEX","Coming off a loss in the SEC title game.")],
 matchups=["Boise State's run game vs. Texas's defensive front: the Broncos need long drives to keep it close."],
 reading=[HEIS]),
"c2-ttu-mia":dict(film=True,
 three=["Miami's Darian Mensah led the nation in passing and finished fourth in the Heisman voting.","Texas Tech has averaged 40 points a game since Tommy Castellanos took over at QB.","Miami is favored by about 7. The winner plays unbeaten Utah."],
 replace={"Miami QB Darian Mensah is a Heisman finalist.":"Miami QB Darian Mensah finished fourth in the Heisman voting after leading the nation with 3,970 passing yards and 36 TDs."},
 add=[S("Since Tommy Castellanos became the starter, Texas Tech is averaging 40 points a game, and it nearly beat Utah in a 34-33 Big 12 title game.",9,["points"],["QB"],["Tommy Castellanos"]),
      S("Miami star receiver Malachi Toney is back from an ankle injury.",7,["stars"],["WR"],["Malachi Toney"])],
 line=7,
 players=[P("Darian Mensah","MIA","QB","3,970 yards, 36 TD; ACC player of the year"),P("Malachi Toney","MIA","WR","1,179 receiving yards; back from an ankle injury"),P("Tommy Castellanos","TTU","QB","19 total TDs in six starts"),P("Austin Romaine","TTU","LB"),P("John Curry","TTU","LB")],
 coaches=[C("Mario Cristobal","MIA","Lost last year's title game; has 'unfinished business' in the playoff."),C("Joey McGuire","TTU","Seeking Texas Tech's first CFP win.")],
 matchups=["Mensah and Toney vs. a Texas Tech secondary whose linebackers have seven interceptions and four pick-sixes.","Castellanos's running vs. a Miami defense that has to stay disciplined."],
 reading=[R("Texas Tech vs. Miami prediction, odds and key players","Sports Illustrated","https://www.si.com/betting/texas-tech-vs-miami-prediction-odds-and-key-players-for-college-football-playoff-first-round-2026"),
  R("Darian Mensah makes Miami the offense no CFP team wants to face","FanSided","https://fansided.com/college-football/darian-mensah-makes-miami-the-one-offense-no-cfp-team-wants-to-face"),
  R("Texas Tech's secondary could be the key to a deep run","FanSided","https://fansided.com/college-football/texas-tech-s-secondary-could-be-the-key-to-a-deep-cfp-run"),
  R("Texas Tech vs. Miami picks and early odds","Covers","https://www.covers.com/ncaaf/texas-tech-vs-miami-prediction-picks-odds-early-leans-cfp-first-round-2026"),
  R("Texas Tech vs. Miami opening odds and early prediction","Sports Betting Dime","https://www.sportsbettingdime.com/news/college-football/texas-tech-vs-miami-opening-odds-cfp-spread-early-prediction/"),HEIS]),
}
REPL={"Utah is the last unbeaten team in the country, led by Heisman finalist Devon Dampier.":"Utah is the last unbeaten team in the country, led by Devon Dampier, the Heisman runner-up.",
"Wake QB Gio Lopez is the school's first Heisman finalist.":"Wake QB Gio Lopez finished third in the Heisman voting, the school's first finalist."}
for n in range(1,7):
    f=f"data/cfb/round-{n}.json";d=json.load(open(f))
    for g in d["games"]:
        site=g.get("site") or ""
        for k,(lat,lon,roof) in V.items():
            if site.startswith(k): g["venue"]={"name":k,"city":site[len(k):].strip(", "),"roof":roof,"lat":lat,"lon":lon}
        if g.get("title","").startswith(("CFP","Fiesta","Cotton","Peach","Rose","Orange","Sugar","National")) or g["id"].split("-")[1] in("fiesta","cotton","peach","rose","orange","sugar","title"):
            g["film"]=True
        for s in g.get("stories",[]):
            s["t"]=REPL.get(s["t"],s["t"])
        x=X.get(g["id"])
        if not x: continue
        for s in g["stories"]:
            s["t"]=x.get("replace",{}).get(s["t"],s["t"])
        have={s["t"] for s in g["stories"]}
        g["stories"]+=[s for s in x.get("add",[]) if s["t"] not in have]
        for k in("three","players","coaches","matchups","reading","film","line","fav","total","tv"):
            if k in x: g[k]=x[k]
        if g["id"]=="c2-iu-byu":
            for s in g["stories"]:
                if s["t"].startswith("Close to a coin flip"): s["t"]="Close to a coin flip: BYU is now about a 2-point favorite after Indiana opened as the favorite."
    json.dump(d,open(f,"w"),indent=1)
print("ok")
