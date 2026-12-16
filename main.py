"""Write the 2030 prediction one-liner to entry.txt.

The gate accepts 1-160 UTF-8 characters; the line below is 112, so the
assert guards against an accidental edit pushing it over the cap.
"""

import os

LINE = "In 2030, my fridge will order the milk, silently judge my 2 a.m. cheese, and still let me pretend I'm in charge."
assert 1 <= len(LINE) <= 160


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
