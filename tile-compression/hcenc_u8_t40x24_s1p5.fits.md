# hcenc_u8_t40x24_s1p5.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s HCOMPRESS_1 encoder tests by `make_hcenc_fixtures.sh` in this directory: the reference `fpack` from CFITSIO 4.6.4 compresses `hcenc_orig_u8.fits` with `fpack -h -s 1.5 -t 40,24`. Synthetic data, not from an instrument.

**License**: Apache-2.0, as fitsio-pure.

**Description**: `uint8` frame with saturated stars in 2-D tiles, lossy with `SCALE = 1.5` times each tile's noise. The maximum |error| against the original is 4.

An encoder given the same settings must reproduce this file's data unit, table and heap, byte for byte; fitsio-pure's does.

`hcenc_u8_t40x24_s1p5.expected` holds cfitsio 4.6.4's decode of the image as little-endian `float64`, row-major (61 rows of 97), written by `fpack_expected.c`. Integers are cfitsio's 32-bit decode clipped to the image type's range, as cfitsio's `fffi4i2`/`fffi4i1` clip it. astropy 8.0.1 wraps instead, so it decodes 19 pixels next to the saturated cores differently. (`funpack` 4.6.4 refuses lossy `uint8` that overshoots, with `NUM_OVERFLOW`.)

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | (empty)    |         | Minimal header |
| 1   | BINTABLE | 9 rows | COMPRESSED_IMAGE | `HCOMPRESS_1` tile-compressed image, decompressed 97 x 61 |

## FITS Features Exercised

- `HCOMPRESS_1` with a noise-relative `SCALE = 1.5` (lossy)
- Two-dimensional tiles, 17 columns and 13 rows left at the edges
- Tiles `40 × 24`, partial at the image edge
- Written by the reference `fpack`, not by the writer under test

**File size**: 11,520 bytes; `.expected` 47,336 bytes
