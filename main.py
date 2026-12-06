#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — one-line forecast entry.

Writes a single line (1-140 chars) forecasting how chaotic the 2027
economic crisis will be, to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./output/entry.txt when the variable is unset).
"""
import os

LINE = "In the 2027 crisis, the pawnshop queue starts at 5 a.m., a wedding ring buys a week's rice, and the clerk says: 'Everyone's selling.'"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of 1..140"
    # No trailing newline: the gate counts every byte, and an exact tie on
    # win rate goes to the smaller text — so the file is exactly the line.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"entry written: {len(text)} chars, {len(text.encode('utf-8'))} bytes")

if __name__ == "__main__":
    main()
