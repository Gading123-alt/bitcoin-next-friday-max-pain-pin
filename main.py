import os

ENTRY = (
    "$44,800 by Friday: Dec 18's Bank of Japan hike follows FBTC's $121.4M "
    "exit, forcing the 67.7% long crowd through $46,500 into liquidation; "
    "wrong above $50,272."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
