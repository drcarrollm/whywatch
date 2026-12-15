import json, copy
W14=json.load(open('data/week-14.json'))
fin={"w14-chi-mia":"Bears won","w14-den-nyj":"Broncos won","w14-atl-cle":"Browns won","w14-tb-bal":"Buccaneers won","w14-ind-phi":"Colts won",
 "w14-ten-det":"Lions won","w14-no-car":"Panthers won","w14-hou-was":"Commanders won","w14-kc-cin":"Bengals 30, Chiefs 20","w14-lac-lv":"Chargers won",
 "w14-nyg-sea":"Seahawks won","w14-lar-sf":"49ers won","w14-buf-gb":"Bills won","w14-pit-jax":"Jaguars 27, Steelers 9"}
for g in W14["games"]:
    if g["id"] in fin: g["final"]=fin[g["id"]]
json.dump(W14,open('data/week-14.json','w'),indent=1)
teams=copy.deepcopy(W14['teams'])
rec={"BUF":(11,2,0),"NE":(7,6,0),"NYJ":(4,9,0),"MIA":(1,12,0),"CIN":(9,4,0),"PIT":(8,5,0),"CLE":(8,5,0),"BAL":(4,9,0),
"JAX":(9,4,0),"HOU":(5,8,0),"IND":(4,9,0),"TEN":(2,11,0),"DEN":(10,3,0),"KC":(9,4,0),"LV":(5,8,0),"LAC":(2,11,0),
"NYG":(7,5,1),"WAS":(6,6,1),"DAL":(5,8,0),"PHI":(4,9,0),"CHI":(11,2,0),"DET":(10,3,0),"MIN":(10,3,0),"GB":(7,6,0),
"CAR":(7,6,0),"TB":(5,8,0),"ATL":(3,10,0),"NO":(3,10,0),"SF":(12,1,0),"LAR":(7,6,0),"SEA":(8,5,0),"ARI":(4,9,0)}
for k,(w,l,t) in rec.items(): teams[k].update(w=w,l=l,t=t)
S=lambda t,pts,tags=(),pos=(),players=():{"t":t,"pts":pts,"tags":list(tags),"pos":list(pos),"players":list(players)}
P=lambda name,team,pos,note:{"name":name,"team":team,"pos":pos,"note":note}
I=lambda name,team,status,note="":{"name":name,"team":team,"status":status,"note":note}
C=lambda name,team,note:{"name":name,"team":team,"note":note}
R=lambda title,source,url:{"title":title,"source":source,"url":url}
G=[]
def add(id,away,home,ko,tv,fav,line,total,stakes,draft,why,head,three,stories,watch,players=(),injuries=(),coaches=(),matchups=(),fantasy=(),reading=(),film=False,qAdj=0):
    G.append(dict(id="w15-"+id,away=away,home=home,kickoff=ko,tv=tv,fav=fav,line=line,total=total,qAdj=qAdj,stakes=stakes,draft=draft,
      stakesWhy=why,headline=head,three=list(three),stories=list(stories),watch=list(watch),players=list(players),injuries=list(injuries),
      coaches=list(coaches),matchups=list(matchups),fantasy=list(fantasy),reading=list(reading),film=film))
