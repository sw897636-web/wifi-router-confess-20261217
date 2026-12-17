import os
from pathlib import Path

ENTRY = "I die nightly so you retype your ex's birthday. Someone here should remember her."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
