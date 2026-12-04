"""The Headline From Crypto's Last Day - MakeFun entry (Python stdlib only).

Emits a single newspaper headline from crypto's final day into
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

Competition gate: entry.txt is UTF-8 text, 1-200 characters, one line,
not whitespace-only. The headline is checked against the gate before it
is written, then the file is read back and compared byte-for-byte with
the intended text so a corrupt or partial write can never slip through.
"""

import os
import sys

HEADLINE = (
    "BITCOIN DEAD AT 17: Peak $126,000, Final Price $0.00 \u2014 Survived by "
    "3.7 Million Coins Behind Passwords Nobody Remembers"
)

MIN_CHARS = 1
MAX_CHARS = 200


def check_gate(text):
    """Raise ValueError if text violates the entry gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if not text.strip():
        raise ValueError("entry must not be whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def utf8_bytes(text):
    """Length of text in UTF-8 bytes. The gate counts characters, but the
    file on disk is bytes and the headline's em dash takes 3 bytes, so the
    two numbers differ (118 chars vs 120 bytes) and both are worth showing."""
    return len(text.encode("utf-8"))


def describe(text):
    return "%d characters, %d UTF-8 bytes" % (len(text), utf8_bytes(text))


def write_entry(argv):
    """Validate the headline, write entry.txt, verify it round-trips.

    With --check, only validate and report; nothing is written."""
    check_gate(HEADLINE)

    if "--check" in argv:
        print("OK: %s" % describe(HEADLINE))
        print(HEADLINE)
        return 0

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(HEADLINE)

    with open(path, "r", encoding="utf-8", newline="") as fh:
        on_disk = fh.read()
    if on_disk != HEADLINE:
        raise ValueError("round-trip mismatch: file content != headline")
    check_gate(on_disk)

    print("Wrote %s (%s)" % (path, describe(HEADLINE)))
    print(HEADLINE)
    return 0


if __name__ == "__main__":
    sys.exit(write_entry(sys.argv[1:]))
