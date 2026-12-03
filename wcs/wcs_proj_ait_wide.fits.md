# wcs_proj_ait_wide.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_ait_wide.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 83 x 45 `uint8` image. `AIT`, Hammer-Aitoff, over the whole sky (about 4.3 deg pixels), galactic, with `CRVAL2 = 31.5` (an oblique aspect). Pixels outside the ellipse have no world coordinates.

`wcs_proj_ait_wide.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 225 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 75 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 83 x 45 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- `AIT`, oblique, all-sky
- galactic
- pixels outside the projection's domain

**File size**: 8,640 bytes; `.wcs.json` 33,659 bytes. **SHA-256**: `85781d7132485092b7e34591b026e1f9c3d24f39dc21c20a43ab35bb432fbbde`; `.wcs.json` `81e2b55acac580ff492f16e00c7ec79a778eaa7e2fe88c4d72e91efdaf419f16`
