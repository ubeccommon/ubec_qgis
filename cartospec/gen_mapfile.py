"""Generate, from one data set: typography table, lockstep symbol tables, fontset.txt, symbols.sym and a
reference MapServer 8 mapfile (theme T2). Validated afterwards with mappyfile."""
import json
import sys
import warnings

warnings.filterwarnings('ignore')
sys.path.insert(0, '.')
from tokens import *  # noqa

DEFRES = 192              # DEFRESOLUTION (spec 10, Appendix F); RESOLUTION 96
PX = DEFRES / 25.4        # MapServer units (mu) per mm: 1 mu = 1/192 in; mu = mm x 7.5591 (measured, Appendix F)
PT_MM = 25.4 / 72         # mm per pt


def px(mm):
    return round(mm * PX, 2)


HALO = json.load(open('halo_calibration.json', encoding='utf-8'))
assert HALO['defresolution'] == DEFRES, 'halo_calibration.json was measured at another DEFRESOLUTION: run tools/calibrate_halo.py'


def olw(role, alias):
    """OUTLINEWIDTH of a role's halo in a font, measured by tools/calibrate_halo.py (no formula holds, Appendix F)"""
    try:
        return HALO['roles'][role][alias]['outlinewidth']
    except KeyError:
        raise SystemExit(f'no measured OUTLINEWIDTH for {role} / {alias}: run tools/calibrate_halo.py')


def ptpx(pt):
    """label SIZE for a size in pt: pt x 2 at DEFRESOLUTION 192 (measured per font, Appendix F)"""
    v = pt * 2
    assert abs(v - round(v)) < 1e-9, f'{pt} pt is not a half-point size'
    return int(round(v))


THEME = dict(T2)
THEME.update(NEUTRAL)
THEME.update(ACCENT)
THEME['green_dark'] = SEQ_GREEN[4]
THEME['green_mid'] = SEQ_GREEN[3]
for i, h in enumerate(SEQ_EMBER, 1):
    THEME[f'seq_ember_{i}'] = h
for i, h in enumerate(['#DCDAD3', '#B9B6AD', '#8F8B82', '#67635B', '#45423C'], 1):
    THEME[f'effort_{i}'] = h            # neutrals n2..n6
for i, h in enumerate(SEQ_BRAND, 1):
    THEME[f'seq_brand_{i}'] = h


def col(token):
    return '%d %d %d' % rgb(THEME[token])


def cola(token, opacity):
    r, g, b = rgb(THEME[token])
    return '"#%02X%02X%02X%02X"' % (r, g, b, round(opacity * 2.55))


# ------------------------------------------------------------------ fonts
FONTS = {  # alias: (family, style, file)
    'ss3-regular': ('Source Sans 3', 'Regular', 'SourceSans3-Regular.otf'),
    'ss3-italic': ('Source Sans 3', 'Italic', 'SourceSans3-It.otf'),
    'ss3-semibold': ('Source Sans 3', 'Semibold', 'SourceSans3-Semibold.otf'),
    'ss3-bold': ('Source Sans 3', 'Bold', 'SourceSans3-Bold.otf'),
    'sf4-regular': ('Source Serif 4', 'Regular', 'SourceSerif4-Regular.otf'),
    'sf4-italic': ('Source Serif 4', 'Italic', 'SourceSerif4-It.otf'),
    'sf4-semibold': ('Source Serif 4', 'Semibold', 'SourceSerif4-Semibold.otf'),
    'sf4-bold': ('Source Serif 4', 'Bold', 'SourceSerif4-Bold.otf'),
    'alg-regular': ('Alegreya', 'Regular', 'Alegreya-Regular.otf'),
    'alg-italic': ('Alegreya', 'Italic', 'Alegreya-Italic.otf'),
    'alg-bold': ('Alegreya', 'Bold', 'Alegreya-Bold.otf'),
    'algs-regular': ('Alegreya Sans', 'Regular', 'AlegreyaSans-Regular.otf'),
    'algs-italic': ('Alegreya Sans', 'Italic', 'AlegreyaSans-Italic.otf'),
    'algs-medium': ('Alegreya Sans', 'Medium', 'AlegreyaSans-Medium.otf'),
    'algs-bold': ('Alegreya Sans', 'Bold', 'AlegreyaSans-Bold.otf'),
}
# workhorse alias -> field-journal alias
FIELD = {'ss3-regular': 'algs-regular', 'ss3-italic': 'algs-italic', 'ss3-semibold': 'algs-medium',
         'ss3-bold': 'algs-bold', 'sf4-regular': 'alg-regular', 'sf4-italic': 'alg-italic',
         'sf4-semibold': 'alg-bold', 'sf4-bold': 'alg-bold'}

