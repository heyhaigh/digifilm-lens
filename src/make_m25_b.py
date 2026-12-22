"""Build a 35 mm DigiFilm carrier with the published M25 coupon B bore."""
import argparse
from hashlib import sha256
import math
from pathlib import Path
import struct
from zipfile import ZipFile

import make_m25 as base

NAME = "DigiFilm-M25-B-Carrier.stl"
PLATE = "DigiFilm-M25-Lead-In-ABC.stl"
PLATE_SHA256 = "cc21b08d831f4ecb36e4fae01d10e0d049579ff081751e49d9f7da3de45dca30"
# Between the widest bore rim (13.04 mm) and the label's inner edge (13.45 mm).
CUT_RADIUS = 13.16


def plate_bytes(path):
    path = Path(path)
    if path.suffix.lower() == ".zip":
        with ZipFile(path) as archive:
            data = archive.read(PLATE)
    else:
        data = path.read_bytes()
    if sha256(data).hexdigest() != PLATE_SHA256:
        raise ValueError(f"Expected the unmodified {PLATE} from DigiFilm-M25-ABC.zip")
    return data


def mark_b(_):
    # Replace the clearance bars with a B in the camera-side engraving.
    glyphs = [("111", "001", "111", "100", "111"),
              ("111", "100", "111", "001", "111"),
              ("11110", "10011", "11110", "10011", "11110")]
    rows = ["".join(c * 2 for c in two + "0" + five + "00" + b)
            for two, five, b in zip(*glyphs)]
    start = 3 * base.N // 4 - len(rows[0]) // 2
    return {(start + i, j) for j, row in enumerate(rows) for i, c in enumerate(row) if c == "1"}


def rim_key(x, y, z):
    # Each of the two rims has one vertex per angular step.
    return round(math.atan2(y, x) * base.N / math.tau) % base.N, z


def read_bore(abc):
    # B is centred at (0, 0) on the plate. Copy its inner triangles in order.
    wall, edges = [], {}
    for record in struct.iter_unpack("<12fH", memoryview(plate_bytes(abc))[84:]):
        tri = record[3:6], record[6:9], record[9:12]
        if all(math.hypot(x, y) < CUT_RADIUS for x, y, z in tri):
            wall.append(tri)
            for v in tri:
                if v[2] in (0, base.FACE):
                    edges[rim_key(*v)] = v
    if len(wall) != 53364 or len(edges) != 2 * base.N:
        raise ValueError("Incompatible B bore or rim tessellation")
    return wall, edges


def build(abc, directory):
    wall, edges = read_bore(abc)
    original = base.patterns
    try:
        base.patterns = mark_b
        carrier = base.make(3)
    finally:
        base.patterns = original

    # Keep the sleeve and flat faces. Snap both annular faces to B's exact
    # float32 rim positions so the imported wall shares their boundary edges.
    def bridge(v):
        return edges[rim_key(*v)] if math.hypot(*v[:2]) < CUT_RADIUS else v

    triangles = [tuple(bridge(v) for v in tri) for tri in carrier
                 if any(math.hypot(x, y) >= CUT_RADIUS for x, y, z in tri)]
    triangles.extend(wall)
    path = Path(directory) / NAME
    path.parent.mkdir(parents=True, exist_ok=True)
    base.write_stl(path, [(triangles, 0)])
    print(path)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("abc", help=f"DigiFilm-M25-ABC.zip or {PLATE}")
    parser.add_argument("directory", nargs="?", default=".", help="Output directory")
    args = parser.parse_args()
    build(args.abc, args.directory)
