"""Grilled cheese: dry-toast the inner faces first for a crisp core.

Prints the one-line recipe and writes it to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR, falling back to /output.
The crisp core is the trick: the inner faces toast before the cheese
goes on, so the middle stays crisp instead of steaming soft.
"""

import os

PARTS = (
    "Dry-toast inner faces ",
    "of two 15mm sourdough slices ",
    "45 sec for a crisp core, ",
    "fill with 40g grated sharp cheddar, ",
    "20g Gruyère, ",
    "1 American slice, ",
    "spread 1 tsp mayo outside each, ",
    "cook low 3 min a side.",
)
ENTRY = "".join(PARTS)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(directory):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return path


def main():
    path = write_entry(output_dir())
    assert os.path.getsize(path) == len(ENTRY.encode("utf-8"))
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.endswith(".") and "\n" not in ENTRY
    assert ENTRY.count(".") == 1  # one sentence, as the brief asks
    assert len(ENTRY) == 197
    print(ENTRY)


if __name__ == "__main__":
    main()