# role: (alias, pt, tracking_pt, case, colour, opacity %, halo_mm, priority, note)
ROLES = {
    'title': ('sf4-bold', 24, 0, 'Sentence', 'ink', 100, 0, None, 'layout'),
    'subtitle': ('ss3-regular', 11, 0, 'Sentence', 'ink_soft', 100, 0, None, 'layout'),
    'panel_title': ('sf4-italic', 11, 0, 'Sentence', 'ink', 100, 0, None, 'layout'),
    'legend_title': ('ss3-semibold', 8, 0, 'Sentence', 'ink', 100, 0, None, 'layout'),
    'legend_label': ('ss3-regular', 7, 0, 'Sentence', 'ink', 100, 0, None, 'layout'),
    'note': ('ss3-regular', 7, 0, 'Sentence', 'ink_soft', 100, 0, None, 'layout: how-to-read, annotations'),
    'credits': ('ss3-regular', 5.5, 0, 'Sentence', 'ink_soft', 100, 0, None, 'layout: minimum size on the sheet'),
    'scale_text': ('ss3-regular', 7, 0, 'Sentence', 'ink', 100, 0, None, 'layout: "Scale 1:50 000 at A3"'),
    'scalebar_numbers': ('ss3-regular', 6.5, 0, 'Sentence', 'ink', 100, 0, None, 'layout'),
    'north_letter': ('ss3-semibold', 7, 0, 'UPPER', 'ink', 100, 0, None, 'layout'),
    'grid_label': ('ss3-regular', 5.5, 0, 'Sentence', 'ink_soft', 100, 0, None, 'layout: outer edges only'),
    'place_city': ('ss3-semibold', 11, 1.5, 'UPPER', 'ink', 100, 1.0, 10, 'feature'),
    'place_town': ('ss3-regular', 8, 0, 'Sentence', 'ink', 100, 0.7, 8, 'feature'),
    'place_village': ('ss3-regular', 6.5, 0, 'Sentence', 'ink', 100, 0.5, 4, 'feature'),
    'place_hamlet': ('ss3-regular', 6, 0, 'Sentence', 'ink_soft', 100, 0.5, 2, 'feature'),
    'water_large': ('sf4-italic', 10, 2.4, 'Sentence', 'water_text', 100, 0, 7, 'feature: sea, gulf, lake > 50 mm²'),
    'water_lake': ('sf4-italic', 7, 0, 'Sentence', 'water_text', 100, 0, 5, 'feature: inside the lake'),
    'water_river': ('sf4-italic', 7, 0.3, 'Sentence', 'water_text', 100, 0.5, 6, 'feature: curved along line'),
    'water_stream': ('sf4-italic', 6, 0.2, 'Sentence', 'water_text', 100, 0.5, 3, 'feature: curved along line'),
    'landform_large': ('ss3-regular', 8.5, 2.6, 'UPPER', 'ink_soft', 75, 0, 5, 'feature: range, peninsula, region'),
    'landform_small': ('ss3-regular', 6, 0.8, 'UPPER', 'ink_soft', 80, 0, 1, 'feature: hill, island, small area'),
    'peak': ('ss3-regular', 6, 0, 'Sentence', 'ink', 100, 0.5, 5, 'feature: name; elevation 5.5 pt below'),
    'contour_label': ('ss3-regular', 5.5, 0, 'Sentence', 'ink_soft', 100, 0.4, 1, 'feature: index contours only'),
    'protected_area': ('ss3-italic', 7, 0.5, 'Sentence', 'green_dark', 100, 0.5, 4, 'feature'),
    'admin_area': ('ss3-regular', 7, 1.5, 'UPPER', 'ink_soft', 70, 0, 3, 'feature: district / state names'),
    'road_ref': ('ss3-semibold', 5.5, 0, 'Sentence', 'ink', 100, 0.5, 2, 'feature'),
    'thematic_value': ('ss3-semibold', 6.5, 0, 'Sentence', 'ink', 100, 0.6, 9, 'feature: values beside thematic symbols'),
    'station_number': ('ss3-semibold', 6.5, 0, 'Sentence', 'paper', 100, 0, 10, 'feature: digits inside station marker'),
}


def typo_table():
    o = ['| Role | Workhorse font (QGIS) | Field-journal font | Size pt | Size mm | Tracking pt | Case | Colour | '
         'Opacity | Halo (QGIS buffer, colour `paper`, 80 %) | MapServer `FONT` | `SIZE` mu | `OUTLINEWIDTH` (Workhorse / Field journal, measured) | `COLOR` / `OUTLINECOLOR` | QGIS priority = `PRIORITY` | Use |',
         '|' + '---|' * 16]
    for role, (al, pt, tr, case, c, op, halo, pr, note) in ROLES.items():
        fam, sty, _ = FONTS[al]
        ffam, fsty, _ = FONTS[FIELD[al]]
        color = f'`{c}`'
        mscol = f'`{col(c)}`' if op == 100 else cola(c, op).replace('"', '`')
        if halo:
            msout = cola('paper', 80).replace('"', '`')
            ow = f'{olw(role, al)} / {olw(role, FIELD[al])}'
            hal = f'{halo} mm'
        else:
            msout, ow, hal = '—', '—', 'none'
        o.append(f'| `{role}` | {fam} {sty} | {ffam} {fsty} | {pt} | {pt * PT_MM:.2f} | {tr} | {case} | {color} | {op} % | '
                 f'{hal} | `{al}` / `{FIELD[al]}` | {ptpx(pt)} | {ow} | {mscol} / {msout} | {pr if pr is not None else "—"} | {note} |')
    return '\n'.join(o)


def fontset(root='/usr/local/share/fonts/cartospec'):
    return '\n'.join(f'{a:<14} {root}/{f}' for a, (_, _, f) in FONTS.items()) + '\n'


