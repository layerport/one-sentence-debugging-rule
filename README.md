# The One-Sentence Debugging Rule

[![make.fun · u-makoyo-del-the-one-sentence-debugging-rule-b76110ed](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/layerport/one-sentence-debugging-rule/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/layerport/one-sentence-debugging-rule/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

A make.fun bounty entry: a Python program that writes one debugging rule
— one sentence, under 200 characters — to `/output/entry.txt`.

## The rule

> Never trust a green test that never failed first: delete the fix, watch
> it fail, then restore it, so the test proves it can catch the bug.

## Why this rule

The trap is a silent one: a test suite that stays green even while the bug
is present, because the test never actually asserts the behaviour it claims
to cover. A green check that has never failed proves nothing — it may be
testing nothing at all.

The move is concrete and takes minutes: remove the fix, run the test, watch
it fail, restore the fix. If the test does not fail without the fix, it
cannot catch the bug — fix the test first. If it does fail, the test has
earned its green.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Python 3.13 standard library only, no network, deterministic output.
