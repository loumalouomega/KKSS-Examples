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
    beam = case.name.startswith(("timoshenko_", "industrial_"))
    expected = "structural" if beam else "example_" + case.name
    if state != receipt["settings"] or state["problemtypeId"] != expected:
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
    if not beam and not (case / ".kratos/problemtypes/example.js").is_file():
        raise ValueError("Missing problemtype")
    return state


def check_contact(work, frames):
    """Check each saved increment of the two published contact benchmarks."""
    mesh = (work / "mesh.mdpa").read_text()
    nodes = {
        int(row[0]): tuple(map(float, row[1:]))
        for line in mesh.split("Begin Nodes")[1]
        .split("End Nodes")[0]
        .strip()
        .splitlines()
        if (row := line.split())
    }
    parts = {}
    for block in mesh.split("Begin SubModelPart ")[1:]:
        ids = block.split("Begin SubModelPartNodes")[1].split("End SubModelPartNodes")[
            0
        ]
        parts[block.split()[0]] = [int(i) for i in ids.split()]
    fixed = parts["DISPLACEMENT_Displacement_Auto1"]
    sphere = "SurfaceLoad3D_Load_on_surfaces_Auto1" in parts
    if sphere:
        # Project the four-node surface conditions onto the loaded xy plane.
        area = 0.0
        for line in (
            mesh.split("Begin Conditions")[1]
            .split("End Conditions")[0]
            .splitlines()[1:]
        ):
            a, b, c, d = [nodes[int(i)] for i in line.split()[2:]]
            area += (
                abs((a[0] - c[0]) * (b[1] - d[1]) - (a[1] - c[1]) * (b[0] - d[0])) / 2
            )
        load = area * 500000
        radius = (3 * load * 6.12372 * (1 - 0.29**2) / (4 * 1e8)) ** (1 / 3)
        reference = 3 * load / (2 * math.pi * radius**2)
    ironing = "DISPLACEMENT_Displacement_Auto3" in parts
    for frame in frames:
        data = frame.read_text().split()
        count = int(data[data.index("POINT_DATA") + 1])
        start = data.index("POINTS") + 3
        # The ASCII writer exports the undeformed grid. Match coordinates,
        # since the arch and support can have distinct nodes at the same point.
        index = {i: k for k, i in enumerate(sorted(nodes))}
        if count != len(nodes) or any(
            not math.isclose(float(data[start + 3 * k + j]), v, abs_tol=1e-6)
            for i, k in index.items()
            for j, v in enumerate(nodes[i])
        ):
            raise ValueError(f"{frame}: unexpected node order")

        def field(name, width=1, data=data, count=count):
            pos = data.index(name)
            if [int(s) for s in data[pos + 1 : pos + 3]] != [width, count]:
                raise ValueError(name)
            values = list(map(float, data[pos + 4 : pos + 4 + width * count]))
            if len(values) != width * count or not all(map(math.isfinite, values)):
                raise ValueError(name)
            return values

        reaction = field("REACTION", 3)
        pressure = -min(field("AUGMENTED_NORMAL_CONTACT_PRESSURE"))
        if pressure <= 0 or max(field("ACTIVE")) <= 0:
            raise ValueError(f"{frame}: missing compressive contact")
        axis = 2 if sphere else 1
        support = sum(reaction[3 * index[i] + axis] for i in fixed)
        if sphere:
            if not math.isclose(pressure, reference, rel_tol=0.1):
                raise ValueError(f"{frame}: peak pressure differs from Hertz estimate")
        else:
            driven = parts["DISPLACEMENT_Displacement_Auto2"]
            load = -sum(reaction[3 * index[i] + axis] for i in driven)
            step = int(frame.stem.split("_")[-1])
            displacement = field("DISPLACEMENT", 3)
            expected = (0.025 * (step - 1), -0.025) if ironing else (0, -0.0002 * step)
            if any(
                not math.isclose(displacement[3 * index[i] + j], v, abs_tol=1e-8)
                for i in driven
                for j, v in enumerate(expected)
            ):
                raise ValueError(f"{frame}: incorrect prescribed travel")
        if load <= 0 or not math.isclose(support, load, rel_tol=0.001):
            raise ValueError(f"{frame}: unbalanced reactions {support}, {load}")


