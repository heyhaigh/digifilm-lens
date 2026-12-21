# SoCal 0.2× and 37 mm hardware · Test 01

**Status — Not started** · [37 mm guide](../37mm.md) · [Open tests](../../README.md#open-tests)

Can the SoCal seat squarely, stay clear of the DigiFilm glass and give us a centered fisheye image with a usable viewfinder?

> [!WARNING]
> Dry fit only. Work over a padded surface. Keep the lens supported independently and leave the carrier unglued. Stop if anything binds, sheds plastic, tilts or touches glass. If clearance is uncertain, stop before putting the assembly on the camera.

**Set out** the V4.1 carriers and pilot, calipers, a pitch gauge if available, a grid, a desk lamp and an opaque card. Add V4.2 and V4.3 with both seals if printed.

Use GitHub’s pencil to edit this log. Change `[ ]` to `[x]` for **checks performed**, including failed attempts. Replace dashes with observations or filenames. Mark skipped tests and give the reason. Use **Pass**, **Fail**, **Inconclusive** or **Skipped** in the verdict column.

## 1. Unpack and measure

- [ ] Photograph the lens and B&H part markings, both threaded ends and a side profile beside a ruler. Keep shipping labels and order details out of public photos.
- [ ] Measure from the flat shoulder that seats against the mount. Use a side view for glass projection. Keep measuring tools off the optics.

| Record | Actual value |
|---|---|
| Date, camera model and shooting mode | — |
| Print version, file, material, nozzle and layer height | — |
| SoCal model, widest diameter, mass and depth forward of shoulder | — |
| Rear thread outside diameter and pitch in mm, plus how verified | — |
| Shoulder to end of threaded stem / deepest rear projection in mm | — / — |
| B&H brand and SKU, male size / female size, pitch if known | — |
| Reference photos | — |

**Identify the 37 mm end first.** If it is the [Sensei SUR-2537](https://www.bhphotovideo.com/c/product/997649-REG/sensei_sur_2537_25_37mm_step_up_ring.html), its 37 mm female side can receive the SoCal off camera. Its 25 mm male side cannot test V4. A different part with a verified **male M37 × 0.75** thread can test V4 separately. Leave the ring out of the direct SoCal-to-V4 assembly.

## 2. Test threads off camera

- [ ] Check the SoCal pitch with a gauge or explicit specification. A 37 mm label or a successful printed plug test alone cannot confirm 0.75 mm. Record any unverified pitch. Skip incompatible pairs and stop if the thread does not start freely.
- [ ] Inspect the threads. Try the printed pilot in V4.1 III first. It felt best in the earlier plastic test. Check the B&H part only in a compatible pairing.
- [ ] Compare the metal stem with the [rear taper](../37mm.md#direct-threads). The opening narrows at **2.875 mm**. The pilot has a narrow tip. Check a longer full-width stem for interference before turning it.
- [ ] Hold each pair square, turn gently backward until the start drops, then clockwise with fingertips. Count turns from pickup. Stop at resistance. Check the shoulder all around, feel for play and inspect for debris after removal. Try II and I only if needed.

| Pair | Turns | Flush, play, release or stop reason | Verdict |
|---|---:|---|---|
| Printed pilot → V4.1 III | — | — | — |
| SoCal → B&H female 37 mm, if applicable | — | — | — |
| B&H male M37 × 0.75 → V4.1 III, if applicable | — | — | — |
| SoCal → V4.1 III | — | — | — |
| SoCal → V4.1 II | — | — | — |
| SoCal → V4.1 I | — | — | — |
| SoCal → V4.2 scalloped III | — | — | — |
| SoCal → V4.3 seal carrier | — | — | — |

**Repeat the best direct fit twice.** Proceed only if the SoCal seats flush and releases cleanly each time, with no binding, skipping, bottoming or rocking. If none qualifies, save a close-up of the gap or damage and skip the assembled tests.

## 3. Check the camera fit

- [ ] Fit the empty 35.0 mm carrier with its arc toward the finder. Check the white step, both curved ends and any tilt. Photograph the front straight on and both sides.
- [ ] Compare the space available behind the seating shoulder with the deepest rear projection. Check both glass and bezel clearance, allowing for measurement uncertainty and movement. Record the smallest gap and method below.
- [ ] Assemble off camera. Support the optic by hand throughout the dry fit. Stop if the carrier lifts, rotates or shifts. Recheck clearance after any carrier or gasket change.

| Print and seal | Minimum gap (mm) and method | Depth from barrel rim (mm) | Photos and fit notes |
|---|---|---|---|
| — | — | — | — |

## 4. Compare the images

- [ ] Keep the camera position, target distance, light and mode fixed. Shoot each pair bare first, then with the same supported assembly. Keep flash off except for the flash pair. Skip flash if the assembly blocks it. Record any automatic exposure changes.
- [ ] Look through the finder from the same eye position before and after fitting. Note how much of the bottom edge disappears and compare framing with the saved image.

| Shot | Bare file | SoCal file | What changed? |
|---|---|---|---|
| Grid or door frame | — | — | Added coverage, curvature and centering — |
| Evenly lit wall | — | — | Full circle, clipped edges or uneven corner shading — |
| Detailed subject near and far | — | — | Center and edge sharpness, usable focus distance — |
| Viewfinder framing | — | — | Obstruction and mismatch with saved frame — |
| Wall with flash on | — | — | New shadow, flare or reflection — |
| Real scene | — | — | Favorite frame and whether the distortion works — |

## 5. Isolate side light

- [ ] Use the **same V4.3 carrier** for every row. Aim at a dark, textured subject with flash off. Keep a lamp just outside the frame. Hold its distance and angle fixed for each side.
- [ ] Shoot unsealed, then shade only the seams with an opaque card. Keep light on the front glass unchanged and the card out of frame. Compare [TPU 85A seals](../37mm.md#seal-and-adhesive-test) A and B one at a time. Stop if either lifts the mount.
- [ ] Repeat from the other side. Repeat any suspicious pair with matched exposure if possible. Mark ambiguous changes inconclusive.

| V4.3 setup | Lamp left file | Lamp right file | Haze, contrast loss, gap or tilt |
|---|---|---|---|
| Open seams | — | — | — |
| Open seams shaded by card | — | — | — |
| Seal A alone | — | — | — |
| Seal B alone | — | — | — |

If shading the seams repeatedly restores contrast, investigate side light. A fixed dark border that persists when shaded may be vignetting. Record “no leak observed under these conditions” only when the comparison supports it.

## 6. Save the result

| Decision | Finding and evidence |
|---|---|
| SoCal and B&H part compatibility | — |
| Best direct carrier, or why none passed | — |
| Finder, flash and fisheye quality | — |
| Side light and preferred seal, if any | — |
| Next change or repeat test | — |

- [ ] Set the status to **Partial**, **Stopped** or **Complete**. Save paired images in a `socal-01/` folder beside this file. Use links like `[Grid](socal-01/grid-socal.jpg)` in the tables. Remove location metadata before publishing.
- [ ] Update only the [open tests](../../README.md#open-tests) supported by the evidence. Keep attachment strength, long-term retention and Moment fit open. A supported dry fit cannot establish them.
