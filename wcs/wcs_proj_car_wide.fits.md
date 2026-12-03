# wcs_proj_car_wide.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_car_wide.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 73 x 41 `uint8` image. `CAR`, plate carrée, over most of the sky (4.75 x 4.25 deg pixels, rotated 10 deg), with `CRVAL2 = -23.5`: the native equator is not the celestial one, so the default `LONPOLE` (180, as `CRVAL2 < 0`) and the oblique rotation are exercised. Pixels whose native latitude is beyond +-90 deg have no world coordinates.

`wcs_proj_car_wide.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 225 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 129 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 73 x 41 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- `CAR`, oblique, wide field
- `PCi_j` x `CDELTi`, rotated
- pixels outside the projection's domain

**File size**: 8,640 bytes; `.wcs.json` 43,904 bytes. **SHA-256**: `76dd5346cf9c3e2f2f985496805189f08c1355fac485724d69a6b7ed0fa2e9b4`; `.wcs.json` `3b5ad6ec15c433a03c1ed3ab2803ae84dc2d6908e8bb93fab57815ce31d1835b`
