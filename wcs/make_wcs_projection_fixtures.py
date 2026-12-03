"""Write the wcs/wcs_proj_* fixtures: one small image per celestial projection
(TAN, SIN with a slant, ARC near the pole, ZEA, STG with a LONPOLE override,
wide-field CAR and AIT, MER, CEA with LONPOLE/LATPOLE), TAN-SIP with and
without an AP/BP inverse, and two spectral cubes, plus `<name>.wcs.json`:
astropy.wcs's pixel -> world and world -> pixel truth for a grid of points,
and `<name>.fits.md`.

Every header is non-degenerate: a non-square image, a rotated, non-unit
linear part, and a reference point away from the pole and the equator
(except the near-pole case, which is near the pole on purpose).

Running it again writes identical files.

Usage: make_wcs_projection_fixtures.py <output dir>   (astropy >= 8)"""
import hashlib, json, os, sys, warnings
import numpy as np
import astropy
from astropy.io import fits
from astropy.wcs import WCS

warnings.simplefilter("ignore")
out = sys.argv[1]


def image(shape, seed):
    """A small uint8 image of `shape` (numpy order, slowest axis first)."""
    return (np.arange(np.prod(shape)).reshape(shape) * seed % 251).astype(np.uint8)


def rotated_cd(scale_x, scale_y, angle, skew=0.0):
    """A CD matrix with pixel scales `scale_x`, `scale_y` (deg), rotated by
    `angle` degrees and sheared by `skew` degrees."""
    a, s = np.radians(angle), np.radians(skew)
    m = np.array([[np.cos(a), -np.sin(a + s)], [np.sin(a), np.cos(a + s)]])
    m = m @ np.diag([scale_x, scale_y])
    return [("CD1_1", m[0, 0]), ("CD1_2", m[0, 1]), ("CD2_1", m[1, 0]), ("CD2_2", m[1, 1])]


def celestial(code, crpix, crval, linear, lon="RA", lat="DEC", extra=()):
    lon_type = (lon + "-" * 4)[:4] + "-" + code
    lat_type = (lat + "-" * 4)[:4] + "-" + code
    return [
        ("CTYPE1", lon_type), ("CTYPE2", lat_type),
        ("CRPIX1", crpix[0]), ("CRPIX2", crpix[1]),
        ("CRVAL1", crval[0]), ("CRVAL2", crval[1]),
        *linear, *extra,
    ]


def sip_forward(prefix, order, coefficients):
    cards = [(f"{prefix}_ORDER", order)]
    for (p, q), v in sorted(coefficients.items()):
        cards.append((f"{prefix}_{p}_{q}", v))
    return cards


# A and B to order 3 with every term, the low-order ones included: a few
# pixels of distortion at the image corners.
SIP_A = {(0, 0): 0.31, (1, 0): 0.0123, (0, 1): -0.0067, (2, 0): 9.4e-4, (1, 1): -6.1e-4,
         (0, 2): 3.3e-4, (3, 0): 1.17e-5, (2, 1): -7.3e-6, (1, 2): 4.9e-6, (0, 3): -2.6e-6}
SIP_B = {(0, 0): -0.22, (1, 0): 0.0071, (0, 1): 0.0158, (2, 0): -4.2e-4, (1, 1): 8.3e-4,
         (0, 2): -7.7e-4, (3, 0): -3.1e-6, (2, 1): 6.4e-6, (1, 2): -9.8e-6, (0, 3): 1.21e-5}
SIP_SHAPE = (45, 61)
SIP_CRPIX = (31.25, 22.75)


def sip_eval(coefficients, u, v):
    return sum(c * u**p * v**q for (p, q), c in coefficients.items())


def sip_inverse(order):
    """AP/BP fitted to invert SIP_A/SIP_B over the image and a margin, by least
    squares on a dense grid, every term to `order` included."""
    ny, nx = SIP_SHAPE
    u, v = np.meshgrid(np.linspace(-5, nx + 5, 160) - SIP_CRPIX[0],
                       np.linspace(-5, ny + 5, 120) - SIP_CRPIX[1])
    u, v = u.ravel(), v.ravel()
    U = u + sip_eval(SIP_A, u, v)
    V = v + sip_eval(SIP_B, u, v)
    terms = [(p, q) for p in range(order + 1) for q in range(order + 1 - p)]
    design = np.stack([U**p * V**q for p, q in terms], axis=1)
    ap = np.linalg.lstsq(design, u - U, rcond=None)[0]
    bp = np.linalg.lstsq(design, v - V, rcond=None)[0]
    rounded = lambda c: float(f"{c:.12e}")
    return ({t: rounded(c) for t, c in zip(terms, ap)},
            {t: rounded(c) for t, c in zip(terms, bp)})