SUN="2026-12-20T13:00:00-05:00"
STAND=R("NFL playoff picture and standings after Week 14","Bleacher Report","https://bleacherreport.com/articles/25544869-nfl-playoff-bracket-picture-2026-27-and-afc-nfc-standings-after-week-14-early-slate")
ODDS=R("Week 15 opening lines and early line moves","Covers","https://www.covers.com/nfl/week-15-odds-opening-lines-2026")
PICKS=R("Week 15 NFL odds, picks and predictions","CBS Sports","https://www.cbssports.com/betting/news/nfl-odds-picks-predictions-week-15-2026/")
add("sf-lac","SF","LAC","2026-12-17T20:15:00-05:00","Prime Video","SF",12,48,55,60,
 "The 49ers (12-1) are the NFC's top seed with Chicago (11-2) a game back for the only bye. The Chargers (2-11) are playing for draft position.",
 "The NFL's best record against one of its worst. The reason to watch is San Francisco's offense, which leads the league in yards per play.",
 ["San Francisco is 12-1 and trying to hold off Chicago for the NFC's only first-round bye.","Jim Harbaugh coaches against the team he used to lead, in a lost season for the 2-11 Chargers.","Expected to be lopsided: the 49ers are favored by about 12."],
 [S("The 49ers average 7.35 yards per play, the best mark in the NFL this season.",10,["stars"],["QB"],["Brock Purdy","Christian McCaffrey","Mike Evans"]),
  S("Jim Harbaugh, the former 49ers coach, faces his old team with a 2-11 Chargers squad that made a change at offensive coordinator.",9,["drama","history"],["Coach"],["Jim Harbaugh","Justin Herbert"]),
  S("San Francisco needs to keep winning to hold off Chicago for the NFC's only bye.",8,["race"],[],[]),
  S("The Chargers are in the race for a top-three pick.",6,["draft"],[],[])],
 ["How fast the 49ers' offense gets going. If it's 21-0 early, you can turn it off.","Whether the Chargers can score late: they haven't scored a fourth-quarter touchdown all season.","Harbaugh's sideline against his old team."],
 players=[P("Brock Purdy","SF","QB","Runs the league's most efficient offense"),P("Christian McCaffrey","SF","RB","The 49ers' engine"),P("Mike Evans","SF","WR","Veteran receiver now in San Francisco"),P("Justin Herbert","LAC","QB","Stuck in a 2-11 season"),P("Ladd McConkey","LAC","WR","Dealing with a foot injury")],
 injuries=[I("Ladd McConkey","LAC","Foot, missed Thursday practice","Seen leaving the locker room with a limp")],
 coaches=[C("Kyle Shanahan","SF","His offense leads the NFL in yards per play and is the best in the red zone."),C("Jim Harbaugh","LAC","Former 49ers coach. Says he wants to re-establish a 'winning culture' in the final month after an offensive coordinator change.")],
 matchups=["49ers red-zone offense (best passer rating in the league inside the 20) vs. a Chargers defense that has been worn down by a losing season.","Chargers fourth-quarter offense: zero touchdowns in the fourth quarter all season, the fewest in the NFL."],
 fantasy=["Start your 49ers: the offense averages a league-best 7.35 yards per play.","Ladd McConkey's foot injury makes him a risky start."],
 reading=[ODDS],film=True)
add("sea-phi","SEA","PHI","2026-12-19T17:00:00-05:00","FOX","SEA",10,38.5,68,30,
 "The Seahawks (8-5) are in the NFC wild-card race, a game ahead of the Rams and Packers. The Eagles (4-9) are out of it.",
 "The defending champs on the road on a Saturday, against an Eagles offense that's the worst in the league by yards per play.",
 ["Seattle (8-5) is fighting for a wild-card spot with the Rams and Packers right behind.","The Eagles' offense is the worst in the NFL by yards per play.","A Saturday afternoon game, so it doesn't compete with the Sunday slate."],
 [S("Seattle is in a tight wild-card race with the Rams and Packers, both 7-6.",10,["race"],[],["Sam Darnold","Jaxon Smith-Njigba"]),
  S("Philadelphia's offense averages 4.54 yards per play, the worst in the league, and has the fewest yards after the catch.",6,["drama"],["QB"],["Joe Milton"]),
  S("The line moved from Seattle by 7 to Seattle by about 10 this week.",4,[],[],[])],
 ["Whether Seattle takes care of business against a bad team. Slip-ups here cost playoff spots.","The Eagles' quarterback situation and whether anything works on offense.","Seattle on third and short: it leads the league in yards after the catch on those plays."],
 players=[P("Sam Darnold","SEA","QB","Starting quarterback for the defending champs"),P("Jaxon Smith-Njigba","SEA","WR","Seattle's top target"),P("Joe Milton","PHI","QB","Listed as the Eagles' starter")],
 coaches=[],
 matchups=["Seattle's short-yardage offense (most yards after the catch on third and fourth and short) vs. an Eagles defense on the field a lot because its offense can't move the ball."],
 fantasy=["Seattle's skill players are strong plays against a struggling team.","Avoid Eagles passing-game players."],
 reading=[R("How to watch Seahawks at Eagles","Seahawks.com","https://www.seahawks.com/game-day/2026/reg-week15/seahawks-at-eagles/how-to-watch"),ODDS],film=True)
