#!/usr/bin/env python3
"""The Best Meal You Ever Had — v6.

A single deterministic program: it writes one Indonesian sentence, at most
200 characters, about the best meal the entrant ever had, to /output/entry.txt.
No randomness, no network, no input — the same sentence every run.
"""

import pathlib

SENTENCE = "Di hari ulang tahun kakek, aku makan ayam goreng di atas makamnya, minyaknya merembes ke koran pembungkusnya, karena katanya piknik selalu mengalahkan doa."


def main() -> None:
    assert len(SENTENCE) <= 200, "entry must be at most 200 characters"
    output = pathlib.Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