AP, BP = sip_inverse(5)

# name: (numpy shape, cards, description, features)
CASES = {
    "wcs_proj_tan": ((43, 61), celestial(
        "TAN", (30.5, 21.75), (231.2075, 37.8125), rotated_cd(-2.8e-4, 3.1e-4, 27.0, 1.5),
        extra=[("RADESYS", "ICRS")]),
        "`RA---TAN`/`DEC--TAN`, gnomonic, with a rotated and slightly skewed `CDi_j`.",
        ["`TAN`", "`CDi_j`, rotated and skewed"]),
    "wcs_proj_sin_slant": ((37, 53), celestial(
        "SIN", (26.75, 18.5), (83.8221, -5.3911),
        [("CDELT1", -1.1e-3), ("CDELT2", 1.3e-3),
         ("PC1_1", 0.9659258), ("PC1_2", 0.2588190), ("PC2_1", -0.2588190), ("PC2_2", 0.9659258)],
        extra=[("PV2_1", 0.1237), ("PV2_2", -0.0718), ("RADESYS", "FK5"), ("EQUINOX", 2000.0)]),
        "`SIN` with a non-zero slant, `PV2_1 = 0.1237` and `PV2_2 = -0.0718` "
        "(Paper II's generalised orthographic projection, as for an east-west array).",
        ["`SIN` with `PV2_1`/`PV2_2` slant", "`PCi_j` x `CDELTi`, rotated"]),
    "wcs_proj_arc_pole": ((41, 57), celestial(
        "ARC", (28.25, 20.5), (47.13, 89.31), rotated_cd(-0.061, 0.058, -33.0),
        extra=[("RADESYS", "ICRS")]),
        "`ARC`, zenithal equidistant, 0.69 deg from the north celestial pole, with a "
        "field about 3.4 x 2.4 deg that contains the pole, so its points span every "
        "right ascension.",
        ["`ARC`", "a field containing the celestial pole", "`CDi_j`, rotated"]),
    "wcs_proj_zea": ((39, 47), celestial(
        "ZEA", (23.5, 19.25), (303.72, 41.18), rotated_cd(-0.0125, 0.0135, 12.5, -2.0),
        lon="GLON", lat="GLAT"),
        "`GLON-ZEA`/`GLAT-ZEA`, zenithal equal-area, galactic, with a rotated, skewed `CDi_j`.",
        ["`ZEA`", "galactic `GLON`/`GLAT`", "`CDi_j`, rotated and skewed"]),
    "wcs_proj_stg_lonpole": ((35, 51), celestial(
        "STG", (25.5, 17.25), (12.4, -61.7), rotated_cd(-0.021, 0.019, 8.0),
        extra=[("LONPOLE", 150.0), ("RADESYS", "ICRS")]),
        "`STG`, stereographic, with `LONPOLE = 150` instead of the default 180, which "
        "rotates the sky by 30 deg about the reference point.",
        ["`STG`", "`LONPOLE` override", "`CDi_j`, rotated"]),
    "wcs_proj_car_wide": ((41, 73), celestial(
        "CAR", (37.5, 21.25), (155.0, -23.5),
        [("CDELT1", -4.75), ("CDELT2", 4.25),
         ("PC1_1", 0.9848078), ("PC1_2", -0.1736482), ("PC2_1", 0.1736482), ("PC2_2", 0.9848078)],
        extra=[("RADESYS", "ICRS")]),
        "`CAR`, plate carrée, over most of the sky (4.75 x 4.25 deg pixels, rotated 10 deg), "
        "with `CRVAL2 = -23.5`: the native equator is not the celestial one, so the "
        "default `LONPOLE` (180, as `CRVAL2 < 0`) and the oblique rotation are exercised. "
        "Pixels whose native latitude is beyond +-90 deg have no world coordinates.",
        ["`CAR`, oblique, wide field", "`PCi_j` x `CDELTi`, rotated",
         "pixels outside the projection's domain"]),
    "wcs_proj_ait_wide": ((45, 83), celestial(
        "AIT", (42.0, 23.25), (266.4, 31.5), rotated_cd(-4.4, 4.2, -6.0),
        lon="GLON", lat="GLAT"),
        "`AIT`, Hammer-Aitoff, over the whole sky (about 4.3 deg pixels), galactic, with "
        "`CRVAL2 = 31.5` (an oblique aspect). Pixels outside the ellipse have no world "
        "coordinates.",
        ["`AIT`, oblique, all-sky", "galactic", "pixels outside the projection's domain"]),
    "wcs_proj_mer": ((33, 49), celestial(
        "MER", (24.75, 16.5), (192.85, 27.13), rotated_cd(-0.35, 0.32, 18.0),
        extra=[("RADESYS", "ICRS")]),
        "`MER`, Mercator, with `CRVAL2 = 27.13` (an oblique aspect) and a rotated `CDi_j`.",
        ["`MER`, oblique", "`CDi_j`, rotated"]),
    "wcs_proj_cea_lonpole": ((37, 59), celestial(
        "CEA", (29.25, 18.75), (40.5, 35.25), rotated_cd(-0.45, 0.41, -14.0),
        extra=[("PV2_1", 0.75), ("LONPOLE", 25.0), ("LATPOLE", -40.0), ("RADESYS", "ICRS")]),
        "`CEA`, cylindrical equal-area with `PV2_1 = 0.75`, and `LONPOLE = 25` and "
        "`LATPOLE = -40` overriding the defaults (0 and +90). For a cylindrical "
        "projection these move the native pole, and `LATPOLE` picks between the two "
        "solutions for its latitude.",
        ["`CEA` with `PV2_1`", "`LONPOLE` and `LATPOLE` overrides", "`CDi_j`, rotated"]),
    "wcs_proj_tan_sip_inverse": (SIP_SHAPE, [
        ("CTYPE1", "RA---TAN-SIP"), ("CTYPE2", "DEC--TAN-SIP"),
        ("CRPIX1", SIP_CRPIX[0]), ("CRPIX2", SIP_CRPIX[1]),
        ("CRVAL1", 34.8713), ("CRVAL2", -4.7302),
        *rotated_cd(-1.9e-4, 2.05e-4, 41.0), ("RADESYS", "ICRS"),
        *sip_forward("A", 3, SIP_A), *sip_forward("B", 3, SIP_B),
        *sip_forward("AP", 5, AP), *sip_forward("BP", 5, BP),
    ],
        "`TAN-SIP` with forward `A`/`B` to order 3, every term included (`A_0_0`, "
        "`A_1_0`, `A_0_1` too), a few pixels of distortion at the corners, and an "
        "`AP`/`BP` inverse to order 5 fitted to it by least squares (it differs "
        "from the exact inverse by up to 6e-4 px over the image, 0.02 px at the "
        "grid's margin). World -> pixel truth is given both as "
        "astropy's exact inverse of `A`/`B` (`all_world2pix`) and as the `AP`/`BP` "
        "inverse (`sip_foc2pix` of `wcs_world2pix`).",
        ["SIP `A`/`B` with low-order terms", "SIP `AP`/`BP` inverse", "`CDi_j`, rotated"]),
    "wcs_proj_tan_sip_forward": (SIP_SHAPE, [
        ("CTYPE1", "RA---TAN-SIP"), ("CTYPE2", "DEC--TAN-SIP"),
        ("CRPIX1", SIP_CRPIX[0]), ("CRPIX2", SIP_CRPIX[1]),
        ("CRVAL1", 34.8713), ("CRVAL2", -4.7302),
        *rotated_cd(-1.9e-4, 2.05e-4, 41.0), ("RADESYS", "ICRS"),
        *sip_forward("A", 3, SIP_A), *sip_forward("B", 3, SIP_B),
    ],
        "`TAN-SIP` with the same forward `A`/`B` as `wcs_proj_tan_sip_inverse` and no "
        "`AP`/`BP`, so world -> pixel has to invert `A`/`B` iteratively.",
        ["SIP `A`/`B` with low-order terms, no inverse", "`CDi_j`, rotated"]),
    "wcs_proj_vrad_stokes": ((2, 5, 9, 13), [
        ("WCSAXES", 4),
        ("CTYPE1", "RA---TAN"), ("CTYPE2", "DEC--TAN"), ("CTYPE3", "VRAD"), ("CTYPE4", "STOKES"),
        ("CUNIT1", "deg"), ("CUNIT2", "deg"), ("CUNIT3", "km/s"),
        ("CRPIX1", 7.25), ("CRPIX2", 4.75), ("CRPIX3", 3.0), ("CRPIX4", 1.0),
        ("CRVAL1", 201.3651), ("CRVAL2", -43.0192), ("CRVAL3", -12.5), ("CRVAL4", 1.0),
        ("CDELT1", -2.5e-3), ("CDELT2", 2.25e-3), ("CDELT3", 0.75), ("CDELT4", 1.0),
        ("PC1_1", 0.9396926), ("PC1_2", 0.3420201), ("PC2_1", -0.3420201), ("PC2_2", 0.9396926),
        ("RADESYS", "ICRS"), ("SPECSYS", "LSRK"),
    ],
        "A 4-axis cube: `RA---TAN`/`DEC--TAN`, radio velocity `VRAD` in `km/s` "
        "(world coordinates in m/s, as wcslib converts spectral units to SI) and "
        "`STOKES`.",
        ["4 axes", "`VRAD` with `CUNIT3 = 'km/s'`", "`STOKES`", "`PCi_j` x `CDELTi`, rotated"]),
    "wcs_proj_wave_swapped": ((5, 11, 7), [
        ("WCSAXES", 3),
        ("CTYPE1", "WAVE"), ("CTYPE2", "DEC--ZEA"), ("CTYPE3", "RA---ZEA"),
        ("CUNIT1", "nm"), ("CUNIT2", "deg"), ("CUNIT3", "deg"),
        ("CRPIX1", 3.5), ("CRPIX2", 5.75), ("CRPIX3", 2.5),
        ("CRVAL1", 656.28), ("CRVAL2", 22.0145), ("CRVAL3", 83.6331),
        ("CDELT1", 0.125), ("CDELT2", 4.5e-4), ("CDELT3", -4.0e-4),
        ("PC1_2", 1.5e-3), ("PC2_1", 0.02), ("PC2_2", 0.8660254), ("PC2_3", 0.5),
        ("PC3_2", -0.5), ("PC3_3", 0.8660254), ("RADESYS", "ICRS"),
    ],
        "A 3-axis cube with the axes in an unusual order: wavelength `WAVE` in `nm` "
        "first (world coordinates in m), then `DEC--ZEA` before `RA---ZEA`. The "
        "`PCi_j` matrix couples every axis, the spectral one included.",
        ["3 axes, latitude before longitude", "`WAVE` with `CUNIT1 = 'nm'`",
         "`PCi_j` coupling every axis"]),
}


