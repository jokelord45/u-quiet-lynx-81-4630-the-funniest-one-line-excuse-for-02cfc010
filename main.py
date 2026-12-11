#!/usr/bin/env python3
"""Write the one-line excuse for being late to /output/entry.txt."""

import os

# Courtroom framing: snooze "showed up" on its exact nine-minute cycle,
# which is more reliability than the sleeper's willpower ever managed.
LINE = (
    "Sorry — my snooze button won custody this morning; "
    "it showed up every nine minutes, unlike my willpower."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
