# cartospec — CARTOGRAPHIC_SPEC.md and its generators

`CARTOGRAPHIC_SPEC.md` is the binding style rulebook for QGIS, MapServer and Mapbender work (version in its header).
Its colour tables, typography table, symbol tables and reference Mapfile are **generated** from the files below; edit
those, never the generated parts of the spec by hand.

| File | Role |
|---|---|
| `tokens.py` | every colour token, the T1 derivation rule, ramps; colour maths (contrast, CVD simulation, OKLab resampling) |
| `gen_tables.py` | writes `tables.md` (palette, ramps, CVD and contrast checks) and `tokens.json` (Appendix B) |
| `gen_mapfile.py` | typography roles, symbol data; builds the layers as data and writes `out/` from it: reference Mapfile, `styles.json` (the same values for QGIS), `fontset.txt`, `symbols.sym`, GetFeatureInfo templates, typography and symbol tables |
| `src/part1.md` … `part4.md` | the prose of the spec, with `<<…>>` placeholders |
| `assemble.py` | builds `CARTOGRAPHIC_SPEC.md`; fails on any unresolved placeholder |
| `halo_calibration.json` | measured `OUTLINEWIDTH` per label role and font, and label `SIZE` per pt (Appendix F); read by `gen_mapfile.py` |
| `tools/calibrate_halo.py` | measures them with `map2img`; run after any change of a role's font, size or halo, or of the MapServer version |
| `tools/spec_to_qgis.py` | QGIS's Python (3.44 and 4.4): QGIS styles (`.qml`), a project and a render from `out/styles.json`, so QGIS and MapServer draw the same map (2.8, 13.4 step 5) |
| `tools/token_audit.py` | fails when a `.map`, `.qml`, `.qgs`/`.qgz`, `.sld` or `.css` uses a colour that is not a token |
| `tools/image_diff.py` | CIEDE2000 diff of two renders (MapServer vs QGIS), pass/fail limits from section 13.4 |
| `test/make_test_data.py` | synthetic GeoPackage and rasters for rendering the reference Mapfile (not real geography) |

## Regenerate after a change (one command)

After a change of a label role's font, size or halo, or a new MapServer version, measure first (needs `map2img`, `python3-fonttools`, `python3-numpy`, `python3-pil` and the fonts of 5.1): `cd ~/projects/ubec_qgis/cartospec && python3 -I tools/calibrate_halo.py --fonts ~/.local/share/fonts/cartospec`. It ends with `RESULT: all within 0.1 mm and 5 %` or stops.

```bash
cd ~/projects/ubec_qgis/cartospec && python3 -m pip install --user --break-system-packages -q colour-science mappyfile && python3 -I gen_tables.py && python3 -I gen_mapfile.py && python3 -I assemble.py && python3 -I tools/token_audit.py tokens.json out/cartospec_example.map && git diff --stat
```

`gen_tables.py` prints `ok`/`FAIL` for every ramp; a `FAIL` blocks the change. Then bump the version and the change
log in `src/part1.md`, run `assemble.py` again and open a pull request.

## Render the reference Mapfile on test data (needs `mapserver-bin`, `gdal-bin`, `python3-gdal`)

```bash
cd test && python3 make_test_data.py data && cp ../out/cartospec_example.map ../out/symbols.sym . && cp -r ../out/templates . && sed 's#/usr/local/share/fonts/cartospec#'"$HOME"'/.local/share/fonts/cartospec#' ../out/fontset.txt > fontset.txt && sed -i 's#SHAPEPATH "../data"#SHAPEPATH "data"#' cartospec_example.map && map2img -m cartospec_example.map -o test_1-100000.png -s 1600 1131 -e 400000 5780000 442333 5809921 && xdg-open test_1-100000.png
```

The fonts of section 5.1 must be installed first (install command in the spec).

Then the same extent from QGIS and the comparison of 13.4 step 5 (labels off; run `spec_to_qgis.py` with QGIS's Python):

```bash
python3 ../tools/spec_to_qgis.py ../out/styles.json --gpkg data/cartospec_example.gpkg --rasters data/raster --qml-dir qml --project test.qgs --render test_qgis.png --extent 400000 5780000 442333 5809921 --size 1600 1131 --no-labels && python3 -I ../tools/image_diff.py test_ms_nolabels.png test_qgis.png --heatmap diff.png
```

`test_ms_nolabels.png` is the MapServer render of a copy of the Mapfile without its `LABEL` blocks. Result on the test data (1.3.0, MapServer 8.6.7, QGIS 3.44.14 and 4.4.0): mean ΔE₀₀ 1.38, p95 8.72, PASS; at 1:10 000 round the test village, where the buildings of 6.6 are drawn (`--extent 427883 5778504 432117 5781496`): mean 0.87, p95 4.49, PASS. For a printed product add `--product print` (names along watercourses every 120 mm instead of 40 mm, 5.2). The test data holds 60 building footprints and a river reach with a mapped surface, whose line has the class `river_area` (6.1).

## Key decisions of v1.0.0 (details in the spec)

- Three themes: **T1 brand duotone** (all colours derived from two brand colours by the Adelaide `palette()` rule; default `#0B2545` / `#8EC5E8`), **T2 conventional** (Adelaide colour theme), **T3 field journal** (Kosiv). One theme per map.
- Shared ramps, colour-blind checked (Machado 2009, CIEDE2000): `seq_ember` (Kosiv), `seq_brand` (rebuilt with even lightness steps), `seq_green`, `div_coolwarm`, `cat_okabe_ito`; effort in neutral greys.
- Fonts: Workhorse = Source Sans 3 + Source Serif 4 (default), Field journal = Alegreya + Alegreya Sans; static OTF from the foundries' repositories; no Google fonts.
- One scale ladder (1:1 000 … 1:5 000 000), five bands, visibility thresholds at geometric midpoints; generalisation set in mm on paper.
- Relief = tint baked into an RGBA COG (shadow ≤ 35 %, light ≤ 25 %), same file in QGIS and MapServer.
- MapServer `RESOLUTION 96`, `DEFRESOLUTION 192` (since 1.1.0): widths and symbol sizes in mu (mm × 7.5591), label `SIZE` = pt × 2, `OUTLINEWIDTH` per label role measured by `tools/calibrate_halo.py` into `halo_calibration.json` (Appendix F); road casings as a separate layer in a group; GetFeatureInfo only on aggregates, with templates.
- Tier P (portable) vs tier Q (QGIS-only) styles; every tier-Q layer has a `__web` fallback before publication.
- Corrections to current projects: Adelaide Open Sans → Source Sans 3, credits 4.4 → 5.5 pt; Kosiv water names `#4F7F8C` → `#40707D` (contrast); Kosiv Multiply relief → baked tint.
