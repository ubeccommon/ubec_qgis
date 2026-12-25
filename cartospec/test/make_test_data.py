"""Synthetic test data for the reference mapfile: NOT real geography. Run with /usr/bin/python3 (python3-gdal)."""
import math
import random
import sys
import os

import numpy as np
from osgeo import gdal, ogr, osr

gdal.UseExceptions()
out = sys.argv[1]
os.makedirs(os.path.join(out, 'raster'), exist_ok=True)
random.seed(4)
srs = osr.SpatialReference()
srs.ImportFromEPSG(25833)
X0, Y0, X1, Y1 = 380000, 5760000, 480000, 5840000

gpkg = os.path.join(out, 'cartospec_example.gpkg')
if os.path.exists(gpkg):
    os.remove(gpkg)
ds = ogr.GetDriverByName('GPKG').CreateDataSource(gpkg)

T = {'s': ogr.OFTString, 'i': ogr.OFTInteger, 'r': ogr.OFTReal}


def mk(name, gtype, fields):
    lyr = ds.CreateLayer(name, srs, gtype)
    for f, t in fields:
        lyr.CreateField(ogr.FieldDefn(f, T[t]))
    return lyr


def put(lyr, wkt, **attrs):
    f = ogr.Feature(lyr.GetLayerDefn())
    for k, v in attrs.items():
        if v is not None:
            f.SetField(k, v)
    f.SetGeometry(ogr.CreateGeometryFromWkt(wkt))
    lyr.CreateFeature(f)


def ring(cx, cy, r, n=24, wob=0.15):
    pts = []
    for i in range(n + 1):
        a = 2 * math.pi * (i % n) / n
        rr = r * (1 + wob * math.sin(3 * a))
        pts.append(f'{cx + rr * math.cos(a):.1f} {cy + rr * math.sin(a):.1f}')
    return 'POLYGON((' + ','.join(pts) + '))'


def wavy(x0, y0, x1, y1, amp=1500, n=40):
    pts = []
    for i in range(n + 1):
        t = i / n
        x, y = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        nx, ny = -(y1 - y0), (x1 - x0)
        ln = math.hypot(nx, ny)
        s = amp * math.sin(t * 6.3)
        pts.append(f'{x + nx / ln * s:.1f} {y + ny / ln * s:.1f}')
    return 'LINESTRING(' + ','.join(pts) + ')'


wp = mk('water_polygons', ogr.wkbPolygon, [('name', 's'), ('class', 's')])
put(wp, ring(410000, 5800000, 4000), name='Großer Müllroser See (test)', **{'class': 'lake'})
put(wp, ring(455000, 5775000, 2500), name='Test Lake', **{'class': 'lake'})
put(wp, ring(440000, 5822000, 1500), name=None, **{'class': 'dry'})

wl = mk('water_lines', ogr.wkbLineString, [('name', 's'), ('class', 's')])
# 1.3.0 (6.1): a stretch of the river has a mapped surface; the line is cut at its edge and the part inside gets
# the class river_area (name only)
_river = ogr.CreateGeometryFromWkt(wavy(380000, 5815000, 480000, 5790000))
_box = ogr.CreateGeometryFromWkt('POLYGON((425000 5750000, 445000 5750000, 445000 5850000, 425000 5850000, 425000 5750000))')
_reach = _river.Intersection(_box)
_surface = _reach.Buffer(350)
put(wp, _surface.ExportToWkt(), name=None, **{'class': 'river'})
for _g, _c in ((_river.Intersection(_surface), 'river_area'), (_river.Difference(_surface), 'river')):
    for _i in range(_g.GetGeometryCount() if _g.GetGeometryName() == 'MULTILINESTRING' else 1):
        _part = _g.GetGeometryRef(_i) if _g.GetGeometryName() == 'MULTILINESTRING' else _g
        put(wl, _part.ExportToWkt(), name='Schlaube (test)', **{'class': _c})
put(wl, wavy(385000, 5770000, 470000, 5830000, 600), name='Oder-Spree-Kanal (test)', **{'class': 'canal'})
put(wl, wavy(420000, 5760000, 430000, 5805000, 900), name='Test Stream', **{'class': 'stream'})
put(wl, wavy(445000, 5760000, 450000, 5800000, 700), name=None, **{'class': 'stream'})

pa = mk('protected_areas', ogr.wkbPolygon, [('name', 's'), ('protect_class', 's'), ('designation', 's')])
put(pa, ring(425000, 5795000, 14000, wob=0.25), name='Naturpark Test', protect_class='5', designation='nature park')