def check_structure(frames, truss):
    # The published meshes have ascending node IDs in VTK point order.
    stride, total = (10, 440) if truss else (3, 60)
    by_step = {int(f.stem.split("_")[-1]): f for f in frames}
    if set(by_step) != set(range(stride, total + 1, stride)):
        raise ValueError("Incomplete structural load history")
    for step, frame in by_step.items():
        data = frame.read_text().split()
        u = data.index("DISPLACEMENT") + 4
        r = data.index("REACTION") + 4
        if truss:
            # One half of the symmetric structure. Green strain = (L²-L0²)/(2 L0²).
            travel = step / 200
            y = 1 - travel
            force = 2.1e11 * 0.01 * (y*y - 1) / 10 * y / math.sqrt(5)
            if not math.isclose(float(data[u + 4]), -travel, abs_tol=3e-7):
                raise ValueError(f"{frame}: incorrect prescribed travel")
            for offset, expected in [(1, -force), (4, force)]:
                if not math.isclose(float(data[r + offset]), expected, rel_tol=1e-6, abs_tol=0.01):
                    raise ValueError(f"{frame}: incorrect vertical reaction")
        else:
            if not math.isclose(float(data[r + 26]), -10 * step, abs_tol=0.001):
                raise ValueError(f"{frame}: clamp reaction does not balance tip load")
            if step == total and not math.isclose(float(data[u + 2]), 53.499805, rel_tol=1e-4):
                raise ValueError(f"{frame}: unexpected final tip displacement")


FLOW_CASES = {
    "backward_step",
    "mac_donald_shock",
    "compressible_sod_shock_tube",
    "fluid_pumping_2D",
}


def sod_state(x, time):
    """Exact self-similar Sod solution for gamma=1.4 and the published split."""
    speed = (x - 0.5) / time
    sound = math.sqrt(1.4)
    if speed < -sound:
        return 1, 1
    if speed < -0.070273:
        ratio = (5 - speed / sound) / 6
        return ratio**5, ratio**7
    if speed < 0.927453:
        return 0.426319, 0.303130
    if speed < 1.752156:
        return 0.265574, 0.303130
    return 0.125, 0.1


