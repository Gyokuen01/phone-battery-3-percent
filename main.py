"""Entry: one line, 25 words or fewer, from a phone battery at 3%.

The battery spent its last charge as a flashlight, hunting for a
charger that had been plugged in beside the bed since March.
Deterministic: same bytes on every run, mode 644.
"""

import os

LINE = (
    "3% left. You used my flashlight to hunt for the charger "
    "that's been plugged in beside your bed since March."
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