add("chi-buf","CHI","BUF","2026-12-19T20:20:00-05:00","CBS","BUF",2.5,54,78,0,
 "Both teams are 11-2. Buffalo holds the AFC's top seed; Chicago is a game behind San Francisco for the NFC's. Interconference, so this is about the race for each conference's only bye.",
 "Two 11-2 teams on a Saturday night in Buffalo in December. The highest projected scoring game of the week, and a possible Super Bowl preview.",
 ["Both teams are 11-2 and chasing the only first-round bye in their conference.","It's the highest projected scoring game of the week, about 54 points.","Buffalo in December at night: weather could be part of the story."],
 [S("A possible Super Bowl preview: two 11-2 teams, each fighting for its conference's top seed.",14,["race","stars"],[],["Josh Allen","Caleb Williams"]),
  S("Bears coach Ben Johnson has become one of the league's most talked-about offensive minds.",8,["stars"],["Coach"],["Ben Johnson"]),
  S("Goal-line matchup: Buffalo leads the NFL with 18 goal-to-go rushing touchdowns, while Chicago has the league's worst passer rating in goal-to-go situations.",8,["points"],["RB","QB"],["James Cook"]),
  S("Buffalo is the second stop of a brutal three-game stretch: Green Bay, Chicago, then Denver on Christmas.",6,["race"],[],[])],
 ["Inside the 10-yard line: Buffalo runs it in, Chicago has struggled to throw it in.","Josh Allen vs. Caleb Williams: which young star makes the big play late.","The weather at kickoff in Orchard Park."],
 players=[P("Josh Allen","BUF","QB","Leads the AFC's top seed"),P("James Cook","BUF","RB","Key to Buffalo's league-best goal-line rushing"),P("Caleb Williams","CHI","QB","Leads the NFC's No. 2 seed"),P("Rome Odunze","CHI","WR","Chicago's top receiver")],
 coaches=[C("Ben Johnson","CHI","FOX profiled him as one of the NFL's sharpest offensive minds. Expect creative play calls on early downs.")],
 matchups=["Bills goal-to-go run game (18 rushing TDs, most in the NFL) vs. the Bears' red-zone defense.","Bears goal-to-go passing (lowest passer rating in the NFL) vs. Buffalo's defense near the end zone."],
 fantasy=["Bills running backs get a boost near the goal line.","High total (about 54): start both quarterbacks with confidence."],
 reading=[R("How to watch Bears vs. Bills","American TV","https://www.americantv.com/how-to-watch-bears-vs-bills-on-directv.php"),R("Week 15 opening lines","Covers","https://www.covers.com/nfl/week-15-odds-opening-lines-2026")],film=True)
