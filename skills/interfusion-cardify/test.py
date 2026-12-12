import json
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
import build

cards = json.loads((build.ROOT / "example.json").read_text())
with tempfile.TemporaryDirectory() as folder:
    for _ in range(2):
        subprocess.run([sys.executable, "-B", build.__file__], cwd=folder, check=True)
    page = Path(folder, build.NAME.lower() + ".html").read_text(encoding="utf8")
    assert page == build.render(cards)
    if build.NAME == "Pagify":
        assert "data:image/png;base64," in page and cards[0]["pin"] == [23, 78]
    else:
        assert len(cards) == 2
    assert "connect-src" not in page and "default-src 'none'" in page
    assert "https://" not in page
cards[0]["question"] = "</script><script>bad()"
assert cards[0]["question"] not in build.render(cards)
for bad in ([], [None], [dict(cards[0], choices=["same", "same"])], [dict(cards[0], pin=[-1, 1])]):
    try:
        build.render(bad)
    except ValueError:
        continue
    raise AssertionError("Invalid review accepted")
print("Offline build, repeat, escaping and validation passed")
