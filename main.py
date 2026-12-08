#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention - make.fun entry.

Writes a compact, repeatable formula for making AI Shorts (max 280 chars)
to /output/entry.txt: the hook template for the first two seconds, the
caption system, the second-by-second retention beat map applied to the
example Short, the tool chain with exact settings, and how the three locks
carry across a series. Stdlib only, deterministic.
"""

import argparse
import os
import sys

ENTRY = (
    "HOOK 0-2s alarm 06:00, $0\u2192$X; VO 'My AI farmed while I slept"
    "\u2014did it win?' W2W Anton Bold white, yellow $/times=proof, center. "
    "3-8 balance, 9-20 02:00/03:30/05:00 1 line each, 21-25 fail=re-hook, "
    "26-30 payoff+Q. GPT-4o, 11Labs Adam, CapCut 9:16/30fps. Series same "
    "frame/font/Q."
)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output",
        default=None,
        help="Output directory (default: $MAKEFUN_OUTPUT_DIR or /output)",
    )
    args = parser.parse_args(argv)

    out_dir = args.output or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
