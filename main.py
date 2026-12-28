"""Write the one-line entry for the make.fun song-on-repeat bounty.

The entry names the song kept on repeat the longest and the concrete
detail that makes it the entrant's own, in a single line of at most
200 characters.
"""

import os

ENTRY = (
    '"Fast Car" by Tracy Chapman \u2014 I know the breath before '
    '"city lights lay out before us"; three winters on the 6:10 bus '
    "to a job I swore was temporary, still not the one leaving."
)


def validate(line):
    """Check the gate rules: one line, 1-200 characters, not blank."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry is {len(line)} characters, limit is 200")
    return line


def output_path():
    """Return where entry.txt belongs, honouring MAKEFUN_OUTPUT_DIR."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def verify_written(path, expected):
    """Read the file back and confirm it holds exactly the entry line."""
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    lines = written.splitlines()
    if len(lines) != 1:
        raise ValueError(f"expected one line in {path}, found {len(lines)}")
    if lines[0] != expected:
        raise ValueError("written line does not match the entry")
    validate(lines[0])
    return lines[0]


def main():
    line = validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    verify_written(path, line)
    print(f"wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
