"""The End Is Nigh: Funniest Doomsday Prediction.

Writes a single-line doomsday prediction (a date plus a short funny reason)
to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
import stat

ENTRY = "March 14, 2044: on Pi Day the universe runs out of digits, hits a rounding error, and collapses in a divide-by-zero crash."


def main():
    # Gate: UTF-8 text, 1-200 characters, not only whitespace, single line.
    assert isinstance(ENTRY, str)
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    ENTRY.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    # Read back what was written and confirm it is exactly the gated entry.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY, "entry.txt differs from the gated entry"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
