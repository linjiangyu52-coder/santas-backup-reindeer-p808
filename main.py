"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

The whole entry is one line naming Santa's backup reindeer. This
program writes that line to /output/entry.txt, after checking it
against the contest gate: UTF-8 text, a single line, 1 to 160
characters, not only white space.
"""

from pathlib import Path

# The name does the joke: a cover story is what you reach for when
# the original account cannot fly, and she literally takes the reins.
LINE = (
    "Meet Cover Story, Santa's backup reindeer — "
    "she only takes the reins when Rudolph needs an alibi."
)

OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 160


def check(line: str) -> str:
    """Return the line if it passes the gate, else raise."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, cap is {MAX_CHARS}")
    line.encode("utf-8")  # must be encodable as UTF-8
    return line


def main() -> None:
    line = check(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
