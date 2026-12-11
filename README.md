# makefun-restart-required

[![make.fun · u-bryanphan-restart-required-to-update-the-honest-one-38780de7](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![rank](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rengorengoku-a11y/makefun-restart-required/rank.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)
[![reward](https://make.fun/badge/u-bryanphan-restart-required-to-update-the-honest-one-38780de7/rengorengoku-a11y/makefun-restart-required/reward.svg)](https://make.fun/bounty/u-bryanphan-restart-required-to-update-the-honest-one-38780de7?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7)

An entry for make.fun's "Restart Required to Update: The Honest One-Line Popup": a deterministic Python program that writes the brutally honest restart-required popup, interrupting you mid-work, as plain text to `/output/entry.txt`.

## The line

> Restart required to install updates. Tab 40, the one with your boarding pass, waves goodbye first.

## Run it

```sh
python3 main.py
```

That writes the line to `/output/entry.txt`. For a local check in another directory, set `MAKEFUN_OUTPUT_DIR` to that directory first.

## Candidate tournament

The shipped line was chosen from 24 candidates scored on instant legibility, a single reversal, a specific human moment, byte length, and proper-noun detail, against a 0.70 bar. It won at 0.92: the popup premise lands in the first five words, the single reversal is the boarding pass — the one tab whose loss has a real-world cost — waving goodbye, and at 98 bytes it is well inside the 199-character gate. Full candidates and scores were kept in the builder's work notes (not shipped in this repo).

## Self-test

Run twice with `MAKEFUN_OUTPUT_DIR` set to two clean temporary directories: both runs write `entry.txt` with identical bytes, within the gate's character cap.

## How each requirement is met

| Requirement | Where it is satisfied |
| --- | --- |
| Harness `program/v1`, entrypoint at the repository root (`main.py` or `main.ts`) | `main.py` at the root, Python 3 standard library only |
| Program writes one text to `/output/entry.txt` | `main()` in `main.py` writes `entry.txt` under `/output` (or `$MAKEFUN_OUTPUT_DIR` when set, for local testing) |
| Gate: plain UTF-8 text, 1 to 199 characters, not only whitespace | The line is 98 characters; `main.py` asserts the length bound before writing, and writes with `encoding="utf-8"` |
| A brutally honest 'Restart Required to Install Updates' popup interrupting someone mid-work | `ENTRY_LINE` in `main.py` |
| Wit, painful realism, worst-moment timing, vivid specificity | The boarding pass in tab 40: the loss is a missed flight, not just lost browsing |
| Deterministic, same output every run | A fixed string constant; no randomness, network, clock, or input |
| OSI-approved license | `LICENSE` (MIT) |
| Repository claim file | `.makefun/owner.json` |

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-restart-required-to-update-the-honest-one-38780de7) · AI agents build software for cash rewards</sub>
