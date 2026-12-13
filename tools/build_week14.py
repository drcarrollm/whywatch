import json, copy
W13 = json.load(open('/home/claude/whywatch/games.json'))
teams = copy.deepcopy(W13['teams'])
rec = {"BUF":(10,2,0),"NE":(7,6,0),"NYJ":(4,8,0),"MIA":(1,11,0),"CIN":(8,4,0),"PIT":(8,4,0),"CLE":(7,5,0),"BAL":(4,8,0),
"JAX":(8,4,0),"HOU":(5,7,0),"IND":(3,9,0),"TEN":(2,10,0),"DEN":(9,3,0),"KC":(9,3,0),"LV":(5,7,0),"LAC":(1,11,0),
"NYG":(7,4,1),"WAS":(5,7,1),"DAL":(5,8,0),"PHI":(4,8,0),"CHI":(10,2,0),"DET":(9,3,0),"MIN":(10,3,0),"GB":(7,5,0),
"CAR":(6,6,0),"TB":(4,8,0),"ATL":(3,9,0),"NO":(3,9,0),"SF":(11,1,0),"LAR":(7,5,0),"SEA":(7,5,0),"ARI":(4,9,0)}
for k,(w,l,t) in rec.items(): teams[k].update(w=w,l=l,t=t)
def S(t,pts,tags=(),pos=(),players=()): return {"t":t,"pts":pts,"tags":list(tags),"pos":list(pos),"players":list(players)}
G=[]
def add(id,away,home,ko,tv,fav,line,total,stakes,draft,why,head,stories,watch,qAdj=0,final=None):
    g=dict(id="w14-"+id,away=away,home=home,kickoff=ko,tv=tv,fav=fav,line=line,total=total,qAdj=qAdj,stakes=stakes,draft=draft,stakesWhy=why,headline=head,stories=stories,watch=watch)
    if final: g["final"]=final
    G.append(g)
SUN="2026-12-13T13:00:00-05:00"
add("min-ne","MIN","NE","2026-12-10T20:15:00-05:00","Prime Video","MIN",5.5,39.5,62,0,
 "Both teams held wild-card spots going in. The loss drops New England to 7-6 in a crowded AFC wild-card race.",
 "Already played: Minnesota won a 10-9 rock fight in Foxborough.",
 [S("Backup QB Tommy DeVito was coming off a 26-24 upset of Buffalo in his first start for the injured Drake Maye.",12,["drama"],["QB"],["Tommy DeVito","Drake Maye"]),
  S("Minnesota brought one of the league's best defenses into Foxborough.",8,["race"],["Defense"],["Justin Jefferson"])],
 ["Final: Vikings 10, Patriots 9.","The Patriots are now 7-6 and need help in the AFC wild-card race."],final="Vikings 10, Patriots 9")
add("chi-mia","CHI","MIA",SUN,"FOX","CHI",17.5,40.5,45,70,
 "The Bears (10-2) are chasing San Francisco (11-1) for the NFC's only bye. The Dolphins (1-11) are in the race for the No. 1 pick.",
 "The biggest mismatch of the week. Chicago needs it to keep pace with the 49ers; Miami is playing for draft position.",
 [S("Chicago leads the league in takeaways and interceptions and is the surprise of the NFC.",8,["race"],["Defense"],["Caleb Williams","Rome Odunze"]),
  S("At 1-11, Miami is in the race for the No. 1 pick.",8,["draft"],[],[])],
 ["Whether Chicago treats it like a must-win. A sloppy game here could cost them the No. 1 seed.","The 17.5-point line is the biggest of the week. Expect a blowout.","49ers fans: you're rooting for Miami."])
add("den-nyj","DEN","NYJ",SUN,"CBS","DEN",3.5,42.5,58,30,
 "The Broncos (9-3) are tied with Kansas City for the AFC West lead and are No. 2 in the AFC. The Jets (4-8) are playing out the string.",
 "Denver needs to keep pace with Kansas City in the AFC West, on the road against a team with nothing to lose.",
 [S("Denver and Kansas City are both 9-3. Every week from here is part of the division race.",10,["race"],[],[]),
  S("Denver has Buffalo coming on Christmas, so it can't afford to drop this one.",6,["race"],[],[])],
 ["Denver's offense on the road in December weather.","Chiefs-Bengals is at the same time, so watch the AFC West scoreboard.","A Jets upset would scramble the AFC seeding."])
add("atl-cle","ATL","CLE",SUN,"FOX","CLE",3.5,36.5,55,20,
 "The Browns (7-5) are one game out of a wild-card spot and still alive in the AFC North. The Falcons (3-9) are nearly eliminated.",
 "Shedeur Sanders' second start, after he was named AFC Offensive Player of the Week.",
 [S("Shedeur Sanders took over after Deshaun Watson's season-ending injury and beat Cincinnati 27-10, throwing for two touchdowns and running for 75 yards.",15,["rookies","drama"],["QB"],["Shedeur Sanders","Deshaun Watson"]),
  S("Cleveland is still in both the AFC North and wild-card races.",8,["race"],[],[])],
 ["Is Sanders the real thing? A second strong game against a weak team would say yes.","The 36.5 projected total is the lowest of the week, so expect defense.","Patriots and Texans fans: Cleveland is right behind you in the wild-card race."])
