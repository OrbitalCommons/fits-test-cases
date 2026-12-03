# wcs_proj_zea.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_zea.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 47 x 39 `uint8` image. `GLON-ZEA`/`GLAT-ZEA`, zenithal equal-area, galactic, with a rotated, skewed `CDi_j`.

`wcs_proj_zea.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 81 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 85 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 47 x 39 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- `ZEA`
- galactic `GLON`/`GLAT`
- `CDi_j`, rotated and skewed

**File size**: 5,760 bytes; `.wcs.json` 22,792 bytes. **SHA-256**: `cbfb2a1a89a8410bd6564107921f4f63e7c0927d8781546814fc1441bea9ad6b`; `.wcs.json` `c797c42d4c0fe57a55c8d26aab0be7a8c3c167dfd962e6549d27de62340364f6`
