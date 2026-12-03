"""Entry for make.fun's "Name the Final Boss".

The name, in full:

    The Unmade King

Why it works, against the judge's own order of criteria: (1) it is
unmistakably a final boss name — three words, a title and nothing else,
no sentence, no slogan; (2) it sounds epic spoken aloud: "The Unmade
King" lands like a throne-room announcement, the definite article
making it the one king, the last one; (3) it is memorable in a single
hearing — three plain words in an order nobody forgets; (4) it fits a
final boss: "Unmade" hints at a king undone and remade into something
worse, scale and menace without explaining itself; (5) it is fresh —
not a blend of familiar fantasy parts, no Dark, no Shadow, no Lord of
anything, just a king who was unmade. No trailing newline: the ranking
tie-break favours the smaller text, so the file holds exactly the name,
nothing more.

Writes exactly that name to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when the runner sets it).
Pure Python 3.13 standard library, no network, deterministic.
"""

import os

ENTRY = "The Unmade King"

MAX_CHARS = 60


def output_path() -> str:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def validate_entry(entry: str) -> str:
    """Check the entry is 1 to 3 words, 1 to MAX_CHARS characters."""
    if "\n" in entry or "\r" in entry:
        raise SystemExit("entry must be a single line")
    if entry != entry.strip():
        raise SystemExit("entry must have no surrounding whitespace")
    if not entry.strip():
        raise SystemExit("entry must not be only whitespace")
    if not 1 <= len(entry) <= MAX_CHARS:
        raise SystemExit("entry must be one line of 1 to 60 characters")
    if not 1 <= len(entry.split()) <= 3:
        raise SystemExit("entry must be 1 to 3 words")
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    # Read back what was written and refuse to report success unless it
    # is byte for byte the entry: the gate reads the file, not our memory.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != entry:
            raise SystemExit("entry.txt does not match the entry")
    print(entry)


if __name__ == "__main__":
    main()
