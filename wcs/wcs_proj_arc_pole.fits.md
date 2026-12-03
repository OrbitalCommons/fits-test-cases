# wcs_proj_arc_pole.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_arc_pole.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 57 x 41 `uint8` image. `ARC`, zenithal equidistant, 0.69 deg from the north celestial pole, with a field about 3.4 x 2.4 deg that contains the pole, so its points span every right ascension.

`wcs_proj_arc_pole.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 81 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 85 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 57 x 41 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- `ARC`
- a field containing the celestial pole
- `CDi_j`, rotated

**File size**: 5,760 bytes; `.wcs.json` 22,327 bytes. **SHA-256**: `ec636f99c079d8e01098e4c8d293e4c6606b2ce7e2e4785dc20d9361c614130f`; `.wcs.json` `ffbc2fff70d1d85fa99c328a7f762993b8295fae043bcbc6ab34894c52a2c505`
