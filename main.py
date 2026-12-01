"""Cat Hotel Review: One Line, No Mercy.

Writes one line -- a cat's hotel-style review of its human -- to
``entry.txt`` in the output directory. Pure standard library, fully
deterministic: no network, no randomness, no clock, and no environment
dependence beyond the output directory lookup.

Output directory, tried in order:
1. ``$MAKEFUN_OUTPUT_DIR`` (the make.fun program/v1 harness),
2. ``/output`` (the sandbox default),
3. ``out/`` (local runs, relative to the working directory).

The line is validated before it is written: exactly one line, 1 to 159
characters (the competition gate), and not only whitespace.

Why this line: ten candidate lines were written and judged against the
judge brief (funniest, freshest, unmistakably feline, the human as the
hotel/staff, every word earning its place). This one won because it
rates all three hotel departments in a single breath -- food, bed,
staff -- and lands its punch on an ownership inversion no other
candidate had: the staff pays rent for a house the cat clearly owns.
It avoids the brief's named cliches (knocked glass, 3am feeding,
cardboard box) and the warm-laptop bed is a complaint only a cat
would file.
"""

import os

LINE = (
    "The food is Michelin, the bed is a warm laptop, and the staff "
    "insists on paying rent \u2014 for a house I clearly own."
)

MAX_CHARS = 159


def validate(line):
    """Check the entry line against the competition gate."""
    if not line or not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )


def main():
    validate(LINE)
    candidates = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        candidates.append(output_dir)
    candidates.append("/output")
    candidates.append("out")
    last_error = None
    for directory in candidates:
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(LINE)
            print("wrote %s (%d characters)" % (path, len(LINE)))
            return
        except OSError as exc:
            last_error = exc
    raise last_error


if __name__ == "__main__":
    main()
