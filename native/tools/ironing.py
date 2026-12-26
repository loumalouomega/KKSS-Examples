"""Preserve the tool mesh and locally grade the block for the first sliding increments."""

import sys
from itertools import pairwise, product
from pathlib import Path


def mesh(source):
    text = Path(source).read_text()
    coords = {
        int(row[0]): tuple(map(float, row[1:]))
        for line in text.split("Begin Nodes")[1]
        .split("End Nodes")[0]
        .strip()
        .splitlines()
        if (row := line.split())
    }
    parts = {}
    for block in text.split("Begin SubModelPart ")[1:]:
        ids = block.split("Begin SubModelPartNodes")[1].split("End SubModelPartNodes")[
            0
        ]
        parts[block.split()[0]] = set(map(int, ids.split()))
    tool = parts["Parts_Parts_Auto1"]
    base = parts["Parts_Parts_Auto2"]
    grid = {tuple(round(10 * x) for x in coords[i]): i for i in base}
    # Original spacing 0.1 x 0.2 x 0.2. Keep the surface resolution near x=0.8.
    xs = [*range(21), 22, 25, 30, 36, 44, 54, 66, 80, 100, 120]
    ys = [0, 10, 20, 28, 34, 38, 40]
    zs = [0, 4, 10]
    ids = {
        old: i
        for i, old in enumerate(
            sorted(tool | {grid[p] for p in product(xs, ys, zs)}), 1
        )
    }
    cells = [
        list(map(int, line.split()[2:]))
        for line in text.split("Begin Elements")[1]
        .split("End Elements")[0]
        .splitlines()[1:]
        if line.strip()
    ]
    split = len(cells)
    assert split == 420 and all(set(c) <= tool for c in cells)
    for (a, b), (c, d), (e, f) in product(pairwise(xs), pairwise(ys), pairwise(zs)):
        cells.append(
            [grid[x, y, z] for z in (e, f) for x, y in [(a, c), (b, c), (b, d), (a, d)]]
        )
    yield "Begin Properties 0\nEnd Properties\nBegin Nodes"
    for old, new in ids.items():
        yield f"{new} " + " ".join(map(str, coords[old]))
    yield "End Nodes\nBegin Elements TotalLagrangianElement3D8N"
    for i, cell in enumerate(cells, 1):
        yield f"{i} 0 " + " ".join(str(ids[n]) for n in cell)
    yield "End Elements"
    for name, members in parts.items():
        yield f"Begin SubModelPart {name}\nBegin SubModelPartNodes"
        yield from map(str, sorted(ids[i] for i in members if i in ids))
        yield "End SubModelPartNodes"
        if name.startswith("Parts_"):
            yield "Begin SubModelPartElements"
            yield from map(
                str,
                range(1, split + 1)
                if members == tool
                else range(split + 1, len(cells) + 1),
            )
            yield "End SubModelPartElements"
        yield "End SubModelPart"


if __name__ == "__main__":
    print("\n".join(mesh(sys.argv[1])))
