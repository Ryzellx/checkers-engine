# checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Ryzellx/checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Ryzellx/checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4,088-byte checkers engine for the make.fun bounty
`tiny-checkers-01-run-20261201` (8x8 English draughts, OpenSpiel dialect).
See the bounty: https://make.fun/bounty/tiny-checkers-01-run-20261201

## Run it

```sh
python3 -P -s main.py
```

The harness runs it as `python3 -P -s /bot/main.py`; it plays through the
trial env at `MAKEFUN_ENV_URL` (`/game`, `/move`, `/resign`).

## Algorithm

- **Board**: 32-bit bitboards (black / white / kings) with precomputed
  step/jump tables.
- **Search**: negamax + alpha-beta, transposition table (dict keyed by the
  position + side + quiet-ply count), capture quiescence (search continues
  past depth 0 through every forced capture), iterative deepening.
- **Ordering**: TT move first, then captures (most pieces / kings taken,
  crowning), then crowning quiet moves.
- **Eval** (side to move): material (man 100, king 130) + piece-square terms
  (advance, centre, back-rank for men; centrality for kings) + a trade term
  that rewards the side ahead in material as pieces come off. The score is
  maintained incrementally in make/unmake, so leaf eval is O(1).
- **Budget**: fixed 8,000 nodes per move, total across all iterative-deepening
  iterations (the first iteration is unlimited; an iteration that runs past
  the budget is dropped whole and the previous iteration's move stands).
  No wall clock, no randomness: the same position always gets the same move,
  so trials replay byte-identically.

## Results (local practice trial-0, 1 CPU, 24 games)

| version | nodes | Elo | W-D-L | think total |
|---|---|---|---|---|
| v1 (readable prototype) | 8,000 | 1240 | 5-13-6 | 138 s |
| v1 golfed (`main.py`) | 8,000 | 1137 | 4-16-4 | 142 s |

The golfed version drops killer/history move ordering to fit in 4,096 bytes.
Ladder for reference: depth-6 1087, depth-8 1235, nodes-32k 1285,
nodes-125k 1385. Clock limit is 360 s per trial; worst move ~0.2 s (limit 10 s).

## Files

- `main.py` — the whole engine (4,088 bytes), Python 3.13 stdlib only.
- `LICENSE` — MIT.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
