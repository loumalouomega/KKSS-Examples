"""Small tutorial meshes for the Kratos flow benchmarks. Coordinates in metres."""

import math
import sys
from collections import Counter
from itertools import combinations


class Mesh:
    def __init__(self):
        self.nodes = {}
        self.elements = {}
        self.conditions = {}
        self.groups = {}
        self.count = 0

    def node(self, x, y):
        return self.nodes.setdefault((round(x, 10), round(y, 10)), len(self.nodes) + 1)

    def group(self, name):
        return self.groups.setdefault(name, (set(), set(), set()))

    def entity(self, kind, group, nodes, boundary=False):
        if boundary:
            index = 1 + sum(map(len, self.conditions.values()))
            collection = self.conditions
        else:
            self.count += 1
            index = self.count
            collection = self.elements
        collection.setdefault(kind, []).append((index, 0, *nodes))
        self.group(group)[0].update(nodes)
        self.group(group)[2 if boundary else 1].add(index)

    def check(self, expected_area):
        # Catch gaps, overlaps and reversed cells, including at the tapered tips.
        coords = list(self.nodes)
        edges = Counter()
        area = 0
        for rows in self.elements.values():
            for _, _, *ids in rows:
                cell = 0
                for a, b in zip(ids, ids[1:] + ids[:1]):
                    if a == b:
                        continue
                    x, y = coords[a - 1]
                    u, v = coords[b - 1]
                    cell += (x * v - y * u) / 2
                    edges[a, b] += 1
                if cell <= 0:
                    raise ValueError(f"Invalid cell {ids}")
                area += cell
        if not math.isclose(area, expected_area) or max(edges.values()) != 1:
            raise ValueError(f"Unexpected domain coverage: {area}")
        if expected_area == 450:
            for a, b in edges:
                if (b, a) not in edges:
                    x, y = coords[a - 1]
                    u, v = coords[b - 1]
                    if not (x == u and x in (0, 30) or y == v and y in (0, 15)):
                        raise ValueError("Gap between soil and fracture")

    def write(self):
        def block(name, rows, kind=""):
            print("Begin", name + kind)
            for row in rows:
                print(*row)
            print("End", name)

        block("Properties", [], " 0")
        block("Nodes", ((i, x, y, 0) for (x, y), i in self.nodes.items()))
        for name, items in [
            ("Elements", self.elements),
            ("Conditions", self.conditions),
        ]:
            for kind, rows in items.items():
                block(name, rows, " " + kind)
        for group, sets in self.groups.items():
            print("Begin SubModelPart", group)
            for label, ids in zip(("Nodes", "Elements", "Conditions"), sets):
                block("SubModelPart" + label, ((i,) for i in sorted(ids)))
            print("End SubModelPart")


def channel(mesh, step):
    # The step is at x=5 and opens the channel from 0.8 to 1 m.
    nx, ny, length, height = (100, 10, 10, 1) if step else (120, 12, 1, 0.1)
    domain, inlet, outlet, wall = (
        ("Bottom_friction", "Inlet", "Outlet", "Walls")
        if step
        else ("FluidParts_Fluid", "Boundaries-Left", "Boundaries-Right", "Slip2D")
    )
    edges = {}
    for i in range(nx):
        for j in range(2 if step and i < nx // 2 else 0, ny):
            a, b, c, d = [
                mesh.node(x * length / nx, y * height / ny)
                for x, y in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))
            ]
            for tri in (
                [(a, b, c), (a, c, d)] if step or j % 2 == 0 else [(a, b, d), (b, c, d)]
            ):
                mesh.entity("Element2D3N", domain, tri)
            for u, v in [(a, b), (b, c), (c, d), (d, a)]:
                if (v, u) in edges:
                    del edges[v, u]
                else:
                    edges[u, v] = True
    coords = list(mesh.nodes)
    for a, b in edges:
        x, end_x = coords[a - 1][0], coords[b - 1][0]
        group = wall
        if x == end_x:
            group = inlet if x == 0 else outlet if x == length else "Backward_step"
        mesh.entity("LineCondition2D2N", group, (a, b), True)


def pumping(mesh):
    from scipy.spatial import Delaunay

    joint = "Interface_Part-auto-1"
    links = "Interface_Part-auto-2"
    excluded = set()

    def strip(start, end, count, taper=False, link=False):
        # Paired nodes meet at each crack tip. The link cells join four branches.
        x, y = start
        dx, dy = end[0] - x, end[1] - y
        previous = None
        for i in range(count + 1):
            t = i / count
            w = 0.02 * (1 - t if taper else 1)
            ux, uy = (-w if dy > 0 else w, 0) if dy else (0, w)
            a, b = [
                mesh.node(x + t * dx + s * ux, y + t * dy + s * uy) for s in (-1, 1)
            ]
            if previous is not None:
                left, right = previous
                quad = (left, a, b, right)
                variant = "LinkInterface" if link else "Interface"
                mesh.entity(
                    f"UPlSmallStrain{variant}Element2D4N",
                    links if link else joint,
                    quad,
                )
                excluded.update(map(frozenset, combinations(quad, 3)))
            previous = a, b

    start = 0.5
    for x in (3.02, 8.06, 13.10):
        strip((start, 7.5), (x - 0.02, 7.5), round((x - 0.02 - start) * 2))
        strip((x - 0.02, 7.5), (x + 0.02, 7.5), 1, link=True)
        for sign in (-1, 1):
            strip((x, 7.5 + sign * 0.02), (x, 7.5 + sign * 3.02), 6, taper=True)
        start = x + 0.02
    strip((start, 7.5), (15.62, 7.5), 5, taper=True)
    for x in range(31):
        for y in range(16):
            if any(abs(x - c) < 0.3 for c in (3.02, 8.06, 13.1)) and 4 <= y <= 11:
                continue
            node = mesh.node(x, y)
            if x in (0, 30) or y in (0, 15):
                part = 1 if x in (0, 30) and y in (0, 15) else 2 if y in (0, 15) else 3
                mesh.group(f"Solid_Displacement-auto-{part}")[0].add(node)
            if y == 15:
                mesh.group("Fluid_Pressure-auto-1")[0].add(node)
    for tri in Delaunay(list(mesh.nodes)).simplices:
        ids = tuple(int(i) + 1 for i in tri)
        if frozenset(ids) not in excluded:
            mesh.entity("UPlSmallStrainFICElement2D3N", "Body_Part-auto-1", ids)
    inlet = (mesh.node(0.5, 7.52), mesh.node(0.5, 7.48))
    mesh.entity(
        "UPlNormalLiquidFluxInterfaceCondition2D2N",
        "Interface_Normal_Fluid_Flux-auto-1",
        inlet,
        True,
    )
    mesh.group(joint)[2].add(1)


if __name__ == "__main__":
    mesh = Mesh()
    if sys.argv[1] == "fluid_pumping_2D":
        pumping(mesh)
    else:
        channel(mesh, sys.argv[1] == "backward_step")
    mesh.check(
        {
            "fluid_pumping_2D": 450,
            "backward_step": 9,
            "compressible_sod_shock_tube": 0.1,
        }[sys.argv[1]]
    )
    mesh.write()
