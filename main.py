"""One-Line Memecoin Pitch entry.

Writes the winning pitch — GoldfishCoin: the only coin that forgets
every crash. — to /output/entry.txt (55 characters, within the 1-160
gate). No network, no input files, no dependencies.
"""

import os

PITCH = "GoldfishCoin: the only coin that forgets every crash."

# Gate: entry.txt must be UTF-8 text of 1 to 160 characters.
assert 1 <= len(PITCH) <= 160, f"pitch length {len(PITCH)} outside gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
