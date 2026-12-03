# wcs_proj_sin_slant.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_sin_slant.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 53 x 37 `uint8` image. `SIN` with a non-zero slant, `PV2_1 = 0.1237` and `PV2_2 = -0.0718` (Paper II's generalised orthographic projection, as for an east-west array).

`wcs_proj_sin_slant.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 81 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 85 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 53 x 37 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- `SIN` with `PV2_1`/`PV2_2` slant
- `PCi_j` x `CDELTi`, rotated

**File size**: 5,760 bytes; `.wcs.json` 22,810 bytes. **SHA-256**: `2313507c6cd399574d0f633fde8b4cd8038c531414339f30aacb58fc6720f6d7`; `.wcs.json` `4d986c6532ab6b668994c526dfcb9ef23126a4658af8a8582fa60c622de57c5a`