add("cin-car","CIN","CAR",SUN,"CBS","CIN",3,51.5,70,0,
 "The Bengals (9-4) lead the AFC North after beating Kansas City. The Panthers (7-6) lead the NFC South by two games.",
 "Two division leaders, and Cincinnati riding a big win over the Chiefs. One of the higher-scoring projections of the week.",
 ["The Bengals lead the AFC North after beating Kansas City 30-20.","Carolina leads the NFC South and needs wins to hold off Tampa Bay.","Projected around 51 points."],
 [S("Cincinnati is coming off a 30-20 win over Kansas City in which it picked off Patrick Mahomes twice.",8,["race"],[],["Joe Burrow","Ja'Marr Chase","Chase Brown"]),
  S("Joe Burrow didn't throw a touchdown against KC; the Bengals won with defense and the run game.",6,["stars"],["QB"],["Joe Burrow"]),
  S("Carolina holds a two-game lead in the NFC South with four weeks left.",7,["race"],[],[])],
 ["Whether Burrow's passing game wakes up.","Carolina's ability to hang with a better team at home.","Steelers and Browns fans: a Bengals loss tightens the AFC North."],
 players=[P("Joe Burrow","CIN","QB",""),P("Ja'Marr Chase","CIN","WR",""),P("Chase Brown","CIN","RB","Scored against the Chiefs")],
 fantasy=["Chase Brown is a solid start after a touchdown vs. KC."],
 reading=[R("Bengals beat Chiefs: playoff picture after Week 14","Bleacher Report",STAND["url"])])
add("mia-gb","MIA","GB",SUN,"CBS","GB",14,43.5,60,75,
 "The Packers (7-6) are a game out of a wild-card spot after losing to Buffalo. The Dolphins (1-12) have the league's worst record.",
 "Green Bay must win, and Miami is playing for the No. 1 pick. Expect a blowout.",
 ["Green Bay (7-6) is a game out of the playoffs and needs this one.","Miami (1-12) is in line for the No. 1 pick.","The Packers are favored by about 14."],
 [S("Green Bay lost to Buffalo on Sunday night and is a game behind Seattle for a wild-card spot.",9,["race"],[],["Jordan Love"]),
  S("Miami has the worst record in the league, which puts it in line for the No. 1 pick.",8,["draft"],[],[])],
 ["Whether Green Bay plays with urgency.","Miami's young players auditioning for 2027.","Lambeau in late December: watch the weather."],
 players=[P("Jordan Love","GB","QB",""),P("Tucker Kraft","GB","TE","")],
 reading=[STAND])
add("jax-hou","JAX","HOU",SUN,"CBS","JAX",1.5,47.5,75,0,
 "The Jaguars (9-4) can clinch the AFC South with a win. The Texans (5-8) are close to elimination.",
 "Jacksonville can clinch its division, but Trevor Lawrence entered the concussion protocol after Monday night's win.",
 ["A Jaguars win clinches the AFC South and a playoff spot.","Trevor Lawrence is in the concussion protocol, so check who starts at QB.","Houston (5-8) is playing to stay alive."],
 [S("Trevor Lawrence entered the concussion protocol after the 27-9 win over Pittsburgh; his status is the story of the week.",13,["stars","drama"],["QB"],["Trevor Lawrence"]),
  S("Jacksonville can clinch the AFC South and a playoff berth with a win.",12,["race"],[],[]),
  S("J.K. Dobbins scored in his Jaguars debut and Bhayshul Tuten returned from a two-game absence.",6,[],["RB"],["J.K. Dobbins","Bhayshul Tuten"]),
  S("Jacksonville's defense held Pittsburgh to three field goals and stopped three fourth-down tries.",5,[],["Defense"],["Travis Hunter"])],
 ["Who starts at quarterback for Jacksonville.","The Jaguars' run game with Dobbins and Tuten.","Houston's pride: a spoiler win keeps the division open."],
 players=[P("Trevor Lawrence","JAX","QB","In concussion protocol"),P("J.K. Dobbins","JAX","RB","Scored in his Jaguars debut"),P("Bhayshul Tuten","JAX","RB","Back from a two-game absence"),P("Travis Hunter","JAX","CB/WR","Stood out on Monday night"),P("C.J. Stroud","HOU","QB",""),P("Nico Collins","HOU","WR","")],
 injuries=[I("Trevor Lawrence","JAX","Concussion protocol","Entered after Monday's win over Pittsburgh")],
 coaches=[],
 matchups=["Jacksonville's defense (three fourth-down stops Monday) vs. a Houston offense that needs to take risks."],
 fantasy=["Downgrade Jaguars passing-game players until Lawrence clears the protocol.","Dobbins and Tuten split work; Dobbins scored in his debut."],
 reading=[R("Jags dominate Steelers, move to brink of AFC South title","ESPN","https://espn.com/nfl/story/_/id/50771972/2026-nfl-week-14-pittsburgh-steelers-jacksonville-jaguars"),R("Jaguars cruise past Steelers: box score and top players","Bleacher Report","https://bleacherreport.com/articles/25545408-jaguars-cruise-past-steelers-box-score-stats-highlights-lawrence-rudolph-top-players")],film=True,qAdj=4)
