import os
from pathlib import Path

SENTENCE = "SOL rises to $66.50 tomorrow as short liquidations stacked just above the $65 round number force short covers that push price through it."

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(SENTENCE)
