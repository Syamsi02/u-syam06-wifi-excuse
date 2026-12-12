"""One-line excuse, in the router's own voice."""

import os

LINE = (
    "Sorry I dropped you — the neighbour microwaved a burrito, "
    "47 devices are screaming at me, and frankly my blinking "
    "light needed a moment to feel something."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass  # local run without a writable /output; the line still prints
    print(LINE)


if __name__ == "__main__":
    main()
