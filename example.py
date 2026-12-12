"""Check two edits for overlap."""
import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parent / "skills/interfusion-portal/plan.py"), run_name="__main__")
