# wcs_proj_tan_sip_forward.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_tan_sip_forward.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 61 x 45 `uint8` image. `TAN-SIP` with the same forward `A`/`B` as `wcs_proj_tan_sip_inverse` and no `AP`/`BP`, so world -> pixel has to invert `A`/`B` iteratively.

`wcs_proj_tan_sip_forward.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 81 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 81 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 61 x 45 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- SIP `A`/`B` with low-order terms, no inverse
- `CDi_j`, rotated

**File size**: 8,640 bytes; `.wcs.json` 21,917 bytes. **SHA-256**: `196f4326567517fb234380169f9deb7c01733bb663318520edea4fbb35cb81a1`; `.wcs.json` `69955168efb054d5561c2e61057299f1691cb164e25cb0b88fa76d5f8d5ed487`
