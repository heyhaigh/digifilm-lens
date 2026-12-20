"""Generate the DigiFilm V4.1 through V4.3 dry-fit prototypes in millimeters."""

import argparse
from io import BytesIO
import math
from pathlib import Path

import manifold3d as m
import numpy as np
import trimesh as tm

# These sample counts also set the angles of the sleeve ends and tapers.
STEPS = 240
SLICES_PER_MM = 32
PITCH = 0.75
THREAD_RADIUS = 18.5
RADIAL_ALLOWANCE = {1: 0.10, 2: 0.16, 3: 0.22}
SEAT_Z = 3.5
SCALLOPED = "DigiFilm_V42_Scalloped_M37_III.stl"


def solid(mesh):
    part = m.Manifold(m.Mesh(mesh.vertices.astype("float32"), mesh.faces.astype("uint32")))
    if part.status() != m.Error.NoError or part.is_empty():
        raise ValueError(f"Invalid input solid ({part.status()})")
    return part


def surface(part):
    if part.status() != m.Error.NoError or part.is_empty():
        raise ValueError(f"Invalid output solid ({part.status()})")
    mesh = part.to_mesh()
    return tm.Trimesh(mesh.vert_properties[:, :3], mesh.tri_verts, process=False)


def export(mesh, path, bodies=1):
    # Use the same float32 STL round trip for intermediates as in the prototypes.
    data = mesh.export(file_type="stl")
    result = tm.load(BytesIO(data), file_type="stl")
    if not result.is_volume or result.body_count != bodies or result.euler_number != 0:
        raise ValueError(f"Invalid mesh for {path}")
    if path is not None:
        path.write_bytes(data)
        print(path)
    return result


def thread_depth(z, i, limit):
    phase = abs((z / PITCH - i / STEPS + 0.5) % 1 - 0.5)
    return min(limit, max(0, (phase - 0.0625) * PITCH * math.sqrt(3)))


def female_radius(z, i, radius):
    # Smooth pilot entry, progressive start, then relief before the rear taper.
    fade = max(0, min(1, (z - 0.5) / 0.5, (2.875 - z) / 0.375))
    return radius - thread_depth(z, i, 0.40595) * fade + max(0, 0.34 - z)


def sleeve_height(i):
    u = min(1, max(0, (abs(i - 60) - 30) / 21))
    return 5 - 4 * u * u * (3 - 2 * u)


def radial_points(angle, profile):
    return [(r * math.cos(angle), r * math.sin(angle), z) for r, z in profile]


def carrier(variant, scalloped=False):
    radius = THREAD_RADIUS + RADIAL_ALLOWANCE[variant]

    def section(i, raised):
        i %= STEPS
        angle = math.tau * i / STEPS
        h = 4 + sleeve_height(i)
        arc = [(19.5, 4), (19.5, h - 0.32), (19.18, h),
               (17.82, h), (17.5, h - 0.32), (17.5, 4)]
        if scalloped:
            w = 20.18 + 0.32 * math.cos(24 * angle)
            profile = [(w - 0.2, 0), (w, 0.2), (w, 3.75), (w - 0.25, 4)]
        else:
            profile = [(20.1, 0), (20.5, 0.4), (20.5, 3.6), (20.1, 4)]
        profile += arc if raised else [arc[0], arc[-1]]
        profile += [(17.28, 4), (17.28, 3.9), (radius, 2.875)]
        for k in reversed(range(round(2.875 * SLICES_PER_MM))):
            z = k / SLICES_PER_MM
            profile.append((female_radius(z, i, radius), z))
        return radial_points(angle, profile)

    triangles = []
    for i in range(STEPS):
        a, b = (section(j, 9 <= i < 111) for j in (i, i + 1))
        for k in range(len(a)):
            triangles.extend([(a[k-1], b[k-1], b[k]), (a[k-1], b[k], a[k])])
    # Close the two end faces of the 153 degree partial sleeve.
    for i in (9, 111):
        arc = section(i, True)[4:10]
        if i == 111:
            arc.reverse()
        for k in range(1, 5):
            triangles.append((arc[0], arc[k], arc[k+1]))
    vertices, faces = np.unique(np.asarray(triangles, dtype="float32").reshape(-1, 3),
                                axis=0, return_inverse=True)
    part = m.Manifold(m.Mesh(vertices, faces.reshape(-1, 3).astype("uint32")))
    for k in range(variant):
        mark = m.Manifold.cube((0.95, 1.2, 2.8), True).translate((0, 19.75, 6.4))
        part -= mark.rotate((0, 0, 6 * (k - (variant - 1) / 2)))
    part -= m.Manifold.cube((5, 1.2, 0.55), True).translate((0, 19.75, 4.6))
    return surface(part)


