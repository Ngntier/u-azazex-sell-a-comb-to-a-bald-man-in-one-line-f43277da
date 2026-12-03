"""One-line sales pitch: an absurd product sold to the person who needs it least.

Writes the pitch to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
from pathlib import Path


def build_pitch() -> str:
    product = "The Garlic-Free Cookbook"
    price = "$24.99"
    hook = "200 recipes, no mirrors required"
    closer = "a vampire bought three, one for every coffin he owns"
    return f"{product}: {price}, {hook} \u2014 {closer}."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    pitch = build_pitch()
    (out_dir / "entry.txt").write_text(pitch + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
