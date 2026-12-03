# wcs_proj_tan_sip_inverse.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_tan_sip_inverse.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 61 x 45 `uint8` image. `TAN-SIP` with forward `A`/`B` to order 3, every term included (`A_0_0`, `A_1_0`, `A_0_1` too), a few pixels of distortion at the corners, and an `AP`/`BP` inverse to order 5 fitted to it by least squares (it differs from the exact inverse by up to 6e-4 px over the image, 0.02 px at the grid's margin). World -> pixel truth is given both as astropy's exact inverse of `A`/`B` (`all_world2pix`) and as the `AP`/`BP` inverse (`sip_foc2pix` of `wcs_world2pix`).

`wcs_proj_tan_sip_inverse.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 81 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 81 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none; and `pixel_ap`, the `AP`/`BP` inverse (`sip_foc2pix` of `wcs_world2pix`).

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 61 x 45 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- SIP `A`/`B` with low-order terms
- SIP `AP`/`BP` inverse
- `CDi_j`, rotated

**File size**: 11,520 bytes; `.wcs.json` 27,503 bytes. **SHA-256**: `e2c2eaafe47081513e0e054dc3ba37d7fe3ebc0230c838d62914cb183b527353`; `.wcs.json` `9a3bf6fc7bb030d836aab5386db8f374779a6d505e6594482e449b2eb70d577c`
