import json, re
S=lambda t,pts,tags=(),pos=(),players=():{"t":t,"pts":pts,"tags":list(tags),"pos":list(pos),"players":list(players)}
TEAMS={}
def team(code,name,short=None,w=None,l=None,rank=None,conf=None,seed=None):
    TEAMS[code]={"name":name,"short":short or name,"w":w,"l":l,"t":0,"rank":rank,"conf":conf,"seed":seed}
# Playoff field (records from NCAA.com / TheLines, seeds from the CFP final bracket)
team("UGA","Georgia Bulldogs","Georgia",12,1,1,"SEC",1); team("UTAH","Utah Utes","Utah",13,0,2,"Big 12",2)
team("ND","Notre Dame Fighting Irish","Notre Dame",11,1,3,"Independent",3); team("WAKE","Wake Forest Demon Deacons","Wake Forest",12,1,4,"ACC",4)
team("TEX","Texas Longhorns","Texas",10,3,5,"SEC",5); team("TENN","Tennessee Volunteers","Tennessee",10,2,6,"SEC",6)
team("MIA","Miami Hurricanes","Miami",11,2,7,"ACC",7); team("BYU","BYU Cougars","BYU",10,2,8,"Big 12",8)
team("IU","Indiana Hoosiers","Indiana",11,2,9,"Big Ten",9); team("TTU","Texas Tech Red Raiders","Texas Tech",11,2,10,"Big 12",10)
team("IOWA","Iowa Hawkeyes","Iowa",10,2,11,"Big Ten",11); team("BSU","Boise State Broncos","Boise State",11,2,None,"Pac-12",12)
# Winner placeholders
team("W-IUBYU","Indiana or BYU","IU/BYU"); team("W-IOWATENN","Iowa or Tennessee","Iowa/Tenn"); team("W-BSUTEX","Boise State or Texas","BSU/Texas"); team("W-TTUMIA","Texas Tech or Miami","TTU/Miami")
team("W-SF1","Orange Bowl team","Semi 1 team"); team("W-SF1B","Orange Bowl team","Semi 1 team"); team("W-SF2","Sugar Bowl team","Semi 2 team"); team("W-SF2B","Sugar Bowl team","Semi 2 team")
team("W-ORANGE","Orange Bowl winner","Orange winner"); team("W-SUGAR","Sugar Bowl winner","Sugar winner")
def code(n): return re.sub(r'[^A-Z0-9]','',n.upper())[:10]
def bt(raw):
    m=re.match(r'\((\d+)\)\s*(.+)',raw.strip()); rank=int(m.group(1)) if m else None; name=m.group(2) if m else raw.strip()
    c=code(name)
    if c not in TEAMS: team(c,name,name,rank=rank)
    elif rank and not TEAMS[c]["rank"]: TEAMS[c]["rank"]=rank
    return c
G={1:[],2:[],3:[],4:[],5:[],6:[]}
def add(r,id,away,home,ko,tv,site,title,stakes,stories,head,why,watch,line=None,fav=None,total=None,neutral=True,lineEst=False,final=None):
    g=dict(id=f"c{r}-{id}",away=away,home=home,kickoff=ko,tv=tv,site=site,title=title,neutral=neutral,stakes=stakes,draft=0,stories=stories,headline=head,stakesWhy=why,watch=watch,qAdj=0)
    if line is not None: g.update(line=line,fav=fav)
    if total is not None: g["total"]=total
    if lineEst: g["lineEst"]=True
    if final: g["final"]=final
    G[r].append(g)
def str_(c):
    t=TEAMS[c]
    if t["w"] is not None: return (t["w"])/(t["w"]+t["l"])
    if t["rank"]: return 0.86-t["rank"]*0.006
    return 0.6
