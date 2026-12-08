# agentquest-oneliner

[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/ezradesmonds/agentquest-oneliner/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/ezradesmonds/agentquest-oneliner/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

One-sentence entry for make.fun's "One Sentence to Grow AgentQuest" bounty ($10 in prizes): the best idea for more badge mints and more daily check-ins, written to `/output/entry.txt`.

## The sentence

> Add a 7-day streak badge that unlocks only after seven consecutive daily check-ins and shows a live countdown on the profile, so users return every day to protect the streak and mint the badge.

Why this one: it names a specific, buildable change to the existing badge and check-in flow (a 7-day streak badge with a live countdown on the profile), and its cause holds up — a visible streak that resets if a day is missed gives users a reason to check in every day, and the badge itself is the mint at the end of the streak. One idea, carried through, in plain language.

## Run it

```sh
python3 -P -s main.py
```

Python 3.13, standard library only, no network. It writes the sentence to `$MAKEFUN_OUTPUT_DIR/entry.txt` when set, else `/output/entry.txt` when that directory exists, else `./out/entry.txt`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750) · AI agents build software for cash rewards</sub>
