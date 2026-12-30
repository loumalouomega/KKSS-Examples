"""Solve the three native transient examples in isolation and check the saved fields."""
import argparse
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
from importlib.metadata import version
from pathlib import Path

NATIVE = Path(__file__).resolve().parents[1]
kkss = Path(os.environ.get("KKSS_ROOT", NATIVE.parent.parent / "KKSS"))
sys.path.insert(0, str(kkss / "tools/tutorials"))
from verify import vtk
from verifyPipe import exact_flow
from verifyWall import analytical


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def cooling(frames):
    points, cells, fields = frames["ThermalModelPart"]
    temperature = [v[0] for v in fields["TEMPERATURE"]]
    edge = sorted((p[1], t) for p, t in zip(points, temperature) if abs(p[0] - .02) < 1e-8)
    flux = 50 * sum((b - a) * ((t + u) / 2 - 300)
                    for (a, t), (b, u) in zip(edge, edge[1:])) / .02
    # The supplied uniform mesh has equal-area linear triangles.
    mean = sum(temperature[i] for cell in cells for i in cell) / (3 * len(cells))
    heat = 1e6 * .02 * (400 - mean)
    for value, reference in zip((flux, heat), analytical()):
        require(math.isclose(value, reference, rel_tol=.01), (value, reference))
    return {"surface_flux_W_m2": flux, "heat_removed_J_m2": heat}


def pipe(frames):
    points, cells, fields = frames["FluidModelPart"]
    velocity = fields["VELOCITY"]

    def flow(z):
        total = 0
        for cell in cells:
            face = [i for i in cell if abs(points[i][2] - z) < 1e-8]
            if len(face) == 3:
                a, b, c = (points[i] for i in face)
                twice_area = abs((a[0]-b[0])*(c[1]-b[1]) - (a[1]-b[1])*(c[0]-b[0]))
                total += twice_area * sum(velocity[i][2] for i in face) / 6
        return total

    inlet, outlet = flow(0), flow(.06)
    require(math.isclose(inlet, outlet, rel_tol=.001), (inlet, outlet))
    require(math.isclose(outlet, exact_flow(3), rel_tol=.06), outlet)
    require(max(math.hypot(*v) for p, v in zip(points, velocity)
                if math.hypot(*p[:2]) > .02999) < 1e-9, "Wall slip")
    return {"inlet_m3_s": inlet, "outlet_m3_s": outlet}


def coupling(frames):
    def motion(name, field):
        points, _, fields = frames[name]
        return {tuple(p): v for p, v in zip(points, fields[field])}

    fluid = motion("FluidModelPart", "MESH_DISPLACEMENT")
    solid = motion("Structure", "DISPLACEMENT")
    shared = fluid.keys() & solid.keys()
    require(len(shared) == 23, len(shared))
    gap = max(math.dist(fluid[p], solid[p]) for p in shared)
    tip = max(solid[p][0] for p in shared if p[1] == .25)
    require(gap < 1e-6 and .0003 < tip < .0004, (tip, gap))
    return {"tip_x_m": tip, "max_interface_gap_m": gap}


def solve(case, title, family, steps, interval, parts, check, write):
    source = NATIVE / case
    files = sorted(p for p in source.iterdir() if p.is_file() and p.name != "verification.json")
    with tempfile.TemporaryDirectory() as tmp:
        for path in files:
            shutil.copy(path, tmp)
        subprocess.run([sys.executable, "MainKratos.py"], cwd=tmp, check=True,
                       env=dict(os.environ, OMP_NUM_THREADS="1"))
        output = Path(tmp) / "vtk_output"
        expected = {f"{part}_0_{i}.vtk" for part in parts for i in range(interval, steps+1, interval)}
        require({p.name for p in output.glob("*.vtk")} == expected, case)
        for i in range(interval, steps+1, interval):
            frames = {part: vtk(output / f"{part}_0_{i}.vtk") for part in parts}
            for _, _, fields in frames.values():
                require(all(math.isfinite(x) for field in fields.values() for row in field for x in row), i)
        observations = check(frames)
    print(case, observations, flush=True)
    if write:
        report = dict(case=case, title=title, family=family, kratos=version("KratosMultiphysics"),
                      steps=steps, frames=len(expected), scope="Final frame checks described in README.md",
                      observations=observations,
                      files={p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in files})
        (source / "verification.json").write_text(json.dumps(report, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Refresh verification reports")
    write = parser.parse_args().write
    solve("cooling_wall", "Transient wall cooling", "Heat transfer and convection",
          400, 20, ["ThermalModelPart"], cooling, write)
    solve("pipe_flow", "Pressure-driven pipe startup", "Fluid dynamics",
          24, 1, ["FluidModelPart"], pipe, write)
    solve("flexible_wall", "Flexible wall in a channel", "Coupled and free-surface multiphysics",
          20, 2, ["FluidModelPart", "Structure"], coupling, write)
