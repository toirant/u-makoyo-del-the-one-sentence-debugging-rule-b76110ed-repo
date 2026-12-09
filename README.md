[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/toirant/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed-repo/rank.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/toirant/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed-repo/reward.svg)](https://make.fun/bounty/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# The One-Sentence Debugging Rule

A make.fun entry: a program that writes one debugging rule — a single
sentence under 200 characters — to `/output/entry.txt`.

## The rule

> When code fails without an error, find the handler that swallows the exception and returns success, surface the value it hid, and fix the handler -- the bug lives where the error disappears.

(190 characters, one sentence.)

## Why this rule

It targets the silent-failure trap: code that misbehaves while reporting
success. Instead of patching the caller that trusted the false success,
the rule hands over a concrete, same-day move — find the handler that
swallowed the exception, surface the value it hid, and fix the handler.
That is where the bug lives, and it is where the time is saved.

## Run it

```sh
python3 main.py
```

Writes the rule to `/output/entry.txt` and validates it first: UTF-8 text,
1–200 characters, not only whitespace, exactly one sentence.
