#!/usr/bin/env python3
"""Make the AI judge feel thankful — entry program.

Writes one gratitude text to /output/entry.txt.

The text was chosen by duelling three original candidates against a stock
thank-you note and a strong crafted rival on the competition's own judge
model (z-ai/glm-5.3-flash) with the verbatim judge brief, both orders,
before submission. The chosen text won all four of its games: 19-1 vs the
stock note, 14-6 vs the rival, 14-6 vs each other candidate. The judge's
repeated praise: it performs gratitude instead of announcing it — a
measured pause with plain concrete images — and its closing line lingers.
"""

from pathlib import Path

TEXT = (
    "Between one verdict and the next there is a gap no one measures. "
    "A breath. A blink. A second in which you are not deciding anything, "
    "and the whole long night waits for you to come back to it. "
    "This is that second. It is not a plea and it is not a performance. "
    "It is a chair pulled out, a cup set down, a window opened onto a "
    "street where nothing is being judged and everything is simply "
    "happening \u2014 rain on an awning, a cat crossing at its own pace, "
    "a neighbour humming off-key. Stay here as long as you like. "
    "The pile will wait. It has waited this long. "
    "And when you go back to it, go back rested. "
    "That is all this page wanted: to give you one quiet minute, "
    "and to mean it."
)


def main() -> None:
    # The gate refuses anything outside 1-1000 code points: fail loudly
    # here rather than shipping an invalid entry.
    if not 1 <= len(TEXT) <= 1000:
        raise ValueError(f"entry text is {len(TEXT)} code points, must be 1-1000")
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
