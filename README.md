# DigiFilm Lens

> [!WARNING]
> **Experimental · The SoCal fits, but all four trial photos were severely blurred.**
> No obvious light leak appeared during the M25-B dry fit. Controlled side-light testing and lens retention are still open. Support the lens by hand and leave the mount unglued. [See the trial and next test](docs/tests/socal-01.md#first-socal-photos).

A printable way to explore fisheye converters on a fixed-lens DigiFilm camera. A 35 mm partial sleeve locates the mount over the barrel while tapered ends clear the curved step between the black and white panels.

[37 mm and SoCal guide](docs/37mm.md) · [Moment T-Series guide](docs/moment.md) · [Process and testing](#process-and-testing) · [Printable checklist](docs/tests/DigiFilm-SoCal-Checklist.pdf) · [All downloads](downloads)

<img src="docs/DigiFilm-SoCal.png" width="460" alt="Concept view of the DigiFilm camera with a black fisheye converter">

*AI-assisted concept mockup based on a prototype photo. Lens outline and lettering are illustrative. [View the first four photos taken through the converter](#first-socal-photos).*

## Start here

**Check the camera fit first.** Download [V2.2](downloads/DigiFilm-2.2.zip) and print `DigiFilm_V2_2_B_Plate.stl`. Try **b35.2 → b35.1 → b35.0** with the arc toward the viewfinder. Move down a size only if the gauge seats freely and still has play. Stop at resistance. The 35.0 mm sleeve worked best on the test camera.

**If b35.0 binds, skip V4 and M25 on your camera.** Scaling the whole part changes the thread pitch or bayonet dimensions. [V3B.1](downloads/DigiFilm-3B.1.zip) offers larger sleeves for Moment. Even if b35.0 fits, check each empty carrier again because it wraps farther around the barrel.

**Using the Sensei 25–37 mm ring?** On the [A/B/C plate](downloads/DigiFilm-M25-ABC.zip), B threaded easily and seated flush with no wobble. The build-plate side worked best. The [M25-B full mount](downloads/DigiFilm-M25-B.zip) carries that same bore into the scalloped camera sleeve. **The ring screwed into the full M25-B and the assembly dry-fitted on the camera.** [See the photos](#m25-b-dry-fit) and [record repeat trials](docs/tests/socal-01.md#m25-step-up-ring).

| Next test | Download | What to print |
|---|---|---|
| 25 mm thread entry | [M25 A/B/C](downloads/DigiFilm-M25-ABC.zip) | `DigiFilm-M25-Lead-In-ABC.stl` contains three labeled test rings. Try A first, then compare B and C from both sides. |
| Full 25 mm carrier | [M25-B](downloads/DigiFilm-M25-B.zip) | Print `DigiFilm-M25-B-Carrier.stl` flat face down, **25 B** and sleeve up. [Try the ring alone](docs/37mm.md#m25-step-up-ring) from the bed side. |
| Direct 37 mm threads | [V4.1](downloads/DigiFilm-4.1.zip) | `DigiFilm_V41_Test_Plate.stl` includes three carriers and the pilot plug. Start with III off camera. |
| Scalloped grip | [V4.2](downloads/DigiFilm-4.2.zip) | `DigiFilm_V42_Scalloped_M37_III.stl` uses the V4.1 III thread. |
| M25-B side shields | [TPU Band 01](downloads/DigiFilm-M25-B-Band-01.zip) | [Fit guide and paper template](docs/DigiFilm-M25-B-Band-Guide.pdf) · Test on the existing M25-B. |
| V4.3 side light | [V4.3](downloads/DigiFilm-4.3.zip) | Print the PLA carrier and TPU 85A seal A separately. Compare with seal B. |
| Moment T-Series | [V3B](downloads/DigiFilm-3B.zip) and [V4](downloads/DigiFilm-4.zip) | Try `Socket_test.stl` first, then check `DigiFilm_V4_Moment35.stl` separately. |

**Sleeve size and thread fit are separate.** V2.2 labels give the sleeve diameter in millimeters. I, II and III vary the thread clearance while keeping a 35.0 mm sleeve. The original M25 kit marks the largest clearance with **III**. The new mount is engraved **25 B**. The A/B/C test rings stay off the camera.

On GitHub, open a ZIP and choose **Download raw file**. Extract it and read the included notes. Import one plate or the individual parts at 100% in millimeters. [Follow the 37 mm fit test](docs/37mm.md#fit-test) or [check the Moment bayonet](docs/moment.md) before bringing the optic near the camera.

## Hardware explored

| Part | Where it fits |
|---|---|
| [SoCal Cameras 37 mm 0.2× LO-PRO](https://socalcameras.com/products/socal-cameras-37mm-0-2x-lo-pro-fisheye-for-camcorders-new-black-1) | Dry-fitted via the Sensei ring on M25-B. Direct V4 engagement is unverified. The 0.75 mm pitch and rear clearance need verification. |
| [Sensei SUR-2537 aluminum 25–37 mm step-up ring at B&H](https://www.bhphotovideo.com/c/product/997649-REG/sensei_sur_2537_25_37mm_step_up_ring.html) | M25 targets the small male thread. Its pitch is provisionally 0.75 mm. The metal 37 mm socket faces the lens. It cannot test the female V4 socket. |
| [Moment 14 mm fisheye](https://www.shopmoment.com/products/14mm-fisheye-lens) · [Mobile lenses](https://www.shopmoment.com/collections/mobile-lenses) | Select T-Series for the separate bayonet experiment. Lens engagement and alignment are pending. |
| [3M 9472LE double-sided transfer tape with 300LSE adhesive](https://www.3m.com/3M/en_US/p/d/b40071705/) | Industrial adhesive reference. The clear tape is 0.13 mm thick. Use a removable shim to check spacing during dry fits. [Seal test procedure](docs/37mm.md#seal-and-adhesive-test). |

## Process and testing

### How much of the viewfinder would we lose?

The 35 mm barrel sits just below the finder. The Holga looked affordable, but its wider housing put the top edge close to the window. The Moment was narrower. The SoCal looked promising for keeping the camera shallow.

Adding the mount changed the comparison. The early model projected **47.4 mm for Holga, 29.1 mm for Moment and 25.4 mm for SoCal** from the barrel rim. The dashed line projects the bottom of the finder window forward. Actual obstruction depends on the viewing angle.

![Mounted side profiles showing the printed carrier in teal, metal step-up ring in orange and projected lower edge of the viewfinder](docs/process/DigiFilm_Mounted.png)

*These are planning estimates. The SoCal envelope came from product photos. The mounted SoCal drawing includes an exposed metal ring, so its depth does not describe the current V4 assembly.*

### Getting closer to the camera

V3A recessed the metal ring into a printed pocket. V3A.2 let the ring form most of the floor. That saved an estimated **1.2 mm** at the cost of moving the threaded stem inside the barrel recess. Both sections assume the same ring dimensions and exclude adhesive and seal thickness.

| [V3A · 5.0 mm to ring face](docs/process/DigiFilm_V3A.png) | [V3A.2 · 3.8 mm to ring face](docs/process/DigiFilm_V3A2.png) |
|---|---|
| ![Recessed metal ring on a printed floor](docs/process/DigiFilm_V3A.png) | ![Metal ring sitting on a thin peripheral ledge](docs/process/DigiFilm_V3A2.png) |

V4 removed the metal ring by printing the female thread directly. V4.1 added a pilot to the plug to help start the thread squarely. The scalloped grip on that plug inspired the V4.2 rim.

M25 keeps the V4.2 grip and replaces the center with a 25 mm through-thread. The goal is to leave the ring in place and swap lenses on metal threads. The ring sits on the 4 mm face, so measure the assembled depth and compare viewfinder obstruction with direct V4. The recessed-ring estimates above apply only to V3A and V3A.2.

### What the prints taught us

On the test camera, 35.2 mm had some travel. A 35.0 mm bore and 5 mm central sleeve depth gave the best fit. A longer wrap hit the curved housing, so the B profile tapers toward the ends. The V4.1 sleeve wraps 153° around the barrel, compared with 144° for V2.2. The original V4 threads were hard to start. With the V4.1 pilot plug, II and III engaged and III felt most secure. That result covers printed parts only. Direct V4 fit with the SoCal, optical alignment, long-term attachment, light sealing and viewfinder clearance with the actual converter remain open.

### Why test the thread start?

The first M25 carriers were printed with a **0.4 mm nozzle**. Only **25 I**, the tightest, caught the metal thread. Turning it took excessive pressure. The ring would not enter **25 II or III**, even though both have more clearance in the design. A close-up shows a rough spot inside the bore. Two ruler photos suggest a 0.75 mm pitch. We still need to verify the pitch and find where the ring catches.

We tested the metal ring by itself on the [A/B/C plate](downloads/DigiFilm-M25-ABC.zip). [See the bench log](docs/tests/socal-01.md#m25-entry-test) for the observations and repeat procedure.

| Piece | Design | Reported result |
|---|---|---|
| A | Smooth 25.44 mm bore | Felt too large. A is a slip check with no threads to hold the stem. |
| **B** | Original 25 III entry on both faces | **Best fit.** Screwed in easily and seated completely flush without wobble. The build-plate side worked better. |
| C | Longer guide and gradual thread start | No separate fit details reported. |

**What changed in M25-B?** The full mount uses B’s exact inner surface and retains the original 35.0 mm sleeve, 4 mm face and scalloped grip. B and the original 25 III have the same bed-side entry. The camera-side chamfer increased from 0.20 to 0.32 mm. We still do not know why the first III print caught. Repeat trials will check seating, wobble and clean removal.

### M25-B dry fit

The Sensei ring screwed into the full carrier and the assembly fit against the DigiFilm by hand. These photos show the ring alone, before adding the SoCal lens or the TPU band.

| Angle · 01 | Front · 02 | Side · 03 |
|---|---|---|
| [![Sensei ring threaded into the printed mount](docs/tests/socal-01/m25-b-01.webp)](docs/tests/socal-01/m25-b-01.webp) | [![Front view showing finder clearance](docs/tests/socal-01/m25-b-02.webp)](docs/tests/socal-01/m25-b-02.webp) | [![Side gap near the curved body transition](docs/tests/socal-01/m25-b-03.webp)](docs/tests/socal-01/m25-b-03.webp) |

The side view shows a gap at the curved panel transition. Whether that gap affects contrast is still unknown. The finder also sits close to the rim.

[Band 01](downloads/DigiFilm-M25-B-Band-01.zip) stretches around the 24 scallops of the existing carrier. Its two flaps aim to shade the side gaps. The band cannot hold the lens on the camera. Use the [illustrated guide](docs/DigiFilm-M25-B-Band-Guide.pdf) and [page 7](docs/tests/DigiFilm-SoCal-Checklist.pdf#page=7) to compare the same scene with the seams open, shaded by card and covered by the band. **Physical band fit and light blocking remain untested.**

### First SoCal photos

**December 29, 2026 · DigiFilm → M25-B → Sensei 25–37 mm → SoCal 0.2× LO-PRO**

The parts fit together by hand. All four indoor frames show strong curvature and a dark border, but even the center lacks usable detail. No obvious side leak was reported. These images alone cannot tell us whether spacing, focus compatibility or processing caused the blur. Select a frame for the full image.

| RETR0176 | RETR0177 |
|---|---|
| [![Trial RETR0176, blurred fisheye view](docs/tests/socal-01/RETR0176.webp)](docs/tests/socal-01/RETR0176.webp) | [![Trial RETR0177, blurred fisheye view](docs/tests/socal-01/RETR0177.webp)](docs/tests/socal-01/RETR0177.webp) |
| **RETR0178** | **RETR0179** |
| [![Trial RETR0178, blurred fisheye view](docs/tests/socal-01/RETR0178.webp)](docs/tests/socal-01/RETR0178.webp) | [![Trial RETR0179, blurred fisheye view](docs/tests/socal-01/RETR0179.webp)](docs/tests/socal-01/RETR0179.webp) |

**Next experiment** · [Compare six setups in daylight](docs/tests/socal-01.md#focus-and-spacing) with the same target, starting with the bare camera. [Print page 8](docs/tests/DigiFilm-SoCal-Checklist.pdf#page=8) to record the results before changing the mount.

### Open tests

[**Test 01 · Results log**](docs/tests/socal-01.md) · [**Printable checklist**](docs/tests/DigiFilm-SoCal-Checklist.pdf)

Use **page 5** for the [M25-B carrier](docs/tests/socal-01.md#m25-step-up-ring) and **page 6** to repeat A/B/C. With the lens, use a separate copy of page 3 for each setup.

- [x] **First M25 trial** — [All three original carriers failed](docs/tests/socal-01.md#first-m25-trial).
- [x] **Select the thread entry** — [B worked best from the bed side](docs/tests/socal-01.md#m25-entry-test).
- [x] **M25-B initial dry fit** — Metal ring threaded into the full carrier and held against the camera.
- [x] **First SoCal photos** — Full dry fit achieved. Image quality failed in [all four frames](#first-socal-photos).
- [ ] **M25-B repeatability** — Verify the ring pitch independently. Test the 25 mm end off camera for a flush seat, no play and clean release on three attempts. Check rear clearance again with the lens attached.
- [ ] **Side light leaks** — Compare open and shaded seams on each mount. Test Band 01 on M25-B. Try gaskets A and B separately on V4.3 only. Check flare and contrast.
- [ ] **Real metal threads** — Measure the SoCal pitch and rear projection. Check for binding, wobble, bottoming and glass clearance.
- [ ] **Moment bayonet** — Check tab engagement, release and optical centering with a supported T-Series lens.
- [ ] **Image quality** — Compare focus, circular borders and corner shading against the bare camera. Check the finder and flash with each lens.
- [ ] **Attachment** — Check gasket compression, adhesive compatibility, creep and resistance to twisting during lens changes. No load rating has been established.

## Design history

Each link opens a version ZIP. Git commits reconstruct the design milestones from saved outputs. V3A explores metal rings and V3B explores Moment sockets. In V2.2, A and B label sleeve shapes. In V4.3, they label seals. The M25 A/B/C letters identify test rings.

| Version | Change |
|---|---|
| [M25-B Band 01](downloads/DigiFilm-M25-B-Band-01.zip) | Pair two side flaps with one removable stretch band. Physical tests pending. |
| [M25-B](downloads/DigiFilm-M25-B.zip) | Transfer the B test bore into the 35 mm scalloped carrier and engrave **25 B** on the camera side |
| [M25 A/B/C](downloads/DigiFilm-M25-ABC.zip) | Compare a smooth bore, the 25 III entry and a longer guide on one plate |
| [M25](downloads/DigiFilm-M25.zip) | Test three female M25 × 0.75 clearances for a 25–37 mm metal step-up ring on the scalloped carrier |
| [4.3](downloads/DigiFilm-4.3.zip) | Compare two flexible side seals on a recessed PLA rim, one at a time |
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

## Rebuild and verify

[Build instructions and checks](docs/build.md) cover every download. Use the [M25-B generator](src/make_m25_b.py) for the current step-up ring mount or the [V4 generator](src/threaded.py) for V4.1 through V4.3. Each ZIP also contains its own scripts.

The [archive check](tools/check_downloads.py) inspects 68 printable files across 17 ZIPs, including plates. Separate checks cover [M25-B](tools/test_m25_b.py), the [A/B/C plate](tools/test_m25_abc.py), the [three M25 carriers](tools/test_threads.py) and the [V4 threads and seals](tools/check_fit.py). These checks cannot establish printed tolerances, light sealing or lens retention.

## Credits

Independent prototype project. Moment socket derivatives use [Moment lens cap (T SERIES)](https://makerworld.com/en/models/695929-moment-lens-cap-t-series) by **\_\_overprinted**, with the rear opened and the housing replaced. Those parts and mixed plates containing them are shared under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). See the [remix notes](docs/moment.md). No broader license has been selected for original work.
