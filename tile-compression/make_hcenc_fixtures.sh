#!/bin/sh
# Write the hcenc_* fixtures: the uncompressed hcenc_orig_* frames, each
# compressed with HCOMPRESS_1 by the reference fpack (CFITSIO 4.6.4), and
# cfitsio's decode of each as little-endian f64 (`<name>.expected`).
# Usage: make_hcenc_fixtures.sh <cfitsio-4.6.4 build dir> <cfitsio install prefix>
set -e
SRC=$1
PREFIX=$2
cc -O2 -I"$PREFIX/include" hcenc_originals.c -L"$PREFIX/lib" -Wl,-rpath,"$PREFIX/lib" -lcfitsio -lm -o hcenc_originals
cc -O2 -I"$PREFIX/include" fpack_expected.c -L"$PREFIX/lib" -Wl,-rpath,"$PREFIX/lib" -lcfitsio -lm -o fpack_expected
./hcenc_originals
make() {
    name=$1 original=$2
    shift 2
    rm -f "$name.fits"
    "$SRC/fpack" "$@" -O "$name.fits" "$original.fits"
    ./fpack_expected "$name.fits[1]" "$original.fits" "$name.expected"
}
# Default tiles: 16 rows, the last 13.
make hcenc_i16_lossless hcenc_orig_i16 -h
make hcenc_i16_s2p5 hcenc_orig_i16 -h -s 2.5
make hcenc_u16_sabs40 hcenc_orig_u16 -h -s -40
# 2-D tiles, 17 columns and 13 rows left at the edges.
make hcenc_u8_t40x24_s1p5 hcenc_orig_u8 -h -s 1.5 -t 40,24
# 32 x 20 tiles would leave 1 pixel at both edges: fpack makes them 33 x 21.
make hcenc_i32_t32x20_s4 hcenc_orig_i32 -h -s 4 -t 32,20
# Quantized floats, NaNs included, the quantized integers compressed lossily
# and losslessly.
make hcenc_f32_q4_s2p5 hcenc_orig_f32 -h -s 2.5 -q 4
make hcenc_f64_q16_s0 hcenc_orig_f64 -h -q 16
rm -f hcenc_originals fpack_expected