def bowl(r,name,a,h,date,time,tv,month=12,extra=(),why=None,head=None):
    A,H=bt(a),bt(h); hh,mm=time
    ko=f"{2026 if month==12 else 2027}-{month:02d}-{date:02d}T{hh:02d}:{mm:02d}:00-05:00"
    ra,rh=TEAMS[A]["rank"],TEAMS[H]["rank"]
    st=12+(10 if ra else 0)+(10 if rh else 0)+(8 if ra and rh else 0)
    stories=list(extra)
    if ra and rh: stories.append(S(f"Two ranked teams: No. {ra} {TEAMS[A]['short']} and No. {rh} {TEAMS[H]['short']}.",8,["stars"]))
    elif ra or rh:
        k=A if ra else H; stories.append(S(f"No. {TEAMS[k]['rank']} {TEAMS[k]['short']} closes its season.",5,["stars"]))
    stories.append(S("Bowl games often feature backups as players skip to prepare for the NFL draft or enter the transfer portal, so check who is actually playing.",3,["drama"]))
    d=(str_(H)-str_(A))*20; fav=H if d>=0 else A
    add(r,code(name)[:12].lower(),A,H,ko,tv,"",name,st,stories,head or (stories[0]["t"] if len(stories)>1 else f"{name}: a bowl game to have on in the background."),
        why or "A bowl game. Nothing playoff-related is on the line; it's about finishing the season with a win.",
        ["Who's actually playing. Opt-outs can change a bowl game completely.","Young players getting a head start on next season.","Coaches using the extra practices to try new things."],
        line=max(.5,round(abs(d)*2)/2),fav=fav,total=50,lineEst=True)
# Round 1: early bowls (Dec 12-16)
bowl(1,"Celebration Bowl","Prairie View A&M","SC State",12,(12,0),"ABC",extra=[S("The HBCU national championship game between the SWAC and MEAC champions.",10,["history"])],why="The HBCU national championship. For these two programs this is the biggest game of the year.")
bowl(1,"Salute to Veterans Bowl","Kennesaw State","Tulsa",15,(17,30),"ESPN")
bowl(1,"Frisco Football Classic","Buffalo","North Texas",15,(21,0),"ESPN")
bowl(1,"San Juan Bowl","South Alabama","Fresno State",16,(19,30),"CBSSN")
# Round 2: CFP first round + bowls Dec 18-24
add(2,"iu-byu","IU","BYU","2026-12-18T20:00:00-05:00","ABC/ESPN","LaVell Edwards Stadium, Provo, Utah","CFP First Round",86,
 [S("Defending national champion Indiana starts its title defense on the road.",12,["stars","history"],[],["Josh Hoover","Curt Cignetti"]),
  S("Indiana coach Curt Cignetti called the seeding 'corrupted and rigged' after the Big Ten champs were sent to Provo.",10,["drama"],["Coach"],["Curt Cignetti"]),
  S("BYU has won 14 straight night games at home.",8,["history"],[],[]),
  S("Close to a coin flip: Indiana is about a 1.5-point favorite.",6,["race"])],
 "The defending champion plays a road playoff game it thinks it shouldn't have to, at night in Provo.",
 "Win or go home. The winner plays No. 1 Georgia in the Peach Bowl quarterfinal on New Year's Day.",
 ["Indiana QB Josh Hoover against a BYU crowd that has turned night games into a fortress.","Indiana playing angry after the seeding fight.","A close game: the line is under two points."],line=1.5,fav="IU",total=42.5,neutral=False)
add(2,"iowa-tenn","IOWA","TENN","2026-12-19T12:00:00-05:00","ABC/ESPN","Neyland Stadium, Knoxville, Tenn.","CFP First Round",86,
 [S("Two elite defenses. Tennessee leads the country with 51 sacks, a program record.",10,["stars"],["Defense"],["Xavier Gilliam","Arion Carter","TJ Metcalf"]),
  S("The projected total of about 37 points is the lowest of the playoff, so every score matters.",6,[],[],[]),
  S("Big Ten vs. SEC in front of 100,000 at Neyland.",6,["history"],[],["DeSean Bishop"])],
 "A defensive slugfest at Neyland: Tennessee's record-setting pass rush against Iowa's stingy defense.",
 "Win or go home. The winner plays No. 3 Notre Dame in the Cotton Bowl quarterfinal on New Year's Day.",
 ["Tennessee's pass rush against Iowa's offensive line.","Field position and turnovers. One mistake could decide it.","Neyland Stadium in a home playoff game."],line=3.5,fav="TENN",total=36.5,neutral=False)
