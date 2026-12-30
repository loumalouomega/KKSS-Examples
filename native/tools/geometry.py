"""Reconstruct reference geometry in KKSS millimetres. Run after build.mjs."""

import collections
import itertools
import math
import re
import sys
from pathlib import Path

from OCP.BRep import BRep_Builder
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge as Edge
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeFace as Face
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeWire as Wire
from OCP.BRepCheck import BRepCheck_Analyzer
from OCP.BRepPrimAPI import (
    BRepPrimAPI_MakeBox,
    BRepPrimAPI_MakeCylinder,
    BRepPrimAPI_MakePrism,
    BRepPrimAPI_MakeSphere,
)
from OCP.GC import GC_MakeArcOfCircle
from OCP.GeomAPI import GeomAPI_Interpolate
from OCP.gp import gp_Ax2, gp_Circ, gp_Dir, gp_Pnt, gp_Vec
from OCP.IFSelect import IFSelect_RetDone
from OCP.STEPControl import STEPControl_AsIs, STEPControl_Writer
from OCP.TColgp import TColgp_HArray1OfPnt
from OCP.TopoDS import TopoDS_Compound


def nodes(text):
    return {
        int(i): tuple(map(float, p))
        for l in text.split("Begin Nodes")[1].split("End Nodes")[0].strip().splitlines()
        if l.strip()
        for i, *p in [l.split()]
    }


def outline(text, pts):
    counts = collections.Counter()
    for line in (
        text.split("Begin Elements")[1].split("End Elements")[0].splitlines()[1:]
    ):
        face = [int(i) for i in line.split()[2:] if pts[int(i)][2] < 1e-7]
        if len(face) == 3:
            counts.update(itertools.combinations(sorted(face), 2))
    adj = collections.defaultdict(list)
    for (a, b), count in counts.items():
        if count == 1:
            adj[a].append(b)
            adj[b].append(a)
    start = min(adj, key=lambda k: pts[k][:2])
    ids = [start]
    while len(ids) < len(adj):
        ids.append(next(i for i in adj[ids[-1]] if i not in ids))
    return [pts[i][:2] for i in ids]


def point(x, y):
    return gp_Pnt(x * 1000, y * 1000, 0)


def segment(samples):
    if len(samples) == 2:
        return Edge(*(point(*p) for p in samples)).Edge()
    array = TColgp_HArray1OfPnt(1, len(samples))
    for i, p in enumerate(samples, 1):
        array.SetValue(i, point(*p))
    curve = GeomAPI_Interpolate(array, False, 1e-8)
    curve.Perform()
    return Edge(curve.Curve()).Edge()


def wire(paths):
    result = Wire()
    for path in paths:
        result.Add(segment(path))
    return result.Wire()


def polygon(*pts):
    return wire(zip_pairs(pts))


def zip_pairs(pts):
    return zip(pts, pts[1:] + pts[:1])


def rectangle(w, h, bottom=0):
    return polygon((0, bottom), (w, bottom), (w, h), (0, h))


def prism(face, depth):
    return BRepPrimAPI_MakePrism(face, gp_Vec(0, 0, 1000 * depth)).Shape()


