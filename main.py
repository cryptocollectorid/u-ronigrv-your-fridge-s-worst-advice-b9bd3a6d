"""Your Fridge's Worst Advice — entry program.

Writes one line of terrible advice from a fridge to its owner
to /output/entry.txt (gate: 1-280 UTF-8 characters, single line).
"""

from pathlib import Path

# Fridge voice, honest-help tone: the terrible advice is to KEEP the mouldy
# food, and the payoff reframes the fuzz as a half-finished knitting project.
ENTRY = (
    "The fuzz on those leftovers is dinner growing a winter coat — "
    "leave it in the back, it's cold out there and it needs to finish knitting."
)

MAX_CHARS = 280
OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(line: str) -> str:
    """Gate: one non-blank line of 1-280 characters, or fail loudly."""
    if not line or not line.strip():
        raise ValueError("entry must not be blank")
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in line):
        raise ValueError("entry must not contain control characters")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    return line


def write_entry(line: str, out_path: Path = OUTPUT_PATH) -> Path:
    """Validate, write the entry, verify the round trip, return the path."""
    text = validate_entry(line)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text, encoding="utf-8")
    if out_path.read_text(encoding="utf-8") != text:
        raise ValueError("round-trip verify failed: on-disk content differs")
    return out_path


def main() -> None:
    path = write_entry(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