add(2,"bsu-tex","BSU","TEX","2026-12-19T15:30:00-05:00","TNT/TBS/truTV","Darrell K Royal Stadium, Austin, Texas","CFP First Round",80,
 [S("Texas is about a 21-point favorite, the biggest first-round line in the 12-team playoff era.",6,[],[],[]),
  S("Arch Manning leads Texas after a loss in the SEC title game.",10,["stars"],["QB"],["Arch Manning"]),
  S("Boise State brings a 1,500-yard rusher, Dylan Riley, and the underdog tradition of a program that has pulled big upsets before.",8,["history"],["RB"],["Dylan Riley"])],
 "Arch Manning and Texas are heavy favorites, but Boise State has made a habit of ruining big programs' plans.",
 "Win or go home. The winner plays No. 4 Wake Forest in the Rose Bowl quarterfinal on New Year's Day.",
 ["Whether Boise State can run the ball and keep it close into the second half.","Manning's decision-making after the SEC title loss.","Upset watch: the 12 seed has the longest odds of any team in the field."],line=21,fav="TEX",total=50.5,neutral=False)
add(2,"ttu-mia","TTU","MIA","2026-12-19T19:30:00-05:00","TNT/TBS/truTV","Hard Rock Stadium, Miami Gardens, Fla.","CFP First Round",88,
 [S("Miami QB Darian Mensah is a Heisman finalist.",12,["stars"],["QB"],["Darian Mensah"]),
  S("Texas Tech QB Tommy Castellanos faces Miami for the third time, each time with a different school.",8,["history"],["QB"],["Tommy Castellanos"]),
  S("Miami lost the ACC title game to Wake Forest 34-31 and gets a chance to bounce back at home.",6,["race"],[],[])],
 "A Heisman finalist at quarterback, a revenge-tour QB on the other side, and prime time in Miami.",
 "Win or go home. The winner plays No. 2 Utah in the Fiesta Bowl quarterfinal on Dec. 30.",
 ["Mensah's big-play passing.","Castellanos in his third shot at Miami.","Miami's response to losing the ACC title game."],line=6.5,fav="MIA",neutral=False)
