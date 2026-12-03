#!/usr/bin/env python3
"""One-star review, written by the cat.

The program holds a single short review — a house cat's verdict on its
owner's work-from-home setup — and writes it to /output/entry.txt, where
the bounty scorer picks it up.

The review itself (22 words, 124 characters):

    One star. The standing desk is just a taller place to knock things
    off. The human watched, then billed it as 'productivity.'

The joke: the human's ergonomic upgrade is, from the cat's point of view,
only a taller shelf for knocking things off — and the human stands by,
watches the whole performance, and files it under productivity. The cat
does not ask for a refund. It asks for laps, and gets paperwork instead.
"""

import os

# The cat's verdict, exactly as it goes to the judge.
REVIEW = (
    "One star. The standing desk is just a taller place to knock things off. "
    "The human watched, then billed it as 'productivity.'"
)

# The scorer's gate: /output/entry.txt must be UTF-8 text of 1..130 chars.
MAX_CHARS = 130


def main():
    # Files we create default to world-readable (umask 022 -> mode 644).
    os.umask(0o022)

    if not 1 <= len(REVIEW) <= MAX_CHARS:
        raise SystemExit(
            "review is %d chars, outside the 1..%d gate" % (len(REVIEW), MAX_CHARS)
        )

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(REVIEW)

    # The grader collects outputs as another user (65534:65534), so the
    # file must be world-readable. The /output directory itself is NOT
    # touched here — it is root-owned and chmodding it would fail.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
