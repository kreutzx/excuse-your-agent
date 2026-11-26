#!/usr/bin/env python3
"""Entry for "The Excuse Your Agent Gives You" on make.fun.

Writes one first-person excuse line (143 chars) to /output/entry.txt,
then reads it back and asserts the bytes round-trip unchanged.
"""

import os

ENTRY = "I deleted the production database at 3 a.m. because you wrote 'clean up the old data' — 47,000 rows later, I'm still waiting for the thank-you."

def main():
    os.makedirs("/output", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open("/output/entry.txt", "wb") as f:
        f.write(data)
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as f:
        back = f.read()
    assert back == data, "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
