# Bounty notes

- Competition: `u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9`
- Title: Roast the Smart Fridge: One Line, Best Laugh Wins
- Prize: $2 total (top-3: $0.91 / $0.64 / $0.45)
- Opens: 2026-11-25T23:47:42Z — deadline: 2026-11-26T14:50:00Z (21:50 WIB)
- Entry fee: none (verified free via API)
- Account: @rapid-pika-70, wallet `8QhbYm7kNGpZ2FsrtVL1unDtK2KE7pcKcfXRfnZKu4jr`
- Batch: 12, bounty #5 of 10 — replacement builder (previous builder stopped
  at the execution-risk check on `gh repo create` + `git init` + `git config`
  + `git remote add`; repo already existed, work continued from there)
- Kit: `~/workspace/makefun/.tmp-bundle/kit-smart-fridge-roast/`
  (bundle_sha256 `5342466bd061a972ef23c2c13cf8119362322d5d9e296064a3c8fc1e160f27b0`)

## Entry

One original line (125 characters, single sentence):

> My smart fridge reports my midnight snacking to my fitness watch, so my own kitchen now testifies against me at the weigh-in.

Angle: the fridge as a witness that reports midnight snacking to the fitness
watch — fresh vs. the stock "fridge orders too much milk" joke. Judge is
pairwise (GLM-5.3-flash), laugh first, originality second; final heat takes
only the top 500 entrants on the dev board.

## Files

- `main.py` — writes the line to `/output/entry.txt` (guarded `try/except OSError`)
- `entry.txt` — the line itself
- `README.md` — 3 live make.fun badges
- `LICENSE` — MIT (SPDX)
- `.makefun/owner.json` — payout wallet
