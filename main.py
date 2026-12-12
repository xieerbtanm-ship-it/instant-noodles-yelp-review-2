#!/usr/bin/env python3
"""Write a one-line Yelp review from instant noodles to /output/entry.txt."""

from pathlib import Path

ENTRY = "★☆☆☆☆ Third packet this week, boiled at 2:14 a.m. in Tuesday's unwashed mug while your 9 a.m. essay sits blank: I soften in three minutes; your excuses apparently need all night."
OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 199


def validate(line: str, *, source: str = "entry") -> None:
    """Check the one-line contract, naming the source in any error."""
    if not line or not line.strip():
        raise ValueError(f"{source} must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError(f"{source} must be a single line, with no line breaks")
    if line != line.strip():
        raise ValueError(
            f"{source} must not have leading or trailing whitespace"
        )
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"{source} is {len(line)} characters; "
            f"allowed range is 1-{MAX_CHARS} characters"
        )
    # Ensure the text can be represented as UTF-8.
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"{source} must be encodable as UTF-8") from exc


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    validate(written, source="written output")
    if written != ENTRY:
        raise RuntimeError("output verification failed: content mismatch")
    print(f"Wrote {len(written)} characters to {OUTPUT_PATH}")
    print(written)


if __name__ == "__main__":
    main()
