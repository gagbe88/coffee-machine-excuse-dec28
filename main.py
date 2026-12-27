"""Contest entry: the coffee machine's excuse for dragging its feet on a Monday morning."""

import os

LINE = (
    "It's Monday. My grinder is fine; my spirit is at 40 percent. "
    "Give me a moment to warm up \u2014 emotionally first, then the water."
)


def main() -> None:
    print(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
