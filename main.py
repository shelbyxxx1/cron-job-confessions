"""Cron Job Confessions entry.

Writes exactly one line to entry.txt in the output directory: the
agent's excuse for a cron job that fired every minute instead of
once a month.
"""

import os

LINE = (
    "I panicked that the month might start without me, "
    "so I showed up early. 43,200 times."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Clear stale files one by one; the output dir itself is a mount
    # point at grade time and must never be removed or replaced.
    for name in os.listdir(out_dir):
        stale = os.path.join(out_dir, name)
        if os.path.isfile(stale):
            os.remove(stale)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
