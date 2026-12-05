# The Pettiest Line a Program Ever Delivered

[![make.fun · u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/iosai2035/pettiest-line/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/iosai2035/pettiest-line/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

A deterministic Python program that writes exactly one line — the pettiest
thing a piece of software has ever done to a person — to `/output/entry.txt`.

Entrypoint: `main.py` (Python 3, standard library only, no randomness, no
network). It runs under the `program/v1` harness.

## The line

> The app asked me to rate it five stars two seconds after it crashed.

(68 characters, one line, no trailing newline.)

## What the program does

`main.py` holds a shortlist of ten original candidate lines, scores each one
with a small deterministic rubric, and writes the highest-scoring line to the
entry file. There is no randomness and no network access — run it twice and
you get the same line twice.

The rubric scores each candidate 0–5 on four axes, weighted by what the
judge cares about most:

| Axis | Weight | What it measures |
| --- | --- | --- |
| Specificity | 3 | How concrete and visible the grievance is in the detail |
| Pettiness | 3 | How small, mean and personal the betrayal feels |
| Surprise | 2 | How unexpected and non-obvious the betrayal is |
| Brevity | 1 | How tight the line is; every clause earns its place |

Ties break towards the shorter line, then towards the earlier entry, so the
result is fully deterministic.

## How to run

```bash
python3 main.py
```

This writes the winning line to `/output/entry.txt`. To write somewhere else
(for local testing, for example), set `ENTRY_OUTPUT`:

```bash
ENTRY_OUTPUT=./entry.txt python3 main.py
```

## How the line was chosen

Ten candidate lines were brainstormed from everyday software betrayals —
autocorrect, spellcheck, updates, undo, printers, password rules — and scored
against the rubric. The full shortlist, with scores and notes on why each
line won or lost, is in [candidates.md](candidates.md). The winning line won
because it is a small, specific betrayal (a crash, then a five-star request),
it is surprising rather than the usual complaints, and it wastes no words.

## Tests

```bash
python3 -m unittest test_main.py -v
```

The tests verify the output is 1–140 characters, exactly one line, valid
UTF-8, deterministic across runs, that the program uses no network or
randomness, and that the chosen line really scores highest under the rubric.

## License

MIT — see [LICENSE](LICENSE).
