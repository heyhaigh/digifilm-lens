"""Check the exported M25 comparison plate, including both entries of each bore."""
from pathlib import Path
import sys

import numpy as np
import trimesh as tm

NAME = "DigiFilm-M25-Lead-In-ABC.stl"
PITCH = .75
RADIUS = 12.72
DEPTH = PITCH * np.sqrt(3) * 5 / 16


def profile(letter, z, turns):
    inset = np.minimum(z, 4 - z)
    if letter == "A":
        return RADIUS + np.maximum(0, .32 - inset)
    phase = np.abs((z / PITCH - turns + .5) % 1 - .5)
    depth = np.clip((phase - 1/16) * PITCH * np.sqrt(3), 0, DEPTH)
    if letter == "B":
        return RADIUS + np.maximum(-depth, .32 - inset)
    limit = DEPTH * np.maximum(0, inset - .625) / .5
    return RADIUS + np.maximum(20/48 - inset, -np.minimum(depth, limit))


def check_stem(radius, z, turns):
    # Advance a 3 mm reference stem by one pitch per turn.
    def gap(travel, phase_shift=0):
        mask = (z >= travel) & (z <= travel + 3)
        stem_z = z[mask] - travel
        stem_angle = turns[mask] - travel / PITCH
        phase = np.abs((stem_z / PITCH - stem_angle + phase_shift + .5) % 1 - .5)
        male = 12.5 - np.clip((phase - 1/16) * np.sqrt(3) * PITCH, 0, .61343 * PITCH)
        return (radius[mask] - male).min()

    # A misaligned stem must interfere, otherwise a smooth bore could pass.
    assert min(gap(-i * PITCH / 8) for i in range(33)) > .18
    assert gap(0, .5) < -.17


def check_plate(path):
    plate = tm.load_mesh(path)
    parts = sorted(plate.split(only_watertight=False, repair=False),
                   key=lambda part: part.bounds[0, 0])
    assert len(parts) == 3 and plate.is_volume
    for letter, x, part in zip("ABC", (-44, 0, 44), parts):
        part.apply_translation((-x, 0, 0))
        assert part.is_volume and part.euler_number == 0 and min(part.area_faces) > 1e-9
        assert np.allclose(part.bounds, [[-15.45, -22.8, 0], [15.45, 15.45, 4]])

        # Sample vertices, edge midpoints and face centres on the inside wall.
        triangles = part.triangles
        wall = triangles[(np.linalg.norm(triangles[:, :, :2], axis=2) < 13.16).all(axis=1)]
        mids = (wall + np.roll(wall, 1, axis=1)) / 2
        samples = np.vstack((wall.reshape(-1, 3), mids.reshape(-1, 3), wall.mean(axis=1)))
        u, v, z = samples.T
        radius = np.hypot(u, v)
        turns = np.arctan2(v, u) / (2 * np.pi)
        assert z.min() == 0 and z.max() == 4
        error = np.abs(radius - profile(letter, z, turns)).max()
        assert error < .019, f"{letter} bore differs by {error:.4f} mm"
        guide = .625 if letter == "C" else .32
        assert radius[np.minimum(z, 4 - z) <= guide].min() > 12.716
        if letter != "A":
            check_stem(radius, z, turns)
            # Flip the plate and align the helix at the opposite end.
            check_stem(radius, 4 - z, 4 / PITCH - turns)
        print(f"{letter} passed, maximum sampled profile error {error:.4f} mm")


if __name__ == "__main__":
    check_plate(Path(sys.argv[1] if len(sys.argv) > 1 else ".") / NAME)
