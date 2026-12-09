/* Uncompressed 97 x 61 frames for checking HCOMPRESS_1 encoders against
   fpack: a sloped, noisy sky (below zero on the signed types), Gaussian
   stars whose cores saturate at the type's maximum, and NaNs in the floats.
   97 x 61 is non-square and leaves partial tiles at both edges with every
   tiling make_hcenc_fixtures.sh uses. */
#include <fitsio.h>
#include <math.h>
#include <stdio.h>
#include <stdlib.h>

#define W 97
#define H 61

/* xorshift64, so the frames don't depend on the C library's rand(). */
static unsigned long long state;
static double uniform(void) {
    state ^= state << 13;
    state ^= state >> 7;
    state ^= state << 17;
    return (state >> 11) / 9007199254740992.0;
}

/* Sky `bg` + slope + noise of about `sigma`, stars peaking at `peak`,
   clipped to [min, max]. */
static void frame(double *out, double bg, double slope, double sigma, double peak, double min,
                  double max, int round_it) {
    const double stars[][3] = {{14.3, 18.6, 1.6}, {40.1, 22.4, 2.4}, {71.8, 47.2, 1.9},
                               {88.5, 9.1, 3.1}, {25.2, 52.7, 1.2}, {59.6, 33.3, 2.2}};
    state = 0x2545f4914f6cdd1dULL;
    for (int y = 0; y < H; y++)
        for (int x = 0; x < W; x++) {
            double noise = uniform() + uniform() + uniform() + uniform() - 2.0;
            double v = bg + slope * (x - y) + sigma * noise;
            for (int s = 0; s < 6; s++) {
                double dx = x - stars[s][0], dy = y - stars[s][1], r = stars[s][2];
                v += peak * (s + 1) / 3.0 * exp(-(dx * dx + dy * dy) / (2 * r * r));
            }
            if (round_it) v = round(v);
            out[y * W + x] = fmin(fmax(v, min), max);
        }
}

static void write(const char *name, int bitpix, int datatype, void *pixels) {
    fitsfile *f;
    int status = 0;
    long naxes[2] = {W, H};
    char path[256];
    snprintf(path, sizeof path, "!%s", name);
    fits_create_file(&f, path, &status);
    fits_create_img(f, bitpix, 2, naxes, &status);
    fits_write_img(f, datatype, 1, W * H, pixels, &status);
    fits_close_file(f, &status);
    if (status) { fits_report_error(stderr, status); exit(1); }
}

int main(void) {
    static double v[W * H];
    static unsigned char u8[W * H];
    static short i16[W * H];
    static unsigned short u16[W * H];
    static int i32[W * H];
    static float f32[W * H];

    frame(v, 30, 0.1, 4, 400, 0, 255, 1);
    for (int i = 0; i < W * H; i++) u8[i] = (unsigned char)v[i];
    write("hcenc_orig_u8.fits", BYTE_IMG, TBYTE, u8);

    frame(v, 20, 2.0, 25, 40000, -32768, 32767, 1);
    for (int i = 0; i < W * H; i++) i16[i] = (short)v[i];
    write("hcenc_orig_i16.fits", SHORT_IMG, TSHORT, i16);

    frame(v, 1200, 3.0, 30, 70000, 0, 65535, 1);
    for (int i = 0; i < W * H; i++) u16[i] = (unsigned short)v[i];
    write("hcenc_orig_u16.fits", USHORT_IMG, TUSHORT, u16);

    frame(v, -50000, 400.0, 3000, 3e9, -2147483648.0, 2147483647.0, 1);
    for (int i = 0; i < W * H; i++) i32[i] = (int)v[i];
    write("hcenc_orig_i32.fits", LONG_IMG, TINT, i32);

    frame(v, -5, 0.05, 2.5, 3000, -1e30, 1e30, 0);
    for (int i = 0; i < W * H; i++) f32[i] = (float)v[i];
    f32[3 * W + 5] = NAN;
    f32[40 * W + 90] = NAN;
    write("hcenc_orig_f32.fits", FLOAT_IMG, TFLOAT, f32);
    v[7 * W + 60] = NAN;
    write("hcenc_orig_f64.fits", DOUBLE_IMG, TDOUBLE, v);
    return 0;
}
