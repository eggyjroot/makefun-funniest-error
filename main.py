"""Funniest Error Message entry: writes the one-sentence error message to /output/entry.txt."""
from pathlib import Path

ENTRY = "ERR_421: Your 'love you too' reached the work group chat, and unsending it now requires a meeting."

def main() -> None:
    # Competition gate: /output/entry.txt must be 1-180 characters;
    # the brief asks for one sentence of at most 25 words.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} chars, gate is 180"
    assert len(ENTRY.split()) <= 25, f"entry is {len(ENTRY.split())} words, brief cap is 25"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
