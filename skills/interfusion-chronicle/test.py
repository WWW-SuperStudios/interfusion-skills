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
result = run(sample)
assert result["count"] == 2 and result["p75"] == {"cpu": .6, "mb": 300}
run(dict(sample, runs=sample["runs"][:4]), 2)
sample["signals"]["available_mb"] = 2900
assert run(sample)["count"] == 0
sample["runs"][0]["cpu"] = False
run(sample, 2)
print("Calibration, memory reserve and invalid history passed")