def geometry(name, text):
    if name == "cooling_wall":
        return Face(rectangle(0.02, 0.02)).Face()
    if name == "pipe_flow":
        return BRepPrimAPI_MakeCylinder(30, 60).Shape()
    if name == "flexible_wall":
        result = TopoDS_Compound()
        builder = BRep_Builder()
        builder.MakeCompound(result)
        wall = [(0.49, 0), (0.49, 0.25), (0.51, 0.25), (0.51, 0)]
        builder.Add(result, Face(polygon((0, 0), *wall, (1, 0), (1, 0.5), (0, 0.5))).Face())
        builder.Add(result, Face(polygon(*reversed(wall))).Face())
        return result
    if name == "backward_step":
        return Face(polygon((0, 0.2), (5, 0.2), (5, 0), (10, 0), (10, 1), (0, 1))).Face()
    if name == "fluid_pumping_2D":
        # Clockwise inner wire follows the tapered interface elements.
        fracture = [(0.5, 7.52)]
        for x in (3.02, 8.06, 13.10):
            fracture.extend([(x - 0.02, 7.52), (x, 10.52), (x + 0.02, 7.52)])
        fracture += [(15.62, 7.5)] + [(x, 15 - y) for x, y in reversed(fracture)]
        face = Face(rectangle(30, 15))
        face.Add(polygon(*fracture))
        return face.Face()
    if name == "shallow_ironing_3D":
        # The source mesh uses the literature dimensions directly in mm.
        result = TopoDS_Compound()
        builder = BRep_Builder()
        builder.MakeCompound(result)
        builder.Add(result, BRepPrimAPI_MakeBox(12, 4, 1).Shape())
        left, right = gp_Pnt(0.2, 4.3, 0), gp_Pnt(1.4, 4.3, 0)
        tool = Wire()
        tool.Add(
            Edge(GC_MakeArcOfCircle(left, gp_Pnt(0.8, 4, 0), right).Value()).Edge()
        )
        corners = [right, gp_Pnt(1.4, 5.2, 0), gp_Pnt(0.2, 5.2, 0), left]
        for a, b in itertools.pairwise(corners):
            tool.Add(Edge(a, b).Edge())
        builder.Add(
            result,
            BRepPrimAPI_MakePrism(Face(tool.Wire()).Face(), gp_Vec(0, 0, 1)).Shape(),
        )
        return result
    if name in ("double_arch", "hertz"):
        result = TopoDS_Compound()
        builder = BRep_Builder()
        builder.MakeCompound(result)
        if name == "hertz":
            # Reference CAD at 1:100 to keep curved-face tessellation tractable.
            r = 61.2372
            builder.Add(
                result, BRepPrimAPI_MakeBox(gp_Pnt(-50, -50, -2), 100, 100, 2).Shape()
            )
            builder.Add(
                result,
                BRepPrimAPI_MakeSphere(gp_Pnt(0, 0, r), r, -math.pi / 2, 0).Shape(),
            )
        else:
            builder.Add(result, BRepPrimAPI_MakeBox(250, 50, 50).Shape())
            axis = gp_Ax2(gp_Pnt(125, 145, 0), gp_Dir(0, 0, 1), gp_Dir(1, 0, 0))
            for inner, outer in [(90, 95), (85, 90)]:
                w = Wire()
                for r in (outer, inner):
                    w.Add(Edge(gp_Circ(axis, r), math.pi, 2 * math.pi).Edge())
                    x = 1 if r == outer else -1
                    w.Add(
                        Edge(
                            gp_Pnt(125 + x * outer, 145, 0),
                            gp_Pnt(125 + x * inner, 145, 0),
                        ).Edge()
                    )
                builder.Add(result, prism(Face(w.Wire()).Face(), 0.05))
        return result
    if name == "beam_nonlinear_cantilever3D_bathe":
        pts = nodes(text)
        arc = GC_MakeArcOfCircle(*(point(*pts[i][:2]) for i in (9, 5, 1)))
        return Edge(arc.Value()).Edge()
    if name == "truss_snap_through":
        return segment([p[:2] for p in nodes(text).values()])
    if name.startswith("timoshenko_"):
        pts = nodes(text)
        wire = Wire()
        for i in range(1, len(pts)):
            wire.Add(Edge(*(gp_Pnt(*(x * 1000 for x in pts[n])) for n in (i, i + 1))).Edge())
        return wire.Wire()
    if name.startswith("beam"):
        return segment([(0, 0), (2 if "cantilever" in name else 1, 0)])
    if name.startswith("press_fit"):
        result = TopoDS_Compound()
        builder = BRep_Builder()
        builder.MakeCompound(result)
        base = polygon((0, 0), (1.9, 0), (1.9, 0.3), (1, 0.3), (0.8, 0.25), (0, 0.25))
        for loop in [base, rectangle(0.45, 0.45, 0.25)]:
            face = Face(loop).Face()
            builder.Add(result, prism(face, 0.25) if name.endswith("3D") else face)
        return result
    if name == "self_contact":
        # The end section contains two curved bends and eight straight runs.
        section = outline(text, nodes(text))
        if len(section) != 280:
            raise ValueError("Unexpected strip topology")
        section += section[:14]
        breaks = [13, 42, 43, 72, 96, 127, 153, 182, 183, 212, 236, 267, 293]
        paths = []
        for i, j in itertools.pairwise(breaks):
            a, b = section[i], section[j]
            paths.append(
                [a, b]
                if min(abs(a[k] - b[k]) for k in (0, 1)) < 1e-8 and j - i in (1, 29, 31)
                else section[i : j + 1]
            )
        return prism(Face(wire(paths)).Face(), 0.1)
    if name.startswith("naca"):
        pts = nodes(text)
        ids = (
            text.split("Begin SubModelPart Body2D_Body")[1]
            .split("Begin SubModelPartNodes")[1]
            .split("End SubModelPartNodes")[0]
        )
        body = [pts[int(i)][:2] for i in ids.split()]
        ends = [min(body), max(body)]
        upper = sorted(ends + [p for p in body if p not in ends and p[1] > 0])
        lower = sorted(
            ends + [p for p in body if p not in ends and p[1] <= 0], reverse=True
        )
        face = Face(polygon((-50, -50), (50, -50), (50, 50), (-50, 50)))
        face.Add(wire([upper, lower]))
        return face.Face()
    if name.startswith("body_fitted"):
        face = Face(rectangle(5, 1))
        axis = gp_Ax2(point(1.25, 0.5), gp_Dir(0, 0, -1))
        face.Add(Wire(Edge(gp_Circ(axis, 100)).Edge()).Wire())
        return face.Face()
    w, h = {
        "mac_donald_shock": (100, 5),
        "compressible_sod_shock_tube": (1, 0.1),
        "solitary_wave": (200, 1),
        "undrained_soil_column_2D": (1, 30),
        "consolidation_2D": (1, 1),
        "low_mach_thermally_driven_cavity": (1, 1),
        "vectorized_cavity_gpu": (1, 1),
        "vectorized_cavity_openmp": (1, 1),
    }[name]
    return Face(rectangle(w, h)).Face()


for mesh in sorted(Path("native").glob("*/mesh.mdpa")):
    if sys.argv[1:] and mesh.parent.name not in sys.argv[1:]:
        continue
    shape = geometry(mesh.parent.name, mesh.read_text())
    if not BRepCheck_Analyzer(shape).IsValid():
        raise ValueError(mesh)
    step = mesh.with_name("model.step")
    writer = STEPControl_Writer()
    writer.Transfer(shape, STEPControl_AsIs)
    if writer.Write(str(step)) != IFSelect_RetDone:
        raise ValueError(step)
    step.write_text(
        re.sub(
            r"\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d", "2000-01-01T00:00:00", step.read_text()
        ).replace(" \n", "\n")
    )
