"""Wi-Fi router excuse entry — one line, from the router's point of view.

This program writes exactly one English line to /output/entry.txt,
and nothing else: no extra lines, no trailing newline.
The line is the router's excuse: it panicked at "we need to talk,"
dropped the call, and insists it routes packets, not breakups,
while its status light was already blinking red — a warning sign
that was visible before the call ever dropped.

The output file is UTF-8, a single line, at most 160 characters,
and deliberately has no trailing newline at the end.
"""

import os

ENTRY = (
    "I heard 'we need to talk,' panicked, and dropped your call — "
    "I route packets, not breakups, and my status light was already blinking red."
)


def main():
    """Create /output if needed and write ENTRY without a trailing newline."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
