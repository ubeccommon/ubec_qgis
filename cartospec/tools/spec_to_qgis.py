#!/usr/bin/env python3
"""spec_to_qgis.py 1.3.0 - QGIS layer styles (and optionally a project and a render) from cartospec's out/styles.json.

The same data that writes the reference Mapfile writes the QGIS styles, so QGIS and MapServer render the same map
(CARTOGRAPHIC_SPEC 2.8). Runs in QGIS 3.44 (Qt5) and 4.4 (Qt6).

Usage (QGIS's Python):
  python3 spec_to_qgis.py styles.json --gpkg data.gpkg --rasters raster_dir --qml-dir styles/ \
      [--project out.qgs] [--render out.png --extent xmin ymin xmax ymax --size 1600 1131] [--no-labels] \
      [--layers water_lines,roads] [--font-set workhorse|field]
Vector layers are read from the GeoPackage table named in each layer's "data"; rasters from <rasters>/<name>.tif
(relief: relief_tint.tif). Layers missing from the data are skipped with a message.
"""
import argparse
import json
import os
import sys

from qgis.core import (Qgis, QgsApplication, QgsBilinearRasterResampler, QgsCoordinateReferenceSystem,
                       QgsFillSymbol, QgsLinePatternFillSymbolLayer, QgsLineSymbol, QgsMapRendererSequentialJob,
                       QgsMapSettings, QgsMarkerLineSymbolLayer, QgsMarkerSymbol, QgsMultiBandColorRenderer,
                       QgsPalettedRasterRenderer, QgsPalLayerSettings, QgsProject, QgsProperty, QgsRasterLayer,
                       QgsRectangle, QgsRuleBasedLabeling, QgsRuleBasedRenderer, QgsSimpleFillSymbolLayer,
                       QgsSimpleLineSymbolLayer, QgsSimpleMarkerSymbolLayer, QgsSymbolLayer, QgsTextBufferSettings,
                       QgsTextFormat, QgsVectorLayer, QgsWkbTypes)
from qgis.PyQt.QtCore import QSize, Qt
from qgis.PyQt.QtGui import QColor, QFont

VERSION = '1.3.0'
MM = Qgis.RenderUnit.Millimeters
PT = Qgis.RenderUnit.Points
SHAPES = {'circle': Qgis.MarkerShape.Circle, 'square': Qgis.MarkerShape.Square,
          'triangle': Qgis.MarkerShape.Triangle, 'diamond': Qgis.MarkerShape.Diamond,
          'chevron': Qgis.MarkerShape.ArrowHead}
NAME_PROP = getattr(getattr(QgsSymbolLayer, 'Property', QgsSymbolLayer), 'Name', None) \
    or getattr(QgsSymbolLayer, 'PropertyName')


def color(spec, token, op=100):
    h = spec['colors'][token].lstrip('#')
    return QColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), round(op * 2.55))


def line_layer(spec, st):
    lyr = QgsSimpleLineSymbolLayer(color(spec, st['color'], st.get('op', 100)), st['mm'])
    lyr.setWidthUnit(MM)
    lyr.setPenJoinStyle(Qt.PenJoinStyle.RoundJoin)
    if st.get('dash'):
        lyr.setUseCustomDashPattern(True)
        lyr.setCustomDashVector(st['dash'])
        lyr.setCustomDashPatternUnit(MM)
        lyr.setPenCapStyle(Qt.PenCapStyle.FlatCap)
    else:
        lyr.setPenCapStyle(Qt.PenCapStyle.FlatCap if st.get('cap') == 'BUTT' else Qt.PenCapStyle.RoundCap)
    return lyr


