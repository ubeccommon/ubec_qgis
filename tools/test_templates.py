#!/usr/bin/env python3
"""Test the UBEC frames and grids in QGIS in several CRSs, places and scales.

Usage (needs PyQGIS):
  QT_QPA_PLATFORM=offscreen python3 tools/test_templates.py ubec_qgis_frames OUTDIR [LOOKS] [SHEETS] [--render]
  LOOKS:  comma list, default all six (simple,survey1930,...)
  SHEETS: comma list of <sheet>_<orientation>, default A3_landscape
For each case it loads the frame, zooms "Map", adds the grid, and checks that the
grid follows the map extent, that the interval gives 2-90 lines across, and that
the scale bar is linked. --render writes a PNG per case at 60 dpi. Exit 1 on problems.
"""
import sys, os, glob, re
from qgis.core import *
from qgis.PyQt.QtXml import QDomDocument
from qgis.PyQt.QtCore import QSize
app = QgsApplication([], False); app.initQgis()
K = sys.argv[1]; OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
CASES = [  # name, crs, lon, lat, scale
 ('verkhovyna_utm35', 'EPSG:32635', 24.78, 48.15, 50000),
 ('verkhovyna_3857', 'EPSG:3857', 24.78, 48.15, 50000),
 ('verkhovyna_4326', 'EPSG:4326', 24.78, 48.15, 50000),
 ('berlin_25833', 'EPSG:25833', 13.40, 52.52, 25000),
 ('adelaide_mga54', 'EPSG:7854', 138.60, -34.93, 1000000),
 ('adelaide_4326', 'EPSG:4326', 138.60, -34.93, 1000000),
 ('quebec_32198', 'EPSG:32198', -71.21, 46.81, 250000),
 ('nyc_ftUS_2263', 'EPSG:2263', -73.98, 40.75, 24000),
 ('world_3857', 'EPSG:3857', 10, 30, 50000000),
]
looks = sys.argv[3].split(',') if len(sys.argv) > 3 else ['simple','survey1930','survey1930_stitch','copperplate1650','copperplate1650_stitch','kosiv']
sheets = sys.argv[4].split(',') if len(sys.argv) > 4 else ['A3_landscape']
render = '--render' in sys.argv
wgs = QgsCoordinateReferenceSystem('EPSG:4326')
def load(lay, path, clear):
    d = QDomDocument(); ok = d.setContent(open(path, encoding='utf-8').read())
    assert ok, path
    items, ok = lay.loadFromTemplate(d, QgsReadWriteContext(), clear)
    assert ok, path
problems = 0
for look in looks:
  for sheet in sheets:
    s = sheet.split('_')[0]
    frame = f'{K}/frames/{s}/ubec_{look}_{sheet}.qpt'; grid = f'{K}/grids/{s}/ubec_{look}_{sheet}_grid.qpt'
    for name, crsid, lon, lat, scale in CASES:
        p = QgsProject.instance(); p.clear(); crs = QgsCoordinateReferenceSystem(crsid); p.setCrs(crs)
        lay = QgsPrintLayout(p); lay.initializeDefaults(); load(lay, frame, True)
        m = lay.itemById('Map')
        assert m.crs() == crs, (m.crs().authid(), crsid)
        c = QgsCoordinateTransform(wgs, crs, p).transform(QgsPointXY(lon, lat))
        m.zoomToExtent(QgsRectangle(c.x()-1, c.y()-1, c.x()+1, c.y()+1)); m.setScale(scale)
        load(lay, grid, False)
        g_item = lay.itemById('Coordinate grid'); lay.refresh()
        out = []
        for g in g_item.grids().asList():
            ctx = g.createExpressionContext()
            prop = g.dataDefinedProperties().property(QgsLayoutObject.MapGridIntervalX)
            iv, ok = prop.valueAsDouble(ctx, -1)
            n_lines = m.extent().width() / iv if iv > 0 else 0
            # sample annotation for a grid line inside the extent
            x0 = (int(m.extent().xMinimum() / iv) + 1) * iv
            ctx.lastScope().setVariable('grid_number', x0); ctx.lastScope().setVariable('grid_axis', 'x')
            ann = QgsExpression(g.annotationExpression()).evaluate(ctx)
            out.append(f"{g.name()}: interval={iv:g} ({n_lines:.1f} across) crs={g.crs().authid() or 'map'} label({x0:g})={ann!r}")
            if not (2 <= n_lines <= 90): problems += 1; out[-1] += '  <-- CHECK'
        ge, me = g_item.extent(), m.extent()
        if not (abs(ge.xMinimum()-me.xMinimum()) < 1e-6*max(1,abs(me.width())) and abs(ge.yMaximum()-me.yMaximum()) < 1e-6*max(1,abs(me.height()))):
            problems += 1; out.append(f'EXTENT MISMATCH grid={ge.toString(0)} map={me.toString(0)}')
        sb = [i for i in lay.items() if isinstance(i, QgsLayoutItemScaleBar)][0]
        linked = sb.linkedMap() is not None; seg_mm = sb.numberOfSegments()*sb.unitsPerSegment()/sb.mapUnitsPerScaleBarUnit()
        sbinfo = f"scalebar linked={linked} {sb.numberOfSegments()}x{sb.unitsPerSegment()/sb.mapUnitsPerScaleBarUnit():g} {sb.unitLabel()} ({sb.rect().width():.0f} mm)"
        if not linked: problems += 1
        print(f"{look:24s} {sheet:16s} {name:18s} grid-crs={g_item.crs().authid()} | {sbinfo} | " + ' | '.join(out))
        if render:
            ex = QgsLayoutExporter(lay); st = QgsLayoutExporter.ImageExportSettings(); st.dpi = 60
            r = ex.exportToImage(f'{OUT}/{look}_{sheet}_{name}.png', st); assert r == QgsLayoutExporter.Success, r
print('problems:', problems)
sys.exit(1 if problems else 0)
