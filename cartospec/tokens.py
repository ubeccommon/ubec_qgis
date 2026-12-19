"""Colour tokens for CARTOGRAPHIC_SPEC.md: single source; tables and checks are generated from here."""
import numpy as np
import colour

W = (255, 255, 255)


def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def hx(c):
    return '#%02X%02X%02X' % tuple(c)


def mix(a, b, t):
    """Adelaide build_brand_map_qgs.py mix(): a + (b - a) * t, rounded."""
    a, b = rgb(a) if isinstance(a, str) else a, rgb(b) if isinstance(b, str) else b
    return hx(tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3)))


# ---------------------------------------------------------------- T1 brand duotone (Adelaide)
D, L = '#0B2545', '#8EC5E8'          # Adelaide defaults (--navy, --light)
T1 = {
    'brand_dark': D, 'brand_light': L,
    'paper': mix(L, W, .93),            # 'land'
    'sea': mix(L, W, .58),
    'shallow': mix(L, W, .85),
    'water_fill': mix(L, W, .30),       # 'water' (lakes, river surfaces)
    'dry': mix(L, W, .78),
    'water_line': mix(L, D, .22),       # 'river'
    'water_text': mix(L, D, .50),
    'ink': D,
    'ink_soft': mix(D, L, .42),         # 'soft'
    'road_primary': mix(D, mix(D, L, .42), .35),  # brand roads: primary
}

# ---------------------------------------------------------------- T2 conventional (Adelaide colour theme + conventions)
T2 = {
    'paper': '#F7F3E7',                 # Adelaide colour theme land (247,243,231)
    'sea': mix(L, W, .22),
    'shallow': mix(L, W, .62),
    'water_fill': mix(L, D, .06),
    'water_line': mix(L, D, .34),
    'water_text': mix(L, D, .58),
    'dry': '#E8E9E0',                   # (232,233,224)
    'ink': '#2B2824',
    'ink_soft': mix(D, (150, 150, 150), .38),
    'contour': '#86684D',               # conventional brown, 4.62:1 on paper for 5.5 pt labels
    # land cover, ESA WorldCover classes (Adelaide colour theme)
    'lc_10_tree': '#A3C293', 'lc_20_shrub': '#C7D2A2', 'lc_30_grass': '#E2E7BF',
    'lc_40_crop': '#F2E9C8', 'lc_50_built': '#DCCDC6', 'lc_60_bare': '#ECE3D0',
    'lc_70_snow': '#FFFFFF', 'lc_90_wetland': '#A8D2C8', 'lc_95_mangrove': '#85B89E',
    'lc_100_moss': '#DFE5C6',
    # roads (Adelaide coloured roads): fill, casing
    'road_motorway': '#D8563F', 'road_motorway_case': '#84291C',
    'road_trunk': '#EB9440', 'road_trunk_case': '#96551A',
    'road_primary': '#F4D462', 'road_primary_case': '#9A8226',
    'road_secondary': '#8A8072',
}

# ---------------------------------------------------------------- T3 field journal (Kosiv-Verkhovyna)
T3 = {
    'paper': '#F3EAD3', 'ink': '#3E3128', 'ink_soft': '#7A6250',  # sepia
    'forest': '#8C9A6B', 'grassland': '#D6CF96',
    'water_line': '#4F7F8C', 'water_fill': '#A8C3C1', 'water_text': '#40707D',  # was #4F7F8C (3.69:1)
    'accent': '#B5643C',
}

# ---------------------------------------------------------------- neutrals (warm grey, all themes)
NEUTRAL = {'n0': '#FFFFFF', 'n1': '#F2F1EC', 'n2': '#DCDAD3', 'n3': '#B9B6AD', 'n4': '#8F8B82',
           'n5': '#67635B', 'n6': '#45423C', 'n7': '#26241F'}

# ---------------------------------------------------------------- thematic ramps (all themes)
SEQ_EMBER = ['#EBC783', '#DDA05F', '#C77543', '#A44B30', '#6F2A21']          # Kosiv species ramp
SEQ_BRAND = ['#CCE5F5', '#80B4D6', '#5681A2', '#2E5172', '#0B2545']  # T1 L->D, even CIELAB L* steps (v1.0.0)
SEQ_GREEN = ['#E3ECC0', '#A9CA84', '#78A55F', '#4E804B', '#215C37']  # even L* steps
DIV_COOLWARM = ['#2B5C83', '#6E9CC0', '#B9D3E6', '#F4F1E8', '#EDCB97', '#D58A4F', '#9A3F27']
CAT_OKABE_ITO = ['#E69F00', '#56B4E9', '#009E73', '#F0E442', '#0072B2', '#D55E00', '#CC79A7']
ACCENT = {'accent_terracotta': '#B5643C', 'alert': '#C23B22', 'highlight': '#E69F00',
          'nodata_hatch': NEUTRAL['n5']}


# ---------------------------------------------------------------- maths
def srgb01(h):
    return np.array(rgb(h)) / 255.0


def lab(h):
    return colour.XYZ_to_Lab(colour.sRGB_to_XYZ(srgb01(h)))


def oklab(h):
    return colour.XYZ_to_Oklab(colour.sRGB_to_XYZ(srgb01(h)))


def from_oklab(v):
    c = np.clip(colour.XYZ_to_sRGB(colour.Oklab_to_XYZ(v)), 0, 1)
    return hx(tuple(int(round(x * 255)) for x in c))


def de(a, b):
    return float(colour.delta_E(lab(a), lab(b), method='CIE 2000'))


def lum(h):
    c = srgb01(h)
    c = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def contrast(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def cvd(h, kind):
    m = colour.blindness.matrix_cvd_Machado2009(kind, 1.0)
    c = srgb01(h)
    lin = np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)
    out = np.clip(m @ lin, 0, 1)
    s = np.where(out <= 0.0031308, out * 12.92, 1.055 * out ** (1 / 2.4) - 0.055)
    return hx(tuple(int(round(x * 255)) for x in s))


def resample(anchors, n):
    """N-class version of a ramp: even steps along the anchors' OKLab polyline."""
    pts = np.array([oklab(h) for h in anchors])
    seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    cum = np.concatenate([[0], np.cumsum(seg)])
    out = []
    for t in np.linspace(0, cum[-1], n):
        i = min(np.searchsorted(cum, t, side='right') - 1, len(seg) - 1)
        f = (t - cum[i]) / seg[i]
        out.append(from_oklab(pts[i] + (pts[i + 1] - pts[i]) * f))
    return out


KINDS = ('Protanomaly', 'Deuteranomaly', 'Tritanomaly')