def marker_layer(spec, st):
    lyr = QgsSimpleMarkerSymbolLayer(SHAPES[st['symbol']], st['size'])
    lyr.setSizeUnit(MM)
    lyr.setColor(color(spec, st['fill'], st.get('op', 100)))
    lyr.setStrokeColor(color(spec, st['outline'], st.get('op', 100)))
    lyr.setStrokeWidth(st['omm'])
    lyr.setStrokeWidthUnit(MM)
    if st.get('sym_attr'):
        lyr.setDataDefinedProperty(NAME_PROP, QgsProperty.fromField('symbol'))
    if st.get('size_attr'):
        lyr.setDataDefinedProperty(getattr(getattr(QgsSymbolLayer, 'Property', QgsSymbolLayer), 'Size', None)
                                   or QgsSymbolLayer.PropertySize, QgsProperty.fromField(st['size_attr']))
    return lyr


def symbol_for(spec, geom, styles):
    if geom == 'POLYGON':
        sym = QgsFillSymbol()
    elif geom == 'LINE':
        sym = QgsLineSymbol()
    else:
        sym = QgsMarkerSymbol()
    sym.deleteSymbolLayer(0)
    for st in styles:
        t = st['type']
        if t == 'fill':
            lyr = QgsSimpleFillSymbolLayer(color(spec, st['color'], st.get('op', 100)), Qt.BrushStyle.SolidPattern,
                                           QColor(0, 0, 0, 0), Qt.PenStyle.NoPen)
        elif t in ('line', 'outline'):
            lyr = line_layer(spec, st)
        elif t == 'hatch':
            lyr = QgsLinePatternFillSymbolLayer()
            lyr.setLineAngle(st['angle'])
            lyr.setDistance(st['spacing'])
            lyr.setDistanceUnit(MM)
            sub = QgsLineSymbol()
            sub.deleteSymbolLayer(0)
            sub.appendSymbolLayer(line_layer(spec, dict(color=st['color'], mm=st['mm'], op=st.get('op', 100),
                                                        cap='BUTT')))
            lyr.setSubSymbol(sub)
            lyr.setClipMode(Qgis.LineClipMode.ClipToIntersection)
        elif t == 'marker':
            lyr = marker_layer(spec, st)
        elif t == 'marker_line':
            lyr = QgsMarkerLineSymbolLayer(True, st['gap'])
            lyr.setIntervalUnit(MM)
            lyr.setPlacements(Qgis.MarkerLinePlacement.Interval)
            m = QgsMarkerSymbol()
            m.deleteSymbolLayer(0)
            ml = QgsSimpleMarkerSymbolLayer(SHAPES[st['symbol']], st['size'])
            ml.setSizeUnit(MM)
            ml.setStrokeColor(color(spec, st['color']))
            ml.setColor(color(spec, st['color']))
            ml.setStrokeWidth(st.get('width', 0.3))
            ml.setStrokeWidthUnit(MM)
            m.appendSymbolLayer(ml)
            lyr.setSubSymbol(m)
            lyr.setColor(color(spec, st['color']))                  # setSubSymbol resets the marker colour
            lyr.subSymbol().symbolLayer(0).setStrokeColor(color(spec, st['color']))
        else:
            raise ValueError(t)
        if 'level' in st:
            lyr.setRenderingPass(st['level'])
        sym.appendSymbolLayer(lyr)
    return sym


def text_format(spec, role_name, font_set):
    r = spec['roles'][role_name]
    alias = r['alias'] if font_set == 'workhorse' else spec['field_fonts'][r['alias']]
    family, style, _file = spec['fonts'][alias]
    f = QFont(family)
    if style in ('Bold', 'Semibold', 'Medium'):
        f.setBold(style == 'Bold')
        f.setWeight(QFont.Weight.Bold if style == 'Bold' else QFont.Weight.DemiBold
                    if style == 'Semibold' else QFont.Weight.Medium)
    if 'Italic' in style:
        f.setItalic(True)
    if r['tracking']:
        f.setLetterSpacing(QFont.SpacingType.AbsoluteSpacing, r['tracking'])
    fmt = QgsTextFormat()
    fmt.setFont(f)
    fmt.setNamedStyle(style)
    fmt.setSize(r['pt'])
    fmt.setSizeUnit(PT)
    fmt.setColor(color(spec, r['color']))
    fmt.setOpacity(r['opacity'] / 100)
    if r['case'] == 'UPPER':
        fmt.setCapitalization(Qgis.Capitalization.AllUppercase)
    if r['halo_mm']:
        b = QgsTextBufferSettings()
        b.setEnabled(True)
        b.setSize(r['halo_mm'])
        b.setSizeUnit(MM)
        b.setColor(color(spec, 'paper'))
        b.setOpacity(0.8)
        b.setFillBufferInterior(True)
        fmt.setBuffer(b)
    return fmt, r


