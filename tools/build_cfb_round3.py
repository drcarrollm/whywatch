"""College round 3 (holiday bowls) upgraded to scored, Tuesday Dec 22, 2026. Also adds round-2 finals.
Reads research notes from a JSON path given as argv[1] (game-by-game facts and links gathered by web search)."""
import json, sys
UPD="Tuesday, Dec 22, 2026, 5:10 PM"
RS=json.load(open(sys.argv[1]))
CODE={"Virginia":"VIRGINIA","Northwestern":"NORTHWESTE","James Madison":"JAMESMADIS","Pitt":"PITT","Illinois":"ILLINOIS","North Carolina":"NORTHCAROL",
 "Marshall":"MARSHALL","Central Michigan":"CENTRALMIC","Minnesota":"MINNESOTA","UCF":"UCF","Army":"ARMY","Virginia Tech":"VIRGINIATE","Duke":"DUKE",
 "Arizona":"ARIZONA","East Carolina":"EASTCAROLI","South Carolina":"SOUTHCAROL","Oklahoma State":"OKLAHOMAST","Clemson":"CLEMSON","Houston":"HOUSTON","Oregon":"OREGON"}
# round 2 finals
r2=json.load(open('data/cfb/round-2.json'))
F={"c2-famousidah":"Texas State 65, Western Michigan 17","c2-puertorico":"Miami (Ohio) 28, Delaware 9"}
for g in r2['games']:
    if g['id'] in F: g['final']=F[g['id']]
r2['updated']=UPD
json.dump(r2,open('data/cfb/round-2.json','w'),indent=1)

