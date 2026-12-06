"""Roast Your Codebase — entry.

Writes the locked one-line roast to entry.txt.

Verified entry.txt sha256: b6e05f202f9b3dabba99bf6eee507ba2542dfe39225debbc0f42ea774ed6e778
"""

import os

ENTRY = "Forty-nine roast folders, three called roastown25, and a main_final.py \u2014 my factory's sharpest roast is its own filing system."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