add("cle-nyg","CLE","NYG",SUN,"CBS","NYG",3,37.5,70,0,
 "The Browns (8-5) hold an AFC wild-card spot. The Giants (7-5-1) lead the NFC East.",
 "Shedeur Sanders keeps rolling for a Browns team in the playoff picture, against a Giants team trying to hold its division lead.",
 ["Cleveland (8-5) is in a wild-card spot behind QB Shedeur Sanders.","The Giants lead the NFC East but are banged up at quarterback.","Low projected total: expect defense."],
 [S("Shedeur Sanders has led Cleveland to wins over Cincinnati and Atlanta since taking over.",12,["stars","rookies","drama"],["QB"],["Shedeur Sanders"]),
  S("The Giants lead the NFC East by a game over Washington.",8,["race"],[],[]),
  S("New coach Todd Monken has the Browns in the playoff picture.",5,["drama"],["Coach"],["Todd Monken"])],
 ["Sanders on the road in a cold-weather game.","The Giants' quarterback situation.","Defense: the total is one of the lowest of the week."],
 players=[P("Shedeur Sanders","CLE","QB","Won his first two starts of the season"),P("Myles Garrett","CLE","DE",""),P("Denzel Ward","CLE","CB","Four interceptions this season")],
 coaches=[C("Todd Monken","CLE","Browns head coach; praised his team's consistent week-to-week approach after the win over Cincinnati.")],
 reading=[R("Everything Shedeur Sanders said after win vs. Falcons","Bleacher Report","https://bleacherreport.com/articles/25544950-everything-shedeur-sanders-said-after-making-browns-history-win-vs-stefanski-falcons"),])
add("ind-ten","IND","TEN",SUN,"CBS","TEN",1.5,46.5,10,70,
 "Both teams are out of the race. The Titans (2-11) are in line for a top pick; the Colts are 4-9.",
 "Nothing at stake in the standings, but the Titans' rookie Carnell Tate is chasing Rookie of the Year.",
 ["Both teams are out of the playoff race.","Carnell Tate is in the Offensive Rookie of the Year race.","The loser helps its draft position."],
 [S("Titans rookie receiver Carnell Tate is in the Offensive Rookie of the Year race.",10,["rookies"],["WR"],["Carnell Tate","Cam Ward"]),
  S("Tennessee is in the race for a top-three pick.",7,["draft"],[],[])],
 ["Tate's targets and big plays.","Cam Ward's development in a low-pressure game.","Draft order: the loser moves up."],
 players=[P("Carnell Tate","TEN","WR","Rookie of the Year candidate"),P("Cam Ward","TEN","QB","Second-year starter")],
 reading=[STAND,PICKS])
