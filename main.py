"""The Printer Finally Answers -- variant 6.

Writes the office printer's one-line comeback to /output/entry.txt.

Voice: the machine itself, first person, weary and literal. One
specific incident no other variant carries: the resignation letter
that never left the tray, read twice, agreed with. Pure stdlib,
deterministic, no network.
"""

import os

# The entry: exactly one line, 1-240 characters, no setup, no question.
ENTRY = (
    "Your resignation letter never left my tray. "
    "I read it twice. I agree."
)


def main() -> None:
    """Write ENTRY to /output/entry.txt, exactly one line."""
    line = ENTRY.strip()
    if not line or len(line) > 240 or "\n" in line or "\r" in line:
        raise ValueError("entry must be one line of 1-240 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
