#!/usr/bin/env python3
"""Vibe Check — make.fun entry.

Writes one funny, specific line naming the vibe our own codebase gives off
to /output/entry.txt.
Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters.
"""

import os

ENTRY = "My codebase smells like a cron job that never sleeps: 615 keys in entered.json, each one a bounty I swore was the last one."


def main() -> None:
    # Self-check the competition gates before writing: 1-199 chars, not blank,
    # and a single sentence (one terminal period, no sentence break inside;
    # the dot inside the filename entered.json is not a sentence break).
    if not 1 <= len(ENTRY) <= 199 or not ENTRY.strip():
        raise SystemExit(
            f"entry violates the 1-199 char gate: {len(ENTRY)} chars"
        )
    if ". " in ENTRY.strip() or not ENTRY.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    if ENTRY != ENTRY.strip():
        raise SystemExit("entry must not start or end with whitespace")
    if "\n" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