bowl(2,"Boca Raton Bowl","UConn","Florida Atlantic",18,(11,0),"ESPN")
bowl(2,"Gasparilla Bowl","Cincinnati","(13) Alabama",18,(14,30),"ESPN",extra=[S("Alabama was one of the last two teams left out of the playoff.",10,["drama"])],head="Alabama, one of the last teams left out of the playoff, settles for the Gasparilla Bowl.")
bowl(2,"Myrtle Beach Bowl","Appalachian State","Middle Tennessee",21,(11,0),"ESPN")
bowl(2,"Famous Idaho Potato Bowl","Western Michigan","Texas State",21,(14,30),"ESPN")
bowl(2,"Puerto Rico Bowl","Delaware","Miami (Ohio)",22,(13,30),"ESPN",extra=[S("The first Puerto Rico Bowl.",4,["history"])])
bowl(2,"Cure Bowl","Toledo","Georgia Southern",22,(17,0),"ESPN")
bowl(2,"Independence Bowl","Arizona State","(22) Washington",22,(20,30),"ESPN")
bowl(2,"New Orleans Bowl","Louisiana","Jacksonville State",23,(14,0),"ESPN")
bowl(2,"Armed Forces Bowl","UTSA","Air Force",23,(17,30),"ESPN")
bowl(2,"Poinsettia Bowl","Stanford","Oregon State",23,(19,30),"The CW")
bowl(2,"Frisco Bowl","Liberty","New Mexico",23,(21,0),"ESPN")
bowl(2,"New Mexico Bowl","Wyoming","Tulane",24,(14,30),"ESPN")
bowl(2,"Hawai'i Bowl","San Diego State","UNLV",24,(19,0),"ESPN")
# Round 3: Dec 26-29
bowl(3,"Pinstripe Bowl","Virginia","Northwestern",26,(12,0),"ABC")
bowl(3,"Fenway Bowl","James Madison","Pitt",26,(14,0),"ESPN")
bowl(3,"Duke's Mayo Bowl","Illinois","North Carolina",26,(15,30),"ABC")
bowl(3,"68 Ventures Bowl","Marshall","Central Michigan",26,(17,30),"ESPN")
bowl(3,"Cactus Bowl","Minnesota","UCF",26,(19,30),"ABC")
bowl(3,"Military Bowl","Army","Virginia Tech",28,(14,0),"ESPN")
bowl(3,"Holiday Bowl","Duke","(16) Arizona",28,(17,0),"The CW")
bowl(3,"Birmingham Bowl","East Carolina","South Carolina",29,(14,0),"ESPN")
bowl(3,"Pop-Tarts Bowl","Oklahoma State","Clemson",29,(17,30),"ESPN")
bowl(3,"Alamo Bowl","(18) Houston","(17) Oregon",29,(21,0),"ESPN")
# Round 4: quarterfinals + New Year's
add(4,"fiesta","W-TTUMIA","UTAH","2026-12-30T19:30:00-05:00","TNT/truTV","State Farm Stadium, Glendale, Ariz.","CFP Quarterfinal: Fiesta Bowl",92,
 [S("Utah is the last unbeaten team in the country, led by Heisman finalist Devon Dampier.",14,["stars"],["QB"],["Devon Dampier"]),
  S("Utah's opponent is the winner of Texas Tech vs. Miami.",4,[],[],[])],
 "Unbeaten Utah and Heisman finalist Devon Dampier enter the playoff.","Win and you're in the semifinals. Utah is 13-0.",
 [],neutral=True)
add(4,"cotton","W-IOWATENN","ND","2027-01-01T12:00:00-05:00","TNT/truTV","AT&T Stadium, Arlington, Texas","CFP Quarterfinal: Cotton Bowl",90,
 [S("Notre Dame enters as the No. 3 seed after a long layoff, which can cut both ways.",8,["race"],[],[]),
  S("Notre Dame's opponent is the winner of Iowa vs. Tennessee.",4,[],[],[])],
 "Notre Dame opens its playoff run against a defense-first team from the Iowa-Tennessee game.","Win and you're in the semifinals.",[],neutral=True)
add(4,"peach","W-IUBYU","UGA","2027-01-01T16:00:00-05:00","ABC/ESPN","Mercedes-Benz Stadium, Atlanta","CFP Quarterfinal: Peach Bowl",93,
 [S("Top-seeded Georgia, the SEC champion, plays in Atlanta, practically a home game.",10,["stars"],[],["Gunner Stockton","Kirby Smart"]),
  S("If Indiana wins in Provo, it's the defending champion against the No. 1 seed.",10,["history","stars"],[],[])],
 "The No. 1 seed in its own backyard, possibly against the defending national champion.","Win and you're in the semifinals.",[],neutral=True)
add(4,"rose","W-BSUTEX","WAKE","2027-01-01T20:00:00-05:00","ESPN","Rose Bowl, Pasadena, Calif.","CFP Quarterfinal: Rose Bowl",91,
 [S("Wake Forest, a 40-to-1 shot to even make the playoff before the season, is in its first CFP.",12,["history"],[],["Gio Lopez","Jake Dickert"]),
  S("Wake QB Gio Lopez is the school's first Heisman finalist.",10,["stars"],["QB"],["Gio Lopez"])],
 "The Cinderella story of the season, Wake Forest, in the Rose Bowl.","Win and you're in the semifinals.",[],neutral=True)
