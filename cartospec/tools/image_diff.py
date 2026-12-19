#!/usr/bin/env python3
"""Compare two renders of the same extent and size (e.g. MapServer map2img vs QGIS export, labels off).

Usage: python3 -I image_diff.py reference.png candidate.png [--paper '#F7F3E7'] [--heatmap diff.png]
Prints mean and 95th-percentile CIEDE2000 and exits 1 when mean > 3.0 or p95 > 10.0 (CARTOGRAPHIC_SPEC 13.4).
Needs: pip install --break-system-packages numpy pillow colour-science
"""
import argparse
import sys

import numpy as np
from PIL import Image
import colour


def load(path, paper):
    im = Image.open(path).convert('RGBA')
    a = np.asarray(im, dtype=float) / 255.0
    rgb, alpha = a[..., :3], a[..., 3:4]
    return rgb * alpha + paper * (1 - alpha)          # composite on the paper colour


def main():
    p = argparse.ArgumentParser()
    p.add_argument('reference')
    p.add_argument('candidate')
    p.add_argument('--paper', default='#F7F3E7')
    p.add_argument('--heatmap')
    p.add_argument('--max-mean', type=float, default=3.0)
    p.add_argument('--max-p95', type=float, default=10.0)
    a = p.parse_args()
    paper = np.array([int(a.paper[i:i + 2], 16) for i in (1, 3, 5)]) / 255.0
    r, c = load(a.reference, paper), load(a.candidate, paper)
    if r.shape != c.shape:
        sys.exit(f'size differs: {r.shape[1]}x{r.shape[0]} vs {c.shape[1]}x{c.shape[0]}')
    lab = lambda x: colour.XYZ_to_Lab(colour.sRGB_to_XYZ(x))
    de = colour.delta_E(lab(r), lab(c), method='CIE 2000')
    mean, p95, mx = float(de.mean()), float(np.percentile(de, 95)), float(de.max())
    print(f'CIEDE2000 mean {mean:.2f}  p95 {p95:.2f}  max {mx:.2f}  (limits: mean <= {a.max_mean}, p95 <= {a.max_p95})')
    if a.heatmap:
        h = np.clip(de / 20.0, 0, 1)
        Image.fromarray((np.dstack([h, 1 - h, 1 - h]) * 255).astype(np.uint8)).save(a.heatmap)
    ok = mean <= a.max_mean and p95 <= a.max_p95
    print('PASS' if ok else 'FAIL')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