SYMBOLS = """SYMBOLSET
  SYMBOL
    NAME "hatch"
    TYPE HATCH
  END
  SYMBOL
    NAME "circle"
    TYPE ELLIPSE
    POINTS 1 1 END
    FILLED TRUE
  END
  SYMBOL
    NAME "square"
    TYPE VECTOR
    POINTS 0 0 0 1 1 1 1 0 0 0 END
    FILLED TRUE
  END
  SYMBOL
    NAME "triangle"
    TYPE VECTOR
    POINTS 0 1 0.5 0 1 1 0 1 END
    FILLED TRUE
  END
  SYMBOL
    NAME "diamond"
    TYPE VECTOR
    POINTS 0.5 0 1 0.5 0.5 1 0 0.5 0.5 0 END
    FILLED TRUE
  END
  SYMBOL
    NAME "chevron"
    TYPE VECTOR
    POINTS 0 0 1 0.5 0 1 END
    FILLED FALSE
  END
END
"""

# ------------------------------------------------------------------ style helpers (return (qgis text, mapserver text))
BANDS = {'B1': (None, 7000), 'B2': (7000, 35000), 'B3': (35000, 160000), 'B4': (160000, 1600000),
         'B5': (1600000, None)}


def band_range(a, b):
    lo, hi = BANDS[a][0], BANDS[b][1]
    return lo, hi


def fill(c, op=100):
    q = f'Simple fill `{c}`{"" if op == 100 else f" {op} %"}'
    m = f'STYLE\n  COLOR {col(c)}\n' + (f'  OPACITY {op}\n' if op != 100 else '') + 'END'
    return q, m, dict(type='fill', color=c, op=op)


def line(c, mm, op=100, dash=None, cap='ROUND', offset=None):
    d = ''
    q = f'Simple line `{c}` {mm} mm = {px(mm)} mu'
    m = f'STYLE\n  COLOR {col(c)}\n  WIDTH {px(mm)}\n'
    if dash:
        q += ', dash ' + '/'.join(str(x) for x in dash) + ' mm = ' + '/'.join(str(px(x)) for x in dash) + ' mu, flat cap'
        m += '  PATTERN ' + ' '.join(str(px(x)) for x in dash) + ' END\n  LINECAP BUTT\n'
    else:
        q += ', round cap/join'
        m += f'  LINECAP {cap}\n  LINEJOIN ROUND\n'
    if op != 100:
        q += f', {op} %'
        m += f'  OPACITY {op}\n'
    return q, m + 'END', dict(type='line', color=c, mm=mm, op=op, dash=list(dash) if dash else None,
                              cap='BUTT' if dash else cap)


def outline(c, mm, op=100, dash=None):
    q = f'Stroke `{c}` {mm} mm = {px(mm)} mu' + (', dash ' + '/'.join(map(str, dash)) + ' mm = ' + '/'.join(str(px(x)) for x in dash) + ' mu' if dash else '') + (f', {op} %' if op != 100 else '')
    m = f'STYLE\n  OUTLINECOLOR {col(c)}\n  WIDTH {px(mm)}\n'
    if dash:
        m += '  PATTERN ' + ' '.join(str(px(x)) for x in dash) + ' END\n  LINECAP BUTT\n'
    if op != 100:
        m += f'  OPACITY {op}\n'
    return q, m + 'END', dict(type='outline', color=c, mm=mm, op=op, dash=list(dash) if dash else None)


def hatch(c, spacing, mm, angle=45, op=100):
    q = f'Line pattern fill `{c}` {mm} mm = {px(mm)} mu, spacing {spacing} mm = {px(spacing)} mu, {angle}°, {op} %, clip lines to shape'
    m = (f'STYLE\n  SYMBOL "hatch"\n  COLOR {col(c)}\n  SIZE {px(spacing)}\n  WIDTH {px(mm)}\n  ANGLE {angle}\n'
         + (f'  OPACITY {op}\n' if op != 100 else '') + 'END')
    return q, m, dict(type='hatch', color=c, spacing=spacing, mm=mm, angle=angle, op=op)


def marker(sym, size, fc, oc, omm, op=100, size_attr=None, sym_attr=False):
    s = f'[{size_attr}]' if size_attr else px(size)
    q = (f'Simple marker {"data-defined shape from field `symbol`" if sym_attr else sym} '
         f'{"data-defined size `size_mm`" if size_attr else f"{size} mm = {px(size)} mu"}, fill `{fc}`, stroke `{oc}` {omm} mm = {px(omm)} mu'
         + (f', {op} %' if op != 100 else ''))
    m = (f'STYLE\n  SYMBOL {"[symbol]" if sym_attr else chr(34) + sym + chr(34)}\n  SIZE {s}\n  COLOR {col(fc)}\n'
         f'  OUTLINECOLOR {col(oc)}\n  WIDTH {px(omm)}\n' + (f'  OPACITY {op}\n' if op != 100 else '') + 'END')
    return q, m, dict(type='marker', symbol=sym, size=size, fill=fc, outline=oc, omm=omm, op=op, size_attr=size_attr,
                      sym_attr=sym_attr)


def marker_line(sym, size, c, gap_mm):
    q = f'Marker line every {gap_mm} mm = {px(gap_mm)} mu, {sym} {size} mm = {px(size)} mu `{c}`, rotate with line'
    m = f'STYLE\n  SYMBOL "{sym}"\n  SIZE {px(size)}\n  COLOR {col(c)}\n  WIDTH {px(0.3)}\n  GAP -{px(gap_mm)}\n  ANGLE AUTO\nEND'
    return q, m, dict(type='marker_line', symbol=sym, size=size, color=c, gap=gap_mm, width=0.3)


class Text(str):
    """Mapfile text that also carries its data for out/styles.json (spec_to_qgis.py)."""
    def __new__(cls, text, data):
        o = str.__new__(cls, text)
        o.data = data
        return o