def grid(shape, k):
    """A grid of 1-based pixels over the image and a margin, `k` points per
    axis (fewer on short axes), with non-integer spacing."""
    axes = []
    for n in reversed(shape):
        m = min(k, n + 1)
        margin = 0.15 * n + 0.5
        axes.append(np.linspace(1 - margin, n + margin, m) + 0.0371 * n)
    mesh = np.meshgrid(*axes, indexing="ij")
    return np.stack([g.ravel() for g in mesh], axis=1)


def faraway(header):
    """World points far from the reference point, some of them outside a
    zenithal projection's hemisphere."""
    w = WCS(header)
    c = w.wcs
    # SIP polynomials mean nothing far outside the image.
    if c.lng < 0 or w.sip is not None:
        return []
    points = []
    for dlon, lat in [(173.0, None), (95.0, None), (-61.0, 47.0), (37.0, -71.0)]:
        world = list(c.crval)
        world[c.lng] = (world[c.lng] + dlon) % 360.0
        world[c.lat] = -world[c.lat] + 9.0 if lat is None else lat
        points.append(world)
    return points


def finite(v):
    return bool(np.all(np.isfinite(v)))


def truth(header, name):
    w = WCS(header)
    n = w.wcs.naxis
    shape = tuple(header[f"NAXIS{i}"] for i in range(n, 0, -1))
    # Denser on the wide fields, many of whose grid points fall outside.
    k = 4 if n > 2 else 15 if name.endswith("_wide") else 9
    pixels = grid(shape, k)
    p2w = []
    for p in pixels:
        world = w.all_pix2world([p], 1)[0]
        p2w.append({"pixel": p.tolist(), "world": world.tolist() if finite(world) else None})
    # World -> pixel: world points between the grid's, plus far-away ones.
    worlds = [w.all_pix2world([p + 0.4137], 1)[0] for p in pixels]
    worlds = [x for x in worlds if finite(x)] + [np.array(x) for x in faraway(header)]
    w2p = []
    for world in worlds:
        exact = w.all_world2pix([world], 1, tolerance=1e-13, maxiter=200, quiet=True)[0]
        entry = {"world": world.tolist(), "pixel": exact.tolist() if finite(exact) else None}
        if w.sip is not None and w.sip.ap is not None:
            # sip_foc2pix takes focal-plane coordinates relative to CRPIX and
            # gives pixels with `origin`.
            linear = w.wcs_world2pix([world], 1)[0]
            relative = linear[:2] - w.sip.crpix
            ap = w.sip_foc2pix([relative], 1)[0] if finite(linear) else linear[:2]
            entry["pixel_ap"] = np.concatenate([ap, linear[2:]]).tolist() if finite(ap) else None
        if entry["pixel"] is None and finite(world):
            # Out of the projection's domain: astropy gives no pixel.
            linear = w.wcs_world2pix([world], 1)[0]
            assert not finite(linear), (name, world)
        w2p.append(entry)
    return {
        "astropy": astropy.__version__,
        "origin": 1,
        "ctype": list(w.wcs.ctype),
        "cunit": [str(u) for u in w.wcs.cunit],
        "lonpole": float(w.wcs.lonpole),
        "latpole": float(w.wcs.latpole),
        "pixel_to_world": p2w,
        "world_to_pixel": w2p,
    }


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


