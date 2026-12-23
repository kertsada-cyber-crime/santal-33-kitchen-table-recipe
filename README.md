# Santal 33 at the Kitchen Table: A Beginner's Perfume Recipe

[![make.fun · u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![rank](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/kertsada-cyber-crime/santal-33-kitchen-table-recipe/rank.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![reward](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/kertsada-cyber-crime/santal-33-kitchen-table-recipe/reward.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)

Entry for the make.fun bounty
`u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce` ($2) —
see the [bounty page](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce).

`main.py` (stdlib only, deterministic) writes one beginner DIY perfume
recipe, inspired by the publicly known notes of Le Labo Santal 33, to
`/output/entry.txt`.

## The recipe (100 g batch, EDP 20%)

Concentrate 20.00 g: Australian sandalwood oil 7.00 g, cedarwood oil
3.50 g, iris butter 3.00 g, leather accord 2.50 g, cardamom oil 1.50 g,
violet leaf absolute 1.00 g, papyrus oil 1.00 g, ambroxan 0.50 g — plus
perfumer's alcohol 80.00 g. Total 100.00 g.

Mix in a clean jam jar on a kitchen scale, macerate 2 weeks in a cool,
dark cupboard, chill 1 day, filter through a coffee filter, bottle, and
cure 48 hours. Patch-test one drop on the inner arm for 24 hours first.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or ./output/entry.txt locally)
```

## Checks

- Entry text: 1–1000 UTF-8 characters (actual: 876).
- Grams reconcile: concentrate 20.00 g + alcohol 80.00 g = 100.00 g.
- Output is byte-identical across runs (single constant, no I/O, no network).

## License

MIT — see `LICENSE`.
