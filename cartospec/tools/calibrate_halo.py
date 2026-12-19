"""calibrate_halo.py 1.1.0 - measure what MapServer draws for label SIZE and OUTLINEWIDTH, write halo_calibration.json

The spec's halos are given in mm (QGIS buffer: distance from the glyph outline). MapServer's OUTLINEWIDTH is a stroke
centred on the glyph outline, and part of it is hidden under the glyph; how much depends on the text size (measured
2026-12-19, MapServer 8.6.7: about 0.4 px at SIZE 18, nearly 2 px at SIZE 48 at 96 dpi). So no single formula maps
mm to OUTLINEWIDTH: this tool measures, per label role and font, the OUTLINEWIDTH whose halo is nearest the role's
halo in mm, and checks that label SIZE = pt x 2 gives the role's size at DEFRESOLUTION 192 (Appendix F).

Method: map2img renders "I      I      I      I" in the role's font at SIZE = pt x 2, black text, red outline,
RESOLUTION 96, DEFRESOLUTION 192, on white. On the row through the middle of the stems the red coverage
(R - G) / 255 is summed and divided by 8 (4 stems, 2 edges): the halo radius in px at 96 dpi. Text size: the cap
height of "H" at SIZE = 2 x 36 against the font's OS/2 cap height.

Needs: map2img (MapServer 8), python3 with numpy, Pillow and fontTools, the fonts of spec 5.1 in --fonts.
Run:   cd cartospec && python3 -I tools/calibrate_halo.py --fonts ~/.local/share/fonts/cartospec
Writes halo_calibration.json beside gen_mapfile.py, which reads it; commit both.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np
from PIL import Image
from fontTools.ttLib import TTFont

VERSION = '1.1.0'
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
os.chdir(HERE)
DEFRES, RES = 192, 96
PX_PER_MM, PX_PER_PT = RES / 25.4, RES / 72


def load_roles():
    """ROLES, FONTS and FIELD from gen_mapfile.py without importing tokens (no colour-science needed here)."""
    src = open('gen_mapfile.py', encoding='utf-8').read()
    ns = {}
    for name in ('FONTS', 'FIELD', 'ROLES'):
        start = src.index(f'\n{name} = ') + 1
        depth, i = 0, src.index('{', start)
        for j in range(i, len(src)):
            depth += {'{': 1, '}': -1}.get(src[j], 0)
            if depth == 0:
                break
        exec(src[start:j + 1], ns)
    return ns['FONTS'], ns['FIELD'], ns['ROLES']


class Renderer:
    def __init__(self, map2img, fontdir):
        self.map2img, self.fontdir = map2img, fontdir
        self.tmp = tempfile.mkdtemp(prefix='calhalo_')
        self.env = dict(os.environ)

    def render(self, font_file, text, size, outline=None, w=900, h=300):
        fs = os.path.join(self.tmp, 'fonts.txt')
        open(fs, 'w').write(f'f {os.path.join(self.fontdir, font_file)}\n')
        out = f' OUTLINECOLOR 255 0 0 OUTLINEWIDTH {outline}' if outline else ''
        mp = os.path.join(self.tmp, 't.map')
        open(mp, 'w').write(f'''MAP
  SIZE {w} {h}
  EXTENT 0 0 {w} {h}
  UNITS METERS
  RESOLUTION {RES}
  DEFRESOLUTION {DEFRES}
  FONTSET "{fs}"
  IMAGECOLOR 255 255 255
  OUTPUTFORMAT NAME "png" DRIVER AGG/PNG IMAGEMODE RGB EXTENSION "png" MIMETYPE "image/png" END
  LAYER NAME "t" TYPE POINT STATUS DEFAULT
    FEATURE POINTS {w // 2} {h // 2} END TEXT "{text}" END
    CLASS LABEL FONT "f" SIZE {size} COLOR 0 0 0{out} POSITION CC FORCE TRUE END END
  END
END
''')
        png = os.path.join(self.tmp, 't.png')
        subprocess.run([self.map2img, '-m', mp, '-o', png], check=True, env=self.env, capture_output=True)
        return np.asarray(Image.open(png).convert('RGB')).astype(float)

    def halo_px(self, font_file, size, ow):
        a = self.render(font_file, 'I      I      I      I', size, ow)
        ink = a[:, :, 1] < 200
        ys = np.where(ink.any(axis=1))[0]
        y = int((ys.min() + ys.max()) / 2)
        return float(np.clip((a[y, :, 0] - a[y, :, 1]) / 255, 0, 1).sum() / 8)

    def size_per_pt(self, font_file, pt=36):
        a = self.render(font_file, 'H', pt * 2, w=400, h=400)
        ys = np.where((a.max(axis=2) < 128).any(axis=1))[0]
        f = TTFont(os.path.join(self.fontdir, font_file))
        cap_pt = (ys.max() - ys.min() + 1) / (PX_PER_PT * f['OS/2'].sCapHeight / f['head'].unitsPerEm)
        return pt * 2 / cap_pt


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--fonts', default=os.path.expanduser('~/.local/share/fonts/cartospec'))
    ap.add_argument('--map2img', default=shutil.which('map2img') or 'map2img')
    ap.add_argument('--max', type=int, default=80, help='largest OUTLINEWIDTH tried')
    a = ap.parse_args()
    print(f'calibrate_halo.py {VERSION}')
    ver = subprocess.run([a.map2img, '-v'], capture_output=True, text=True).stdout.split(' OUTPUT')[0].strip()
    print(ver)
    fonts, field, roles = load_roles()
    r = Renderer(a.map2img, a.fonts)
    result = {'tool': f'calibrate_halo.py {VERSION}', 'mapserver': ver, 'resolution': RES, 'defresolution': DEFRES,
              'size_per_pt': {}, 'roles': {}}
    for alias in sorted({al for al, *_ in roles.values()} | {field[al] for al, *_ in roles.values()}):
        result['size_per_pt'][alias] = round(r.size_per_pt(fonts[alias][2]), 3)
    worst = max(abs(v - 2) / 2 for v in result['size_per_pt'].values())
    print(f'label SIZE per pt (expected 2.0): ' + ', '.join(f'{k} {v}' for k, v in result['size_per_pt'].items()))
    ok = worst <= 0.05
    for role, (al, pt, _tr, _case, _c, _op, halo, *_rest) in roles.items():
        if not halo:
            continue
        target = halo * PX_PER_MM
        result['roles'][role] = {'pt': pt, 'halo_mm': halo}
        for alias in (al, field[al]):
            best = None
            for ow in range(1, a.max + 1):
                got = r.halo_px(fonts[alias][2], int(round(pt * 2)), ow)
                if best is None or abs(got - target) < abs(best[1] - target):
                    best = (ow, got)
                if got > target + 1.5:
                    break
            ow, got = best
            err = got / PX_PER_MM - halo
            result['roles'][role][alias] = {'outlinewidth': ow, 'halo_mm_drawn': round(got / PX_PER_MM, 3)}
            flag = 'ok' if abs(err) <= 0.1 else 'FAIL'
            ok &= flag == 'ok'
            print(f'{flag:4} {role:15} {pt:>4} pt  halo {halo} mm  {alias:13} OUTLINEWIDTH {ow:>3} -> '
                  f'{got / PX_PER_MM:.3f} mm ({err:+.3f})')
    with open('halo_calibration.json', 'w', encoding='utf-8') as fh:
        json.dump(result, fh, indent=1, ensure_ascii=False)
        fh.write('\n')
    shutil.rmtree(r.tmp, ignore_errors=True)
    print('halo_calibration.json written;', 'RESULT: all within 0.1 mm and 5 %' if ok else 'RESULT: FAIL (see above)')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
