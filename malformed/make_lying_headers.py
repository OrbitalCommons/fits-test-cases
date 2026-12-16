"""Write the lying-header tile-compressed fixtures in this directory.

Two honest RICE_1 images of the same 256 x 256 int16 data (one tile per row,
and one tile for the whole image), and four copies whose ZNAXISn/ZTILEn cards
were edited without touching the tile table or heap, so the header claims a
far larger image than the file holds:

- A: ZNAXIS1 = ZNAXIS2 = 1,000,000 over the 256 one-row tiles
- B: ZNAXIS2 = 1,000,000 over the 256 one-row tiles
- C: ZNAXIS = ZTILE = 1,000,000 square, one tile (1e12 pixels)
- C2: ZNAXIS = ZTILE = 40,000 square, one tile (1.6e9 pixels)

A reader must reject A, B, C and C2 without aborting on an allocation and
without returning pixels. Needs numpy and astropy. Run from this directory.
"""
import numpy as np
from astropy.io import fits

rng = np.random.default_rng(7)
data = rng.integers(-3000, 3000, (256, 256)).astype(np.int16)


def compressed(path, tile_shape):
    fits.HDUList(
        [fits.PrimaryHDU(), fits.CompImageHDU(data, compression_type="RICE_1", tile_shape=tile_shape)]
    ).writeto(path, overwrite=True)


def edit(src, dst, cards):
    """Copy `src` to `dst` with the integer cards in `cards` rewritten in place."""
    raw = bytearray(open(src, "rb").read())
    for key, value in cards.items():
        name = key.ljust(8).encode()
        at = next(i for i in range(0, len(raw), 80) if raw[i:i + 8] == name)
        raw[at:at + 80] = (key.ljust(8) + "= " + str(value).rjust(20)).ljust(80).encode()
    open(dst, "wb").write(raw)


compressed("lying_ctrl_rows.fits", (1, 256))
compressed("lying_ctrl_one_tile.fits", (256, 256))
edit("lying_ctrl_rows.fits", "lying_A_znaxis_1e6.fits", {"ZNAXIS1": 1000000, "ZNAXIS2": 1000000})
edit("lying_ctrl_rows.fits", "lying_B_znaxis2_1e6.fits", {"ZNAXIS2": 1000000})
edit("lying_ctrl_one_tile.fits", "lying_C_one_tile_1e6.fits",
     {"ZNAXIS1": 1000000, "ZNAXIS2": 1000000, "ZTILE1": 1000000, "ZTILE2": 1000000})
edit("lying_ctrl_one_tile.fits", "lying_C2_one_tile_4e4.fits",
     {"ZNAXIS1": 40000, "ZNAXIS2": 40000, "ZTILE1": 40000, "ZTILE2": 40000})
