# hcenc_orig_u8.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s HCOMPRESS_1 encoder tests by `hcenc_originals.c` in this directory (run by `make_hcenc_fixtures.sh`), with CFITSIO 4.6.4. Synthetic data, not from an instrument.

**License**: Apache-2.0, as fitsio-pure.

**Description**: The uncompressed `uint8` frame the `hcenc_*` fixtures compress. Sky about 30 with a slope and noise of about 4, and six Gaussian stars whose cores saturate at 255 (123 pixels). 97 × 61, so every tiling the fixtures use leaves partial tiles at the right and bottom edges.

## HDU Structure

| HDU | Type    | Dimensions | EXTNAME | Description |
|-----|---------|------------|---------|-------------|
| 0   | Primary | 97 x 61    |         | `BITPIX = 8` image |

## FITS Features Exercised

- An uncompressed primary image, the input to `fpack -h` and to the encoder under test

**File size**: 11,520 bytes