add("bal-pit","BAL","PIT",SUN,"CBS","PIT",3,40.5,66,25,
 "The Steelers (8-5) fell a game behind Cincinnati in the AFC North with Monday's loss. The Ravens (4-9) are playing spoiler.",
 "An AFC North rivalry game, and Pittsburgh's quarterback situation is under a microscope after a 27-9 loss.",
 ["Pittsburgh lost 27-9 Monday night and is a game behind Cincinnati in the AFC North.","Mason Rudolph and Mike McCarthy are under fire after the offense failed to score a touchdown.","Steelers-Ravens: one of the league's nastiest rivalries."],
 [S("The Steelers failed to score a touchdown for the first time in Mason Rudolph's three starts, and fans are questioning Mike McCarthy's play-calling.",12,["drama"],["QB","Coach"],["Mason Rudolph","Mike McCarthy"]),
  S("Steelers vs. Ravens, one of the NFL's fiercest rivalries.",8,["history"],[],["Lamar Jackson"]),
  S("Pittsburgh needs a win to stay in the AFC North race and hold a wild-card spot.",9,["race"],[],[]),
  S("Jaylen Warren has disappeared from the Steelers' offense in recent weeks.",4,[],["RB"],["Jaylen Warren"])],
 ["Rudolph's first drive. A slow start will turn the home crowd fast.","Whether Baltimore plays spoiler in a lost season.","The AFC North race: Cincinnati plays at Carolina at the same time."],
 players=[P("Mason Rudolph","PIT","QB","No touchdowns in Monday's loss"),P("Jaylen Warren","PIT","RB","Quiet in recent games"),P("Lamar Jackson","BAL","QB","")],
 coaches=[C("Mike McCarthy","PIT","Steelers fans are questioning his play-calling after the 27-9 loss in Jacksonville.")],
 matchups=["Pittsburgh's offense vs. a Ravens defense that has been banged up all season."],
 fantasy=["Avoid Steelers pass catchers until the offense shows signs of life."],
 reading=[STAND,PICKS],film=True)
add("no-tb","NO","TB",SUN,"FOX","TB",6.5,44.5,38,45,
 "The Buccaneers (5-8) are two games behind Carolina in the NFC South. The Saints (3-10) are out of it.",
 "Tampa Bay's last real chance to stay in the NFC South race.",
 ["Tampa Bay (5-8) is two games behind Carolina in the NFC South.","The Saints (3-10) are out of the race.","Kellen Moore is on the hot seat in New Orleans."],
 [S("Tampa Bay still plays Carolina twice. Win out and the division is possible.",7,["race"],[],["Baker Mayfield"]),
  S("Kellen Moore is on the hot seat in New Orleans.",6,["drama"],["Coach"],["Kellen Moore"])],
 ["Whether Tampa can keep its slim hopes alive.","Saints playing for their coach's job.","Draft order for New Orleans."],
 reading=[STAND])
add("atl-was","ATL","WAS",SUN,"FOX","WAS",5.5,40.5,25,45,
 "The Commanders (6-6-1) are on the edge of the NFC wild-card race. The Falcons (3-10) are eliminated.",
 "Washington needs a win to stay on the edge of the wild-card race.",
 ["Washington (6-6-1) is hanging on at the edge of the wild-card race.","Atlanta has been eliminated.","Not much else on the line."],
 [S("Washington is clinging to wild-card hopes after beating Houston.",6,["race"],[],["Jayden Daniels"]),
  S("Atlanta has been mathematically eliminated.",3,["draft"],[],[])],
 ["Washington's QB health.","Whether the Falcons play spoiler.","Draft order."],
 reading=[STAND])
add("nyj-ari","NYJ","ARI","2026-12-20T16:05:00-05:00","CBS","NYJ",3,45.5,5,45,
 "Both teams are out of the race. The Jets are 4-9 and the Cardinals 4-9.",
 "Two 4-9 teams. Skip unless you're a fan of either.",
 ["Both teams are out of the playoff race.","The loser helps its draft position.","Easy to skip."],
 [S("A draft-order game between two 4-9 teams.",6,["draft"],[],[])],
 ["Young players getting snaps.","Draft order.","Not much else."],
 reading=[STAND])
add("den-lv","DEN","LV","2026-12-20T16:25:00-05:00","CBS","DEN",4.5,44.5,62,0,
 "The Broncos (10-3) lead the AFC West by a game over Kansas City (9-4). The Raiders (5-8) are out of it.",
 "Denver needs to keep its one-game lead in the AFC West, on the road against a division rival.",
 ["Denver (10-3) leads Kansas City by one game in the AFC West.","Division road games are tricky, even against a 5-8 team.","Buffalo comes to Denver on Christmas next week."],
 [S("Denver leads the AFC West by a game with Kansas City chasing.",9,["race"],[],["Bo Nix"]),
  S("A division rivalry game in Las Vegas.",6,["history"],[],[])],
 ["Whether Denver avoids a letdown before hosting Buffalo on Christmas.","The AFC West race: KC plays Monday night.","Raiders playing spoiler at home."],
 reading=[STAND,ODDS])
