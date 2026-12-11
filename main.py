"""It Works on My Machine: One Line Excuse — make.fun entry.

Writes one line, the excuse that comes right after "it works on my
machine", to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line names the exact thing that differed: the feature only works
when clicked slowly, the way its author clicks when nervous. A normal
human click exposed the missing debounce and created 37 duplicate
orders before lunch.
"""

import os
import sys

LINE = (
    "The feature works if you click slowly, like I do when I'm nervous. "
    "The client clicked it like a normal human. "
    "It created 37 duplicate orders before lunch."
)


def validate(text: str) -> bytes:
    """Gate-check the line exactly the way the sealed scorer does.

    The gate counts UTF-8 characters (1-200), not bytes, and rejects
    text that is only whitespace. One line only: no newline inside.
    """
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text.encode("utf-8")


def main() -> int:
    try:
        data = validate(LINE)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
