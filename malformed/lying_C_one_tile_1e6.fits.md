# lying_C_one_tile_1e6.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s malformed-input tests by `make_lying_headers.py` in this directory, with astropy. Synthetic data: 256 × 256 `int16` from `numpy.random.default_rng(7).integers(-3000, 3000)`.

**License**: Apache-2.0, as fitsio-pure.

**Description**: `lying_ctrl_one_tile.fits` with `ZNAXISn` and `ZTILEn` rewritten to 1,000,000. The tile count (1) agrees with the table, so the lie is only visible in the tile: 10^12 pixels claimed from 111,253 bytes of Rice data, which can't hold more than about 9.5 million. A reader must report an error even for a small region, rather than allocate the tile.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | (empty)    |         | Minimal header |
| 1   | BINTABLE | 1 col x 1 rows | COMPRESSED_IMAGE | `RICE_1` tile-compressed image; header claims ZNAXIS 1,000,000 × 1,000,000, ZTILE 1,000,000 × 1,000,000 |

## FITS Features Exercised

- `RICE_1`, lossless, `ZBITPIX = 16`
- Tile table and heap exactly as astropy wrote them for the 256 × 256 image

**File size**: 118,080 bytes