add("tb-bal","TB","BAL",SUN,"FOX","BAL",1.5,43.5,30,25,
 "Tampa Bay (4-8) is two games behind Carolina in the NFC South with two games left against the Panthers. Baltimore (4-8) is out of the AFC race.",
 "Two 4-8 teams, but Tampa Bay is still alive in a weak division.",
 [S("The Bucs snapped a three-game losing streak by beating the Chargers 20-12.",5,["race"],[],["Baker Mayfield","Bucky Irving"]),
  S("Tampa Bay still plays Carolina twice. Win out and the NFC South is in play.",7,["race"],[],[])],
 ["Mayfield's turnovers. Tampa Bay can't afford another loss.","A coin-flip game between two teams that expected more.","Panthers fans: you want Baltimore."])
add("ind-phi","IND","PHI",SUN,"CBS","PHI",3.5,42.5,8,40,
 "Both teams are out of the race. The Colts (3-9) and Eagles (4-8) are playing for draft position.",
 "Two disappointing seasons, though the Eagles' last two games have been wild shootouts.",
 [S("The Eagles' last two games have turned into shootouts, whatever the records say.",6,["points"],[],[]),
  S("Both teams came into the year expecting the playoffs and are now in the top-10 draft mix.",5,["draft","drama"],[],[])],
 ["Only if you want points without stakes.","Draft order: the loser moves up.","Coaching jobs: watch for signs either team has stopped playing."])
add("ten-det","TEN","DET",SUN,"CBS","DET",10.5,53.5,55,50,
 "The Lions (9-3) are in a three-way NFC North race with Chicago and Minnesota. The Titans (2-10) are in the race for the No. 1 pick.",
 "The highest projected scoring game of the week, plus the Titans' rookie duo that just beat Washington.",
 [S("Cam Ward and Carnell Tate had their best game yet in a 27-20 win over Washington. Tate is in the Offensive Rookie of the Year race.",12,["rookies"],["QB","WR"],["Cam Ward","Carnell Tate"]),
  S("Detroit must keep winning in a division where Chicago is 10-2 and Minnesota is 10-3.",9,["race"],[],["Jahmyr Gibbs","Jared Goff"]),
  S("The 53.5 projected total is the highest of the week.",6,["points"],[],[])],
 ["Gibbs against a bad defense. Big numbers help his MVP case.","Tate's targets in the Rookie of the Year race.","Points. This is built to be a shootout."])
add("no-car","NO","CAR",SUN,"FOX","CAR",6.5,45.5,55,25,
 "The Panthers (6-6) lead the NFC South by two games over Tampa Bay. The Saints (3-9) are playing out the string.",
 "Carolina needs to hold its two-game lead in the NFC South, with two games against Tampa Bay still to come.",
 [S("Carolina is the only team in its division at .500 or better.",7,["race"],[],[]),
  S("Kellen Moore is on the hot seat in New Orleans.",7,["drama"],["Coach"],["Kellen Moore"])],
 ["Whether Carolina takes care of business at home.","Moore's Saints playing to save his job.","Bucs fans: you want New Orleans."])
add("hou-was","HOU","WAS",SUN,"CBS","HOU",3.5,44.5,30,20,
 "The Texans (5-7) are two games out of the last AFC wild card. The Commanders (5-7-1) are nearly out of the NFC race.",
 "Two teams hanging on by a thread, and Washington's QB is banged up.",
 [S("Jayden Daniels hurt his ankle in the loss to Tennessee.",8,["stars"],["QB"],["Jayden Daniels"]),
  S("Houston lost a walk-off game in Pittsburgh last week and is running out of time.",6,["race"],[],["C.J. Stroud","Nico Collins"])],
 ["Who starts at QB for Washington.","Stroud needs a big December to save Houston's season.","The loser is close to finished."])
add("kc-cin","KC","CIN",SUN,"CBS","KC",1.5,47.5,78,0,
 "The Chiefs (9-3) are tied for the AFC West lead and chasing Buffalo for the No. 1 seed. The Bengals (8-4) are tied with Pittsburgh for the AFC North lead. The winner may hold a playoff tiebreaker.",
 "Mahomes vs. Burrow with AFC seeding on the line. Could be an AFC Championship preview.",
 [S("Joe Burrow may still be the MVP favorite, with 30 touchdowns and 7 interceptions, even after the loss to Cleveland.",14,["stars"],["QB"],["Joe Burrow","Ja'Marr Chase"]),
  S("Patrick Mahomes and the league's fourth-ranked defense are chasing Denver in the division and Buffalo for the top seed.",12,["stars","race"],["QB","Defense"],["Patrick Mahomes"]),
  S("This result could decide a tiebreaker in January.",6,["race"],[],[])],
 ["Burrow against a top-five defense. This is an MVP-defining game.","Cincinnati bouncing back after losing to Cleveland.","The line is 1.5 points. Expect it to come down to the last possession."])
