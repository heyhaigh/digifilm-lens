# DigiFilm Lens

A printable way to explore fisheye converters on a fixed-lens DigiFilm camera. A 35 mm partial sleeve locates the mount over the barrel while tapered ends clear the curved step between the black and white panels.

[37 mm and SoCal guide](docs/37mm.md) · [Moment T-Series guide](docs/moment.md) · [All downloads](downloads)

<img src="docs/DigiFilm-SoCal.png" width="460" alt="Concept view of the DigiFilm camera with a black fisheye converter">

*AI-assisted concept mockup based on a prototype photo. Lens outline and lettering are illustrative. Physical testing with the SoCal lens is pending.*

## Start here

| Goal | Download | First part to try |
|---|---|---|
| Check the camera fit | [V2.2](downloads/DigiFilm-2.2.zip) | B35.0 with arc toward the finder |
| Check 37 mm threads | [V4.1](downloads/DigiFilm-4.1.zip) | Test Plate with three clearances and a pilot plug |
| Try the scalloped grip | [V4.2](downloads/DigiFilm-4.2.zip) | III with 24 scallops and a 41 mm outer diameter |
| Investigate side light | [V4.3](downloads/DigiFilm-4.3.zip) | PLA carrier and a separate TPU 85A seal A |
| Explore Moment optics | [V4](downloads/DigiFilm-4.zip) | Moment35 integrated socket |

Open the ZIP and import either a plate or individual parts into your slicer at 100% in millimeters. Print only the parts you need. All mounts are dry-fit prototypes. Support the lens by hand and check glass clearance. The sleeve alone cannot be relied on to carry a lens.

## What the prints taught us

On the test camera, 35.2 mm had some travel. A 35.0 mm bore and 5 mm central sleeve depth gave the best fit. A longer wrap hit the curved housing, so the B profile tapers toward the ends. The original threaded set was hard to start. With the V4.1 pilot plug, II and III engaged and III felt most secure. That result covers printed parts only. Metal thread fit, optical alignment, long-term attachment, light sealing and viewfinder clearance with an actual converter remain open.

## Design history

Each link opens a version ZIP. Git commits reconstruct the design milestones from saved outputs. The A and B branches explore metal rings and Moment sockets respectively.

| Version | Change |
|---|---|
| [4.3](downloads/DigiFilm-4.3.zip) | Seat two flexible side seal profiles on a recessed PLA rim |
| [4.2](downloads/DigiFilm-4.2.zip) | Scallop the outer edge of the III carrier |
| [4.1](downloads/DigiFilm-4.1.zip) | Add pilot plug, progressive thread entry and three clearance trials |
| [4](downloads/DigiFilm-4.zip) | Cut M37 threads, extend the sleeve and integrate the Moment carrier |
| [3A.2](downloads/DigiFilm-3A.2.zip) | Reduce the ring ledge and engrave a three-size plate |
| [3A](downloads/DigiFilm-3A.zip) | Recess a trial metal step-up ring into the tapered carrier |
| [clearance](downloads/DigiFilm-clearance.zip) | Compare estimated Holga, Moment and SoCal footprints |
| [3B.1](downloads/DigiFilm-3B.1.zip) | Integrate Moment sockets with both V2.2 sleeve profiles |
| [2.2](downloads/DigiFilm-2.2.zip) | Compare straight and tapered sleeve ends at the body transition |
| [3B](downloads/DigiFilm-3B.zip) | Extract the Moment T-Series socket and make a standalone test plate |
| [2.1](downloads/DigiFilm-2.1.zip) | Test deeper sleeves at 35.0, 35.1 and 35.2 mm |
| [2-engraved](downloads/DigiFilm-2-engraved.zip) | Engrave diameters on the three V2 gauges |
| [2](downloads/DigiFilm-2.zip) | Fit a 35 mm barrel with a partial rear sleeve |
| [1](downloads/DigiFilm-1.zip) | Gauge 28 to 36 mm bezel sizes with plain ring pockets |

## Working with the generators

The version ZIPs include the available Python geometry scripts. Use a scratch directory since scripts write into the current folder. Install numpy, trimesh, manifold3d, scipy, networkx and lxml. Unpack 4, 4.1, 4.2 and 4.3 into sibling folders named V4, V41, V42 and V43. Keep filenames intact. Run python build.py from inside V41, V42 or V43 with earlier folders present. V4 uses thread.py and gauge.py. Some scripts depend on the earlier source text, so keep an unedited copy. For Moment builds, place the original creator's 3MF alone in a sibling upload folder. V3B.1 includes the joint V2.2 generator.

## Credits

Independent prototype project. Moment socket derivatives use [Moment lens cap (T SERIES)](https://makerworld.com/en/models/695929-moment-lens-cap-t-series) by **\_\_overprinted**, with the rear opened and the housing replaced. Those parts and mixed plates containing them are shared under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See the [remix notes](docs/moment.md). No broader license has been selected for original work.
