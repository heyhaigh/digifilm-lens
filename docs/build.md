# Rebuild and verify the prototypes

[Version index](../README.md#design-history) · [37 mm fit test](37mm.md#fit-test) · [Moment guide](moment.md)

**To print an existing part**, extract its ZIP and read the enclosed notes. The STL and 3MF files contain geometry. Choose the correct printer and material settings in your slicer. Python is only needed to rebuild or check files.

## Set up Python

Run these commands from the repository root. The [package versions](../requirements.txt) match the Python 3.12 environment used for the checks.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, create the environment with `py -3.12 -m venv .venv` and activate it with `.\.venv\Scripts\Activate.ps1` before the install step.

## Check the published designs

```sh
python tools/check_downloads.py
python tools/check_fit.py
```

- [check_downloads.py](../tools/check_downloads.py) reads 18 ZIPs in place. It checks archive integrity, the presence of instructions, local file links, copies of the V4 and M25 scripts and an inventory of 69 printable files containing 107 solids. Counts include copies on plates. Each solid must be closed, consistently wound, positive in volume and resting on Z = 0.
- [check_fit.py](../tools/check_fit.py) moves the V4.1 plug along the modeled 0.75 mm pitch in 30° steps from seated to fully withdrawn. It checks 53 positions in each of V4.1 I, II and III, V4.2 III and V4.3 III. A half-turn without axial travel must cause interference in each socket. This control catches oversized smooth holes that would pass a clearance test.
- The same script checks each TPU seal for collisions with the V4.3 carrier in its intended position. It does not model the camera body or deformation.

A pass cannot establish real thread fit, lens retention, compression, optical alignment or light sealing. See [open tests](../README.md#open-tests) before trying hardware.

## Build the threaded versions

### M25 entry test

The [A/B/C ZIP](../downloads/DigiFilm-M25-ABC.zip) contains the original plate, the [generator](../src/make_m25_abc.py), its shared M25 geometry and the [plate check](../tools/test_m25_abc.py). Run from the repository root after installing the dependencies above.

```sh
python src/make_m25_abc.py build/m25-abc
python tools/test_m25_abc.py build/m25-abc
```

A checks the smooth bore. B repeats the original 25 III entry on both faces. C retains the same thread and clearance with a 0.625 mm unthreaded lead and a 0.5 mm ramp. The [physical comparison](tests/socal-01.md#m25-entry-test) is separate from the digital checks.

### M25-B Band 01

Run `python src/make_m25_band.py downloads/DigiFilm-M25-B.zip build/band` to generate the [removable band](../downloads/DigiFilm-M25-B-Band-01.zip). The check compares the rim with the actual carrier STL, samples 36 sections and tests aligned and misaligned positions. The fitted model assumes uniform stretch. Grip, camera contact and light blocking require physical tests.

### M25-B full carrier

The [M25-B ZIP](../downloads/DigiFilm-M25-B.zip) contains the ready-to-print STL. To rebuild it, the [generator](../src/make_m25_b.py) reads the center bore from the [published A/B/C plate](../downloads/DigiFilm-M25-ABC.zip) and joins it to the scalloped carrier. The script checks the input plate’s SHA-256 before copying its triangles.

```sh
python src/make_m25_b.py downloads/DigiFilm-M25-ABC.zip build/m25-b
python tools/test_m25_b.py downloads/DigiFilm-M25-ABC.zip build/m25-b
```

The [carrier check](../tools/test_m25_b.py) compares the inner surface with B and the outside with the original 25 III shell, checks for one closed solid and samples a virtual threaded stem. See [page 5 of the checklist](tests/DigiFilm-SoCal-Checklist.pdf#page=5) for the separate physical test.

### Original M25 step-up ring

The [M25 kit](../downloads/DigiFilm-M25.zip) includes three individual carriers, one combined plate and the same [generator](../src/make_m25.py) and [thread test](../tools/test_threads.py) as this repository. Run these commands from the repository root.

```sh
python src/make_m25.py build/m25
python tools/test_threads.py build/m25
```

Generation uses Python 3.10 or later. The NumPy test samples the three individual STLs against a nominal 2.5 mm long M25 × 0.75 stem. The modeled stem must clear the helical path and interfere when rotated half a turn without axial travel. The real Sensei pitch and stem length still need measurement.

### Direct V4

Run any of these independently. The [shared generator](../src/threaded.py) writes to `build/v4.1`, `build/v4.2` or `build/v4.3` by default. Use `--out DIR` for a custom directory. Matching filenames will be replaced.

```sh
python src/threaded.py 4.1
python src/threaded.py 4.2
python src/threaded.py 4.3
```

The checks above inspect the ZIPs. To compare a local build with its shipped STLs, run the following from the root after generating the three versions. Mesh exporters can vary across platforms, so investigate geometry if a binary comparison fails.

```sh
python - <<'PY'
from pathlib import Path
from zipfile import ZipFile

for version in ("4.1", "4.2", "4.3"):
    folder = Path("build") / f"v{version}"
    with ZipFile(f"downloads/DigiFilm-{version}.zip") as archive:
        for name in archive.namelist():
            if name.endswith(".stl") and archive.read(name) != (folder / name).read_bytes():
                raise SystemExit(f"Different STL in {version} — {name}")
    print(f"V{version} matches")
PY
```

## Build from one ZIP

Extract each version into its **own scratch folder**. Run the commands in that folder, left to right. Older scripts write directly into the working directory and can overwrite existing STLs and 3MFs. V4.1–V4.3 include a copy of the shared generator and write to a separate build directory.

| Version | Commands in order | Result |
|---|---|---|
| V1 | `python build.py` | Bezel gauges and plate |
| V2 and V2.1 | `python generate.py` in each folder | Sleeve gauges and plate |
| V2 engraved | `python engrave.py` | Engraved gauges and plate |
| V2.2 | `python build.py` | Six gauges, full plate and B-only plate |
| V3A | `python model.py` | Three ring seats |
| V3A.2 | `python model.py`, `python label.py` | Unmarked singles and engraved plate |
| V3B | `python adapt.py`, `python plate.py` | Moment gauge, carriers and credited 3MF |
| V3B.1 | `python build.py` | Six Moment carriers plus V2.2 gauge intermediates |
| Clearance | `python test.py` | 3MF with three estimated envelopes |
| V4 threaded | `python thread.py`, `python gauge.py` | Three carriers, plate and plug |
| V4 Moment | `python moment.py` | Integrated socket |
| V4 combined | `python all_four.py` | Combines the V4 M37 plate and Moment35 STL in the folder |
| V4.1 | `python build.py` | Three carriers, pilot and two plates |
| V4.2 | `python build.py` | Scalloped III |
| V4.3 | `python build.py` | PLA III and two TPU seals |
| M25 | `python source/make_m25.py rebuilt`, `python source/test_threads.py rebuilt` | Three scalloped carriers and a combined plate, then a digital thread check |
| M25-B Band 01 | `python make_m25_band.py DigiFilm-M25-B.zip build` with the separate carrier ZIP | One TPU band |
| M25-B | See the [offline commands](#m25-b-offline-rebuild) below | One carrier marked **25 B** |
| M25 A/B/C | `python source/make_m25_abc.py rebuilt`, `python source/test_m25_abc.py rebuilt` | One plate of three rings, then a digital check of both entries |

The print geometry is the same as in the earlier downloads. The rebuild scripts and notes have been revised. New 3MF exports can have different internal identifiers.

### M25-B offline rebuild

From the extracted M25-B folder with the dependencies installed, regenerate the reference plate in a scratch directory, then build and check the carrier.

```sh
python source/make_m25_abc.py reference
python source/make_m25_b.py reference/DigiFilm-M25-Lead-In-ABC.stl rebuilt
python source/test_m25_b.py reference/DigiFilm-M25-Lead-In-ABC.stl rebuilt
```

If the mesh exporter produces different plate bytes on your platform, use the original `DigiFilm-M25-ABC.zip` as the first argument to both M25-B scripts.

## Moment source

Generating the Moment sockets in V3B, V3B.1 and V4 requires the original [Moment lens cap (T SERIES)](https://makerworld.com/en/models/695929-moment-lens-cap-t-series#profileId-624926) by **\_\_overprinted**. Choose the profile named **0.2mm layer, 2 walls, 30% infill**. Keep its 3MF unchanged. You can assemble plates from the supplied STLs without this file.

Put the original at `../upload/Moment+lens+Cap+T+series.3mf` relative to the extracted generator folder, or set `DIGIFILM_MOMENT_3MF` to the original file's absolute path. The generator checks the uncompressed `3D/Objects/object_1.model` entry against this SHA-256 digest.

```text
c113e12482613aac963466541ecadcc253c87f3e1477c09665b579bac54c52ee
```

A mismatch can mean a different profile, a changed upload or a slicer re-export. The extraction uses coordinates specific to the original mesh. Check the source before adapting it. Keep the [creator credit and reuse terms](moment.md#credit-and-reuse) with the derivatives.
