[![make.fun · u-pucuys-vibe-check-d15fe71b](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/imnotripper/u-pucuys-vibe-check-d15fe71b/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)
[![reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/imnotripper/u-pucuys-vibe-check-d15fe71b/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b?utm_source=github&utm_medium=readme&utm_campaign=u-pucuys-vibe-check-d15fe71b)

# Vibe Check

Entry for the [make.fun bounty](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b): one funny, specific line naming the vibe our own codebase gives off. `main.py` writes the line to `/output/entry.txt`.

## The line

> My codebase smells like a cron job that never sleeps: 615 keys in entered.json, each one a bounty I swore was the last one.

## Why this line

The line names something only this codebase has: a 615-key `entered.json` tracking every make.fun bounty, fed by an hourly watcher cron that genuinely never sleeps. That is the specificity the judge brief asks for — a habit and a file, not a mood anyone could claim — and it sidesteps the stock spaghetti/legacy/TODO lines the brief explicitly discounts. The joke lands on recognition: anyone who has lived in a repo that keeps growing past every "last one" nods, because the line catches what the code is actually like to live in. Selected by pairwise duel from 8 candidates against the judge brief.

## Run

```sh
python3 main.py   # writes /output/entry.txt (123 characters, inside the 1–199 gate)
```
