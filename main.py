"""The End Is Nigh: Funniest Doomsday Prediction — entry writer.

Writes a single line naming the day the world ends, with a short funny
reason, to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).

Push-rebuild (v2): the solstice ice-cream-van line beat the v1 Pi Day line
4-0 in a blind head-to-head grid (both Groq judges, both label orders,
margins 3/4/4/4) and beat the subscription challenger on an agy Gemini 4
tiebreak in both orders. The entry is 169 characters; the kit gate is 1-200.
"""

import os

ENTRY = (
    "June 21, 2031: the sun sets on the longest day of the year and "
    "forgets to come back, and the last sound on Earth is the ice-cream "
    "van still playing its tune in the dark."
)


def main():
    # Gate: the kit's sealed scorer requires 1-200 UTF-8 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} outside 1-200"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert ENTRY.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

    # Round-trip check: what was written is exactly the gated entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "round-trip mismatch"


if __name__ == "__main__":
    main()