def check_flow(frames, steps, state):
    case = state["problemtypeId"].removeprefix("example_")
    if any(s.get("solverStepResult") is not True for s in steps):
        raise ValueError(f"{case}: unsuccessful solver step")
    by_step = {int(f.stem.split("_")[-1]): f for f in frames}
    stride = state["output"]["interval"]
    if set(by_step) != set(range(stride, len(steps) + 1, stride)):
        raise ValueError(f"{case}: incomplete output history")
    for step, frame in sorted(by_step.items()):
        data = frame.read_text().split()
        i = data.index("POINTS")
        n = int(data[i + 1])
        coords = list(map(float, data[i + 3 : i + 3 + 3 * n]))
        xs, ys = coords[::3], coords[1::3]
        fields = {}
        for name in state["output"]["nodalVariables"]:
            i = data.index(name)
            width = int(data[i + 1])
            values = list(map(float, data[i + 4 : i + 4 + width * n]))
            if (
                int(data[i + 2]) != n
                or len(values) != width * n
                or not all(map(math.isfinite, values))
            ):
                raise ValueError(f"{frame}: invalid {name}")
            fields[name] = values
        if "HEIGHT" in fields and min(fields["HEIGHT"]) <= 0:
            raise ValueError(f"{frame}: dry channel")
        if case == "backward_step":
            # The closed basin preserves the volume of the original 5 cm pulse.
            eta = fields["FREE_SURFACE_ELEVATION"]
            i = data.index("CELLS")
            volume = 0
            for j in range(i + 3, i + 3 + int(data[i + 2]), 4):
                a, b, c = map(int, data[j + 1 : j + 4])
                area = (
                    (xs[b] - xs[a]) * (ys[c] - ys[a])
                    - (xs[c] - xs[a]) * (ys[b] - ys[a])
                ) / 2
                volume += area * (eta[a] + eta[b] + eta[c]) / 3
            if not math.isclose(volume, 0.02, rel_tol=0.005):
                raise ValueError(f"{frame}: pulse volume {volume}")
        elif case == "fluid_pumping_2D":
            pressure = fields["LIQUID_PRESSURE"]
            if max(abs(p) for p, y in zip(pressure, ys) if y == 15) > 1e-6:
                raise ValueError(f"{frame}: nonzero pressure at drain")
            if step == max(by_step) and not math.isclose(
                min(pressure), -90.53, rel_tol=0.02
            ):
                raise ValueError(f"{frame}: unexpected injection pressure")
        elif case == "compressible_sod_shock_tube":
            if min(fields["PRESSURE"]) <= 0 or min(fields["DENSITY"]) <= 0:
                raise ValueError(f"{frame}: nonphysical gas state")
            if step == max(by_step):
                time = steps[step - 1]["time"]
                exact = [sod_state(x, time) for x in xs]
                for k, name in enumerate(("DENSITY", "PRESSURE")):
                    error = sum(abs(v - r[k]) for v, r in zip(fields[name], exact)) / n
                    if error > 0.025:
                        raise ValueError(f"{frame}: mean absolute {name} error {error}")
        elif case == "mac_donald_shock" and step == max(by_step):
            h = fields["HEIGHT"]
            discharge = sum(a * b for a, b in zip(h, fields["VELOCITY"][::3])) / n
            left = [v for x, v in zip(xs, h) if x == 66]
            right = [v for x, v in zip(xs, h) if x == 67]
            if (
                not math.isclose(discharge, 2, rel_tol=0.02)
                or sum(right) / len(right) - sum(left) / len(left) < 0.3
            ):
                raise ValueError(f"{frame}: expected a hydraulic jump at x=66.67 m")


def check_beam(work):
    header, frame = map(json.loads, (work / "beam-results.jsonl").read_text().splitlines())
    members = sorted(frame["members"], key=lambda m: m["element"])
    if len(members) != 16 or not header["sections"][0]["design"]:
        raise ValueError("Incomplete beam snapshot")
    props = read(work / "StructuralMaterials.json")["properties"][0]["Material"]["Variables"]
    e = props["YOUNG_MODULUS"]
    g = e / (2 * (1 + props["POISSON_RATIO"]))
    tip = members[-1]["nodes"][1]
    length = tip["x"][0]
    def check(value, expected):
        if not math.isclose(value, expected, rel_tol=1e-5, abs_tol=1e-8):
            raise ValueError(f"{work.name}: {value} differs from {expected}")
    for m in members:
        for sample in m["samples"]:
            force = sample["values"]
            if not all(map(math.isfinite, force)):
                raise ValueError("Non-finite beam force")
            if work.name.endswith("_shaft"):
                check(force[3], 1000)
            elif work.name.endswith("_supported"):
                check(force[1], -500 if m["element"] <= 8 else 500)
            elif work.name.endswith("_portal"):
                if m["element"] <= 4 or m["element"] > 12:
                    check(force[0], -500)
            else:
                check(force[1], -800 if work.name.endswith("_box") else -1000)
    if work.name.endswith("_shaft"):
        check(tip["r"][0], 1000 * length / (g * props["IT"]))
    elif not work.name.endswith(("_portal", "_supported")):
        force = -800 if work.name.endswith("_box") else -1000
        check(tip["u"][1], force * (length**3 / (3 * e * props["I33"]) +
                                    length / (g * props["AREA_EFFECTIVE_Y"])))
        if work.name.endswith("_box"):
            check(tip["u"][0], 600 * length / (e * props["CROSS_AREA"]))


