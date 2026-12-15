# Why Watch

Why I need to watch this game. A phone-first web app that gives every NFL game and college postseason game a personal 0-100 "watch score" with storylines and things to look for.

Live at https://drcarrollm.github.io/whywatch/

## Files
- `index.html`: the whole app (questionnaire, scoring, week menu, game pages). No build step.
- `data/weeks.json`: list of weeks with date ranges and status (`scored` or `preview`). The app opens the first week whose `end` date hasn't passed.
- `data/week-N.json`: one file per week. Scored weeks carry `teams` (records as of that week) and full game objects. Preview weeks carry only matchups, kickoff times and TV.
- `games.json`: legacy copy of the current scored week, kept so older cached versions of the app still load.

## College football
- `data/cfb/rounds.json`: postseason rounds (early bowls, CFP first round, holiday bowls, quarterfinals and New Year's, semifinals, championship).
- `data/cfb/round-N.json`: games for each round. Playoff placeholders use team codes starting with `W-` (for example `W-TTUMIA` = winner of Texas Tech vs. Miami); replace them with the real team code once a game is decided.
- `data/cfb/teams.json`: every postseason team (record if known, ranking, conference, seed).
- `tools/build_cfb.py`: the script that first generated these files.

## Viewer levels (version 5)
Set in "Your picks" and saved as `level` in the `whywatch.prefs.v1` preferences: `ww` Weekend Warrior, `reg` Sunday Regular (default), `film` Film Room.
- Weekend Warrior: home screen leads with "Your game this week" (top watch score among unplayed games) plus a backup pick. Game pages show the headline, `three`, and How to watch only.
- Sunday Regular: adds the expected margin ("Bills expected to win by about 3", built from `line` and `fav`, never betting odds), total points, storylines, stakes, up to 4 `players`, `injuries`, `fantasy`, the first 3 `reading` links, score breakdown.
- Film Room: everything, plus `coaches`, `matchups`, all `reading` links, and ESPN depth chart, ESPN team page, official site and SB Nation fan blog for both NFL teams. Mark the week's top 5 to 7 games and every playoff game `film: true`; those get the full write-up.

## Live stats (NFL)
Game pages load season stats in the reader's browser from ESPN's public feed, so stats are always current and need no weekly research:
- Sunday Regular and Film Room: each team's season passing, rushing and receiving leaders (scoreboard for that week), plus a season stat line for every name in `players`.
- Film Room: full season and last-5-games tables for each key player, and a team comparison (points scored and allowed, total, passing and rushing yards, third-down and red-zone rates, sacks, takeaways, turnover differential) with league ranks.
For a player's stats to appear, the `players` name must match ESPN's spelling (suffixes like Jr. and III are ignored) and `team` must be the correct team code. Points allowed and its rank are calculated from ESPN standings. Yards allowed isn't in the feed. If the feed fails, the page says "Live stats unavailable right now."

## Game fields added in version 5 (scored weeks)
- `three`: three short sentences, the Weekend Warrior summary.
- `players`: `[{name, team, pos, note}]`. `injuries`: `[{name, team, status, note}]`. `coaches`: `[{name, team, note}]`.
- `matchups`, `fantasy`: lists of sentences.
- `reading`: `[{title, source, url}]`. Only use URLs that came from real search results or that you fetched. Find them with web searches, game by game. Core sources, every week:
  - Fan blogs (a consistent source): the SB Nation blog for each team (list in `BLOG` in index.html), plus other well-known team blogs.
  - National outlets: ESPN, Sports Illustrated, Bleacher Report, The Ringer, FOX Sports.
  - National newspapers: The New York Times (and The Athletic), The Washington Post, USA Today, The Wall Street Journal, the Los Angeles Times.
  - Also: NFL.com, CBS Sports, team sites and local papers in each team's city.
  Aim for a mix on each Film Room game: at least one fan blog, one national outlet and one newspaper where real ones exist. No sports-reference sites.
- `film`: true for full Film Room games.
- `tv`: networks separated by `/` (CBS, FOX, NBC, ABC, ESPN, Prime Video, NFL Network, Peacock, TNT, TBS, truTV, CBSSN, The CW, Netflix). The app turns these into streaming and free antenna options.
- College only: `venue: {name, city, roof, lat, lon}`. NFL venues come from `data/stadiums.json` by home team. `roof` is `open`, `dome`, `covered` or `retractable`; open-air games get a live kickoff forecast from Open-Meteo within 14 days.

## Generators
- `tools/build_week15.py`: example of writing a full scored week with every level field. Copy it for the next week.
- `tools/project_nfl.py`: early-look weeks. `tools/build_cfb.py` then `tools/enrich_cfb.py`: college rounds (run in that order).

## Status values
- `scored`: game-week data with real lines, injuries and full storylines.
- `projected`: an early look built from current standings with estimated lines (`lineEst: true`). For the NFL, regenerate with `python3 tools/project_nfl.py` after updating the latest scored week.
- `preview`: matchups and times only.

## Daily update (5:10 PM ET)
A scheduled task runs every day. Tuesday is the full weekly build below. Other days are a news refresh of the current week: finals, injuries, starting QBs, line moves, new storylines and new reading links, plus the `updated` field (for example "Wednesday, Dec 16, 2026, 5:10 PM"), which the app shows under the week dates. The version number only goes up on Tuesdays.

## Weekly update (every Tuesday)
1. NFL: add `final` scores to the week just played, write the coming week as a fully `scored` file with all version 5 fields (same shape as `data/week-15.json`; copy `tools/build_week15.py`), set its status in `data/weeks.json`, copy it to `games.json`, then run `python3 tools/project_nfl.py` to refresh every later week from the new records.
2. College: add finals, swap decided `W-` placeholders for real teams, update records, and upgrade the next round to `scored` with real lines and storylines.
3. Check every reading link is real. Then raise the version number next to "About this app" in `index.html`, commit and push.

## Score
Stakes 40% + Quality 25% + Story 35%, then personal bonuses (your team, division or conference, playoff-race impact, favorite player).