ab = mk('admin_boundaries', ogr.wkbLineString, [('name', 's'), ('admin_level', 'i')])
put(ab, 'LINESTRING(472000 5760000, 474000 5800000, 471000 5840000)', name='country', admin_level=2)
put(ab, 'LINESTRING(380000 5835000, 480000 5832000)', name='state', admin_level=4)
put(ab, 'LINESTRING(400000 5760000, 403000 5840000)', name='district', admin_level=6)
put(ab, 'LINESTRING(380000 5785000, 470000 5788000)', name='municipality', admin_level=8)

rd = mk('roads', ogr.wkbLineString, [('name', 's'), ('ref', 's'), ('class', 's')])
for i, c in enumerate(['motorway', 'trunk', 'primary', 'secondary', 'tertiary', 'unclassified']):
    put(rd, wavy(380000, 5765000 + i * 12000, 480000, 5770000 + i * 12000, 800), name=f'{c} road', ref=f'B{i}', **{'class': c})

rl = mk('rail', ogr.wkbLineString, [('name', 's'), ('class', 's')])
put(rl, 'LINESTRING(380000 5826000, 480000 5812000)', name='rail', **{'class': 'rail'})

pt = mk('paths', ogr.wkbLineString, [('name', 's'), ('class', 's')])
put(pt, 'LINESTRING(405000 5790000, 415000 5810000)', name='track', **{'class': 'track'})
put(pt, 'LINESTRING(408000 5790000, 418000 5810000)', name='path', **{'class': 'path'})

