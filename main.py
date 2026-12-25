"""The Human Waiter Premium.

A one line world prediction for 2030.
"""

from pathlib import Path

LINE = (
    "In 2030, fancy restaurants will proudly charge extra for a human waiter "
    "who forgets your order, spills a little water, and doesn't sell your data."
)


def main() -> None:
    """Write the prediction to the entry file and echo it to stdout."""
    if len(LINE) > 180:
        raise ValueError("Prediction exceeds the 180 character limit")
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
