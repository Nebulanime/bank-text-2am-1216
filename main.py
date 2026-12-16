"""Write the 2 A.M. bank text bounty entry to /output/entry.txt."""

import os

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 179

ENTRY_TEXT = (
    "You bought a $120 weighted blanket at 2 a.m. I now weigh $38. "
    "We're both under pressure, but only one of us is cozy."
)


def validated_entry() -> str:
    """Return the entry text after enforcing the bounty constraints."""
    if not ENTRY_TEXT.strip():
        raise ValueError("entry text must not be empty")
    if "\n" in ENTRY_TEXT or "\r" in ENTRY_TEXT:
        raise ValueError("entry text must be a single line")
    if len(ENTRY_TEXT) > MAX_CHARS:
        raise ValueError(f"entry text exceeds the {MAX_CHARS}-character limit")
    return ENTRY_TEXT


def main() -> None:
    """Write the validated entry without a trailing newline."""
    text = validated_entry()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
