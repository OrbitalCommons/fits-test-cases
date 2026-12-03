# wcs_proj_vrad_stokes.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_vrad_stokes.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 13 x 9 x 5 x 2 `uint8` image. A 4-axis cube: `RA---TAN`/`DEC--TAN`, radio velocity `VRAD` in `km/s` (world coordinates in m/s, as wcslib converts spectral units to SI) and `STOKES`.

`wcs_proj_vrad_stokes.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 192 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 196 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 13 x 9 x 5 x 2 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- 4 axes
- `VRAD` with `CUNIT3 = 'km/s'`
- `STOKES`
- `PCi_j` x `CDELTi`, rotated

**File size**: 5,760 bytes; `.wcs.json` 84,122 bytes. **SHA-256**: `e2f950038c97fc98ba49777b26d8808aa548c0edf3a82b7ff2e495a9f9e86fa9`; `.wcs.json` `aee060263a82d4584fee74c6fd58c791ba02c1173929402d3ac8fb8877a9edd9`
