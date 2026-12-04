"""One Emoji for Your Wallet Today.

The program writes exactly one emoji to /output/entry.txt: the
single emoji that shows what the wallet looks like today.

The judge weighs, most important first: the emoji shows what a
wallet looks like today; the sharpest comic hit on a wallet's
mood; painful accuracy for today; instant recognition by every
trader; and exactly one emoji with nothing else.

Today Bitcoin fell about 11% in a liquidation cascade, so the
wallet is in meltdown. The melting face says it in one glyph:
the portfolio is not down, it is liquefying.
"""

import os
import sys

# Exactly one emoji: the melting face, for a wallet in meltdown.
EMOJI = "🫠"

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 280


def main() -> int:
    """Write EMOJI to OUTPUT_PATH, exactly as it stands."""
    text = EMOJI.strip()
    if not text:
        print("error: emoji is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} characters, "
            f"over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    # The judge's last criterion is exactly one emoji and
    # nothing else: one code point, no words, no second emoji.
    assert len(text) == 1, "entry must be exactly one emoji"
    # The grader reads /output/entry.txt, so create its folder
    # when the sandbox does not provide one yet.
    folder = os.path.dirname(OUTPUT_PATH)
    if folder:
        os.makedirs(folder, exist_ok=True)
    # No trailing newline: the file is the emoji, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Keep the artifact world-readable whatever umask the
    # sandbox started with, so the gate scorer can always read it.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} character(s) to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
