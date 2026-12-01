# Module: `cli.py`

Purpose: argparse command-line interface wrapping `Deltacoin`; prints JSON. Full detail: [full reference](../reference.md#clipy).

## Imports
`argparse`, `json`, `sys`, `pathlib.Path`, `typing.Any`, and `from .core import Deltacoin, WEIGHTS`.

## Functions
- `emit(value) -> None` — print `value` as indented JSON (`ensure_ascii=False`).
- `parser() -> argparse.ArgumentParser` — build parser with global `--db` (default `deltacoin.sqlite3`) and all subcommands: `register`, `verify`, `show`, `list`, `tree`, `score`, `balance`, `list-price`, `listings`, `record-sale`, `price-check`, `price-history`, `token-create`, `token-transfer`, `token-history`.
- `main(argv=None) -> int` — parse, build `Deltacoin(args.db)`, dispatch, emit JSON, return `0`; on `ValueError`/`FileNotFoundError`/`JSONDecodeError` print `error: ...` to stderr and return `2`.

## Subcommand arguments
See the [CLI topic](../topics/cli.md) for every subcommand's positional args and flags.

## Entry
`if __name__ == "__main__": raise SystemExit(main())`.