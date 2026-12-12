import json
import subprocess
import sys
import tempfile
from pathlib import Path

root = Path(__file__).resolve().parent
sample = json.loads((root / "example.json").read_text())


def run(data, expected=0):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder, "input.json")
        path.write_text(json.dumps(data))
        p = subprocess.run([sys.executable, "-B", root / "plan.py", path, "--inspect"],
                           cwd=folder, capture_output=True, text=True)
        assert p.returncode == expected, p
        assert list(Path(folder).iterdir()) == [path]
        event = json.loads(p.stdout)
        assert bool(event["error"]) == bool(expected)
        return event.get("result")


for bad in (None, {}, [], dict(sample, extra="invalid")):
    run(bad, 2)
assert run(sample)["count"] == 0
sample["signals"]["idle"] = .45
assert run(sample)["count"] == 2
sample["signals"]["pressure"] = True
assert run(sample)["count"] == 0
run(dict(sample, job={"cpu": 0, "mb": 20}), 2)
run(dict(sample, signals=dict(sample["signals"], idle=2)), 2)
print("Idle, pressure and validation passed")
