"""Build the reversible A/B/C M25 entry test plate, in millimetres."""
import io
import math
from pathlib import Path
import sys

import manifold3d as m
import numpy as np
import trimesh as tm

from make_m25 import FACE, N, PITCH, RADIAL, STEPS_MM, point, quad, thread

NAME = "DigiFilm-M25-Lead-In-ABC.stl"
RADIUS = 12.5 + RADIAL[2]  # 25 III major radius and A slip bore
DEPTH = math.sqrt(3) * 5 / 16 * PITCH
# Stroke coordinates relative to the centre of each tab's engraving.
LETTERS = {
    "A": [
        [(-2.05, -2.44), (-.15, 2.44), (.15, 2.44), (2.05, -2.44)],
        [(-1.36, -.76), (1.36, -.76)],
    ],
    "B": [
        [(-1.66, -2.44), (-1.66, 2.44), (.85, 2.44), (1.64, 1.83),
         (1.64, .62), (.85, 0), (-1.66, 0)],
        [(.85, 0), (1.85, -.62), (1.85, -1.82), (.85, -2.44), (-1.66, -2.44)],
    ],
    "C": [
        [(1.85, 1.51), (.92, 2.44), (-.88, 2.44), (-1.9, 1.42),
         (-1.9, -1.42), (-.88, -2.44), (.92, -2.44), (1.85, -1.51)],
    ],
}


def bore(letter, i, z):
    if letter == "B":
        # Repeat the carrier's bed-side chamfer at the top as well.
        return max(thread(i, z, RADIAL[2]), RADIUS + .32 + z - FACE)
    # C has a 20/48 mm chamfer and 10/48 mm straight guide at each end.
    # Ramp tooth height over the next 0.5 mm, keeping the same helix as B.
    inset = min(z, FACE - z)
    if inset <= .625:
        return RADIUS + max(0, 20 / 48 - inset)
    return max(thread(i, z, RADIAL[2]), RADIUS - DEPTH * (inset - .625) / .5)


def ring(letter):
    outside = [(15.15, 0), (15.45, .30), (15.45, 3.70), (15.15, FACE)]
    heights = [k / STEPS_MM for k in range(round(FACE * STEPS_MM), -1, -1)]

    def section(i):
        if letter == "A":
            inside = [(RADIUS + .32, FACE), (RADIUS, FACE - .32),
                      (RADIUS, .32), (RADIUS + .32, 0)]
        else:
            inside = [(bore(letter, i, z), z) for z in heights]
        return [point(i, r, z) for r, z in outside + inside]

    triangles = []
    a = section(0)
    for i in range(1, N + 1):
        b = section(i)
        for k in range(len(a)):
            triangles.extend(quad(a[k-1], b[k-1], b[k], a[k]))
        a = b
    vertices, ids = np.unique(np.asarray(triangles, dtype=np.float32).reshape(-1, 3),
                              axis=0, return_inverse=True)
    return m.Manifold(m.Mesh(vertices, ids.reshape(-1, 3).astype(np.uint32)))


def label_tab():
    tab = m.Manifold.cube((13, 6.8, FACE), True).translate((0, -17.4, 2))
    tab += m.Manifold.cube((9, 2, FACE), True).translate((0, -21.8, 2))
    for x in (-4.5, 4.5):
        tab += m.Manifold.cylinder(FACE, 2, quality=48).translate((x, -20.8, 0))
    return tab


def coupon(letter):
    part = ring(letter)
    if part.status() != m.Error.NoError:
        raise ValueError(f"Invalid ring {letter}: {part.status()}")
    part = part + label_tab()
    for stroke in LETTERS[letter]:
        for (x, y), (u, v) in zip(stroke, stroke[1:]):
            angle = math.degrees(math.atan2(v - y, u - x))
            cut = m.Manifold.cube((math.hypot(u - x, v - y) + .4, .86, 1), True)
            part -= cut.rotate((0, 0, angle)).translate(((x + u) / 2, -19 + (y + v) / 2, FACE))
    if part.status() != m.Error.NoError:
        raise ValueError(f"Could not build {letter}: {part.status()}")
    mesh = part.to_mesh()
    return tm.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts, process=False)


def build(directory):
    path = Path(directory) / NAME
    path.parent.mkdir(parents=True, exist_ok=True)
    # Preserve the original A/B plate's float32 rounding before adding C.
    pair = tm.util.concatenate([coupon("A").apply_translation((-22, 0, 0)),
                                coupon("B").apply_translation((22, 0, 0))])
    pair = tm.load_mesh(io.BytesIO(pair.export(file_type="stl")), file_type="stl")
    plate = tm.util.concatenate([pair.apply_translation((-22, 0, 0)),
                                 coupon("C").apply_translation((44, 0, 0))])
    plate.export(path)
    print(path)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else ".")
