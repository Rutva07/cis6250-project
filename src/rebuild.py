"""Rebuild the research outputs from the repository root, recording wall times."""

import json
import os
import pathlib
import subprocess
import sys
import time

base = pathlib.Path(__file__).resolve().parents[1]
os.chdir(base)
os.environ.update(
    MPLCONFIGDIR=str(base / "tmp/mpl"),
    XDG_CACHE_HOME=str(base / "tmp/cache"),
    PYTHONPATH=str(base / "src"),
    PYTHONDONTWRITEBYTECODE="1",
)
for p in [
    "tmp/mpl",
    "tmp/cache",
    "paper/figures",
    "paper/tables",
    "results/raw",
    "results/processed",
    "results/certificates",
]:
    (base / p).mkdir(parents=True, exist_ok=True)
record = {}
for name in [
    "experiments",
    "extended",
    "reproduction",
    "certify",
    "independent",
    "additional_certificates",
    "figures",
    "tests",
]:
    t = time.perf_counter()
    cmd = (
        [sys.executable, "src/" + name + ".py"]
        if name != "tests"
        else [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", "tests"]
    )
    result = subprocess.run(cmd, text=True, capture_output=True)
    print(name, result.returncode, result.stdout[-300:], result.stderr, flush=True)
    result.check_returncode()
    record[name] = {
        "seconds": round(time.perf_counter() - t, 3),
        "stdout": result.stdout,
        "stderr": result.stderr,
    }
json.dump(record, open("results/processed/execution.json", "w"), indent=2)
