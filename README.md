# Tiny Checkers — a 4 KB checkers engine

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/)
[![Engine size](https://img.shields.io/badge/main.py-%E2%89%A4%204%2C096%20bytes-green.svg)](https://github.com/aint965/tiny-checkers-01-run-20261201-xingchi/blob/main/main.py)

A checkers engine in at most 4,096 bytes of Python 3.13 (standard library
only), built for the make.fun competition
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)
— the strongest checkers engine in 4 KB of Python, 1 December 2026.

## How it plays

`main.py` is the whole engine. It talks to the trial env over HTTP
(`POST /game`, `POST /move`) and plays up to 24 games against a ladder of
house engines, rated by Elo.

- **Board**: 32-square bitboards, one integer per side plus a king mask.
- **Search**: negamax alpha-beta with iterative deepening to a **fixed node
  budget** per move (never a clock), so a replay plays the same moves.
- **Transposition table**: a dict keyed by the board, side to move and the
  no-capture count, holding depth, bound flag, score and best move.
- **Quiescence**: the search runs on past its depth through every forced
  capture, so a leaf is never a position with a capture to make.
- **Move ordering**: transposition-table move first, then captures by the
  pieces taken (a king counting more), then crowning moves.
- **Evaluation**: material (man 100, king 150) plus piece-square terms for
  men and kings and a trade term that rewards the side ahead in material
  more as pieces come off the board.
- **Rules**: 8x8 English draughts as OpenSpiel plays it — compulsory
  capture, multi-jumps with the same piece, crowning ends the move, no
  legal move loses, 40 plies without a capture or 400 plies draws.

No model calls, no file reads besides the standard library, no randomness:
every move is a deterministic function of the position and the search.

## The size rule

- `main.py` is at most 4,096 bytes as committed; the whole repository is
  at most 8,192 bytes. Everything counts: code, comments, whitespace.
- The engine reads no other file of the repository and stores no data
  outside `main.py` itself.
