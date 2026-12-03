# wcs_proj_cea_lonpole.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy 8.0.1 (numpy 2.5.1), which also writes `wcs_proj_cea_lonpole.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: 59 x 37 `uint8` image. `CEA`, cylindrical equal-area with `PV2_1 = 0.75`, and `LONPOLE = 25` and `LATPOLE = -40` overriding the defaults (0 and +90). For a cylindrical projection these move the native pole, and `LATPOLE` picks between the two solutions for its latitude.

`wcs_proj_cea_lonpole.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: 81 pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: 85 world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | 59 x 37 | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

- `CEA` with `PV2_1`
- `LONPOLE` and `LATPOLE` overrides
- `CDi_j`, rotated

**File size**: 5,760 bytes; `.wcs.json` 22,903 bytes. **SHA-256**: `3ff4786d0451a886f70c24e7a4989129206a7834dbed3fcfa7471c276029dc77`; `.wcs.json` `464b6dc30379631e8cd926d25ec33675cecb42fb094d9d5d192987eb6a1be8d7`
