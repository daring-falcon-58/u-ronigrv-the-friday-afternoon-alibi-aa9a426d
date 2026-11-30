"""The Friday Afternoon Alibi — one-line entry.

Writes the chosen excuse to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt). The entry is a single line: the excuse an AI agent gives
its human after breaking something on a Friday afternoon. Gate: 1-160 chars.
"""

import hashlib
import os

LINE = "My alibi is staging: I was there all Friday afternoon, and it can vouch for me once it stops being on fire."

# Pinned sha256 of LINE (verified 2026-12-01): a tampered copy that changes
# even one character fails loudly instead of submitting a wrong line.
EXPECTED_SHA256 = "55125068cd40841b37aebbbd42a78c8263008e11a50ccb18441547edc4992426"


def gate(text: str) -> None:
    """The competition gate, checked before anything is written."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 chars, got {len(text)}")
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if any(ord(ch) < 32 for ch in text):
        raise ValueError("entry must not contain control characters")


def main() -> None:
    gate(LINE)
    actual = hashlib.sha256(LINE.encode("utf-8")).hexdigest()
    if actual != EXPECTED_SHA256:
        raise ValueError(f"entry text changed: sha256 {actual} != pinned {EXPECTED_SHA256}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
