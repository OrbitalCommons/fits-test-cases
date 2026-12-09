# hcenc_orig_i32.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s HCOMPRESS_1 encoder tests by `hcenc_originals.c` in this directory (run by `make_hcenc_fixtures.sh`), with CFITSIO 4.6.4. Synthetic data, not from an instrument.

**License**: Apache-2.0, as fitsio-pure.

**Description**: The uncompressed `int32` frame the `hcenc_*` fixtures compress. Sky about -50000 (minimum -76428) with a slope and noise of about 3000, and six Gaussian stars whose cores saturate at 2147483647 (86 pixels). 97 × 61, so every tiling the fixtures use leaves partial tiles at the right and bottom edges.

## HDU Structure

| HDU | Type    | Dimensions | EXTNAME | Description |
|-----|---------|------------|---------|-------------|
| 0   | Primary | 97 x 61    |         | `BITPIX = 32` image |

## FITS Features Exercised

- An uncompressed primary image, the input to `fpack -h` and to the encoder under test

**File size**: 28,800 bytes
