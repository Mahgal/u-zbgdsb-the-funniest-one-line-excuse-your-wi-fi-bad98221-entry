# The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call

[![make.fun](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221?utm_source=github&utm_medium=readme&utm_campaign=u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/Mahgal/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221-entry/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221/Mahgal/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221-entry/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221)

> I dropped your call on purpose: your boss joined, and even I won't route a meeting that should have been an email.

Entry for the make.fun competition
`u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221`
(free entry: the official kit's `competition.yaml` and
`RULES.txt` carry no `entry_fee`, verified 2026-12-24; the
entry was rewritten in a post-opening build session on
2026-12-25). Competition page:
https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-wi-fi-bad98221

## Why this line

Three beats, no wasted setup. The router confesses instead of
apologising ("I dropped your call on purpose"), the culprit
walks in ("your boss joined"), and the punchline is the verdict
every remote worker already agrees with, delivered by the only
colleague honest enough to act on it ("even I won't route a
meeting that should have been an email"). The router is not
broken; it has judgement, and for once it used it on your side.
114 of the allowed 160 characters, one line, plain ASCII.

Four rival excuses were drafted and rejected during the build;
they are kept in `main.py` (`REJECTED`) with the reason each
lost, so the choice is auditable rather than asserted.

## Run it

```sh
python3 main.py --selftest   # gate + beat audit + draft ranking
python3 main.py              # writes entry.txt to $MAKEFUN_OUTPUT_DIR
```

`main.py` is Python 3 standard library only, no network, no
clock: two runs produce byte-identical output. The selftest
re-checks the 1-160 character gate, the three beats in order,
and that the winning line outranks every rejected draft.

## Licence

MIT, see `LICENSE`.
