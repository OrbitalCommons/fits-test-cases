# hcenc_i16_lossless.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s HCOMPRESS_1 encoder tests by `make_hcenc_fixtures.sh` in this directory: the reference `fpack` from CFITSIO 4.6.4 compresses `hcenc_orig_i16.fits` with `fpack -h`. Synthetic data, not from an instrument.

**License**: Apache-2.0, as fitsio-pure.

**Description**: `int16` frame with negative sky and saturated stars, lossless (`SCALE = 0`).

An encoder given the same settings must reproduce this file's data unit, table and heap, byte for byte; fitsio-pure's does.

`hcenc_i16_lossless.expected` holds cfitsio 4.6.4's decode of the image as little-endian `float64`, row-major (61 rows of 97), written by `fpack_expected.c`. It equals the original exactly, and astropy 8.0.1 decodes the same.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | (empty)    |         | Minimal header |
| 1   | BINTABLE | 4 rows | COMPRESSED_IMAGE | `HCOMPRESS_1` tile-compressed image, decompressed 97 x 61 |

## FITS Features Exercised

- `HCOMPRESS_1` with `SCALE = 0` (lossless)
- Tiles `97 × 16`, fpack's default for 61 rows, partial at the image edge
- Written by the reference `fpack`, not by the writer under test

**File size**: 14,400 bytes; `.expected` 47,336 bytes