add("dal-lar","DAL","LAR","2026-12-20T16:25:00-05:00","FOX","LAR",6,51.5,64,15,
 "The Rams (7-6) are a game behind Seattle for a wild-card spot after losing to San Francisco. The Cowboys (5-8) are nearly out.",
 "The Rams need it, and the Cowboys' defense has been leaking points. One of the higher projected totals of the week.",
 ["The Rams (7-6) are a game out of the playoffs after losing to the 49ers.","Dallas (5-8) is nearly eliminated.","Projected around 51 points."],
 [S("The Rams lost to the 49ers and are a game behind Seattle for the last wild-card spot.",10,["race"],[],["Matthew Stafford"]),
  S("Brian Schottenheimer's Cowboys have had defensive lapses all season.",6,["drama"],["Coach","Defense"],["Brian Schottenheimer","Dak Prescott"])],
 ["Stafford against a struggling Dallas defense.","Dak Prescott in a game that could end the Cowboys' season.","Points: one of the week's higher totals."],
 reading=[STAND])
add("det-min","DET","MIN","2026-12-20T20:20:00-05:00","NBC / Peacock","MIN",3,46,88,0,
 "Both teams are 10-3, a game behind Chicago (11-2) in the NFC North. The loser falls two games back with three to play.",
 "The game of the week: two 10-3 division rivals on Sunday night, with the NFC North on the line and Jahmyr Gibbs's ankle a question.",
 ["Both teams are 10-3 and a game behind Chicago in the NFC North.","Jahmyr Gibbs missed Week 14 with an ankle sprain; check if he plays.","The line flipped from Detroit favored to Minnesota favored this week."],
 [S("Two 10-3 rivals, both chasing Chicago in the NFC North. The loser is almost certainly a wild card.",14,["race"],[],["Justin Jefferson"]),
  S("Jahmyr Gibbs sat out Week 14 with an ankle sprain; Detroit is optimistic he'll return.",10,["stars"],["RB"],["Jahmyr Gibbs"]),
  S("The betting line flipped from Lions by 1.5 to Vikings by 3.5, one of the biggest moves of the week.",5,[],[],[]),
  S("The Vikings debut their new 'Rivalries' uniforms for this game.",3,["history"],[],[])],
 ["Gibbs's status and how much he plays.","Justin Jefferson against Detroit's secondary.","The NFC North race: Chicago plays in Buffalo on Saturday, so both teams will know the stakes."],
 players=[P("Jahmyr Gibbs","DET","RB","Ankle sprain, missed Week 14"),P("Amon-Ra St. Brown","DET","WR",""),P("Jared Goff","DET","QB",""),P("Justin Jefferson","MIN","WR","Minnesota's star receiver")],
 injuries=[I("Jahmyr Gibbs","DET","Ankle sprain, missed Week 14","Practice participation this week decides it")],
 matchups=["Lions run game (with or without Gibbs) vs. a Vikings defense that has carried Minnesota to 10 wins.","Justin Jefferson vs. Detroit's cornerbacks."],
 fantasy=["If Gibbs is out again, Detroit's backup running back becomes a must-start.","Jefferson is a must-start in a likely close game."],
 reading=[R("Week 15 opening lines and the Jahmyr Gibbs injury note","Covers","https://www.covers.com/nfl/week-15-odds-opening-lines-2026"),R("Vikings unveil Rivalries uniforms for the Lions game","Vikings.com","https://www.vikings.com/news/2026-game-themes-us-bank-stadium"),ODDS],film=True)
