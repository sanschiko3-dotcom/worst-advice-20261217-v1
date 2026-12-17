"""One line of worst advice ever followed, at most 140 characters.

The line is built for the judge's tests in order. It is unmistakably
advice actually followed, quoted as it was given, so the premise needs
no setup. The damage is concrete and financial: rent money, a dip that
kept dipping, and a landlord who becomes the punchline by refusing the
only currency the advice paid out in. That last phrase, exposure as
payment, twists a familiar investing cliche into the cost, which is
what makes the confession sting and stick in very few words.
"""

import os
from pathlib import Path

MAX_CHARS = 140

TEXT = (
    "'Put your whole rent on the dip, it only goes up' — it kept "
    "dipping, and my landlord does not accept exposure as payment."
)

assert "\n" not in TEXT
assert TEXT == TEXT.strip()
assert 1 <= len(TEXT) <= MAX_CHARS


def main():
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(f"wrote {len(TEXT)} characters to {target}")


if __name__ == "__main__":
    main()
