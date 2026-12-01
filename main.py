"""The funniest thing a washing machine would say.

Writes one short first-person line from the machine to
``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).

The line is a fixed, deterministic string: no randomness, no network,
no input. Stdlib only.
"""

import os

# The entry: the sock-thief story, flipped. The sock did not get lost;
# it eloped with a coin in the lint trap, and the machine officiated.
# Every prop (sock, coin, lint trap) lives inside the drum, the voice
# is smug and theatrical from the first word, and the turn lands in
# the second sentence.
ENTRY = (
    "Your left sock didn't get lost. "
    "It eloped with a coin in the lint trap, "
    "and I officiated the wedding."
)


def main() -> None:
    """Write the entry line to <output dir>/entry.txt."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
