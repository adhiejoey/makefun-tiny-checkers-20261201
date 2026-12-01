# Tiny Checkers — a 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/adhiejoey/makefun-tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/adhiejoey/makefun-tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (English draughts) engine in one 4 KB Python file, written for the
[make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty
"The strongest checkers engine in 4 KB of Python".

## How it plays

`main.py` is the whole engine (Python 3.13, standard library only). It talks
to the contest env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`) and plays
every game of the trial:

- **Board**: 32 dark squares as three bitboards (black, white, kings).
- **Rules**: its own move generator — compulsory captures, multi-jumps with
  the same piece, crowning ends the move, no flying kings — checked
  move-for-move against the env's legal moves over full practice trials.
- **Search**: negamax alpha-beta with iterative deepening on a fixed node
  budget (never a clock, so replays play identical moves), a transposition
  table, killer moves and a history table, with quiescence through forced
  captures so a leaf is never a position with a capture to make.
- **Evaluation**: material (man 100, king 175) plus piece-square terms for
  advancement and king centralisation, and a trade bonus that grows as
  pieces come off the board.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py
```

It reads no file but its own bytes, makes no model call, and uses no
randomness: the same position always gets the same move.

## Licence

MIT — see [LICENSE](LICENSE).
