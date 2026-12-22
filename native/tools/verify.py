"""Check saved inputs, and optionally solve in isolated temporary directories."""

import argparse
import hashlib
import json
import math
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text())


def check_inputs(case):
    receipt = read(case / "kkss-preparation-v1.json")
    state = read(case / "mesh.kratoscase.json")
    if state != receipt["settings"] or state["problemtypeId"] != "example_" + case.name:
        raise ValueError(f"{case}: stale case state")
    for item in [receipt["sourceMesh"], *receipt["inputs"]]:
        path = case / item["name"]
        if hashlib.sha256(path.read_bytes()).hexdigest() != item["revision"]:
            raise ValueError(f"{path}: regenerate the case")
    mesh = (case / "mesh.mdpa").read_text()
    for entry in state["assignments"] + state["materials"]:
        if not re.search(
            r"Begin SubModelPart\s+" + re.escape(entry["smpPath"]) + r"\s", mesh
        ):
            raise ValueError(entry)
    parts = read(case / "model.step.parts.json")
    if not (case / parts["source"]).is_file() or len(parts["parts"]) < 3:
        raise ValueError("Missing CAD or parts")
    if not (case / ".kratos/problemtypes/example.js").is_file():
        raise ValueError("Missing problemtype")
    return state


def check_run(work, state):
    events = [
        json.loads(line)
        for line in (work / "kkss-convergence-v2.jsonl").read_text().splitlines()
    ]
    steps = [e for e in events if e["event"] == "step"]
    if (
        not steps
        or not events[-1].get("completed")
        or any(e.get("converged") is False for e in steps)
    ):
        raise ValueError("Incomplete run or failed convergence")
    parameters = read(work / "ProjectParameters.json")
    if steps[-1]["time"] + 1e-8 < parameters["problem_data"]["end_time"]:
        raise ValueError("Stopped early")
    if "eigensolver_settings" in parameters["solver_settings"]:
        frames = list((work / "EigenResults").glob("*.vtk"))
        modes = re.findall(
            rb"EigenFrequency_\[Hz\]_([0-9.eE+-]+)_DISPLACEMENT", frames[0].read_bytes()
        )
        if len(modes) != state["values"]["problem"]["modes"] or not all(
            0 < float(m) < math.inf for m in modes
        ):
            raise ValueError("Missing or invalid eigenfrequencies")
        for mode, reference in zip(modes, [0.5595, 3.5068, 9.82]):
            if not math.isclose(float(mode), reference, rel_tol=0.001):
                raise ValueError(f"Expected {reference} Hz, got {mode!r}")
        return len(steps), len(frames), [float(m) for m in modes]
    frames = list((work / "vtk_output").glob("*.vtk"))
    last = max(frames, key=lambda p: int(p.stem.split("_")[-1]))
    data = last.read_text().split()
    count = int(data[data.index("POINT_DATA") + 1])
    ranges = {}
    for name in state["output"]["nodalVariables"]:
        i = data.index(name)
        size = count * int(data[i + 1])
        values = list(map(float, data[i + 4 : i + 4 + size]))
        if (
            not count
            or count != int(data[i + 2])
            or len(values) != size
            or not all(map(math.isfinite, values))
        ):
            raise ValueError(name)
        ranges[name] = (min(values), max(values))
    if not any(a < b for a, b in ranges.values()):
        raise ValueError("All requested fields are constant")
    return len(steps), len(frames), ranges


def solve(case, state, full):
    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp) / case.name
        shutil.copytree(
            case,
            work,
            ignore=shutil.ignore_patterns(
                "*.vtk", "*.jsonl", "*.dat", "*.log", "EigenResults", "vtk_output"
            ),
        )
        if not full and case.name == "solitary_wave":
            path = work / "ProjectParameters.json"
            parameters = read(path)
            parameters["problem_data"]["end_time"] = 1
            path.write_text(json.dumps(parameters))
        subprocess.run(
            [sys.executable, "MainKratos.py"],
            cwd=work,
            check=True,
            env={**os.environ, "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1"},
        )
        print(case.name, *check_run(work, state), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--run",
        action="store_true",
        help="Solve defaults, limiting the wave to one second",
    )
    parser.add_argument(
        "--full",
        action="store_true",
        help="Solve all selected cases to their configured end times",
    )
    parser.add_argument("cases", nargs="*")
    args = parser.parse_args()
    sources = {
        p.name
        for p in (ROOT.parent / "examples/kratos-upstream").iterdir()
        if (p / "source").is_dir()
    }
    cases = (sources - {"press_fit"}) | {"press_fit_2D", "press_fit_3D"}
    for name in args.cases or sorted(cases):
        if name not in cases:
            parser.error(f"Unknown case {name}")
        case = ROOT / name
        state = check_inputs(case)
        print(name, "inputs OK", flush=True)
        if args.run or args.full:
            solve(case, state, args.full)
