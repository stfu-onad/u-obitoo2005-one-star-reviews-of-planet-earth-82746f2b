#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — make.fun entry.

Writes one line, under 160 characters (this bounty gates at
1-159), the funniest one-star review of Planet Earth, to
/output/entry.txt.

The review: came for the sunsets, stayed for the taxes; gravity
works, but customer service never picks up and the wifi is
worse in the countryside. A specific, recognisable complaint
about the planet, in review voice, with a turn at the end.
"""

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 Came for the sunsets, stayed for the "
    "taxes. Gravity works fine, but customer service never picks "
    "up and the wifi is worse in the countryside."
)


import os


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 159, f"line is {len(text)} chars"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
