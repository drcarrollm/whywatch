# Why Watch

Why I need to watch this game. A phone-first web app that gives every NFL game a personal 0-100 "watch score" with storylines and things to look for.

## How it works
- `index.html`: the whole app (questionnaire, scoring, game cards). No build step.
- `games.json`: this week's slate. It's the only file that changes week to week.

## Score
Stakes 40% + Quality 25% + Story 35%, then personal bonuses (your team, division rivals, playoff-race impact, favorite player). See "How the score works" in the app.

## Weekly update
Replace `games.json` with the new week's games, records, lines, stakes and storylines, then commit. GitHub Pages redeploys on its own.