WATER_REPEAT_PRINT_MM = 120   # names along watercourses on printed products (Michel, 2026-12-25)


def label(role, text='[name]', kind='point', extra='', offset_mm=0.6, repeat_mm=40, minfeature=True, force=False,
          repeat_print_mm=None):
    # repeat_mm: screen products and the Mapfile; repeat_print_mm: P-SHEET and P-FIG (5.2, since 2.0.0)
    if repeat_print_mm is None:
        repeat_print_mm = WATER_REPEAT_PRINT_MM if role in ('water_river', 'water_stream') and kind == 'line' else repeat_mm
    al, pt, tr, case, c, op, halo, pr, _ = ROLES[role]
    t = f'(upper("{text}"))' if case == 'UPPER' else f'"{text}"'
    m = f'LABEL\n  FONT "{al}"\n  SIZE {ptpx(pt)}\n'
    m += f'  COLOR {col(c)}\n' if op == 100 else f'  COLOR {cola(c, op)}\n'
    if halo:
        m += f'  OUTLINECOLOR {cola("paper", 80)}\n  OUTLINEWIDTH {olw(role, al)}\n'
    if kind == 'line':
        m += f'  ANGLE FOLLOW\n  REPEATDISTANCE {round(repeat_mm * PX)}\n  MAXOVERLAPANGLE 22.5\n'
    elif kind == 'point':
        o_ = round(offset_mm * PX)
        m += f'  POSITION AUTO\n  OFFSET {o_} {o_}\n'
    else:   # polygon / over point
        m += '  POSITION CC\n' + ('  MINFEATURESIZE AUTO\n' if minfeature else '') + ('  FORCE TRUE\n' if force else '')
    m += f'  BUFFER {round(1.0 * PX)}\n  PARTIALS FALSE\n  PRIORITY {max(1, pr or 1)}\n'
    m += extra
    m += f'  TEXT {t}\nEND'
    d = dict(role=role, field=text.strip('[]'), kind=kind, offset_mm=offset_mm, repeat_mm=repeat_mm, force=force)
    if kind == 'line':
        d['repeat_print_mm'] = repeat_print_mm
    return Text(m, d)


def indent(s, n):
    return '\n'.join(' ' * n + x if x else x for x in s.split('\n'))


def cls(name, mexp, styles, lab=None, qexp=None, minsd=None, maxsd=None):
    o = f'CLASS\n  NAME "{name}"\n'
    if minsd is not None:
        o += f'  MINSCALEDENOM {minsd}\n'
    if maxsd is not None:
        o += f'  MAXSCALEDENOM {maxsd}\n'
    if mexp:
        o += f'  EXPRESSION {mexp}\n'
    for _q, m, _d in styles:
        o += indent(m, 2) + '\n'
    if lab:
        o += indent(lab, 2) + '\n'
    return Text(o + 'END', dict(name=name, qexp=qexp, minsd=minsd, maxsd=maxsd, styles=[d for _q, _m, d in styles],
                                label=getattr(lab, 'data', None)))


LAYERS = []
LAYER_DATA = {}   # name -> layer data for out/styles.json, the same values as the Mapfile
TEMPLATES = {}
ROWS = {}      # layer -> list of table rows


def layer(name, ltype, title, data, classes, bands=('B1', 'B5'), extra_meta=None, attribution=('OSM',),
          processing=(), composite=None, labelled=False, enable='GetMap GetLegendGraphic', include_items=None, status='ON', group=None):
    lo, hi = band_range(*bands)
    ROWS[name] = [r.replace('| layer range |', f'| {lo or 0} – {hi or "∞"} |') for r in ROWS.get(name, [])]
    o = f'LAYER\n  NAME "{name}"\n' + (f'  GROUP "{group}"\n' if group else '') + f'  TYPE {ltype}\n  STATUS {status}\n'
    if ltype == 'RASTER':
        o += f'  DATA "{data}"\n'
    else:
        o += f'  CONNECTIONTYPE OGR\n  CONNECTION "cartospec_example.gpkg"\n  DATA "{data}"\n'
    o += '  PROJECTION\n    "init=epsg:25833"\n  END\n'
    if lo:
        o += f'  MINSCALEDENOM {lo}\n'
    if hi:
        o += f'  MAXSCALEDENOM {hi}\n'
    for p in processing:
        o += f'  PROCESSING "{p}"\n'
    if composite:
        o += f'  COMPOSITE\n    OPACITY {composite}\n  END\n'
    att = {'OSM': ('© OpenStreetMap contributors, ODbL', 'https://www.openstreetmap.org/copyright'),
           'GBIF': ('GBIF.org, derived dataset [TBD: DOI]', 'https://www.gbif.org/derived-dataset'),
           'WC': ('ESA WorldCover 2021 v200, CC BY 4.0', 'https://esa-worldcover.org'),
           'DEM': ('Copernicus DEM, © DLR e.V. / Airbus, provided under COPERNICUS by the EU and ESA',
                   'https://spacedata.copernicus.eu'),
           'N2K': ('Natura 2000, EEA / DG ENV, CC BY 4.0', 'https://www.eea.europa.eu'),
           'OWN': ('[TBD: project data owner and licence]', '[TBD: URL]')}[attribution[0]]
    o += ('  METADATA\n'
          f'    "wms_title" "{title}"\n'
          f'    "wms_abstract" "[TBD: one-sentence abstract per layer]"\n'
          f'    "wms_attribution_title" "{att[0]}"\n'
          f'    "wms_attribution_onlineresource" "{att[1]}"\n'
          f'    "wms_enable_request" "{enable}"\n')
    if include_items is not None:
        o += f'    "gml_include_items" "{include_items}"\n    "wms_include_items" "{include_items}"\n'
    if 'GetFeatureInfo' in enable:
        TEMPLATES[name] = include_items
    for k, v in (extra_meta or {}).items():
        o += f'    "{k}" "{v}"\n'
    o += '  END\n'
    if 'GetFeatureInfo' in enable:
        o += f'  TEMPLATE "templates/{name}.html"\n'
    for c in classes:
        o += indent(c, 2) + '\n'
    o += 'END'
    LAYERS.append(o)
    LAYER_DATA[name] = dict(type=ltype, title=title, data=data, minsd=lo, maxsd=hi, status=status, group=group,
                            include_items=include_items, attribution=attribution[0],
                            classes=[c.data for c in classes])
    return LAYER_DATA[name]


