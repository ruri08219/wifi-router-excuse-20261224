"""Wi-Fi router excuse entry.

Writes one line (137 characters) to /output/entry.txt as UTF-8, with no
trailing newline. The router, in its own deadpan device logic, admits it
dropped the call on purpose: it overheard the words "we need to talk",
panicked, and cut the connection because routing packets is its job and
handling a breakup is not -- with its red status light as the punchline.
"""

import os

ENTRY = (
    "I heard 'we need to talk,' panicked, and dropped your call "
    "— I route packets, not breakups, and my status light was "
    "already blinking red."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
