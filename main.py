import os
from pathlib import Path

ENTRY = (
    "$46,420 Friday: Dec 15 PPI and Dec 17 ECB keep the Fed hawkish while "
    "IBIT shed $75.8M Friday; break $45,649 and Strategy's premium takes "
    "the first wound."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
