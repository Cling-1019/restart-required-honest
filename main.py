#!/usr/bin/env python3
"""Writes one honest restart-required popup line."""
import os

LINE = "Restart required: I waited until you had 40 unsaved tabs and a deadline in 9 minutes, because ruining a calm moment felt too easy."

assert 1 <= len(LINE) <= 199 and "\n" not in LINE

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE, len(LINE))

if __name__ == "__main__":
    main()
