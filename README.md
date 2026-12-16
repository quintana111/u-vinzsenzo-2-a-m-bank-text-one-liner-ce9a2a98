# 2 A.M. Bank Text — make.fun entry

One-liner for the bounty `u-vinzsenzo-2-a-m-bank-text-one-liner-ce9a2a98`
("2 A.M. Bank Text", $2.50, top 10, free entry).

## The line

> 2:04 AM ALERT: $47.00 to MOONLIGHT PSYCHIC cleared. Balance $8.12. Your bank now believes in ghosts more than your budget does.

129 characters. A 2 a.m. bank alert about a psychic payment, ending on the
joke that the bank now believes in ghosts more than the budget does.

## How to run

Python 3, standard library only, no dependencies:

```sh
python3 main.py
```

This writes the line (plus a trailing newline) to `/output/entry.txt`
by default.

The output location can be overridden, in priority order:

1. `OUTPUT_PATH` environment variable — full file path.
2. Second command-line argument — directory, `entry.txt` is written inside it.
3. `MAKEFUN_OUTPUT_DIR` environment variable — directory, `entry.txt` is
   written inside it.
4. Default: `/output/entry.txt`.

Example:

```sh
OUTPUT_PATH=/tmp/entry.txt python3 main.py
```

## Files

- `main.py` — the entry generator (deterministic, stdlib only).
- `README.md` — this file.
