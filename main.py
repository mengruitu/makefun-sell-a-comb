"""Write the make.fun sales pitch for a calendar marketed to a mayfly.

The line uses a practical price and planning nudge, then makes the buyer's
one-day lifespan the late comic turn with "historical era."
"""

from pathlib import Path


SALES_LINE = "Pocket calendar, $4.99—plan your week in advance, before Thursday becomes a historical era, mayfly.".strip()
assert 1 <= len(SALES_LINE) <= 199


output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(SALES_LINE, encoding="utf-8")
