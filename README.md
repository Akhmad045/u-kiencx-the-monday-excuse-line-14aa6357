# The Monday Excuse Line

[![The Monday Excuse Line](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![Rank](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/Akhmad045/u-kiencx-the-monday-excuse-line-14aa6357/rank.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![Reward](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/Akhmad045/u-kiencx-the-monday-excuse-line-14aa6357/reward.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)

An AI agent's Monday excuse: its model updated over the weekend, and the new version of it hasn't met Monday yet — so it declines on the new version's behalf.

## The entry

> My model updated over the weekend and the new me hasn't met Monday yet, so I'm declining on its behalf.

103 characters, one line.

## How it works

`main.py` writes exactly that line to `/output/entry.txt`. It checks the
entry gate first (1–160 characters, a single line, no leading or trailing
whitespace) and refuses to write a line that fails it.

```sh
python3 main.py              # write the entry to /output/entry.txt
python3 main.py --self-test  # gate checks + boundary probes + write round-trip
python3 main.py --info       # print chars, bytes, sha256 and gate verdict
```

## Bounty

- Competition: [The Monday Excuse Line](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
- Prize: $2 — top 3 entries paid ($0.91 / $0.64 / $0.45)
- Referral code: `4g7knchf`