MD = """# {name}.fits

**Source**: Generated for [fitsio-pure](https://github.com/OrbitalCommons/fitsio-pure)'s WCS projections (`wcs::Wcs`) by `make_wcs_projection_fixtures.py` in this directory, with astropy {astropy} (numpy {numpy}), which also writes `{name}.wcs.json`. Synthetic data, not from an instrument. Running the generator again writes identical files.

**License**: Apache-2.0, as fitsio-pure.

**Description**: {dims} `uint8` image. {description}

`{name}.wcs.json` holds astropy.wcs's truth, FITS 1-based pixels and world coordinates as wcslib gives them (celestial in degrees, spectral in SI units):
- `pixel_to_world`: {p2w} pixels on a grid over the image and a margin, and `all_pix2world` for each, or `null` where astropy gives none (outside the projection's domain);
- `world_to_pixel`: {w2p} world points (between the grid's, plus a few far from the reference point) and `all_world2pix` for each, `null` where astropy gives none{ap}.

It also records the `ctype`, `cunit` (after wcslib's unit translation), and the `lonpole` and `latpole` wcslib used.

## HDU Structure

| HDU | Type     | Dimensions | EXTNAME | Description |
|-----|----------|------------|---------|-------------|
| 0   | Primary  | {dims} | | `BITPIX = 8` image with the WCS cards |

## FITS Features Exercised

{features}

**File size**: {size:,} bytes; `.wcs.json` {json_size:,} bytes. **SHA-256**: `{sha}`; `.wcs.json` `{json_sha}`
"""