def pal_for(spec, lab, font_set, product='screen'):
    fmt, r = text_format(spec, lab['role'], font_set)
    p = QgsPalLayerSettings()
    p.fieldName = lab['field']
    p.setFormat(fmt)
    p.priority = r['priority'] if r['priority'] is not None else 5
    if lab['kind'] == 'line':
        p.placement = Qgis.LabelPlacement.Curved
        # 5.2: on printed products (P-SHEET, P-FIG) names along lines repeat at repeat_print_mm (since 1.3.0)
        p.repeatDistance = (lab.get('repeat_print_mm', lab.get('repeat_mm', 40)) if product == 'print'
                            else lab.get('repeat_mm', 40))
        p.repeatDistanceUnit = MM
        p.maxCurvedCharAngleIn = 20
        p.maxCurvedCharAngleOut = -20
        p.mergeLines = True if hasattr(p, 'mergeLines') else None
    elif lab['kind'] == 'point':
        p.placement = Qgis.LabelPlacement.OrderedPositionsAroundPoint
        p.dist = 0.6                       # from symbol bounds (spec 5.2)
        p.distUnits = MM
        p.offsetType = Qgis.LabelOffsetType.FromSymbolBounds
    else:
        p.placement = Qgis.LabelPlacement.OverPoint
    if lab.get('force'):
        p.displayAll = True
    return p


def make_vector(spec, name, L, gpkg, font_set, labels, product='screen'):
    vl = QgsVectorLayer(f'{gpkg}|layername={L["data"]}', name, 'ogr')
    if not vl.isValid():
        print(f'skip {name}: table {L["data"]} not in {gpkg}')
        return None
    geom = L['type']
    root = QgsRuleBasedRenderer.Rule(None)
    lroot = QgsRuleBasedLabeling.Rule(None)
    levels = False
    for c in L['classes']:
        rule = QgsRuleBasedRenderer.Rule(symbol_for(spec, geom, c['styles']) if c['styles'] else None,
                                         c['minsd'] or 0, c['maxsd'] or 0, c['qexp'] or '', c['name'])
        root.appendChild(rule)
        levels = levels or any('level' in s for s in c['styles'])
        if labels and c.get('label'):
            lroot.appendChild(QgsRuleBasedLabeling.Rule(pal_for(spec, c['label'], font_set, product),
                                                        c['minsd'] or 0, c['maxsd'] or 0, c['qexp'] or '',
                                                        c['name']))
    ren = QgsRuleBasedRenderer(root)
    for r_, c in zip(root.children(), L['classes']):      # marker lines: re-apply colours after the rule owns the symbol
        sym = r_.symbol()
        for i, st in enumerate(c['styles']):
            if sym is not None and st['type'] == 'marker_line':
                sl = sym.symbolLayer(i)
                for j in range(sl.subSymbol().symbolLayerCount()):
                    sl.subSymbol().symbolLayer(j).setColor(color(spec, st['color']))
                    sl.subSymbol().symbolLayer(j).setStrokeColor(color(spec, st['color']))
    if levels:
        ren.setUsingSymbolLevels(True)
    vl.setRenderer(ren)
    if labels and lroot.children():
        vl.setLabeling(QgsRuleBasedLabeling(lroot))
        vl.setLabelsEnabled(True)
    return vl


