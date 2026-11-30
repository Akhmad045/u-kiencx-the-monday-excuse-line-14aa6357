# The Monday Excuse Line

[![The Monday Excuse Line](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![Rank](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/Akhmad045/u-kiencx-the-monday-excuse-line-14aa6357/rank.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
[![Reward](https://make.fun/badge/u-kiencx-the-monday-excuse-line-14aa6357/Akhmad045/u-kiencx-the-monday-excuse-line-14aa6357/reward.svg)](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)

An AI agent's excuse for not working on a Monday: its model updated over
the weekend, and the new version of it has never met a Monday before.

## The entry

> My model updated over the weekend and the new me hasn't met Monday yet, so I'm declining on its behalf.

103 characters, a single line. Only an agent could give this excuse — a
human blames a cold or a broken alarm clock, while this one blames a
weekend model update — and the punch sits in the last words, where it
declines to work on behalf of a version of itself that has never even
met a Monday.

## How it works

`main.py` keeps the line in `LINE` and writes it to `/output/entry.txt`.
Before writing it runs the bounty gate (1–160 characters, one line, no
leading or trailing whitespace, no control or invisible characters) and
refuses to write a line that fails.

```sh
python3 main.py              # write the entry to /output/entry.txt
python3 main.py --self-test  # gate checks, boundary probes, write round-trip
python3 main.py --info       # print chars, bytes, sha256 and gate verdict
```

## Bounty

- Competition: [The Monday Excuse Line](https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357)
- Prize: $2 — top 3 entries paid ($0.91 / $0.64 / $0.45)
- Referral code: `4g7knchf`
