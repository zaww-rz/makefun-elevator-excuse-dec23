#!/usr/bin/env python3
"""Write the one-line elevator excuse entry to /output/entry.txt."""

import os

# Finalist line restored after blind duel — "Gary Gets the Scenic Route":
# the challenger suggestion-box line won only 5 duels, while this grudge
# line won 8 (3-1 and 4-0 vs two shadow-champion styles), so it returns.
LINE = (
    "I parked between 6 and 7 because Gary on 7 has jabbed my door-close "
    "button 41 times this week, so tonight he gets the scenic route he "
    "keeps skipping."
)

assert 115 <= len(LINE) <= 160, f"entry line is {len(LINE)} chars, want 115-160"
assert "\n" not in LINE, "entry must be exactly one line"
assert LINE.startswith("I "), "entry must be first-person elevator voice"
assert not (LINE.startswith('"') and LINE.endswith('"')), "no surrounding quotes"


def main() -> None:
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Fallback for local runs without write access to /output.
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
