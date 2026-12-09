#!/usr/bin/env python3
"""Writes the entry line to /output/entry.txt."""

SENTENCE = "Yes — $150K by 2027, because every cycle's 'this time is different' crowd keeps buying the top while the ETFs quietly buy the bottom. The suits arrived; the volatility just got a tie."

def main():
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
