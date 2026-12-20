"""Check archived V4.1–4.3 STL geometry in millimetres. Digital checks only.

The sampled coaxial path cannot establish print tolerance, retention, real
lens compatibility or light sealing. Requires trimesh, numpy and manifold3d.
"""

import argparse
from io import BytesIO
from pathlib import Path
from zipfile import BadZipFile, ZipFile

import manifold3d as m
import trimesh

PITCH = 0.75
SHOULDER_Z = 4.5
SEAL_SEAT_Z = 3.5
ANGLES = range(0, 1561, 30)  # Seated to fully withdrawn, 3.25 mm of travel.
EPSILON = 1e-6  # Cubic millimetres of numerical noise.


def load_part(downloads, version, name):
    archive = downloads / f"DigiFilm-{version}.zip"
    try:
        with ZipFile(archive) as source:
            data = source.read(name)
        mesh = trimesh.load_mesh(BytesIO(data), file_type="stl")
    except (OSError, BadZipFile, KeyError, ValueError) as exc:
        raise ValueError(f"Cannot load {archive.name}/{name}: {exc}") from exc
    if not mesh.is_volume or mesh.body_count != 1:
        raise ValueError(f"{name} must contain one closed solid")
    solid = m.Manifold(m.Mesh(mesh.vertices.astype("float32"), mesh.faces.astype("uint32")))
    if solid.status() != m.Error.NoError or solid.is_empty():
        raise ValueError(f"Invalid solid in {name} ({solid.status()})")
    return solid


def check_overlap(a, b, label, expect_collision=False):
    intersection = a ^ b
    if intersection.status() != m.Error.NoError:
        raise ValueError(f"{label} intersection failed ({intersection.status()})")
    volume = abs(intersection.volume())
    if expect_collision:
        if not volume > EPSILON:
            raise ValueError(f"{label} should interfere, got {volume:g} mm³")
    elif not volume <= EPSILON:
        raise ValueError(f"{label} overlaps by {volume:g} mm³")


def run(downloads):
    pilot = load_part(downloads, "4.1", "DigiFilm_V41_Pilot_Test_Plug.stl")
    pilot = pilot.translate((0, 0, -SHOULDER_Z))
    carrier = load_part(downloads, "4.3", "DigiFilm_V43_PLA_III.stl")
    mounts = {
        f"V4.1 {bars}": load_part(downloads, "4.1", f"DigiFilm_V41_35_M37_{n}.stl")
        for n, bars in enumerate(("I", "II", "III"), start=1)
    }
    mounts["V4.2 III"] = load_part(downloads, "4.2", "DigiFilm_V42_Scalloped_M37_III.stl")
    mounts["V4.3 III"] = carrier

    # Rotate in place as a negative control. A smooth oversized bore would fail.
    wrong_phase = pilot.rotate((0, 0, 180))
    for name, mount in mounts.items():
        check_overlap(wrong_phase, mount, f"{name} half-turn control", expect_collision=True)
        for degrees in ANGLES:
            pose = pilot.rotate((0, 0, -degrees)).translate((0, 0, -degrees * PITCH / 360))
            check_overlap(pose, mount, f"{name} at {degrees}° withdrawal")
        print(f"PASS {name} — {len(ANGLES)} pilot positions and half-turn control")

    for variant in ("A", "B"):
        seal = load_part(downloads, "4.3", f"DigiFilm_V43_TPU85A_{variant}.stl")
        check_overlap(seal.translate((0, 0, SEAL_SEAT_Z)), carrier, f"V4.3 seal {variant}")
        print(f"PASS V4.3 seal {variant} — no PLA interference in the seated pose")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("downloads", type=Path, nargs="?",
                        default=Path(__file__).resolve().parents[1] / "downloads")
    try:
        run(parser.parse_args().downloads)
    except ValueError as exc:
        raise SystemExit(f"FAIL {exc}") from exc
