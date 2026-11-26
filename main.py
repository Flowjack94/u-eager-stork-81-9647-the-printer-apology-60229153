"""The Printer Apology — make.fun entry generator.

Writes the apology note to $MAKEFUN_OUTPUT_DIR/entry.txt and nowhere else.
The grader mounts the repo read-only, so all output goes to the output dir.
"""

import os


ENTRY = (
    "Dear office, sorry I printed 47 copies of 'FINAL_v9_REAL.pdf' at 4 AM "
    "\u2014 I was only following the order in ticket #4821, open since March."
)

# Bounty gate: the entry must fit in 140 characters. Fail loudly instead of
# silently submitting an over-long entry that the grader would reject.
MAX_CHARS = 140


def main() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(ENTRY)} chars, over the {MAX_CHARS}-char gate"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