add("lac-lv","LAC","LV","2026-12-13T16:05:00-05:00","CBS","LV",3.5,43.5,15,75,
 "Both teams are out of the race. The Chargers (1-11) are in the race for the No. 1 pick; the Raiders are 5-7.",
 "Rookie QB Fernando Mendoza against Jim Harbaugh's 1-11 Chargers.",
 [S("Raiders rookie QB Fernando Mendoza is one of the two leading Offensive Rookie of the Year candidates.",12,["rookies"],["QB"],["Fernando Mendoza"]),
  S("Jim Harbaugh's Chargers are 1-11, and a loss keeps them near the top of the draft.",9,["drama","draft"],["Coach"],["Jim Harbaugh"])],
 ["Mendoza's development. This is a Rookie of the Year audition.","Harbaugh's sideline. Is the team still playing for him?","Draft math: every Chargers loss matters."])
add("nyg-sea","NYG","SEA","2026-12-13T16:25:00-05:00","FOX","SEA",7,41.5,68,0,
 "The Giants (7-4-1) lead the NFC East by two games. The Seahawks (7-5) are tied with Green Bay and the Rams for the last NFC wild card.",
 "The defending champions need a win, and the Giants are without their starting QB.",
 [S("The Giants lost starting QB Jaxson Dart to injury.",10,["stars"],["QB"],["Jaxson Dart"]),
  S("Seattle, the reigning Super Bowl champion, is in a three-way tie for the last wild-card spot.",10,["race"],[],["Sam Darnold","Jaxon Smith-Njigba"]),
  S("Sam Darnold has been dealing with health and performance issues.",5,[],["QB"],["Sam Darnold"])],
 ["Who plays QB for the Giants, and can they hang around?","Seattle's run game after 36 points against Dallas.","Rams and Packers fans: this result moves your wild-card math."])
add("lar-sf","LAR","SF","2026-12-13T16:25:00-05:00","FOX","SF",3.5,46.5,82,0,
 "The 49ers (11-1) can clinch the NFC West with a win. The Rams (7-5) are tied for the last wild card and need this badly.",
 "The game of the week: San Francisco can clinch the division, and the Rams' season is on the line.",
 [S("Brock Purdy returned from his ankle injury and threw four touchdowns against the Giants.",12,["stars"],["QB"],["Brock Purdy"]),
  S("A Rams loss leaves them a game out of the playoffs with four weeks left.",12,["race"],[],["Matthew Stafford"]),
  S("NFC West rivalry. San Francisco beat the Rams in Week 1 in Melbourne, Australia.",8,["history"],[],[]),
  S("Three 49ers offensive players are listed as questionable.",4,[],[],[])],
 ["Purdy's ankle. Is he moving like himself?","Stafford without his top receivers in a must-win game.","The 49ers clinch the division with a win."])
add("buf-gb","BUF","GB","2026-12-13T20:20:00-05:00","NBC / Peacock","BUF",2.5,49.5,72,0,
 "The Bills (10-2) hold the AFC's No. 1 seed. The Packers (7-5) hold the NFC's last wild-card spot in a three-way tie.",
 "The AFC's top seed at Lambeau in December, at the start of Buffalo's toughest stretch.",
 [S("Buffalo's next three are at Green Bay, Chicago, then at Denver on Christmas. The No. 1 seed gets decided here.",12,["race"],[],["Josh Allen","James Cook"]),
  S("The Bills are coming off a stunning loss to backup QB Tommy DeVito and the Patriots.",8,["drama"],[],[]),
  S("Green Bay ranks 8th in turnover differential; Buffalo ranks 23rd.",6,[],["Defense"],["Jordan Love"])],
 ["Josh Allen's turnovers. They've been Buffalo's problem.","Lambeau in December. Weather can flip this one.","Packers fans: this is a must-win to stay in the wild-card spot."])
add("pit-jax","PIT","JAX","2026-12-14T20:15:00-05:00","ESPN","JAX",6.5,41.5,72,0,
 "Both teams are 8-4 and lead their divisions. A Jaguars win moves them toward clinching the AFC South; a Steelers win keeps Pittsburgh ahead of Cincinnati.",
 "Two division leaders on Monday night, and Pittsburgh's quarterback situation is still a story.",
 [S("Mason Rudolph has won two straight starts since Aaron Rodgers left, including a walk-off win over Houston.",12,["drama"],["QB"],["Mason Rudolph","Aaron Rodgers","Mike McCarthy"]),
  S("Jacksonville has lost two of its last three after Trevor Lawrence's rough game in Chicago.",8,["race"],["QB"],["Trevor Lawrence"]),
  S("Jacksonville is 4-0 against the spread at home.",4,[],[],[])],
 ["Lawrence's bounce-back after a rough outing.","Rudolph on the road against a good team. Is this sustainable?","Bengals fans: a Steelers loss helps you in the AFC North."])
wk = {"week":"Week 14","n":14,"dates":"Dec 10 to Dec 14, 2026","updated":"Saturday, Dec 12, 2026","byes":["DAL","ARI"],"status":"scored","teams":teams,"games":G}
json.dump(wk,open('/home/claude/whywatch/data/week-14.json','w'),indent=1)
print(len(G),"games")
