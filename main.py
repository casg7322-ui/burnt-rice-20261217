import os
from pathlib import Path

TEXT = (
    "1. Off heat, stand pot in 2cm cold water 2 min; do not stir, so scorching stops.\n"
    "2. Spoon pale rice into a warm bowl, stopping 2cm above base at first tan grains; never scrape.\n"
    "3. Lay dry bread on top, cover 5 min to absorb burnt smell, discard it, fluff with a fork.\n"
)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
