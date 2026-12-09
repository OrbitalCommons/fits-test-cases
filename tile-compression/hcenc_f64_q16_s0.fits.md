# hcenc_f64_q16_s0.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s HCOMPRESS_1 encoder tests by `make_hcenc_fixtures.sh` in this directory: the reference `fpack` from CFITSIO 4.6.4 compresses `hcenc_orig_f64.fits` with `fpack -h -q 16`. Synthetic data, not from an instrument.

**License**: Apache-2.0, as fitsio-pure.

**Description**: `float64` frame with one NaN pixel, quantized with `q = 16` and `SUBTRACTIVE_DITHER_1` (`ZDITHER0 = 8322`, from fpack's clock), and its integers compressed losslessly (`SCALE = 0`). The maximum |error| against the original's other pixels, from quantizing, is 0.0727. The NaN decodes as NaN.

An encoder given the same settings must reproduce this file's data unit, table and heap, byte for byte; fitsio-pure's does.

`hcenc_f64_q16_s0.expected` holds cfitsio 4.6.4's decode of the image as little-endian `float64`, row-major (61 rows of 97), written by `fpack_expected.c`. Doubles are read as `TDOUBLE` with NaN for nulls. astropy 8.0.1 decodes the same.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | (empty)    |         | Minimal header |
| 1   | BINTABLE | 4 rows | COMPRESSED_IMAGE | `HCOMPRESS_1` tile-compressed image, decompressed 97 x 61 |

## FITS Features Exercised

- `HCOMPRESS_1` of quantized floats, `SCALE = 0`
- `SUBTRACTIVE_DITHER_1` with per-tile `ZSCALE`/`ZZERO`, and `ZBLANK`
- Tiles `97 × 16`, fpack's default for 61 rows, partial at the image edge
- Written by the reference `fpack`, not by the writer under test

**File size**: 17,280 bytes; `.expected` 47,336 bytes
