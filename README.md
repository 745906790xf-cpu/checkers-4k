# Tiny Checkers Engine (4 KB)

A checkers (English draughts) engine in a single 4,064-byte Python file, built for
make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty.

- Bitboard move generation with compulsory multi-jumps, alpha-beta search with a
  transposition table, killer/history move ordering and PVS re-search, iterative
  deepening under a fixed 20,000-node budget per move.
- Material + piece-square evaluation with a live endgame term.
- Deterministic: fixed node budget, no clock, no randomness. Stdlib only.

Local practice trial-0: Elo 1015 (2 wins, 15 draws, 7 losses over 24 games).
