# lying_C2_one_tile_4e4.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s malformed-input tests by `make_lying_headers.py` in this directory, with astropy. Synthetic data: 256 × 256 `int16` from `numpy.random.default_rng(7).integers(-3000, 3000)`.

**License**: Apache-2.0, as fitsio-pure.

**Description**: As `lying_C_one_tile_1e6.fits`, at 40,000 square: 1.6 × 10^9 pixels (6.4 GB as `f32`), an allocation that can succeed on a large machine. The Rice data still can't hold that many pixels, so a reader must report an error.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | (empty)    |         | Minimal header |
| 1   | BINTABLE | 1 col x 1 rows | COMPRESSED_IMAGE | `RICE_1` tile-compressed image; header claims ZNAXIS 40,000 × 40,000, ZTILE 40,000 × 40,000 |

## FITS Features Exercised

- `RICE_1`, lossless, `ZBITPIX = 16`
- Tile table and heap exactly as astropy wrote them for the 256 × 256 image

**File size**: 118,080 bytes
