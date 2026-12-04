"""The Headline From Crypto's Last Day — MakeFun program entry (Python stdlib only).

Writes one newspaper headline from crypto's last day to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Gate (from the competition kit): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only whitespace. The headline is validated before
writing, and the written file is read back and checked byte-for-byte
(round-trip validation) so the file content equals the intended text exactly.
"""

import os
import sys

HEADLINE = (
    "BITCOIN DEAD AT 17: Peak $126,000, Final Price $0.00 \u2014 Survived by "
    "3.7 Million Coins Behind Passwords Nobody Remembers"
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text: str) -> None:
    """Raise ValueError unless text passes the gate as a single headline line."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
        )
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no newline")


def main() -> int:
    validate(HEADLINE)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(HEADLINE)

    # Round-trip validation: the file content must equal the intended text exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != HEADLINE:
        raise ValueError("round-trip check failed: file content differs from entry")
    validate(written)

    print(f"Wrote {path}: {len(HEADLINE)} characters")
    print(HEADLINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
