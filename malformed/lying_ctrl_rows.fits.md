# lying_ctrl_rows.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s malformed-input tests by `make_lying_headers.py` in this directory, with astropy. Synthetic data: 256 × 256 `int16` from `numpy.random.default_rng(7).integers(-3000, 3000)`.

**License**: Apache-2.0, as fitsio-pure.

**Description**: Control: the honest image, one tile per row (256 tiles). Its pixels sum to 737,667; the 10 × 10 box at the origin sums to 16,832.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | (empty)    |         | Minimal header |
| 1   | BINTABLE | 1 col x 256 rows | COMPRESSED_IMAGE | `RICE_1` tile-compressed image; header claims ZNAXIS 256 × 256, ZTILE 256 × 1 |

## FITS Features Exercised

- `RICE_1`, lossless, `ZBITPIX = 16`
- Tile table and heap exactly as astropy wrote them for the 256 × 256 image

**File size**: 120,960 bytes
