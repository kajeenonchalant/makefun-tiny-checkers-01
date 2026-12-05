[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/kajeenonchalant/makefun-tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/kajeenonchalant/makefun-tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers entry

A checkers (English draughts) engine in one Python file, `main.py`
(at most 4,096 bytes), for the make.fun tiny-checkers bounty.

It plays through the env at `MAKEFUN_ENV_URL` (`POST /game`,
`POST /move`) and picks each move with iterative-deepening alpha-beta
search over 32-square bitboards: compulsory multi-jump captures,
capture quiescence, a transposition table, killer/history move
ordering, and a material + piece-square evaluation (man 100, king 190,
advancement, centre and back-rank terms, endgame trade pressure, and
damping as the 40-ply no-capture draw approaches). The search budget
is a fixed node count per move, never a clock, so replays match.

Based on the MIT starter driver shipped with the competition kit
(see LICENSE).

Current version: v5 (20k node budget per move, 75M cumulative cap),
re-authored via file writes for submission; engine unchanged.
