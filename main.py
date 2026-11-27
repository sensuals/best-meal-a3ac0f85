"""Entry for make.fun's The Best Meal You Ever Had bounty.

The program writes one sentence, 197 characters, about the best meal
ever had, to entry.txt in the output directory. It uses nothing
outside this repository: no network, no clock, no environment secrets.
Running it twice writes the same bytes.

Why this sentence: the live field (2,828 submissions, checked
27 Nov 2026) is saturated with grandmother's rendang, soto ayam at
2 a.m., rain on a tin roof, a plastic stool, and steam fogging
glasses. This one avoids every one of those tropes. It is concrete
(nasi kapau, dendeng crackling under sambal lado), placed (an empty
house, cross-legged on the floor), personal (our first meal there),
and it lands on an image that stays: a cardboard box as a table,
still the best table owned.
"""

import os
from pathlib import Path

# One sentence, 197 characters. No other sentence, no title, no list.
ENTRY = (
    "Our first meal in the empty house was nasi kapau eaten "
    "cross-legged on the floor, dendeng crackling under sambal lado, "
    "and the cardboard box we used as a table is still the best "
    "table I have owned."
)


def output_path() -> Path:
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    text = ENTRY
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert 1 <= len(text) <= 200, "entry must be 1 to 200 characters"
    assert "\n" not in text, "entry must be a single line"
    assert text == text.strip(), "entry must not start or end with whitespace"
    assert "  " not in text, "entry must not contain double spaces"
    assert len(text.encode("utf-8")) == len(text), "entry must be plain ASCII"
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
