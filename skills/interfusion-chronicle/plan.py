"""Local, single-request planner. Only validated numeric values and indexes reach the trace."""
import argparse
import json
import math
import os
import re
import sys
import time
from pathlib import Path


def require(condition, reason="Check the input against example.json."):
    if not condition:
        raise ValueError(reason)


def fields(obj, keys):
    require(type(obj) is dict and set(obj) == set(keys.split()))


def number(n, minimum=0):
    require(type(n) in (int, float) and math.isfinite(n) and n >= minimum)
    return n


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "Remove duplicate fields.")
    return obj


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, default=Path(__file__).with_name("example.json"))
    if "live" in globals():
        parser.add_argument("--live", action="store_true", help="Replace fixture signals with local estimates")
    view = parser.add_mutually_exclusive_group()
    view.add_argument("--developer", action="store_true")
    view.add_argument("--inspect", nargs="?", const="", metavar="SEARCH")
    args = parser.parse_args()
    start = time.time_ns()
    event = dict(version=1, trace=str(start), at_ns=start, source="file", target=TASK,
                 retries=0, cost=0, error=None)
    try:
        require(args.file.is_file(), "Supply a readable local JSON file.")
        with args.file.open("rb") as stream:
            data = stream.read(1048577)
        require(len(data) <= 1048576, "Split input into files of at most 1 MiB.")
        payload = json.loads(data.decode("utf8"), object_pairs_hook=unique)
        if getattr(args, "live", False):
            event["source"] = "file + system"
            require(isinstance(payload, dict))
            payload["signals"] = live()
        event["result"], event["input"] = plan(payload)
    except (OSError, ArithmeticError, RecursionError, KeyError, TypeError, ValueError, RuntimeError) as exc:
        event["error"] = str(exc) if type(exc) is ValueError and str(exc).startswith(
            ("Check ", "Supply ", "Split ", "Remove ", "Local ")) else "Check input format, permissions and local readings."
    event["duration_ns"] = time.time_ns() - start
    if args.inspect is not None:
        raw = json.dumps(event, allow_nan=False)
        if args.inspect.lower() in raw.lower():
            print(raw)
    else:
        print(event["error"] or event["result"]["summary"], file=sys.stderr if event["error"] else sys.stdout)
        if args.developer:
            print({k: v for k, v in event.items() if k != "input"})
    return 2 if event["error"] else 0

import subprocess


def reading(*args):
    try:
        return subprocess.check_output(args, timeout=3, stderr=subprocess.DEVNULL, text=True)
    except subprocess.SubprocessError:
        raise ValueError("Local probe failed. Retry without --live.") from None


def live():
    cores = os.cpu_count()
    if sys.platform == "darwin":
        total = os.sysconf("SC_PHYS_PAGES") * os.sysconf("SC_PAGE_SIZE") / 1e6
        stats = reading("/usr/bin/vm_stat")
        page = int(re.search(r"page size of (\d+)", stats)[1])
        available = sum(int(re.search("Pages " + key + r":\s+(\d+)", stats)[1])
                        for key in ("free", "inactive")) * page / 1e6
    elif sys.platform.startswith("linux"):
        info = dict(re.findall(r"(MemTotal|MemAvailable):\s+(\d+)", Path("/proc/meminfo").read_text()))
        total, available = (int(info[k]) * 1024 / 1e6 for k in ("MemTotal", "MemAvailable"))
    else:
        raise ValueError("Local estimates need macOS or Linux. Retry without --live.")
    require(cores and cores > 0)
    return dict(cores=cores, idle=max(0, 1 - os.getloadavg()[0] / cores),
                available_mb=available, total_mb=total, pressure=None)


def cost(job):
    fields(job, "cpu mb")
    return number(job["cpu"], 0.001), number(job["mb"], 1)


def capacity(s, job):
    fields(s, "cores idle available_mb total_mb pressure")
    cpu, mb = cost(job)
    require(number(s["idle"]) <= 1 and number(s["available_mb"]) <= number(s["total_mb"], 1))
    require(type(s["pressure"]) is bool or s["pressure"] is None)
    free = number(s["cores"], 1) * max(0, s["idle"] - .2)
    memory = max(0, s["available_mb"] - max(3000, .2 * s["total_mb"]))
    fits = dict(cpu=math.floor(round(free / cpu, 10)), memory=math.floor(memory / mb))
    if s["pressure"]:
        fits["pressure"] = 0
    count = min(fits.values())
    reason = ", ".join(k for k in fits if fits[k] == count)
    return dict(fits=fits, count=count, summary=f"{'RUN' if count else 'WAIT'} · {count} fit · limited by {reason}")

TASK = "chronicle"


def plan(data):
    fields(data, "signals runs")
    runs = data["runs"]
    require(type(runs) is list and len(runs) >= 5, "Supply at least five completed runs of the same task.")
    for row in runs:
        cost(row)
    rank = math.ceil(.75 * len(runs)) - 1
    job = {k: sorted(row[k] for row in runs)[rank] for k in ("cpu", "mb")}
    result = capacity(data["signals"], job)
    result["p75"] = job
    result["summary"] += f" · p75 of {len(runs)} runs: {job['cpu']} cores, {job['mb']} MB"
    return result, data


if __name__ == "__main__":
    sys.exit(main())
