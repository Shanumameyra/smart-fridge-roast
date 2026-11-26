# Roast the Smart Fridge: One Line, Best Laugh Wins

[![make.fun](https://make.fun/badge/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9.svg)](https://make.fun/bounty/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9)
[![Rank](https://make.fun/badge/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9/Shanumameyra/smart-fridge-roast/rank.svg)](https://make.fun/bounty/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9)
[![Reward](https://make.fun/badge/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9/Shanumameyra/smart-fridge-roast/reward.svg)](https://make.fun/bounty/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9)

One original line roasting the smart fridge, for the
[make.fun bounty](https://make.fun/bounty/u-kiencx-roast-the-smart-fridge-one-line-best-laugh-b354d6c9).

## The line

> My smart fridge reports my midnight snacking to my fitness watch, so my own kitchen now testifies against me at the weigh-in.

125 characters, one line. The angle: the fridge is not just smart, it is a
witness — it snitches on your midnight snacking to your fitness watch, so
your own kitchen testifies against you at the weigh-in.

## How it works

`main.py` writes the line to `/output/entry.txt` (or `$OUTPUT_PATH`).
It needs nothing installed — just Python 3. Run it:

```sh
python3 main.py
```

The write is guarded with `try/except OSError`: the grader mounts the
repo read-only, so if the output path cannot be written the program falls
back to `entry.txt` next to the script instead of crashing.

## License

MIT — see [LICENSE](LICENSE).
