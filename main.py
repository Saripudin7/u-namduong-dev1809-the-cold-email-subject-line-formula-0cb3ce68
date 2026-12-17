# SPDX-License-Identifier: MIT
"""Write a reusable cold-email subject-line formula plus one filled example."""

import os

ENTRY = (
    "Formula: [Name], [number]% of [Company] [audience] [leak] "
    "— worth a [time] look? "
    "Example: Maya, 14% of Acme trial users vanish at checkout "
    "— worth a 2-minute look?"
)


def main() -> None:
    words = ENTRY.split()
    assert ENTRY.strip(), "entry must not be blank"
    assert 1 <= len(ENTRY) <= 280, "gate: entry must be 1-280 characters"
    assert len(words) < 40, "task: formula plus example must be under 40 words"
    assert "[Name]" in ENTRY and "Example:" in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
