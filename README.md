# One-Sentence Debugging Rule

[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/muherilobak-web/one-sentence-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/muherilobak-web/one-sentence-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

This entry is a tiny program that writes a single, direct debugging rule for human developers and AI coding agents: when a bug refuses to reproduce because its state shifts on every run, stop chasing it and freeze its world instead — capture the random seed, every input, and the clock, then replay that exact recording until the failure becomes deterministic and observable.

## How to run

Run `main.py` with Python:

```sh
python3 main.py
```

Running it writes `entry.txt` containing exactly the one-sentence rule.

---

*Made for [make.fun](https://make.fun/r/bt57jd3y).*
