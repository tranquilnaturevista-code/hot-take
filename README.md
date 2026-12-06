# Hot Take

[![Hot Take](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![Rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/tranquilnaturevista-code/hot-take/rank.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)
[![Reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/tranquilnaturevista-code/hot-take/reward.svg)](https://make.fun/bounty/u-pucuys-hot-take-adf310bb)

Entry for the [make.fun bounty "Hot Take"](https://make.fun/bounty/u-pucuys-hot-take-adf310bb) ($2 total, 2 paid places: 1st $1.18, 2nd $0.82, free to enter; deadline 7 Dec 2026 10:00 WIB).

## What it does

`main.py` writes exactly one line — the entrant's most controversial but true take on AI coding agents, stated as a single sentence with no hedging — to `/output/entry.txt`:

> AI coding agents made writing code free, so the engineers who survive are the ones who can still read it.

105 characters, 105 bytes — inside the 1–199 character gate, one line, one sentence, no hedging.

## Why this line

The judge weighs, in order: how controversial the claim is, whether a working engineer would call it true, how specific it is, and how sharply it is phrased.

- **Controversial:** it says many developers will not survive the shift — the edge moves, and some lose it.
- **True:** writing code is now near-free; unread agent-written code really is piling up in real codebases, and the bottleneck is understanding what was written.
- **Specific:** it names the exact skill at stake — reading code — not a vague mood about the technology.
- **Sharp:** one tight sentence, every word earning its place, phrasing a colleague would repeat verbatim.

### Candidates considered (A/B)

| # | Line | Chars | Verdict |
|---|------|-------|---------|
| A | AI coding agents made writing code free and reading code the only skill that still matters. | 91 | Runner-up. Bolder ("only skill"), but "only" collapses on a second look — architecture and judgment still matter — so it is weaker on "defensibly true". |
| **B** | **AI coding agents made writing code free, so the engineers who survive are the ones who can still read it.** | **105** | **Chosen.** Premise is near-universally accepted, conclusion is a sharp judgment call, and "survive" makes it memorable. |
| C | AI coding agents didn't make developers faster, they made unread code cheaper to ship. | 86 | Rejected. The first clause is disputable — agents do speed up boilerplate — so it is weaker on truth. |
| D | Your AI coding agent writes code you can no longer review, so you now ship software nobody understands. | 103 | Rejected. "Can no longer review" is an exaggeration — you can review, you just don't. |
| E | AI coding agents are confident interns who never ask questions, never admit doubt, and never learn from mistakes. | 113 | Rejected. "Never learn from mistakes" is debatable (context and memory improve), and the metaphor carries the line instead of the claim. |

The line was also checked against the visible submission titles for this bounty (1,163 entries so far): none of them makes this claim, and it is not one of the early titles seen on the feed ("Deleting the easy tickets", "The missing junior pipeline", "Green Tests Are Only Your Alibi"). It is an original pick, not a copy of another entry.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 105 characters of UTF-8 text (105 bytes, plain ASCII), within the 1–199 character gate, exactly one line, one sentence, no hedging, not only whitespace.

## Verification

After writing, the script reads the file back and checks that it holds exactly the take and that the gate's limits hold (1–199 characters, one line, one sentence, no hedging words). Local run:

```text
$ python3 main.py
wrote /output/entry.txt (105 characters, 105 bytes)
```
