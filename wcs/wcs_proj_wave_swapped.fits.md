# wcs_proj_wave_swapped.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_wave_swapped.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 7 x 11 x 5 `uint8` image. A 3-axis cube with the axes in an unusual order: wavelength `WAVE` in `nm` first (world coordinates in m), then `DEC--ZEA` before `RA---ZEA`. The `PCi_j` matrix couples every axis, the spectral one included.

`wcs_proj_wave_swapped.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 64 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 68 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 7 x 11 x 5 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- 3 axes, latitude before longitude
- `WAVE` with `CUNIT1 = 'nm'`
- `PCi_j` coupling every axis

**File size**: 5,760 bytes; `.wcs.json` 24,627 bytes. **SHA-256**: `ab75c38effdf413af7378d8cdadd09edc88a30bd6e0b480e44684dbb0c2da2f5`; `.wcs.json` `325125b41179aff966f22aa886fbbc3f4ea703a741f5f28637c863c51dce8dba`