S=lambda t,pts,tags=(),pos=(),players=():{"t":t,"pts":pts,"tags":list(tags),"pos":list(pos),"players":list(players)}
# Per-bowl writing: stakes, headline, three, stories, watch, film
W={
"Pinstripe Bowl":dict(stakes=14,film=False,
  head="Two 7-5 teams in Yankee Stadium. Virginia is chasing a program record; Northwestern is on its backup quarterback and a first-time play-caller.",
  three=["Virginia and Northwestern, both 7-5, meet for the first time, at Yankee Stadium.","Northwestern starts backup QB Nicco Marchiol, and its play-caller is new after Chip Kelly left for Oregon.","Northwestern is expected to win by about 2 or 3 in a low-scoring game."],
  stories=[S("Virginia has won three straight, capped by a 37-13 rout of Virginia Tech, with four defensive touchdowns in that stretch. A win would set a program record for wins over two seasons.",5,["history"]),
   S("Northwestern quarterback Aidan Chiles hasn't played since Oct. 31; Nicco Marchiol starts. Offensive coordinator Chip Kelly left for Oregon, so QB coach Jerry Neuheisel calls plays for the first time.",5,["drama"],["QB","Coach"],["Nicco Marchiol"]),
   S("Both teams have only six giveaways all season, the fewest in FBS.",3,[])],
  watch=["Virginia's run game behind an offensive line with five All-ACC players.","Marchiol and a first-time play-caller.","Yankee Stadium in late December: watch the weather."]),
"Fenway Bowl":dict(stakes=14,film=False,
  head="Football at Fenway Park: high-scoring James Madison against a Pitt team so short-handed it hasn't named a quarterback.",
  three=["James Madison (9-3) averages 41 points a game.","Pitt (6-6) has lost seven players to the transfer portal and hasn't named a starting quarterback.","James Madison is expected to win by about 3 or 4."],
  stories=[S("Pitt started 5-0, then went 1-6 after quarterback Mason Heintschel tore his ACL. Coach Pat Narduzzi says 'anyone could start' between Holden Geriner and freshman Corey Dailey.",5,["drama"],["QB"],["Holden Geriner"]),
   S("Billy Napier's first James Madison team started 7-0 and scores 41.2 points a game; it beat Coastal Carolina 66-10 in its finale.",5,["stars"],["Coach"],["JC Evans"]),
   S("Pitt is missing seven transfer-portal entrants plus players preparing for the draft.",4,["drama"]),
   S("A football game at Fenway Park.",3,["history"])],
  watch=["Who plays quarterback for Pitt.","James Madison's offense against a reshuffled defense.","The novelty of football at Fenway."]),
"Duke's Mayo Bowl":dict(stakes=16,film=False,
  head="Bill Belichick's first college bowl game, against an Illinois team that may not know its quarterback until kickoff.",
  three=["Bill Belichick coaches his first college bowl game.","Illinois is missing its starting quarterback and its best receiver.","North Carolina is expected to win by about 6 or 7."],
  stories=[S("Bill Belichick's first bowl as a college coach. North Carolina has lost five straight bowls, and offensive coordinator Bobby Petrino just left to coach UTEP.",8,["stars","drama"],["Coach"],["Bill Belichick"]),
   S("Illinois' quarterback Katin Houser re-fractured his hand and the backup is transferring; Bret Bielema has hinted at 'guest quarterbacks.' Top receiver Collin Dixon (14 TDs) opted out.",6,["drama"],["QB"],["Dane Eisenmenger"]),
   S("North Carolina freshman Travis Burgess has thrown for 300-plus yards in each of his last two starts.",4,["stars"],["QB"],["Travis Burgess"]),
   S("And the winning coach gets a mayonnaise bath.",3,["history"])],
  watch=["Belichick on a college bowl sideline.","Who plays quarterback for Illinois.","The postgame mayo bath."]),
"68 Ventures Bowl":dict(stakes=10,film=False,
  head="Marshall's first bowl in three years against a Central Michigan team down to a quarterback with 17 career passes.",
  three=["Marshall (7-5) plays its first bowl since 2023.","Central Michigan (6-6) is likely starting Marcus Beamon, who has 17 career passes.","Marshall is expected to win by about 3 or 4."],
  stories=[S("Central Michigan's starting quarterback entered the transfer portal and its backup is hurt, so Marcus Beamon likely starts. The Chippewas are 6-0 when they run for 200 yards.",5,["drama"],["QB"],["Marcus Beamon"]),
   S("Marshall fired its offensive coordinator midseason; it's Tony Gibson's first bowl as head coach.",3,["drama"],["Coach"]),
   S("First meeting since 2002.",2,["history"])],
  watch=["Central Michigan's run game with an inexperienced quarterback.","Marshall QB Carlos Del Rio-Wilson's legs.","A good one to have on in the background."]),
"Cactus Bowl":dict(stakes=12,film=False,
  head="P.J. Fleck's perfect bowl record at Minnesota is on the line with a backup quarterback, against Scott Frost's UCF.",
  three=["P.J. Fleck has never lost a bowl game at Minnesota.","Minnesota's starting quarterback entered the transfer portal.","UCF is expected to win by about 3 or 4 in a low-scoring game."],
  stories=[S("P.J. Fleck is unbeaten in bowl games at Minnesota, but quarterback Drake Lindsey entered the portal and senior Max Shikenjanski likely starts. Fleck fired his offensive coordinator in November.",6,["drama","history"],["QB","Coach"]),
   S("Scott Frost's first bowl in his second stint at UCF. He and Fleck met four times when Frost coached Nebraska.",4,["history"],["Coach"]),
   S("Alonza Barnett III starts for UCF; receiver Josh Derry has 947 yards and 9 TDs.",3,["stars"],["QB","WR"],["Alonza Barnett III","Josh Derry"])],
  watch=["Minnesota's backup quarterback.","Josh Derry against Minnesota's secondary.","Whether Fleck's bowl streak survives."]),
"Military Bowl":dict(stakes=14,film=False,
  head="Army plays in Navy's stadium two weeks after beating Navy, against James Franklin's first Virginia Tech team.",
  three=["Army (7-5) plays in Annapolis, Navy's home, after beating Navy.","Virginia Tech (6-6) has lost four straight in James Franklin's first season.","Virginia Tech is expected to win by about 2 or 3."],
  stories=[S("Army quarterback Cale Hellums has 1,107 rushing yards and 20 rushing TDs running the triple option, which ate up 33 minutes a game.",5,["stars"],["QB"],["Cale Hellums"]),
   S("Virginia Tech has lost four straight and dismissed defensive coordinator Brent Pry, its former head coach; a safeties coach calls the defense.",5,["drama"],["Coach"],["James Franklin"]),
   S("Hokies tight end Luke Reynolds won the Mackey Award, and running back Jeffrey Overton Jr. is 65 yards from 1,000.",4,["stars"],["TE","RB"],["Luke Reynolds"])],
  watch=["Army's triple option against a reshuffled Hokies defense.","Whether Overton reaches 1,000 yards.","Army playing in Navy's stadium."]),
"Holiday Bowl":dict(stakes=20,film=False,
  head="No. 16 Arizona, which just missed the playoff, against Duke's Doak Walker contender Nate Sheppard.",
  three=["Arizona (9-3) just missed the playoff; all three losses came to playoff teams.","Duke running back Nate Sheppard has 1,508 yards and 21 TDs.","Arizona is expected to win by about 4 or 5."],
  stories=[S("Arizona just missed the 12-team playoff; its three losses all came to playoff teams. A win ties the school record of 33 wins over four seasons.",6,["race","history"]),
   S("Duke's Nate Sheppard (1,508 rushing yards, 21 TDs) is a Doak Walker Award frontrunner and says he'll play.",6,["stars"],["RB"],["Nate Sheppard"]),
   S("Noah Fifita (3,705 yards, 29 TDs) may be playing his final college game.",5,["stars"],["QB"],["Noah Fifita"]),
   S("Brent Brennan cites 'unfinished business' after losing last year's Holiday Bowl.",3,["drama"],["Coach"])],
  watch=["Sheppard against Arizona's red-zone defense, the best in FBS.","Fifita's possible farewell.","Late-afternoon kickoff in San Diego on The CW."]),
"Birmingham Bowl":dict(stakes=12,film=False,
  head="South Carolina without its star pass rusher, against an East Carolina team calling its own plays after losing both coordinators.",
  three=["South Carolina (6-6) lost its last three games.","Projected top-10 pick Dylan Stewart opted out; LaNorris Sellers says he'll play.","South Carolina is expected to win by about 14."],
  stories=[S("South Carolina pass rusher Dylan Stewart, a projected top-10 pick, opted out. Quarterback LaNorris Sellers will play and says he's returning in 2027.",5,["stars","drama"],["QB"],["LaNorris Sellers"]),
   S("East Carolina fired its offensive coordinator and lost its defensive coordinator to Georgia Tech; head coach Blake Harrell calls plays.",4,["drama"],["Coach"]),
   S("East Carolina has won its last two bowls against Power Four teams.",3,["history"])],
  watch=["Sellers' running.","East Carolina's play-calling with no coordinators.","Expected to be lopsided."]),
"Pop-Tarts Bowl":dict(stakes=20,film=True,
  head="Oklahoma State lost its record-setting quarterback to the draft, so a true freshman makes his first start against Dabo Swinney's Clemson.",
  three=["Oklahoma State QB Drew Mestemaker, who led FBS in passing, opted out for the NFL draft.","True freshman Broderick Vehrs makes his first start against Clemson.","Clemson is expected to win by about 2 or 3."],
  stories=[S("Drew Mestemaker (34 TDs, 327 yards a game) opted out, flipping the expected winner. True freshman Broderick Vehrs, who has thrown 16 passes, starts.",7,["drama"],["QB"],["Broderick Vehrs"]),
   S("First-year Oklahoma State coach Eric Morris says he modeled his offense on Dabo Swinney's title teams and calls this a 'statement' game.",5,["drama"],["Coach"]),
   S("Oklahoma State scores 41.8 points a game, fourth in FBS, and beat No. 6 Oregon in Week 2. Clemson allows 19.4.",5,["points"]),
   S("Clemson is missing two All-American-level defenders to opt-outs and two defensive linemen for the first half after a fight with South Carolina.",4,["drama"],["Defense"]),
   S("Clemson's 22nd straight postseason trip. The winner eats the edible mascot.",3,["history"])],
  watch=["Vehrs' first college start.","Running back Caleb Hawkins (1,339 yards) against Clemson's front.","Clemson's defensive line without two starters in the first half."]),
"Alamo Bowl":dict(stakes=26,film=True,
  head="The best non-playoff matchup of the week: No. 17 Oregon, with Chip Kelly back calling plays, against No. 18 Houston and a former Duck.",
  three=["No. 17 Oregon (8-4) plays No. 18 Houston (9-3) indoors in San Antonio.","Oregon starts Dylan Raiola, and new offensive coordinator Chip Kelly calls plays.","Oregon is expected to win by about 4 in the highest-scoring projection of these bowls."],
  stories=[S("Chip Kelly is back at Oregon as offensive coordinator. Dante Moore hasn't been cleared from a concussion, so Dylan Raiola (17 TDs, 2 INTs) starts.",7,["stars","drama"],["QB","Coach"],["Dylan Raiola"]),
   S("Oregon's stars are playing, not opting out, including edge Matayo Uiagalelei, one sack from the school career record.",6,["stars"],["Defense"],["Matayo Uiagalelei"]),
   S("Houston quarterback Conner Weigman (25 TDs) hopes to play through a shoulder injury; freshman Keisean Henderson started the last two games.",5,["drama"],["QB"],["Conner Weigman","Keisean Henderson"]),
   S("Former Duck Makhi Hughes (963 yards) leads Houston's run game against his old team, and his brother plays cornerback for Oregon.",4,["drama"],["RB"],["Makhi Hughes"]),
   S("Oregon has won all three previous meetings.",2,["history"])],
  watch=["Chip Kelly's play calls.","Uiagalelei chasing the sack record.","Who plays quarterback for Houston."]),
}
r3=json.load(open('data/cfb/round-3.json'))
teams=json.load(open('data/cfb/teams.json'))
for g in r3['games']:
    name=g['title']; d=RS['games'][name]; w=W[name]
    fav=CODE[d['fav']]
    g.update(kickoff=d['kickoff'],tv=d['tv'],fav=fav,line=float(d['line']),stakes=w['stakes'],headline=w['head'],three=w['three'],
             stories=w['stories']+[S("Bowl games often feature backups as players skip to prepare for the NFL draft or enter the transfer portal, so check who is actually playing.",3,["drama"])],
             watch=w['watch'],venue=d['venue'],film=w['film'])
    if d.get('total'): g['total']=float(d['total'])
    else: g.pop('total',None)
    g.pop('lineEst',None)
    ra,rh=d['records'][d['away']].split(' ')[0],d['records'][d['home']].split(' ')[0]
    g['stakesWhy']=f"A bowl game: {d['away']} ({ra}) vs. {d['home']} ({rh}). Nothing playoff-related is on the line; it's about finishing the season with a win."
    g['players']=[{"name":p['name'],"team":CODE.get(p['team'],p['team']),"pos":p['pos'],"note":p['note']} for p in d['players']]
    g['injuries']=[{"name":p['name'],"team":CODE.get(p['team'],p['team']),"status":p['status'],"note":p['note']} for p in d['injuries']]
    g['coaches']=[{"name":p['name'],"team":CODE.get(p['team'],p['team']),"note":p['note']} for p in d['coaches']]
    g['matchups']=d['matchups']; g['fantasy']=[]
    g['reading']=[{"title":r['title'],"source":r['source'],"url":r['url']} for r in d['reading']]
    for side in ('away','home'):
        k=CODE[d[side]]; rec=d['records'][d[side]].split(' ')[0].split('-')
        teams['teams'][k].update(w=int(rec[0]),l=int(rec[1]))
r3['status']='scored'; r3['updated']=UPD
json.dump(r3,open('data/cfb/round-3.json','w'),indent=1)
json.dump(teams,open('data/cfb/teams.json','w'),indent=1)
idx=json.load(open('data/cfb/rounds.json'))
for w in idx['weeks']:
    if w['n']==3: w['status']='scored'
json.dump(idx,open('data/cfb/rounds.json','w'),indent=1)
print("round 3:",len(r3['games']),"games, links:",sum(len(g['reading']) for g in r3['games']))
