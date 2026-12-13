import os
from pathlib import Path

ENTRY = "$49,150 Friday: Fed's Dec 9 hike crowded shorts below $48,400; their stop cascade, not buyers, drags BTC to $49,100. Below $46,900, I'm wrong."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
