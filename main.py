"""Funniest Error Message entry.

Writes one deadpan error line for a real-life mishap to /output/entry.txt.
The code is HTTP 206 (Partial Content): the message "Not ill" to Mum was
delivered in two ranges, the "ill" chunk arrived first and filled the house
with 53 relatives, and the late "not" chunk landed mid-toast, leaving a
bill for 53.
"""
from pathlib import Path

ENTRY = "Error 206 Partial Content: 'Not ill' to Mum; 'ill' arrived first: 53 relatives, 7 soups, Bali-booked; the late chunk 'not' arrived mid-toast; bill for 53."

MAX_CHARS = 180   # competition gate for /output/entry.txt
MAX_WORDS = 25    # brief cap: one sentence, at most 25 words


def check_gate(text: str) -> None:
    """Fail loudly if the entry would break the competition gate."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-{MAX_CHARS}")
    words = len(text.split())
    if words > MAX_WORDS:
        raise ValueError(f"entry is {words} words, brief cap is {MAX_WORDS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> None:
    check_gate(ENTRY)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