def row(lname, cname, qexp, mexp, styles, bands, theme_note=''):
    if isinstance(bands[0], str) or bands == ('B1', 'B5'):
        rng = 'layer range'
    else:
        lo, hi = bands
        rng = f'{lo or 0} – {hi or "∞"}'
    ROWS.setdefault(lname, []).append(
        f'| {cname} | `{qexp}` | `{mexp}` | ' + '<br>'.join(q for q, _m, _d in styles)
        + f' | {rng} | {theme_note} |')


# ------------------------------------------------------------------ layers (T2 values)
def add(lname, cname, qexp, mexp, styles, bands=('B1', 'B5'), lab=None, cls_minmax=None, note=''):
    row(lname, cname, qexp, mexp, styles, cls_minmax or bands, note)
    mn, mx = (cls_minmax if cls_minmax else (None, None))
    return cls(cname, mexp, styles, lab, qexp=qexp, minsd=mn, maxsd=mx)


# relief (baked RGBA tint, section 7)
layer('relief', 'RASTER', 'Relief shading', 'raster/relief_tint.tif',
      [cls('Relief', None, [])], processing=('RESAMPLE=BILINEAR', 'BANDS=1,2,3,4'), attribution=('DEM',),
      composite=100)['raster'] = 'rgba'   # spec 10: without it MapServer blends the RGBA tint wrongly (measured 1.2.0)
ROWS['relief'] = ['| Relief (baked RGBA tint) | — | — | Multiband colour, no blend mode, 100 % | 0 – ∞ | section 7 |']

# land cover raster (WorldCover)
lc = [(10, 'Tree cover', 'lc_10_tree'), (20, 'Shrubland', 'lc_20_shrub'), (30, 'Grassland', 'lc_30_grass'),
      (40, 'Cropland', 'lc_40_crop'), (50, 'Built-up', 'lc_50_built'), (60, 'Bare or sparse vegetation', 'lc_60_bare'),
      (70, 'Snow and ice', 'lc_70_snow'), (80, 'Water', 'water_fill'), (90, 'Herbaceous wetland', 'lc_90_wetland'),
      (95, 'Mangroves', 'lc_95_mangrove'), (100, 'Moss and lichen', 'lc_100_moss')]
layer('landcover', 'RASTER', 'Land cover', 'raster/landcover.tif',
      [add('landcover', n, f'pixel value = {v}', f'([pixel] = {v})', [fill(t)]) for v, n, t in lc],
      processing=('RESAMPLE=NEAREST',), attribution=('WC',))
LAYER_DATA['landcover'].update(raster='paletted', palette=[[v, n, t] for v, n, t in lc])

# water polygons
wp_lab = label('water_lake', kind='polygon')
layer('water_polygons', 'POLYGON', 'Sea, lakes and river surfaces', 'water_polygons', [
    add('water_polygons', 'Sea', '"class" = \'sea\'', '("[class]" = "sea")', [fill('sea'), outline('water_line', 0.12)],
        lab=label('water_large', kind='polygon')),
    add('water_polygons', 'Lake or river surface', '"class" IN (\'lake\',\'river\',\'reservoir\')',
        '("[class]" IN "lake,river,reservoir")', [fill('water_fill'), outline('water_line', 0.12)], lab=wp_lab),
    add('water_polygons', 'Intermittent or dry', '"class" = \'dry\'', '("[class]" = "dry")',
        [fill('dry'), outline('water_line', 0.12, dash=(1.0, 0.6))]),
], labelled=True, include_items='name,class')

# water lines
layer('water_lines', 'LINE', 'Rivers, canals and streams', 'water_lines', [
    add('water_lines', 'River', '"class" = \'river\'', '("[class]" = "river")', [line('water_line', 0.45)],
        lab=label('water_river', kind='line')),
    add('water_lines', 'Canal', '"class" = \'canal\'', '("[class]" = "canal")', [line('water_line', 0.35, cap='BUTT')],
        lab=label('water_river', kind='line')),
    add('water_lines', 'Stream (named)', '"class" = \'stream\' AND "name" IS NOT NULL',
        '("[class]" = "stream" AND "[name]" != "")', [line('water_line', 0.18)],
        lab=label('water_stream', kind='line'), cls_minmax=(None, 160000)),
    add('water_lines', 'Stream (unnamed)', '"class" = \'stream\' AND "name" IS NULL',
        '("[class]" = "stream" AND "[name]" = "")', [line('water_line', 0.12)], cls_minmax=(None, 35000)),
    # 2.0.0: the part of a watercourse that lies inside a mapped water area: no line (0 %), the name stays (6.1)
    add('water_lines', 'River or canal inside a water area (name only)', '"class" IN (\'river_area\',\'canal_area\')',
        '("[class]" IN "river_area,canal_area")', [line('water_line', 0.45, op=0)],
        lab=label('water_river', kind='line')),
    add('water_lines', 'Stream inside a water area (name only)', '"class" = \'stream_area\' AND "name" IS NOT NULL',
        '("[class]" = "stream_area" AND "[name]" != "")', [line('water_line', 0.18, op=0)],
        lab=label('water_stream', kind='line'), cls_minmax=(None, 160000)),
], bands=('B1', 'B4'), include_items='name,class')