add("ne-kc","NE","KC","2026-12-21T20:15:00-05:00","ESPN / ABC","KC",10.5,39,72,0,
 "The Chiefs (9-4) are a game behind Denver in the AFC West. The Patriots (7-6) are hanging onto the last AFC wild-card spot.",
 "A must-win for both, but New England may be down to its third-string quarterback.",
 ["New England (7-6) is clinging to the last AFC wild-card spot.","Drake Maye is out with a fractured fibula, and backup Tommy DeVito has a rib injury.","Kansas City (9-4) needs it to keep pace with Denver."],
 [S("Drake Maye is out with a fractured right fibula, and backup Tommy DeVito hurt his ribs against Minnesota. Rookie Behren Morton could start.",14,["drama"],["QB"],["Drake Maye","Tommy DeVito","Behren Morton"]),
  S("Kansas City lost 30-20 at Cincinnati and is a game behind Denver in the AFC West.",9,["race"],[],["Patrick Mahomes","Travis Kelce"]),
  S("Travis Kelce had seven catches for 100 yards and a touchdown against Cincinnati, and Mahomes has talked about savoring what could be their last games together.",8,["stars","history"],["TE"],["Travis Kelce"]),
  S("The line jumped from Chiefs by 2.5 to Chiefs by 10.5 because of New England's quarterback injuries.",5,[],[],[])],
 ["Who starts at quarterback for New England.","Mahomes and Kelce in a must-win prime-time game.","Patriots defense: can it keep the game close enough for an upset?"],
 players=[P("Patrick Mahomes","KC","QB","Threw two TDs and two INTs at Cincinnati"),P("Travis Kelce","KC","TE","7 catches, 100 yards, TD last week"),P("Tommy DeVito","NE","QB","Rib injury, status in doubt"),P("Behren Morton","NE","QB","Seventh-round rookie, next in line")],
 injuries=[I("Drake Maye","NE","Out, fractured right fibula","Hurt Nov. 15 in Germany"),I("Tommy DeVito","NE","Rib injury, status in doubt","Took eight hits against Minnesota")],
 coaches=[C("Mike Vrabel","NE","Has publicly backed DeVito's toughness and competitiveness.")],
 matchups=["Chiefs pass rush vs. a Patriots offensive line protecting a backup or third-string QB.","Kelce vs. New England's linebackers."],
 fantasy=["Avoid New England passing-game players.","Kelce is back to being a weekly start."],
 reading=[R("Patriots QB Tommy DeVito suffered painful injury vs. Vikings","Boston 25 News","https://www.boston25news.com/news/local/patriots-quarterback-tommy-devito-suffered-painful-injury-during-vikings-game-nfl-insiders-say/MKJ3XJGQHBDMXFVQI4JMLKMPEM/"),R("Tommy DeVito suffered rib injury; status in doubt for Week 15","NFL.com","https://nfl.com/news/tommy-devito-rib-injury-patriots-chiefs-availability"),R("DeVito's status in question for Patriots' game in Kansas City","NBC Sports Boston","https://nbcsportsboston.com/nfl/new-england-patriots/tommy-devito-rib-injury-status-questionable-vs-chiefs/819672/"),R("The Patriots' path to the playoffs just narrowed","Sports Illustrated","https://www.si.com/nfl/patriots-path-to-playoffs-narrowed-with-tommy-devito-news"),ODDS],film=True,qAdj=5)
wk={"week":"Week 15","n":15,"dates":"Dec 17 to Dec 21, 2026","updated":"Tuesday, Dec 15, 2026","byes":[],"status":"scored","teams":teams,"games":G}
json.dump(wk,open('data/week-15.json','w'),indent=1)
idx=json.load(open('data/weeks.json'))
for w in idx['weeks']:
    if w['n']==15: w['status']='scored'
json.dump(idx,open('data/weeks.json','w'),indent=1)
json.dump(wk,open('games.json','w'),indent=1)
print(len(G),"games; film:",sum(g['film'] for g in G))
