# Why Watch

Why I need to watch this game. A phone-first web app that gives every NFL game a personal 0-100 "watch score" with storylines and things to look for.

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

## Status values
- `scored`: game-week data with real lines, injuries and full storylines.
- `projected`: an early look built from current standings with estimated lines (`lineEst: true`). For the NFL, regenerate with `python3 tools/project_nfl.py` after updating the latest scored week.
- `preview`: matchups and times only.

## Weekly update (every Tuesday)
1. NFL: add `final` scores to the week just played, write the coming week as a fully `scored` file (same shape as `data/week-14.json`), set its status in `data/weeks.json`, copy it to `games.json`, then run `python3 tools/project_nfl.py` to refresh every later week from the new records.
2. College: add finals, swap decided `W-` placeholders for real teams, update records, and upgrade the next round to `scored` with real lines and storylines.
3. Raise the version number next to "About this app" in `index.html`, commit and push.

## Score
Stakes 40% + Quality 25% + Story 35%, then personal bonuses (your team, division or conference, playoff-race impact, favorite player).