# buildings (2.0.0): footprints, bands B1 and B2 (3.4: in B2 only if the story needs them)
layer('buildings', 'POLYGON', 'Buildings', 'buildings', [
    add('buildings', 'Building', '"class" = \'building\'', '("[class]" = "building")', [fill('n5')]),
], bands=('B1', 'B2'), include_items='class')

# protected areas
layer('protected_areas', 'POLYGON', 'Protected areas', 'protected_areas', [
    add('protected_areas', 'Protected area', '"protect_class" IS NOT NULL', '("[protect_class]" != "")',
        [fill('green_mid', 8), outline('green_mid', 0.5, op=80, dash=(3.0, 1.5))],
        lab=label('protected_area', kind='polygon')),
], bands=('B1', 'B4'), attribution=('N2K',), include_items='name,protect_class,designation')

# admin boundaries
layer('admin_boundaries', 'LINE', 'Administrative boundaries', 'admin_boundaries', [
    add('admin_boundaries', 'Country', '"admin_level" = 2', '([admin_level] = 2)',
        [line('n2', 1.6, op=60), line('ink', 0.6, dash=(4.0, 1.0, 0.6, 1.0))]),
    add('admin_boundaries', 'State / region', '"admin_level" = 4', '([admin_level] = 4)',
        [line('n5', 0.45, dash=(4.0, 1.2, 0.6, 1.2))], cls_minmax=(None, 3500000)),
    add('admin_boundaries', 'District', '"admin_level" = 6', '([admin_level] = 6)',
        [line('n4', 0.3, dash=(2.5, 1.0))], cls_minmax=(None, 700000)),
    add('admin_boundaries', 'Municipality', '"admin_level" = 8', '([admin_level] = 8)',
        [line('n4', 0.18, dash=(1.2, 0.8))], cls_minmax=(None, 70000)),
], attribution=('OSM',))

# roads: per band classes (T2 coloured)
ROADS = [  # class, fill, casing, B4 fill/case mm (Adelaide), B3 fill/case mm
    ('motorway', 'road_motorway', 'road_motorway_case', (0.62, 0.92), (0.9, 1.3)),
    ('trunk', 'road_trunk', 'road_trunk_case', (0.50, 0.76), (0.75, 1.1)),
    ('primary', 'road_primary', 'road_primary_case', (0.34, 0.56), (0.6, 0.9)),
    ('secondary', 'road_secondary', None, (0.20, 0.20), (0.45, 0.45)),
    ('tertiary', 'paper', 'n4', None, (0.35, 0.55)),
    ('unclassified', 'ink_soft', None, None, (0.2, 0.2)),
]
rc, rk = [], []
for cname, f, k, b4, b3 in ROADS:
    for band, wf in (('B2', 1.25), ('B3', 1.0), ('B4', None)):
        if band == 'B4':
            if b4 is None:
                continue
            fw, kw = b4
        else:
            fw, kw = round(b3[0] * wf, 2), round(b3[1] * wf, 2)
        lo, hi = BANDS[band]
        if band == 'B2':
            lo = None
        nm = f'{cname.capitalize()} ({band}{"–B1" if band == "B2" else ""})'
        styles = ([line(k, kw)] if k else []) + [line(f, fw)]
        row('roads', nm, f'"class" = \'{cname}\'', f'("[class]" = "{cname}")', styles, (lo, hi),
            'casing: layer `roads_casing`' if k else '')
        rcl = cls(nm, f'("[class]" = "{cname}")', [line(f, fw)], qexp=f'"class" = \'{cname}\'', minsd=lo, maxsd=hi)
        rcl.data['styles'] = ([dict(line(k, kw)[2], level=0)] if k else []) + [dict(line(f, fw)[2], level=1)]
        rc.append(rcl)
        if k:
            rk.append(cls(nm + ' casing', f'("[class]" = "{cname}")', [line(k, kw)], qexp=f'"class" = \'{cname}\'',
                          minsd=lo, maxsd=hi))
layer('roads_casing', 'LINE', 'Road casings (drawn under all road fills)', 'roads', rk, bands=('B1', 'B4'),
      enable='GetMap', include_items='', group='roads')['qgis_skip'] = True
layer('roads', 'LINE', 'Roads', 'roads', rc, bands=('B1', 'B4'), include_items='name,ref,class', group='roads')

# rail
layer('rail', 'LINE', 'Railways', 'rail', [
    add('rail', 'Railway', '"class" = \'rail\'', '("[class]" = "rail")',
        [line('ink', 0.45, cap='BUTT'), line('paper', 0.25, dash=(1.5, 1.5))]),
], bands=('B1', 'B4'))

