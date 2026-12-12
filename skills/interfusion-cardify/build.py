NAME = "Cardify"
"""Build an offline review in the current directory."""
import base64
import hashlib
import json
import os
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def render(cards):
    if type(cards) is not list or not cards or len(cards) > 1000:
        raise ValueError("Use 1–1000 cards per review.")
    for card in cards:
        keys = {"question", "detail", "choices"}
        if NAME == "Pagify":
            keys.add("pin")
        if type(card) is not dict or set(card) != keys:
            raise ValueError("Match the example fields.")
        if "pin" in card:
            pin = card["pin"]
            if type(pin) is not list or len(pin) != 2 or not all(
                    type(x) in (int, float) and 0 <= x <= 100 for x in pin):
                raise ValueError("Use two percentages for the pin.")
        pair = card["choices"]
        if type(pair) is not list or len(pair) != 2 or pair[0] == pair[1]:
            raise ValueError("Supply two different choices.")
        for text in [card["question"], card["detail"], *pair]:
            if type(text) is not str or not text.strip() or len(text) > 1000:
                raise ValueError("Use short nonempty labels and text.")
    data = json.dumps(cards).replace("<", r"\u003c")
    photo = ""
    if NAME == "Pagify":
        with (ROOT / "page.png").open("rb") as f:
            raw = f.read(8388609)
        if not raw.startswith(b"\x89PNG\r\n\x1a\n") or len(raw) > 8388608:
            raise ValueError("Supply a PNG up to 8 MiB.")
        photo = '<figure><img alt="Page for review" src="data:image/png;base64,' + base64.b64encode(raw).decode() + '"><b>1</b></figure>'
    key = hashlib.sha256((NAME + data + photo).encode()).hexdigest()
    template = (ROOT / "review.html").read_text(encoding="utf8")
    return template.replace("@NAME@", NAME).replace("@KEY@", key).replace("@PHOTO@", photo).replace("@DATA@", data)


def main():
    with (ROOT / "example.json").open("rb") as f:
        raw = f.read(1048577)
    if len(raw) > 1048576:
        raise ValueError("Keep example.json under 1 MiB.")
    html = render(json.loads(raw.decode("utf8")))
    target = Path(NAME.lower() + ".html")
    with tempfile.NamedTemporaryFile(dir=".", delete=False) as tmp:
        temp = Path(tmp.name)
    try:
        temp.write_text(html, encoding="utf8")
        if target.is_symlink() or (target.exists() and (
                not target.is_file() or target.stat().st_size != temp.stat().st_size
                or target.read_bytes() != temp.read_bytes())):
            raise ValueError("Move the previous HTML file first.")
        if not target.exists():
            os.link(temp, target)
    finally:
        temp.unlink(missing_ok=True)
    print("Open", target)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, RecursionError) as e:
        raise SystemExit(str(e) if type(e) is ValueError else "Check JSON, assets and folder permissions.")