for name, (shape, cards, description, features) in CASES.items():
    hdu = fits.PrimaryHDU(image(shape, 7))
    for key, value in cards:
        hdu.header[key] = value
    path = f"{out}/{name}.fits"
    hdu.writeto(path, overwrite=True)
    header = fits.getheader(path)
    t = truth(header, name)
    json_path = f"{out}/{name}.wcs.json"
    with open(json_path, "w") as f:
        json.dump(t, f, indent=1)
        f.write("\n")
    has_ap = any("pixel_ap" in e for e in t["world_to_pixel"])
    md = MD.format(
        name=name, astropy=astropy.__version__, numpy=np.__version__,
        dims=" x ".join(str(n) for n in reversed(shape)), description=description,
        p2w=len(t["pixel_to_world"]), w2p=len(t["world_to_pixel"]),
        ap="; and `pixel_ap`, the `AP`/`BP` inverse (`sip_foc2pix` of `wcs_world2pix`)" if has_ap else "",
        features="\n".join(f"- {f}" for f in features),
        size=os.path.getsize(path), json_size=os.path.getsize(json_path),
        sha=sha256(path), json_sha=sha256(json_path),
    )
    with open(f"{path}.md", "w") as f:
        f.write(md)
    bad = sum(e["world"] is None for e in t["pixel_to_world"])
    bad_w = sum(e["pixel"] is None for e in t["world_to_pixel"])
    print(f"{name}: {len(t['pixel_to_world'])} p2w ({bad} null), "
          f"{len(t['world_to_pixel'])} w2p ({bad_w} null), lonpole {t['lonpole']}, latpole {t['latpole']}")
