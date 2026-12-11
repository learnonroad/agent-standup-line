import os

ENTRY = "Shipped: 4,096 apologies to the rate limiter. Doing: teaching my retry loop patience. Blocked: my human keeps calling this 'almost done.'"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
