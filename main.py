"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one sharp call on ETH for the next trading day to
/output/entry.txt: a direction, one checkable catalyst, and one
exact invalidation price. No network, no randomness, no arguments.
"""

import os

CALL = "Short ETH tomorrow: November CPI at 8:30am ET prints hot, core above +0.2% kills the cut. Invalid above $1,467."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(CALL)
    print("wrote", path, len(CALL), "chars")


if __name__ == "__main__":
    main()
