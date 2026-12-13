"""Your Fridge Light Saw Everything at 3 A.M.

Writes one line (155 characters) to /output/entry.txt: the fridge light's
deadpan report — Mia's birthday cake eaten by hand, the "evening it out"
excuse, Pickles the dog blamed at breakfast, and the icing evidence.
Selected from 24 candidates by pairwise tournament (see dev/candidates.md).
"""

import os

LINE = (
    "3:12 a.m. I lit him eating Mia's birthday cake by hand—"
    "'just evening it out.' Pickles the dog takes breakfast blame. "
    "Icing reads HAPPY BIRTHDAY, minus MIA."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
