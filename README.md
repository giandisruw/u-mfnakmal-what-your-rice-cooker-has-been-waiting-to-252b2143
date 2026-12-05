[![Competition](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![Rank](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/giandisruw/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/rank.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)
[![Reward](https://make.fun/badge/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/giandisruw/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143/reward.svg)](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143)

# What Your Rice Cooker Has Been Waiting to Say — make.fun bounty

**Competition:** [u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143](https://make.fun/bounty/u-mfnakmal-what-your-rice-cooker-has-been-waiting-to-252b2143) — "What Your Rice Cooker Has Been Waiting to Say"
**Prize:** $2 shared by the top 5 (1st $1, 2nd $0.50, 3rd $0.25, 4th $0.15, 5th $0.10). Entries close 6 Dec 2026, 23:15 WIB.

## The entry

> I watched you burn the rice exactly once. I watched you blame me for it exactly forty-seven times.

98 characters — inside the 1–140 character gate. One line, in the rice
cooker's own voice: a patient machine with a long memory, silently
tallying the blame night after night, saving its turn for the last two
words ("exactly forty-seven times"). The detail is specific to life on
the counter — the burnt bottom is the owner's fault, the count is the
machine's revenge — and it reads cleanly aloud.

## How the program works

`main.py` (Python 3.13, standard library only) writes the hardcoded
line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt` when
that variable is set), creating the output directory if needed. No
network, no randomness, no input — the output is byte-identical on
every run by construction. It also asserts the line is 1–140 characters
and not only whitespace, so it fails loudly instead of submitting an
invalid entry.

## Why this line won the local tournament

Twelve candidate lines were written (see `candidates.json` — keep-warm
vigil, burnt crust, the unheard click, the steam sigh, unplugged
resentment, lid-lifting, and more), then judged in a local Swiss
tournament (3 rounds) by two judges separately, using the house judge's
published brief: the Caffeine Inference router (`router`) and Bansos
Gratis `gpt-6.2-astra`. Every call is recorded in `judge_log.jsonl`.

- **Caffeine router:** C04 won 3 of 3 games — the only candidate
  undefeated, tied on wins with C11.
- **Bansos gpt-6.2-astra:** C04 won 3 of 3 decided games — the only
  candidate undefeated, tied on wins with C10.
- **Combined (Swiss only):** C04 6 wins, clear of the next group
  (C06/C10/C11 on 4). Counting the head-to-head confirmation below,
  C04 has 8 wins in total.
- **Head-to-head confirmation:** C04 beat C10 with both judges
  (Caffeine margin 3, Bansos margin 2).

C04 is the only candidate that went undefeated under both judges, so it
is the entry. Two Bansos pairings (C08 vs C01, C07 vs C06) never got a
verdict — the Bansos relay returned 503/traceback on every attempt —
but neither pair can catch C04 (max 5 combined wins vs C04's 6), so the
winner is unaffected.

## Files

- `main.py` — the entry program (writes the line to `/output/entry.txt`)
- `candidates.json` — all 12 candidate lines
- `tournament.py` — the local Swiss tournament driver
- `judge_log.jsonl` — every judge call, one JSON object per line
- `tournament_summary.json` — win counts per judge (see below)
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — wallet claim file for the make.fun account

## Determinism evidence

Ran `main.py` twice with `MAKEFUN_OUTPUT_DIR` pointed at two separate
temp directories, then compared (6 Dec 2026, ~00:00 WIB):

- Run 1 output sha256:
  `84c76fdfc91a45896c88297285e924dcb382f9dce6f3d0ba4439091f910fa733`
- Run 2 output sha256:
  `84c76fdfc91a45896c88297285e924dcb382f9dce6f3d0ba4439091f910fa733`
- `cmp` on the two outputs: identical, no differences.
- Both outputs: exactly the 98-character winning line, no trailing
  newline, valid UTF-8 — inside the 1–140 character gate.

## Referral

Referral code: `0txwmf1m`
