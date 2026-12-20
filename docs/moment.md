# Moment T-Series socket

> [!WARNING]
> **Experimental hardware. Light leaks are still untested.**
> The camera sleeve and printed test plug have been dry-fitted. Neither lens system has been validated as a working assembly. Keep a hand under the lens during tests. Leave the mount unglued until fit, clearance and alignment are confirmed.

[Open tests](../README.md#open-tests)

[Version index](../README.md) · [Socket test](../downloads/DigiFilm-3B.zip) · [V3B.1 sleeves](../downloads/DigiFilm-3B.1.zip) · [Integrated V4](../downloads/DigiFilm-4.zip)

This design explores a twist-lock socket for [Moment mobile lenses](https://www.shopmoment.com/collections/mobile-lenses), starting with the [14 mm fisheye in T-Series](https://www.shopmoment.com/products/14mm-fisheye-lens). Other mount families and the 8 mm option have no demonstrated fit here. Check the exact mount generation before buying. No 37 mm ring is used.

1. Print `Socket_test.stl` from V3B to check the bayonet separately. Inspect the sliced ledges, remove loose strands and test over a soft surface. The original geometry came from a rear cap and does not establish a load rating.
2. The standalone socket is 24 mm across. It floats in the 25.4 mm V2.2 opening. Use an integrated carrier for alignment. V3B.1 compares straight and tapered ends. V4 includes `DigiFilm_V4_Moment35.stl` with longer tapered ends. V4 has a fixed 35.0 mm bore. If the 35.0 mm gauge binds, try the 35.1 or 35.2 mm sleeves in V3B.1. Keep the bayonet at 100% scale.
3. Print the integrated mount with its large flat face down. Inspect the sliced bayonet overhangs. **Repeat the tab test on the carrier.** The gauge is 3.68 mm deep and the integrated plate is 2.4 mm thick. Check how far the tabs and rear glass project beyond the plate. Verify that both tabs engage and release gently off camera. Stop if the print flexes, binds or sheds plastic.
4. Dry-fit the empty carrier with the raised arc toward the viewfinder. Check for rocking at the white panel. Support the lens independently. Check rear-element clearance, compare straight-on photos and inspect field symmetry. The modeled socket center is within 0.03 mm of the barrel center. Apparent offset in dry-fit photos remains unresolved. Camera optics, print tolerances, seating and parallax all matter.

The [37 mm seal and adhesive test](37mm.md#seal-and-adhesive-test) describes a separate experiment. The V4.3 gasket was designed for the threaded carrier. Fit on the Moment carrier is unverified.

## Credit and reuse

The Moment parts adapt [Moment lens cap (T SERIES)](https://makerworld.com/en/models/695929-moment-lens-cap-t-series) by **\_\_overprinted**. The socket walls were extracted, the back opened and the cap shell replaced by a gauge or DigiFilm carrier. The creator lists the source under [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/). The remixes and combined plates containing them use the same license. Keep attribution and the license with redistributions. No endorsement is implied. The packaged meshes are ready to slice. [Regenerating the socket](build.md#moment-source) requires the original 3MF from the creator.
