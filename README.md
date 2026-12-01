# Deltacoin Prototype

Deltacoin is a **local prototype** for document provenance, W3rk scoring, price checks, and simulated token records. It registers PDF files, records their SHA-256 fingerprints and version trees, applies a demo scoring rubric with capped demo credits, checks reference prices from comparable completed sales, and simulates token records and transfers in a local SQLite database.

> This is a prototype only. Tokens and credits here are simulated records. It is **not** a blockchain, custody system, payment system, or proof of objective value, safety, or market price.

## Repository layout

```
DuxCoin/
├── README.md                 # this file
├── pyproject.toml            # build + package + console-script config
├── .gitignore                # ignored paths
├── w3rk-demo-v1.json         # scoring rubric definition (weights, reward rules)
├── SKILL.md                  # deep-research skill notes (repo artifact, not app config)
├── core.py                   # Deltacoin class: all core logic + SQLite schema
├── cli.py                    # argparse command-line interface
├── __main__.py               # `python -m` entry point
├── __init__.py               # package metadata (__version__)
├── test_core.py              # unittest suite (7 tests)
├── docs/                     # full documentation (see below)
│   ├── reference.md          # single combined API + config reference
│   ├── topics/               # per-topic documentation
│   │   ├── architecture.md
│   │   ├── core.md
│   │   ├── cli.md
│   │   └── configuration.md
│   └── modules/              # per-module documentation (mirrors source files)
│       ├── core.md
│       ├── cli.md
│       ├── __main__.md
│       ├── __init__.md
│       └── test_core.md
├── Deltacoin_ Full Platform Design.md   # background design notes
├── Deltacoin scripted prototype.md      # background design notes
├── Deltacoin Platform Design_ Research-Based Draft.md
├── Deltacoin and W3rk_ Research Review of the Full Design.md
├── Deltacoin_ What Each Practical Point Means and How Sound It Is.md
├── pasted_content*.txt         # background research notes
└── deltacoin-working-repo.zip  # archived snapshot
```

## Quickstart

Requires Python 3.10+.

```sh
# Install in editable mode (adds the `deltacoin` console script)
pip install -e .

# Show all commands
deltacoin --help

# Register a PDF, then verify it
deltacoin register path/to/file.pdf --title "Spec" --category mechanical --license license-v1 --submitter alice
deltacoin verify <document_id>

# Run the test suite
python -m unittest test_core -v
```

If `python` is not on your PATH, use `py -m ...` (Windows) or `python3 -m ...`.

The default database is `./deltacoin.sqlite3`; override with the global `--db` option.

## Documentation index

- [Full reference (all modules + config)](docs/reference.md)
- Topics:
  - [Architecture](docs/topics/architecture.md)
  - [Core API](docs/topics/core.md)
  - [CLI](docs/topics/cli.md)
  - [Configuration](docs/topics/configuration.md)
- Modules:
  - [core.py](docs/modules/core.md)
  - [cli.py](docs/modules/cli.md)
  - [__main__.py](docs/modules/__main__.md)
  - [__init__.py](docs/modules/__init__.md)
  - [test_core.py](docs/modules/test_core.md)