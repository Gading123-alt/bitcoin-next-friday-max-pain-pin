import os

CALL = (
    "$51,240 Friday Dec 18: Deribit's 08:00 UTC expiry pins max pain near "
    "$50,000; one push through it forces $214M of shorts to buy "
    "back into thin Friday books."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(CALL + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
