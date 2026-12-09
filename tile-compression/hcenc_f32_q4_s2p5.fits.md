# hcenc_f32_q4_s2p5.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s HCOMPRESS_1 encoder tests by `make_hcenc_fixtures.sh` in this directory: the reference `fpack` from CFITSIO 4.6.4 compresses `hcenc_orig_f32.fits` with `fpack -h -s 2.5 -q 4`. Synthetic data, not from an instrument.

**License**: Apache-2.0, as fitsio-pure.

**Description**: `float32` frame with two NaN pixels, quantized with `q = 4` and `SUBTRACTIVE_DITHER_1` (`ZDITHER0 = 8322`, from fpack's clock), and its integers compressed lossily with `SCALE = 2.5` times each tile's noise. The maximum |error| against the original's other pixels is 3.30. The NaNs don't survive: they are quantized to the null value -2147483647, which the lossy transform moves past `INT_MIN`, so cfitsio decodes them as about 1.9e9 and 2.0e9, not NaN.

An encoder given the same settings must reproduce this file's data unit, table and heap, byte for byte; fitsio-pure's does.

`hcenc_f32_q4_s2p5.expected` holds cfitsio 4.6.4's decode of the image as little-endian `float64`, row-major (61 rows of 97), written by `fpack_expected.c`. Floats are read as `TFLOAT` with NaN for nulls, then widened. astropy 8.0.1 decodes the same.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | (empty)    |         | Minimal header |
| 1   | BINTABLE | 4 rows | COMPRESSED_IMAGE | `HCOMPRESS_1` tile-compressed image, decompressed 97 x 61 |

## FITS Features Exercised

- `HCOMPRESS_1` of quantized floats, noise-relative `SCALE = 2.5` (lossy)
- `SUBTRACTIVE_DITHER_1` with per-tile `ZSCALE`/`ZZERO`, and `ZBLANK`
- Tiles `97 × 16`, fpack's default for 61 rows, partial at the image edge
- Written by the reference `fpack`, not by the writer under test

**File size**: 14,400 bytes; `.expected` 47,336 bytes