def pilot():
    profiles = []
    for i in range(STEPS):
        angle = math.tau * i / STEPS
        rim = 21.5 + 0.45 * math.cos(24 * angle)
        profile = [(16.3, 0), (rim-0.35, 0), (rim, 0.35), (rim, 4.15), (rim-0.35, 4.5)]
        for k in range(round(3.25 * SLICES_PER_MM) + 1):
            z = k / SLICES_PER_MM
            r = THREAD_RADIUS - thread_depth(z, i, 0.46)
            r = min(r, 17.9 + max(0, 2.5-z), 18.035+z) - max(0, z-3.03)
            profile.append((r, 4.5 + z))
        profile.extend([(16.25, 7.75), (16, 7.5), (16, 0.3)])
        profiles.append(radial_points(angle, profile))
    return sweep(profiles)


def sweep(profiles):
    n = len(profiles[0])
    faces = []
    for i in range(STEPS):
        for k in range(n):
            a, b = i*n + k, ((i+1) % STEPS)*n + k
            c, d = b - k + (k+1) % n, a - k + (k+1) % n
            faces.extend([(a, b, c), (a, c, d)])
    return tm.Trimesh(np.asarray(profiles).reshape(-1, 3), faces)


def seal(extra):
    profiles = []
    for i in range(STEPS):
        d = abs(i - 60)
        h = sleeve_height(i) * min(1, max(0, (59-d) / 8))
        h += extra * max(0, 1 - abs(d-49) / 10)
        profile = [(18.57, 0), (19.44, 0), (19.44, 0.6+h), (18.57, 0.6+h)]
        profiles.append(radial_points(math.tau * i / STEPS, profile))
    return surface(solid(sweep(profiles)))


def build(version, output):
    output.mkdir(exist_ok=True, parents=True)
    if version == "4.1":
        row = []
        for j in (1, 2, 3):
            part = export(carrier(j), output / f"DigiFilm_V41_35_M37_{j}.stl")
            row.append(part.apply_translation([(j-2)*62, 0, 0]))
        plate = export(tm.util.concatenate(row), output / "DigiFilm_V41_M37_Plate.stl", 3)
        plug = export(pilot(), output / "DigiFilm_V41_Pilot_Test_Plug.stl")
        tests = tm.util.concatenate([plate, plug.apply_translation([0, 62, 0])])
        export(tests, output / "DigiFilm_V41_Test_Plate.stl", 4)
    elif version == "4.2":
        export(carrier(3, scalloped=True), output / SCALLOPED)
    elif version == "4.3":
        base = solid(export(carrier(3, scalloped=True), None))
        outer = m.Manifold.cylinder(8, 23, quality=STEPS)
        inner = m.Manifold.cylinder(9, 18.45, quality=STEPS).translate((0, 0, -0.5))
        recessed = base - (outer - inner).translate((0, 0, SEAT_Z))
        export(surface(recessed), output / "DigiFilm_V43_PLA_III.stl")
        for name, extra in (("A", 0), ("B", 0.42)):
            export(seal(extra), output / f"DigiFilm_V43_TPU85A_{name}.stl")
    else:
        raise ValueError(f"Unknown version {version}")


def main(default=None):
    parser = argparse.ArgumentParser(description=__doc__)
    if default is None:
        parser.add_argument("version", choices=["4.1", "4.2", "4.3"])
    parser.add_argument("--out", type=Path, help="Output directory (default build/vVERSION)")
    args = parser.parse_args()
    version = default or args.version
    build(version, args.out or Path("build") / f"v{version}")


if __name__ == "__main__":
    main()
