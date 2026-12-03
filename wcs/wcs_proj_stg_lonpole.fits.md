# wcs_proj_stg_lonpole.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_stg_lonpole.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 51 x 35 `uint8` image. `STG`, stereographic, with `LONPOLE = 150` instead of the default 180, which rotates the sky by 30 deg about the reference point.

`wcs_proj_stg_lonpole.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 81 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 85 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 51 x 35 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- `STG`
- `LONPOLE` override
- `CDi_j`, rotated

**File size**: 5,760 bytes; `.wcs.json` 22,455 bytes. **SHA-256**: `97863203ee06ff714b1cd4fcb3a5b63759cf6e83b2d1ab03b55f231682db6cd6`; `.wcs.json` `3ec36eb956b6d572a6380c7c39815e058df0a2df357383a079e7a625df164bc5`
