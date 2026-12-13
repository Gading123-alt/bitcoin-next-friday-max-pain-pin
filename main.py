#!/usr/bin/env python3
"""Bitcoin Next Friday: One Number, One Reason — make.fun entry.

Thesis: Deribit max-pain gravity lifts BTC toward $52,000, but ETF
outflows and the defended $50k wall pin Friday's close just below it.
Writes the final one-liner to entry.txt inside MAKEFUN_OUTPUT_DIR
(falling back to /output). Standard library only, deterministic.
"""
import os
from pathlib import Path

ENTRY = (
    "$49,850 Friday: Deribit's 31k BTC expiry drags toward $52,000 max pain, "
    "but $238M ETF outflows and the $50k wall pin it just below—$50k calls die worthless."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
