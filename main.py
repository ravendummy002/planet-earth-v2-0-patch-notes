"""Planet Earth v2.0 patch notes entry.

Writes a single changelog line for Planet Earth v2.0 to /output/entry.txt.
"""

import os

ENTRY = (
    # Gate: one line, 1-180 chars, UTF-8, not only whitespace.
    "v2.0: Fixed leap seconds. "
    "Regression: the Moon now drifts 3.8 cm/year and nobody filed a ticket. "
    "Known issue: time zones still refuse to agree."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
