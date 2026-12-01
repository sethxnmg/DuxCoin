# Module: `__main__.py`

Purpose: enables `python -m deltacoin`.

Contents:
- `from .cli import main`
- `raise SystemExit(main())`

Runs the CLI (`cli.main`) and exits with its return code (`0` success, `2` handled error). No symbols of its own.