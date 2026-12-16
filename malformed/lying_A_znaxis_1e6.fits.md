# lying_A_znaxis_1e6.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s malformed-input tests by `make_lying_headers.py` in this directory, with astropy. Synthetic data: 256 × 256 `int16` from `numpy.random.default_rng(7).integers(-3000, 3000)`.

**License**: Apache-2.0, as fitsio-pure.

**Description**: `lying_ctrl_rows.fits` with `ZNAXIS1` and `ZNAXIS2` rewritten to 1,000,000. ZTILEn now cuts the claimed image into 3,906 × 1,000,000 tiles, but the table holds 256. A reader that trusts the header allocates 2 TB (and aborts), or decodes the 256 tiles into the wrong places and returns wrong pixels for a small region. It must report an error.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | (empty)    |         | Minimal header |
| 1   | BINTABLE | 1 col x 256 rows | COMPRESSED_IMAGE | `RICE_1` tile-compressed image; header claims ZNAXIS 1,000,000 × 1,000,000, ZTILE 256 × 1 |

## FITS Features Exercised

- `RICE_1`, lossless, `ZBITPIX = 16`
- Tile table and heap exactly as astropy wrote them for the 256 × 256 image

**File size**: 120,960 bytes