# paths
layer('paths', 'LINE', 'Paths and tracks', 'paths', [
    add('paths', 'Track', '"class" = \'track\'', '("[class]" = "track")', [line('ink_soft', 0.2, dash=(1.0, 0.6))]),
    add('paths', 'Path / trail', '"class" IN (\'path\',\'footway\',\'bridleway\')', '("[class]" IN "path,footway,bridleway")',
        [line('ink_soft', 0.15, dash=(0.6, 0.6))]),
], bands=('B1', 'B2'))

# contours (from the DEM, section 7; index contours labelled with the elevation)
layer('contours', 'LINE', 'Contours', 'contours', [
    add('contours', 'Index contour', '"is_index" = 1', '([is_index] = 1)', [line('contour', 0.2, op=75)],
        lab=label('contour_label', text='[elev]', kind='line', repeat_mm=60)),
    add('contours', 'Contour', '"is_index" = 0', '([is_index] = 0)', [line('contour', 0.1, op=47)]),
], bands=('B1', 'B3'), attribution=('DEM',), include_items='elev')

# peaks (data schema 3.3: name, ele; the elevation line below the name is not in the reference Mapfile yet)
layer('peaks', 'POINT', 'Peaks', 'peaks', [
    add('peaks', 'Peak', '"ele" IS NOT NULL', '("[ele]" != "")', [marker('triangle', 1.4, 'ink', 'paper', 0.15)],
        lab=label('peak', offset_mm=0.7 + 0.6)),
], bands=('B1', 'B3'), include_items='name,ele')

# places
layer('places', 'POINT', 'Places', 'places', [
    add('places', 'City', '"place" = \'city\'', '("[place]" = "city")', [marker('circle', 2.6, 'paper', 'ink', 0.5)],
        lab=label('place_city', offset_mm=1.3 + 0.6)),
    add('places', 'Town', '"place" = \'town\'', '("[place]" = "town")', [marker('circle', 1.4, 'ink', 'paper', 0.2)],
        lab=label('place_town', offset_mm=0.7 + 0.6)),
    add('places', 'Village', '"place" = \'village\'', '("[place]" = "village")', [marker('circle', 0.8, 'ink_soft', 'paper', 0.12)],
        lab=label('place_village', offset_mm=0.4 + 0.4), cls_minmax=(None, 700000)),
    add('places', 'Hamlet', '"place" IN (\'hamlet\',\'locality\')', '("[place]" IN "hamlet,locality")', [],
        lab=label('place_hamlet', kind='polygon', minfeature=False), cls_minmax=(None, 70000)),
], include_items='name,place')

# biodiversity hexagons (Kosiv rule, P-tier web style)
HEX_BREAKS = [(1, 5), (6, 9), (10, 15), (16, 25), (26, 9999)]   # example: Kosiv 2026-12-08
hc = []
for i, (lo_, hi_) in enumerate(HEX_BREAKS, 1):
    hc.append(add('obs_hex', f'{lo_}–{hi_}' if hi_ < 9999 else f'{lo_} or more',
                  f'"n_obs" >= 5 AND "n_species" >= {lo_} AND "n_species" <= {hi_}',
                  f'([n_obs] >= 5 AND [n_species] >= {lo_} AND [n_species] <= {hi_})',
                  [fill(f'seq_ember_{i}'), outline('ink_soft', 0.1, op=40)]))
hc.append(add('obs_hex', 'Fewer than 5 records', '"n_obs" BETWEEN 1 AND 4', '([n_obs] >= 1 AND [n_obs] <= 4)',
              [hatch('nodata_hatch', 1.0, 0.12, 45, 69), outline('nodata_hatch', 0.12, op=59, dash=(0.8, 0.5))]))
layer('obs_hex', 'POLYGON', 'Species recorded per hexagon', 'obs_hex', hc, bands=('B2', 'B4'),
      attribution=('GBIF',), enable='GetMap GetLegendGraphic GetFeatureInfo', include_items='n_obs,n_species')

# effort
ec = []
for i, (lo_, hi_) in enumerate([(1, 4), (5, 9), (10, 24), (25, 49), (50, 999999)], 1):
    ec.append(add('obs_effort', f'{lo_}–{hi_}' if hi_ < 999999 else f'{lo_} or more',
                  f'"n_obs" >= {lo_} AND "n_obs" <= {hi_}', f'([n_obs] >= {lo_} AND [n_obs] <= {hi_})',
                  [fill(f'effort_{i}'), outline('paper', 0.1)]))
layer('obs_effort', 'POLYGON', 'Observation effort (records per hexagon)', 'obs_hex', ec, bands=('B2', 'B5'),
      attribution=('GBIF',), include_items='n_obs', status='OFF')

# sensors: symbol from field, colour from value class, stale = hollow
sc = []
for i in range(1, 6):
    sc.append(add('sensors', f'Value class {i}', f'"stale" = 0 AND "value_class" = {i}',
                  f'("[stale]" = "0" AND [value_class] = {i})',
                  [marker('circle', 3.0, f'seq_brand_{i}', 'ink', 0.3, sym_attr=True)]))
sc.append(add('sensors', 'No current reading', '"stale" = 1', '("[stale]" = "1")',
              [marker('circle', 3.0, 'paper', 'n5', 0.3, sym_attr=True)]))
layer('sensors', 'POINT', 'Sensor stations (latest value)', 'sensors_latest', sc, bands=('B1', 'B4'),
      attribution=('OWN',), enable='GetMap GetLegendGraphic GetFeatureInfo',
      include_items='station_id,station_type,variable,value,unit,observed_at')

