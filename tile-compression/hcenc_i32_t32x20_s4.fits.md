# hcenc_i32_t32x20_s4.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s HCOMPRESS_1 encoder tests by `make_hcenc_fixtures.sh` in this directory: the reference `fpack` from CFITSIO 4.6.4 compresses `hcenc_orig_i32.fits` with `fpack -h -s 4 -t 32,20`. Synthetic data, not from an instrument.

**License**: Apache-2.0, as fitsio-pure.

**Description**: `int32` frame with negative sky and stars saturated at 2147483647, lossy with `SCALE = 4` times each tile's noise. Tiles of 32 × 20 would leave 1 pixel at both edges, so fpack enlarges them to 33 × 21, as `imcomp_init_table` does. cfitsio's 64-bit decode isn't clipped to `int32`: values decoded just past 2147483647 wrap to negative, the maximum |error| against the original, 4.29e9.

An encoder given the same settings must reproduce this file's data unit, table and heap, byte for byte; fitsio-pure's does.

`hcenc_i32_t32x20_s4.expected` holds cfitsio 4.6.4's decode of the image as little-endian `float64`, row-major (61 rows of 97), written by `fpack_expected.c`. `int32` values aren't clipped. astropy 8.0.1 decodes the same, wrapping as cfitsio does.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | (empty)    |         | Minimal header |
| 1   | BINTABLE | 9 rows | COMPRESSED_IMAGE | `HCOMPRESS_1` tile-compressed image, decompressed 97 x 61 |

## FITS Features Exercised

- `HCOMPRESS_1` with a noise-relative `SCALE = 4` (lossy), compressed with 64-bit integers
- Tile dimensions enlarged so no edge tile is under 4 pixels
- Tiles `33 × 21`, partial at the image edge
- Written by the reference `fpack`, not by the writer under test

**File size**: 11,520 bytes; `.expected` 47,336 bytes
