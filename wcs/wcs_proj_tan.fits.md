# wcs_proj_tan.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_tan.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 61 x 43 `uint8` image. `RA---TAN`/`DEC--TAN`, gnomonic, with a rotated and slightly skewed `CDi_j`.

`wcs_proj_tan.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 81 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 85 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 61 x 43 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- `TAN`
- `CDi_j`, rotated and skewed

**File size**: 5,760 bytes; `.wcs.json` 22,732 bytes. **SHA-256**: `4fe2e8b9ff7275080a68ecb1a2905bedf295a15f4a8a66246d4c39359d1a4905`; `.wcs.json` `01aeb7be1bfc43026ee3821dbc70d8d4c9f79da4bf1e33d72145af5febbad09e`