# routes / transects
layer('routes', 'LINE', 'Routes and transects', 'routes', [
    add('routes', 'Route', '"kind" IN (\'route\',\'transect\')', '("[kind]" IN "route,transect")',
        [line('paper', 1.4), line('accent_terracotta', 0.8), marker_line('chevron', 1.6, 'paper', 25)]),
], bands=('B1', 'B3'), attribution=('OWN',), include_items='name,kind')

# education / POI stations
layer('stations', 'POINT', 'Learning stations', 'stations', [
    add('stations', 'Station', '"num" IS NOT NULL', '("[num]" != "")', [marker('circle', 4.0, 'ink', 'paper', 0.3)],
        lab=label('station_number', text='[num]', kind='polygon', minfeature=False, force=True)),
], bands=('B1', 'B3'), attribution=('OWN',), include_items='num,name', enable='GetMap GetLegendGraphic GetFeatureInfo')

ORDER = ['landcover', 'water_polygons', 'relief', 'contours', 'protected_areas', 'obs_hex', 'obs_effort', 'admin_boundaries',
         'water_lines', 'buildings', 'paths', 'rail', 'roads_casing', 'roads', 'routes', 'peaks', 'places', 'sensors', 'stations']
LAYERS.sort(key=lambda l: ORDER.index(l.split('NAME "', 1)[1].split('"')[0]))

MAP = f'''MAP
  NAME "cartospec_example"
  # theme T2 conventional; generated by gen_mapfile.py from CARTOGRAPHIC_SPEC.md v1.2.0
  EXTENT 380000 5760000 480000 5840000
  UNITS METERS
  SIZE 1600 1131
  MAXSIZE 8192
  RESOLUTION 96
  DEFRESOLUTION {DEFRES}
  IMAGECOLOR {col('paper')}
  FONTSET "fontset.txt"
  SYMBOLSET "symbols.sym"
  SHAPEPATH "../data"
  PROJECTION
    "init=epsg:25833"
  END
  OUTPUTFORMAT
    NAME "png"
    DRIVER "AGG/PNG"
    MIMETYPE "image/png"
    IMAGEMODE RGBA
    EXTENSION "png"
    FORMATOPTION "COMPRESSION=6"
    TRANSPARENT ON
  END
  OUTPUTFORMAT
    NAME "jpeg"
    DRIVER "AGG/JPEG"
    MIMETYPE "image/jpeg"
    IMAGEMODE RGB
    EXTENSION "jpg"
    FORMATOPTION "QUALITY=88"
  END
  WEB
    METADATA
      "ows_title" "[TBD: project title, en]"
      "ows_title.ger" "[TBD: Projekttitel, de]"
      "ows_abstract" "[TBD: what the service shows, for whom, data date]"
      "ows_languages" "eng,ger"
      "ows_onlineresource" "https://[TBD: host]/ows/cartospec_example?"
      "ows_srs" "EPSG:25833 EPSG:3857 EPSG:4326"
      "ows_keywordlist" "[TBD: keywords]"
      "ows_contactorganization" "[TBD: organisation]"
      "ows_contactelectronicmailaddress" "[TBD: e-mail]"
      "ows_accessconstraints" "none"
      "ows_fees" "none"
      "ows_enable_request" "GetCapabilities GetMap GetLegendGraphic"
      "wms_feature_info_mime_type" "text/html"
      "labelcache_map_edge_buffer" "-10"
    END
  END
{chr(10).join(indent(l, 2) for l in LAYERS)}
END
'''

if __name__ == '__main__':
    import os
    os.makedirs('out', exist_ok=True)
    open('out/cartospec_example.map', 'w').write(MAP)
    open('out/fontset.txt', 'w').write(fontset())
    open('out/symbols.sym', 'w').write(SYMBOLS)
    os.makedirs('out/templates', exist_ok=True)
    for n, items in TEMPLATES.items():
        cells = ' · '.join(f'{i}: [{i}]' for i in items.split(','))
        open(f'out/templates/{n}.html', 'w').write(f'<!-- MapServer Template -->\n<p class="cs-info">{cells}</p>\n')
    open('out/typo_table.md', 'w').write(typo_table() + '\n')
    # the same data for QGIS: tools/spec_to_qgis.py builds the QGIS styles from it (section 2.8)
    styles = dict(spec_version=json.load(open('tokens.json', encoding='utf-8'))['version'], theme='T2',
                  colors={k: v for k, v in THEME.items()}, fonts={a: list(v) for a, v in FONTS.items()},
                  field_fonts=FIELD,
                  roles={r: dict(alias=al, pt=pt, tracking=tr, case=case, color=c, opacity=op, halo_mm=halo, priority=pr,
                                 note=note) for r, (al, pt, tr, case, c, op, halo, pr, note) in ROLES.items()},
                  order=ORDER, layers={n: LAYER_DATA[n] for n in ORDER})
    with open('out/styles.json', 'w', encoding='utf-8') as f:
        json.dump(styles, f, indent=1, ensure_ascii=False)
        f.write('\n')
    with open('out/symbol_tables.md', 'w') as f:
        for k, rows in ROWS.items():
            f.write(f'\n<!-- {k} -->\n| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |\n|---|---|---|---|---|---|\n')
            f.write('\n'.join(rows) + '\n')
    print(len(LAYERS), 'layers;', len(MAP.splitlines()), 'mapfile lines')
