"""Write a single UTF-8 forecast line to the configured output directory.
The concrete 40% rent increase and spoken euphemism make it memorable.
"""

import os
from pathlib import Path


LINE = "In 2027 my landlord raised rent 40% and called it a vibe adjustment."

if not LINE.strip():
    raise ValueError("The entry line must not be empty or whitespace-only.")
if len(LINE) > 140:
    raise ValueError("The entry line must be at most 140 characters.")

output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_bytes(LINE.encode("utf-8"))
