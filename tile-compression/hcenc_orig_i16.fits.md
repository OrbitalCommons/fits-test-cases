# hcenc_orig_i16.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s HCOMPRESS_1 encoder tests by `hcenc_originals.c` in this directory (run by `make_hcenc_fixtures.sh`), with CFITSIO 4.6.4. Synthetic data, not from an instrument.

**License**: Apache-2.0, as fitsio-pure.

**Description**: The uncompressed `int16` frame the `hcenc_*` fixtures compress. Sky about 20 with a slope that takes it below zero (minimum -122) and noise of about 25, and six Gaussian stars whose cores saturate at 32767 (68 pixels). 97 × 61, so every tiling the fixtures use leaves partial tiles at the right and bottom edges.

## HDU Structure

| HDU | Type    | Dimensions | EXTNAME | Description |
|-----|---------|------------|---------|-------------|
| 0   | Primary | 97 x 61    |         | `BITPIX = 16` image |

## FITS Features Exercised

- An uncompressed primary image, the input to `fpack -h` and to the encoder under test

**File size**: 17,280 bytes
