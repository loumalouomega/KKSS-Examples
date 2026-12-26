"""Coarsen the pinned structured Hertz3DHexa mesh, retaining original coordinates."""

import sys
from pathlib import Path


def mesh(source):
    text = Path(source).read_text()
    nodes = {
        int(row[0]): row[1:]
        for line in text.split("Begin Nodes")[1]
        .split("End Nodes")[0]
        .strip()
        .splitlines()
        if (row := line.split())
    }
    groups = []
    for block in text.split("Begin Elements")[1:]:
        groups.append(
            [
                list(map(int, line.split()[2:]))
                for line in block.split("End Elements")[0].splitlines()[1:]
                if line.strip()
            ]
        )
    sphere, plane = groups
    assert (len(sphere), len(plane)) == (57600, 3600)
    # Upstream enumerates i fastest, then depth, then k. Merge 5 x 4 x 5
    # sphere cells and 5 x 1 x 5 support cells, retaining the centre node.
    ids, cells, loads = {}, [], []

    def point(old):
        return ids.setdefault(old, len(ids) + 1)

    yield "Begin Properties 0\nEnd Properties\n"
    for body, depth in [(sphere, 16), (plane, 1)]:
        stride = max(1, depth // 4)
        for k in range(0, 60, 5):
            for j in range(0, depth, stride):
                for i in range(0, 60, 5):
                    cell = []
                    for corner in range(8):
                        u = i + (4 if corner % 4 in (0, 3) else 0)
                        v = j + (stride - 1 if corner % 4 in (0, 1) else 0)
                        w = k + (4 if corner < 4 else 0)
                        cell.append(point(body[u + 60 * (v + depth * w)][corner]))
                    cells.append(cell)
                    if body is sphere and j + stride == depth:
                        loads.append([cell[c] for c in (0, 1, 5, 4)])
        if body is sphere:
            split = len(cells)
    assert len(ids) == 13 * 13 * 7
    yield "Begin Nodes"
    for old, new in ids.items():
        yield f"{new} " + " ".join(nodes[old])
    yield "End Nodes"
    for section, kind, entries in [
        ("Elements", "SmallDisplacementElement3D8N", cells),
        ("Conditions", "SurfaceLoadCondition3D4N", loads),
    ]:
        yield f"Begin {section} {kind}"
        for index, row in enumerate(entries, 1):
            yield f"{index} 0 " + " ".join(map(str, row))
        yield f"End {section}"
    for part in text.split("Begin SubModelPart ")[1:]:
        name = part.split()[0]
        members = part.split("Begin SubModelPartNodes")[1].split(
            "End SubModelPartNodes"
        )[0]
        selected = sorted(ids[int(n)] for n in members.split() if int(n) in ids)
        assert selected
        yield f"Begin SubModelPart {name}"
        yield "Begin SubModelPartNodes"
        yield from map(str, selected)
        yield "End SubModelPartNodes"
        if name.startswith("Parts_"):
            yield "Begin SubModelPartElements"
            yield from map(
                str,
                range(1, split + 1)
                if name.endswith("1")
                else range(split + 1, len(cells) + 1),
            )
            yield "End SubModelPartElements"
        elif name.startswith("SurfaceLoad"):
            assert set(selected) == {n for face in loads for n in face}
            yield "Begin SubModelPartConditions"
            yield from map(str, range(1, len(loads) + 1))
            yield "End SubModelPartConditions"
        yield "End SubModelPart"


if __name__ == "__main__":
    print("\n".join(mesh(sys.argv[1])))