# 1.3.0 (6.6): building footprints round the test village, 10 x 12 m, drawn in bands B1 and B2 only
bd = mk('buildings', ogr.wkbPolygon, [('class', 's')])
for _i in range(60):
    _x = 430000 + ((_i % 10) - 5) * 95 + 30 * ((_i * 7) % 5)
    _y = 5780000 + ((_i // 10) - 3) * 80 + 20 * ((_i * 3) % 4)
    put(bd, f'POLYGON(({_x} {_y}, {_x + 12} {_y}, {_x + 12} {_y + 10}, {_x} {_y + 10}, {_x} {_y}))', **{'class': 'building'})

pl = mk('places', ogr.wkbPoint, [('name', 's'), ('place', 's')])
for x, y, n, p in [(412000, 5806000, 'Müllrose', 'town'), (465000, 5800000, 'Frankfurt (Oder)', 'city'),
                   (430000, 5780000, 'Test Village', 'village'), (395000, 5820000, 'Їжак-Хутір', 'hamlet')]:
    put(pl, f'POINT({x} {y})', name=n, place=p)

hx = mk('obs_hex', ogr.wkbPolygon, [('n_obs', 'i'), ('n_species', 'i')])
r = 2000
for row in range(14):
    for col in range(16):
        cx = 392000 + col * r * 1.5
        cy = 5772000 + row * r * math.sqrt(3) + (col % 2) * r * math.sqrt(3) / 2
        pts = [f'{cx + r * math.cos(math.pi / 3 * k):.1f} {cy + r * math.sin(math.pi / 3 * k):.1f}' for k in range(7)]
        n = max(0, int(random.expovariate(1 / 8)) - 2)
        put(hx, 'POLYGON((' + ','.join(pts) + '))', n_obs=n, n_species=min(n, max(1, int(n * 0.6))) if n else 0)

se = mk('sensors_latest', ogr.wkbPoint, [('station_id', 's'), ('station_type', 's'), ('symbol', 's'),
                                         ('variable', 's'), ('value', 'r'), ('unit', 's'), ('observed_at', 's'),
                                         ('value_class', 'i'), ('stale', 'i')])
for i, (st, sy) in enumerate([('water', 'circle'), ('air', 'square'), ('soil', 'triangle'), ('weather', 'diamond')] * 2):
    put(se, f'POINT({400000 + i * 9000} {5830000 - (i % 3) * 3000})', station_id=f'S{i}', station_type=st, symbol=sy,
        variable='test', value=float(i), unit='u', observed_at='2026-12-09T08:00:00Z', value_class=1 + i % 5,
        stale=1 if i == 7 else 0)

ro = mk('routes', ogr.wkbLineString, [('name', 's'), ('kind', 's')])
put(ro, wavy(400000, 5795000, 440000, 5815000, 1200), name='Transect 1', kind='transect')

stn = mk('stations', ogr.wkbPoint, [('num', 's'), ('name', 's')])
for i in range(1, 6):
    put(stn, f'POINT({402000 + i * 6000} {5800000 + (i % 2) * 4000})', num=str(i), name=f'Station {i}')
ds = None

# rasters: RGBA relief tint and WorldCover-like classes
W, H, px = 1000, 800, 100.0
gt = (X0, px, 0, Y1, 0, -px)
yy, xx = np.mgrid[0:H, 0:W]
dem = 60 + 40 * np.sin(xx / 70.0) * np.cos(yy / 90.0) + 15 * np.sin(xx / 23.0 + yy / 31.0)
mem = gdal.GetDriverByName('MEM').Create('', W, H, 1, gdal.GDT_Float32)
mem.SetGeoTransform(gt)
mem.SetProjection(srs.ExportToWkt())
mem.GetRasterBand(1).WriteArray(dem)
hs = gdal.DEMProcessing(os.path.join(out, 'raster', 'hillshade.tif'), mem, 'hillshade', multiDirectional=True,
                        zFactor=3)
h = hs.GetRasterBand(1).ReadAsArray().astype(float)
hs = None
p2, med, p98 = np.percentile(h[h > 0], [2, 50, 98])
with open(os.path.join(out, 'raster', 'relief_tint.txt'), 'w') as f:
    f.write(f'nv 0 0 0 0\n0 11 37 69 128\n{p2:.0f} 11 37 69 128\n{med:.0f} 255 255 255 0\n{p98:.0f} 255 255 255 77\n255 255 255 255 77\n')
gdal.DEMProcessing(os.path.join(out, 'raster', 'relief_tint.tif'), os.path.join(out, 'raster', 'hillshade.tif'),
                   'color-relief', colorFilename=os.path.join(out, 'raster', 'relief_tint.txt'), addAlpha=True,
                   creationOptions=['COMPRESS=DEFLATE', 'TILED=YES'])
lc = np.choose(((xx // 120 + yy // 140) % 6), [10, 20, 30, 40, 50, 90]).astype(np.uint8)
d = gdal.GetDriverByName('GTiff').Create(os.path.join(out, 'raster', 'landcover.tif'), W, H, 1, gdal.GDT_Byte,
                                         ['COMPRESS=DEFLATE'])
d.SetGeoTransform(gt)
d.SetProjection(srs.ExportToWkt())
d.GetRasterBand(1).WriteArray(lc)
d = None
# contours (10 m, index every 50 m) and peaks from the same synthetic DEM
vds = ogr.Open(os.path.join(out, 'cartospec_example.gpkg'), update=1)
co = vds.CreateLayer('contours', srs, ogr.wkbLineString)
co.CreateField(ogr.FieldDefn('elev', ogr.OFTReal))
co.CreateField(ogr.FieldDefn('is_index', ogr.OFTInteger))
band = mem.GetRasterBand(1)
gdal.ContourGenerate(band, 10.0, 0.0, [], 0, 0, co, -1, 0)
co.ResetReading()
feat = co.GetNextFeature()
while feat is not None:
    feat.SetField('is_index', 1 if round(feat.GetField('elev')) % 50 == 0 else 0)
    co.SetFeature(feat)
    feat = co.GetNextFeature()
n_contours = co.GetFeatureCount()
pk = vds.CreateLayer('peaks', srs, ogr.wkbPoint)
for fname, ftype in (('name', ogr.OFTString), ('ele', ogr.OFTInteger)):
    pk.CreateField(ogr.FieldDefn(fname, ftype))
for name, (col_, row_) in (('Говерла (test)', (int(70 * math.pi / 2), int(90 * 2 * math.pi))),
                           ('Test Hill', (int(70 * 5 * math.pi / 2), int(90 * 2 * math.pi))),
                           ('Ærø Høj (test)', (int(70 * 9 * math.pi / 2), int(90 * 6 * math.pi) % H))):
    row_, col_ = min(row_, H - 1), min(col_, W - 1)
    ele = int(round(float(dem[row_, col_])))
    feat = ogr.Feature(pk.GetLayerDefn())
    feat.SetField('name', name)
    feat.SetField('ele', ele)
    geom = ogr.CreateGeometryFromWkt(f'POINT({X0 + (col_ + 0.5) * px} {Y1 - (row_ + 0.5) * px})')
    feat.SetGeometry(geom)
    pk.CreateFeature(feat)
    feat = None
band = None
co = pk = None
vds = None
mem = None
print('contours:', n_contours, '| peaks: 3')
print('p2/median/p98 of hillshade:', round(p2), round(med), round(p98))