def check_portal(work):
    """Check all base cases and direct combinations in global SI coordinates."""
    with (work / "beam-results.jsonl").open() as stream:
        model = json.loads(next(stream))["portal"]
        cases = model["cases"]
        xyz = model["nodes"]
        if len(cases) != (25 if model["params"]["spatial"] else 19):
            raise ValueError("Incomplete load sequence")
        responses = {}
        for case, line in zip(cases, stream, strict=True):
            step = json.loads(line)
            name, factors = case["name"], case["factors"]
            if step["case"] != name or len(step["members"]) != len(model["bars"]):
                raise ValueError(name)
            balance = [0.] * 6

            def accumulate(node, force, moment=(0., 0., 0.)):
                x = xyz[node - 1]
                for i in range(3):
                    a, b = (i + 1) % 3, (i + 2) % 3
                    balance[i] += force[i]
                    balance[i+3] += moment[i] + x[a]*force[b] - x[b]*force[a]

            for key, factor in factors.items():
                for node, force in enumerate(model["loads"][key], 1):
                    accumulate(node, [factor*v for v in force])
            response = []
            for r in step["reactions"]:
                accumulate(r["node"], r["force"], r["moment"])
                response.extend(r["force"] + r["moment"])
            if max(map(abs, balance)) > 0.01:
                raise ValueError((name, balance))
            for member in step["members"]:
                for node in member["nodes"]:
                    response.extend(node["u"] + node["r"])
                for sample in member["samples"]:
                    response.extend(sample["values"])
            if not all(map(math.isfinite, response)):
                raise ValueError("Nonfinite response")
            if len(factors) > 1:
                for i, value in enumerate(response):
                    expected = sum(f*responses[k][i] for k, f in factors.items())
                    if not math.isclose(value, expected, abs_tol=1e-5, rel_tol=1e-7):
                        raise ValueError((name, i, value, expected))
            else:
                responses[name] = response
            if name == "SLS_S":
                ridge = [n["u"][1] for m in step["members"] for n in m["nodes"]
                         if n["id"] in model["ridge"]]
                expected = -0.11179442 if model["params"]["spatial"] else -0.11427545
                if not math.isclose(min(ridge), expected, rel_tol=1e-5):
                    raise ValueError("Snow ridge displacement changed")
    for suffix in ("report.html", "schedule.csv", "reactions.csv", "envelopes.csv", "service.csv"):
        if not (work / ("portal-" + suffix)).stat().st_size:
            raise ValueError(suffix)


def check_run(work, state):
    if work.name.startswith("industrial_"):
        check_portal(work)
    if work.name.startswith("timoshenko_"):
        check_beam(work)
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
    if state["problemtypeId"] in (
        "example_double_arch",
        "example_hertz",
        "example_shallow_ironing_3D",
    ):
        if len(frames) != len(steps):
            raise ValueError("Expected one contact frame per increment")
        check_contact(work, frames)
    if state["problemtypeId"] in ("example_beam_nonlinear_cantilever3D_bathe", "example_truss_snap_through"):
        check_structure(frames, state["problemtypeId"] == "example_truss_snap_through")
    if state["problemtypeId"].removeprefix("example_") in FLOW_CASES:
        check_flow(frames, steps, state)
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
    cases.update({"double_arch", "hertz", "shallow_ironing_3D"})
    cases.update({"beam_nonlinear_cantilever3D_bathe", "truss_snap_through"})
    cases.update(FLOW_CASES)
    cases.update({"industrial_hall_3d", "industrial_portal_2d"})
    cases.update(p.name for p in ROOT.glob("timoshenko_*") if p.is_dir())
    for name in args.cases or sorted(cases):
        if name not in cases:
            parser.error(f"Unknown case {name}")
        case = ROOT / name
        state = check_inputs(case)
        print(name, "inputs OK", flush=True)
        if args.run or args.full:
            solve(case, state, args.full)
