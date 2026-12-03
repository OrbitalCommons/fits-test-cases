# wcs_proj_mer.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_mer.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 49 x 33 `uint8` image. `MER`, Mercator, with `CRVAL2 = 27.13` (an oblique aspect) and a rotated `CDi_j`.

`wcs_proj_mer.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 81 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 85 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 49 x 33 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- `MER`, oblique
- `CDi_j`, rotated

**File size**: 5,760 bytes; `.wcs.json` 22,953 bytes. **SHA-256**: `e0582451bef1f87b918c1f11519445f7e5b15859c7c079dc6ac2d9b16ca9d718`; `.wcs.json` `bac7ef4058599df2f9f474576a38939e8cb68c2f4e766124dc4e199591283985`