def make_raster(spec, name, L, rdir):
    path = os.path.join(rdir, 'relief_tint.tif' if L.get('raster') == 'rgba' else f'{name}.tif')
    rl = QgsRasterLayer(path, name)
    if not rl.isValid():
        print(f'skip {name}: {path} missing')
        return None
    if L.get('raster') == 'rgba':
        r = QgsMultiBandColorRenderer(rl.dataProvider(), 1, 2, 3)
        r.setAlphaBand(4)
        rl.setRenderer(r)
        rl.resampleFilter().setZoomedInResampler(QgsBilinearRasterResampler())
        rl.resampleFilter().setZoomedOutResampler(QgsBilinearRasterResampler())
    else:
        classes = [QgsPalettedRasterRenderer.Class(v, color(spec, t), n) for v, n, t in L['palette']]
        rl.setRenderer(QgsPalettedRasterRenderer(rl.dataProvider(), 1, classes))
    return rl


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('styles')
    ap.add_argument('--gpkg', required=True)
    ap.add_argument('--rasters', default='.')
    ap.add_argument('--qml-dir')
    ap.add_argument('--project')
    ap.add_argument('--render')
    ap.add_argument('--extent', nargs=4, type=float)
    ap.add_argument('--size', nargs=2, type=int, default=[1600, 1131])
    ap.add_argument('--dpi', type=float, default=96)
    ap.add_argument('--no-labels', action='store_true')
    ap.add_argument('--layers')
    ap.add_argument('--crs', default='EPSG:25833')
    ap.add_argument('--font-set', default='workhorse', choices=['workhorse', 'field'])
    ap.add_argument('--product', default='screen', choices=['screen', 'print'],
                    help='print: label repeat distances of P-SHEET and P-FIG (5.2); screen: as the Mapfile')
    a = ap.parse_args()
    print(f'spec_to_qgis.py {VERSION}')
    spec = json.load(open(a.styles, encoding='utf-8'))
    if spec.get('spec_version'):
        print('styles.json of cartospec', spec['spec_version'])
    app = QgsApplication([], False)
    app.initQgis()
    proj = QgsProject.instance()
    proj.setCrs(QgsCoordinateReferenceSystem(a.crs))
    want = a.layers.split(',') if a.layers else None
    made = []
    for name in spec['order']:
        L = spec['layers'][name]
        if L.get('qgis_skip') or (want and name not in want):
            continue
        lyr = make_raster(spec, name, L, a.rasters) if L['type'] == 'RASTER' else \
            make_vector(spec, name, L, a.gpkg, a.font_set, not a.no_labels, a.product)
        if lyr is None:
            continue
        lyr.setScaleBasedVisibility(bool(L['minsd'] or L['maxsd']))
        lyr.setMaximumScale(L['minsd'] or 0)
        lyr.setMinimumScale(L['maxsd'] or 0)
        proj.addMapLayer(lyr)
        if L.get('status') == 'OFF':
            proj.layerTreeRoot().findLayer(lyr.id()).setItemVisibilityChecked(False)
        elif lyr is not None:
            made.append(lyr)
        if a.qml_dir:
            os.makedirs(a.qml_dir, exist_ok=True)
            lyr.saveNamedStyle(os.path.join(a.qml_dir, f'{name}.qml'))
    if a.project:
        proj.write(a.project)
    if a.render:
        ms = QgsMapSettings()
        ms.setLayers(list(reversed(made)))          # first in list = top
        ms.setDestinationCrs(proj.crs())
        ms.setExtent(QgsRectangle(*a.extent))
        ms.setOutputSize(QSize(*a.size))
        ms.setOutputDpi(a.dpi)
        ms.setBackgroundColor(color(spec, 'paper'))
        ms.setFlag(Qgis.MapSettingsFlag.DrawLabeling, not a.no_labels)
        ms.setFlag(Qgis.MapSettingsFlag.Antialiasing, True)
        job = QgsMapRendererSequentialJob(ms)
        job.start()
        job.waitForFinished()
        job.renderedImage().save(a.render)
        print('rendered', a.render, 'scale 1:%d' % round(ms.scale()))
    print('layers:', ', '.join(l.name() for l in made))
    app.exitQgis()


if __name__ == '__main__':
    sys.exit(main())
