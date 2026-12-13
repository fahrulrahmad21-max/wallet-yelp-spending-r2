"""Write the wallet's one-line Yelp review entry to /output/entry.txt."""

import os

OPENING = "★☆☆☆☆ Carried me everywhere, "
IMPULSE_BUY = "then emptied me at 2 a.m. on a 'limited' hoodie; "
SUBSCRIPTION = "the gym app he hasn't opened since spring "
BILLING = "still bills us monthly. "
CLOSING = "Would not be his wallet again."

EXPECTED_LENGTH = 174


def build_entry() -> str:
    """Assemble the review line from its named parts."""
    return OPENING + IMPULSE_BUY + SUBSCRIPTION + BILLING + CLOSING


def main() -> None:
    text = build_entry()
    assert len(text) == EXPECTED_LENGTH, len(text)
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
    except OSError:
        out_path = "entry.txt"
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
