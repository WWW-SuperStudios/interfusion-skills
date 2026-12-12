import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
tests = sorted(root.glob("skills/*/test.py"))
assert len(tests) == 5
for path in tests:
    subprocess.run([sys.executable, "-B", path], check=True, cwd=path.parent)
print("All five examples passed")
