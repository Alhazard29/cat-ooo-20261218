#!/usr/bin/env python3
"""Write the cat's out-of-office auto-reply to /output/entry.txt.

The reply is a single UTF-8 line of at most 200 characters, as the
competition brief requires. The output directory is only created if
missing; its ownership and permissions are left untouched.
"""

from pathlib import Path

# Delegation is the joke: a self-important cat manager, a precise
# paperwork-sitting appointment, and a closing flip at the human's expense.
ENTRY = (
    "Out of office until Thursday. Meetings go to the goldfish, deadlines "
    "to the dog, paperwork to me — I sit on it at 5:17 p.m. "
    "One of us is already outperforming my human."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 200


def render(entry: str) -> str:
    """Return the entry as one newline-terminated line, validating it first."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    return entry + "\n"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(render(ENTRY), encoding="utf-8")
    OUTPUT_PATH.chmod(0o644)


if __name__ == "__main__":
    main()
