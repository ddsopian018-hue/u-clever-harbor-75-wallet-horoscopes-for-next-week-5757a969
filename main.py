"""Wallet Horoscopes for Next Week — one-line horoscope writer.

Writes next week's horoscope for a crypto wallet to entry.txt.

The line is measured, not guessed: 116 characters (gate is 1-140)
and 20 words (gate is at most 20), one exact number (312),
punch on the last beat.
"""

import os

LINE = "Next week your wallet files a formal complaint: opened 312 times, fed nothing since March, and blamed for the crash."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
