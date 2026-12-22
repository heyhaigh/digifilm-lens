"""Verify the exported M25-B carrier against the ABC plate and original III sleeve."""
import argparse
from pathlib import Path
import sys

import numpy as np
import trimesh as tm

from test_m25_abc import PITCH, check_stem, profile

# The ZIP keeps the generators alongside this script. In the repo they live in src.
if not Path(__file__).with_name("make_m25_b.py").is_file():
    sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
import make_m25
from make_m25_b import NAME, PLATE, plate_bytes


def triangles(data):
    record = np.dtype([("normal", "<3f4"), ("vertices", "<f4", (3, 3)), ("flags", "<u2")])
    return np.frombuffer(data, dtype=record, offset=84)["vertices"].astype(float)


def bore(t):
    return t[(np.linalg.norm(t[:, :, :2], axis=2) < 13.16).all(axis=1)]


def exterior(t):
    # Include the scallops and raised sleeve. Exclude the bed face (new bore
    # boundary) and the rear engraving between radii 13.45 and 17.15 mm.
    return t[(np.linalg.norm(t[:, :, :2], axis=2) > 17.16).any(axis=1)
             & (t[:, :, 2] > 0).any(axis=1)]


def check_carrier(abc, directory):
    path = Path(directory) / NAME
    carrier = triangles(path.read_bytes())
    wall = bore(carrier)
    assert len(wall) == 53364
    assert np.array_equal(wall, bore(triangles(plate_bytes(abc)))), "Coupon B bore changed"

    # Compare as stored in binary STL, with single-precision coordinates.
    original = np.asarray(make_m25.make(3), dtype=np.float32).astype(float)
    assert np.array_equal(exterior(carrier), exterior(original)), "Outer shell changed"
    sleeve = carrier[(carrier[:, :, 2] > 4).any(axis=1)]
    reference = original[(original[:, :, 2] > 4).any(axis=1)]
    assert np.array_equal(sleeve, reference), "Camera sleeve changed"
    print(f"Exact match for {len(wall)} B bore and {len(sleeve)} III sleeve triangles")

    mesh = tm.load_mesh(path)
    assert mesh.is_volume and mesh.is_watertight and mesh.is_winding_consistent
    assert mesh.body_count == 1 and mesh.euler_number == 0
    assert np.allclose(mesh.bounds, [[-20.5, -20.5, 0], [20.5, 20.5, 9]])

    # Sample vertices, edge midpoints and face centres just as on coupon B.
    mids = (np.roll(wall, 1, axis=1) + wall) / 2
    x, y, z = np.vstack((wall.reshape(-1, 3), mids.reshape(-1, 3), wall.mean(axis=1))).T
    radius = np.hypot(x, y)
    turns = np.arctan2(y, x) / (2 * np.pi)
    error = np.abs(radius - profile("B", z, turns)).max()
    assert error < .019, f"Sampled bore differs by {error:.4f} mm"
    check_stem(radius, z, turns)
    check_stem(radius, 4 - z, 4 / PITCH - turns)
    print(f"Closed 41 × 41 × 9 mm carrier, both virtual stem checks passed, max error {error:.4f} mm")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("abc", help=f"DigiFilm-M25-ABC.zip or {PLATE}")
    parser.add_argument("directory", nargs="?", default=".", help="Carrier STL directory")
    args = parser.parse_args()
    check_carrier(args.abc, args.directory)
