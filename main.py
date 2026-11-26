"""Museum of the Year 3000.

The museum label a museum in the year 3000 places next to an ordinary
object from today: a sticky note carrying its owner's password, stuck to
the very machine the password was meant to protect.

Deterministic: no randomness, no clock, no network. Writes exactly one
line (1-200 characters, UTF-8) to /output/entry.txt.
"""

import os

LABEL = "Sticky note, c. 2025. The password, written down and stuck to the machine it was meant to protect."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL)


if __name__ == "__main__":
    main()
