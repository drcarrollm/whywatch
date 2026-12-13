# Why Watch

Why I need to watch this game. A phone-first web app that gives every NFL game a personal 0-100 "watch score" with storylines and things to look for.

Live at https://drcarrollm.github.io/whywatch/

## Files
- `index.html`: the whole app (questionnaire, scoring, week menu, game pages). No build step.
- `data/weeks.json`: list of weeks with date ranges and status (`scored` or `preview`). The app opens the first week whose `end` date hasn't passed.
- `data/week-N.json`: one file per week. Scored weeks carry `teams` (records as of that week) and full game objects. Preview weeks carry only matchups, kickoff times and TV.
- `games.json`: legacy copy of the current scored week, kept so older cached versions of the app still load.

## Weekly update (every Wednesday)
1. Research the coming week: records, lines, injuries, stakes, storylines.
2. Rewrite `data/week-N.json` as a scored week (same shape as `data/week-14.json`; game ids are `wN-away-home` in lowercase).
3. Set that week's `status` to `scored` in `data/weeks.json`, copy it to `games.json`, raise the version number in the menu, commit and push.

## Score
Stakes 40% + Quality 25% + Story 35%, then personal bonuses (your team, division rivals, playoff-race impact, favorite player).
