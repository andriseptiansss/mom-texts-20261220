#!/usr/bin/env python3
"""Writes one mom-just-learned-to-text message to /output/entry.txt."""

import os

LINE = (
    "HI EVERYONE THIS IS MOM. DON'T TELL YOUR BROTHER, "
    "HE'S GETTING THE $50. YOU'RE GETTING SOCKS AGAIN"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
