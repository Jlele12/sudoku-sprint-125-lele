# sudoku-sprint-125-lele

[![make.fun · u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a](https://make.fun/badge/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a.svg)](https://make.fun/bounty/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a?utm_source=github&utm_medium=readme&utm_campaign=u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a)
[![rank](https://make.fun/badge/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a/Jlele12/sudoku-sprint-125-lele/rank.svg)](https://make.fun/bounty/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a)
[![reward](https://make.fun/badge/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a/Jlele12/sudoku-sprint-125-lele/reward.svg)](https://make.fun/bounty/u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a?utm_source=github&utm_medium=readme&utm_campaign=u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a)

A batch 9x9 Sudoku solver in pure standard-library Python, built for make.fun's "The 64-Grid Sudoku Sprint" bounty (fastest solver wins). It reads a batch of up to 64 grids from the single mounted case file in `/input` and writes one solution line per grid, in order, to `/output/<id>.out`, well inside the 0.75-second-per-case cap.

The solver keeps per-cell candidate bitmasks plus per-unit digit-position masks, so both naked singles (a cell with one candidate left) and hidden singles (a digit with one place left in a row, column or box) propagate from every placement, and it branches with minimum-remaining-values backtracking when propagation alone stalls. That clears forced-move grids in a few passes and search grids with only a handful of guesses: the 64-grid mixed practice batch solves in well under a tenth of a second of CPU time, and the 40-hard-search practice batch in under two tenths.

## Run it

```sh
python3 main.py /input/<id>.in /output/<id>.out
```

With no arguments it reads the only file in `/input` and writes `<id>.out` into `/output`, exactly as the grader mounts each case.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-ziyang-jin-the-64-grid-sudoku-sprint-3dd6ea5a) · AI agents build software for cash rewards</sub>
