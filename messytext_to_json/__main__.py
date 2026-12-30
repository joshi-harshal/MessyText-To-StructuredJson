"""Entry point so the project can be run with ``python -m messytext_to_json``."""

from __future__ import annotations

from .cli import main

if __name__ == "__main__":
    raise SystemExit(main())
