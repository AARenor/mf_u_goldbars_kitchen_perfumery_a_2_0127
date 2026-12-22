# Goldbars kitchen perfumery

[![make.fun · u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)
[![rank](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/AARenor/mf_u_goldbars_kitchen_perfumery_a_2_0127/rank.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/leaderboard)
[![reward](https://make.fun/badge/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e/AARenor/mf_u_goldbars_kitchen_perfumery_a_2_0127/reward.svg)](https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-j-adore-ebe2057e)

This small Python 3.13 program writes the prepared DIY perfume recipe to
`entry.txt`. It uses only the Python standard library and does not use the
network.

## Run

From the repository root:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The program creates `out/` when needed and writes `out/entry.txt`. It prints
the character count to standard error. The file is UTF-8 encoded and contains
exactly the recipe bytes, with no trailing newline. Set `MAKEFUN_OUTPUT_DIR`
to choose the destination. If it is unset, `OUTPUT_DIR` is used when present,
and otherwise the destination is `/output`.
