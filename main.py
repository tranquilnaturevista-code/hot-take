#!/usr/bin/env python3
"""Hot Take -- make.fun bounty u-pucuys-hot-take-adf310bb.

Writes exactly one line -- the entrant's most controversial but true
take on AI coding agents, stated as a single sentence with no hedging --
to /output/entry.txt.

The take:

    AI coding agents made writing code free, so the engineers who
    survive are the ones who can still read it.

Why this line: writing code is now near-free, so the scarce skill is
no longer producing code but understanding it. That flips the usual
story (agents make developers faster, or replace them) into a claim
about survival: the developers who keep their edge are the ones who
can still read, review, and reason about code the agent wrote. It is
controversial because it says many developers will not survive the
shift, specific because it names the exact skill (reading code),
defensible because unread agent-written code really is piling up in
real codebases, and tight enough to repeat to a colleague verbatim.

Python 3, standard library only, deterministic, no network.
The output directory is /output, or MAKEFUN_OUTPUT_DIR when set.
"""

import os
import sys

TAKE = (
    "AI coding agents made writing code free, so the engineers "
    "who survive are the ones who can still read it."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TAKE)
    # Self-check: read the file back and verify it holds exactly the
    # take, and that the gate's limits hold (1-199 characters, not
    # only whitespace, exactly one line, one sentence, no hedging).
    # Reading back catches a partial write or an encoding surprise
    # instead of trusting the write.
    with open(path, "r", encoding="utf-8", newline="\n") as f:
        written = f.read()
    if written != TAKE:
        print("error: entry.txt does not match the take", file=sys.stderr)
        return 1
    if not (1 <= len(written) <= 199):
        print(f"error: take is {len(written)} characters, must be 1-199",
              file=sys.stderr)
        return 1
    if not written.strip():
        print("error: take is only whitespace", file=sys.stderr)
        return 1
    if "\n" in written:
        print("error: take must be exactly one line", file=sys.stderr)
        return 1
    if written.count(".") != 1:
        print("error: take must be exactly one sentence", file=sys.stderr)
        return 1
    for hedge in ("maybe", "perhaps", "probably", "might", "could be",
                  "I think", "in my opinion", "sort of", "kind of"):
        if hedge in written.lower():
            print(f"error: take contains hedging ({hedge!r})",
                  file=sys.stderr)
            return 1
    print(f"wrote {path} ({len(written)} characters, "
          f"{len(written.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
