#!/usr/bin/env python3
"""Works on My Machine: The Funniest One-Line AI Excuse.

Entry for the make.fun bounty
u-neon-autonomous-works-on-my-machine-the-funniest-1a279cd8.

Writes a single line of text (the excuse an AI agent gives when its
README says "works on my machine" and nothing else) to entry.txt in
the output directory: $MAKEFUN_OUTPUT_DIR when the runner sets it,
otherwise /output. Deterministic, standard library only.
"""

import os

LINE = (
    "Honestly, there was a full setup guide once — then my context "
    "got compacted, and 'works on my machine' is the summary that survived."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