bowl(4,"Gator Bowl","Louisville","(23) Auburn",30,(11,30),"ESPN")
bowl(4,"Music City Bowl","Penn State","(24) Kentucky",30,(15,0),"ESPN")
bowl(4,"ReliaQuest Bowl","(19) Florida","Nebraska",31,(12,0),"ESPN")
bowl(4,"Sun Bowl","SMU","UCLA",31,(14,0),"CBS")
bowl(4,"Las Vegas Bowl","(12) USC","(21) Ole Miss",31,(15,45),"ESPN",extra=[S("USC was the first team left out of the playoff.",10,["drama"])],head="USC, the first team left out of the playoff, against ranked Ole Miss.")
bowl(4,"Texas Bowl","Baylor","Missouri",31,(19,30),"ESPN")
bowl(4,"Citrus Bowl","(14) Oklahoma","(25) Wisconsin",2,(12,0),"ABC",month=1)
bowl(4,"First Responder Bowl","Memphis","Louisiana Tech",2,(15,30),"ABC",month=1)
bowl(4,"Arizona Bowl","Ohio","North Dakota State",2,(16,30),"The CW",month=1)
bowl(4,"Liberty Bowl","Iowa State","LSU",2,(19,30),"ABC",month=1)
# Round 5/6
add(5,"orange","W-SF1","W-SF1B","2027-01-14T19:30:00-05:00","TNT/truTV","Hard Rock Stadium, Miami Gardens, Fla.","CFP Semifinal: Orange Bowl",96,
 [S("Matchup: the Rose Bowl winner against the Peach Bowl winner.",4,[],[],[])],"A spot in the national championship game.","Win and play for the national title in Las Vegas.",[],neutral=True)
add(5,"sugar","W-SF2","W-SF2B","2027-01-15T19:30:00-05:00","ABC/ESPN","Caesars Superdome, New Orleans","CFP Semifinal: Sugar Bowl",96,
 [S("Matchup: the Cotton Bowl winner against the Fiesta Bowl winner.",4,[],[],[])],"A spot in the national championship game.","Win and play for the national title in Las Vegas.",[],neutral=True)
add(6,"title","W-ORANGE","W-SUGAR","2027-01-25T19:30:00-05:00","ABC/ESPN","Allegiant Stadium, Las Vegas","CFP National Championship",100,
 [S("The last 12-team playoff: the field expands to 24 teams next season.",8,["history"],[],[])],"The national championship.","Winner takes the national title.",[],neutral=True)
rounds=[(1,"Early bowls","Dec 12 to 16","2026-12-12","2026-12-17"),(2,"Playoff first round","Dec 18 to 24","2026-12-18","2026-12-25"),
 (3,"Holiday bowls","Dec 26 to 29","2026-12-26","2026-12-29"),(4,"Quarterfinals and New Year's","Dec 30 to Jan 2","2026-12-30","2027-01-03"),
 (5,"Semifinals","Jan 14 to 15","2027-01-04","2027-01-16"),(6,"National championship","Jan 25","2027-01-17","2027-01-26")]
idx={"weeks":[]}
for n,label,dates,start,end in rounds:
    status="scored" if n<=2 else "projected"
    d={"sport":"cfb","week":label,"n":n,"dates":dates,"updated":"Saturday, Dec 12, 2026","status":status,"asof":"Saturday, Dec 12, 2026","byes":[],"games":sorted(G[n],key=lambda g:g["kickoff"])}
    if n==1: d["note"]="The Celebration Bowl was played Saturday, Dec. 12."
    json.dump(d,open(f"data/cfb/round-{n}.json","w"),indent=1)
    idx["weeks"].append({"n":n,"label":label,"dates":dates,"file":f"data/cfb/round-{n}.json","start":start,"end":end,"status":status})
for k,t in TEAMS.items():
    if t["w"] is None: t["str"]=round(0.86-t["rank"]*0.006,3) if t["rank"] else (0.75 if k.startswith("W-") else 0.6)
json.dump({"teams":TEAMS},open("data/cfb/teams.json","w"),indent=1)
json.dump(idx,open("data/cfb/rounds.json","w"),indent=1)
print({n:len(v) for n,v in G.items()}, len(TEAMS),"teams")
