#!/usr/bin/env python3
"""Write the printer excuse entry to /output/entry.txt."""

import os

ENTRY = "I ate page two of your resume because you called yourself calm under pressure and I wanted proof."


def main():
    # Gate guard: the entry must stay a single line within 1-160 characters.
    if not 1 <= len(ENTRY) <= 160 or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be one line of 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    # Direct write only (no tempfile/rename): the output directory is
    # owned by the runner, so renaming over it is not relied upon.
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
        handle.flush()
        os.fsync(handle.fileno())
    # Force a readable mode regardless of the process umask.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
