# CARTOGRAPHIC_SPEC.md

**Cartographic specification for QGIS · MapServer · Mapbender**
Map work of Michel Garand and UBEC (Ubuntu Bioregional Economic Commons), own projects (e.g. Erdpuls Müllrose, Kosiv–Verkhovyna) and client work (e.g. Adelaide).

| | |
|---|---|
| Version | **2.0.0** |
| Date | 2026-12-09 |
| Status | Binding for every map project that names this version in its README |
| Owner | Michel Garand |
| Stack checked | QGIS 3.44.16 LTR (scripts must also run in 4.4), MapServer 8.6.6 (current release; reference Mapfile also rendered in 8.0.1), Mapbender 5.0.2, GDAL 3.10 |
| Machine copy | Appendix B (`tokens.json`). Tables in sections 4–6 and Appendix C are generated from it by `cartospec/gen_tables.py` and `cartospec/gen_mapfile.py` |

## Change log

| Version | Date | Change |
|---|---|---|
| 2.0.0 | 2026-12-25 | From the ecovillage site sheets (Verkhovyna, runs on real data on 2026-12-24 and 2026-12-25). **MAJOR, because three rules change what an existing map shows when its project moves to this version:** (1) a watercourse inside a mapped water area is drawn as a name only: `water_lines` classes `river_area`, `canal_area`, `stream_area`, lines cut in data preparation (6.1); (2) on a map with vector water the land-cover raster's water cells take the class of their neighbours (6.2); (3) names along watercourses repeat every 120 mm on printed products (`P-SHEET`, `P-FIG`); 40 mm stays for screen products, `P-WEBIMG` and the Mapfile (5.2; `styles.json` carries `repeat_print_mm`, `spec_to_qgis.py --product print`). Additions: layer `buildings` (6.6, 6.0.3, 6.0.4; fill `n5`, bands B1–B2) and a minimum building area in 3.4. The reference Mapfile changes by additions only, and data without the new layer or classes draws as before. Mapbender slugs of applications generated under this version end in `_v2` (8.5). These changes were merged as 1.3.0 (pull request #7) and renumbered the same day, before any project had pinned 1.3.0; there is no released 1.3.0. |
| 1.2.0 | 2026-12-19 | QGIS styles from the same data as the Mapfile: `gen_mapfile.py` builds the layers as data and writes `out/styles.json` beside the Mapfile; `tools/spec_to_qgis.py` builds the QGIS styles (`.qml`), a project and a render from it (recovered from the Kosiv projects; QGIS 3.44 and 4.4). Reference Mapfile: layers `contours` and `peaks` (values of section 7 and 5.2), and `COMPOSITE OPACITY 100` on the relief (without it MapServer blended the RGBA tint 26 of 255 levels too dark over land cover; measured). 13.4 step 5 passes on the test data (mean ΔE₀₀ 1.38, p95 8.71, QGIS 3.44 and 4.4). Sizes in mu written in the prose converted to 192 (missed in 1.1.0). |
| 1.1.0 | 2026-12-19 | MapServer `DEFRESOLUTION` 144 → 192 (decision of 2026-12-19). Measured (Appendix F): at 144, label `SIZE` = pt × 2 drew every label about 35 % too large, and `OUTLINEWIDTH` = halo mm × 5.67 drew halos of about 0.1 mm. Widths and symbol sizes: mu = mm × 7.5591. Label `SIZE` = pt × 2 (now right). `OUTLINEWIDTH` per role and font from `halo_calibration.json` (`tools/calibrate_halo.py`), because no formula holds. Mapfiles of 1.0.0 must be regenerated. |
| 1.0.0 | 2026-12-09 | First binding version, derived from a review of the Kosiv–Verkhovyna map (Stage 4, 2026-12-09) and the Adelaide brand map (2026-12-09). Corrections to both are listed in Appendix A. |

**Units used in this document**

| Unit | Meaning | Conversion |
|---|---|---|
| mm | millimetres on the printed sheet (QGIS symbol unit "Millimeters") | — |
| pt | typographic point (QGIS text unit "Points") | 1 pt = 0.3528 mm |
| mu | MapServer size unit at `DEFRESOLUTION 192` | 1 mu = 1/192 in = 0.375 pt = 0.1323 mm; widths and symbol sizes: mu = mm × 7.5591; label `SIZE` = pt × 2 and `OUTLINEWIDTH` per role are measured values, not unit conversions (Appendix F) |
| px | screen pixel at 96 dpi (CSS, web images) | 1 px = 0.2646 mm; px = pt × 1.3333 |

`[TBD: needs X]` marks a value that depends on information or files not yet supplied. Agents must not fill a `[TBD]` themselves (section 13).

---

## 0. How to use this specification

**This document overrides improvised choices.** A colour, font, size, scale, expression or layout rule that is defined here is used as written. A project may only (a) choose among the options this document offers (theme, font set, ramp, product type, scale band), (b) fill `[TBD]` values, and (c) record a deviation in its README under "Deviations from CARTOGRAPHIC_SPEC", with the reason and the approving pull request.

**Three readers, one document:**

- **Cartographer in QGIS:** work from the tables. Every QGIS value is given in mm or pt with the menu path where it is set. Styles are saved as `.qml` and layouts as `.qpt` (section 9) so the next map starts from them.
- **AI agent generating configs:** read section 13 first. The machine copy of all colour tokens is Appendix B; the reference Mapfile is Appendix C. Never invent a value that is not in this document; never fill a `[TBD]`.
- **Reviewer:** run the release checklist (section 12) on the exported files, not on the screen view.

**Where it lives and how it changes:**

- Repository: the spec, its generators (`tokens.py`, `gen_tables.py`, `gen_mapfile.py`) and `tools/` live in the folder `cartospec/` of github.com/ubeccommon/ubec_qgis, next to the UBEC frames (local clone: `~/projects/ubec_qgis/cartospec/`).
- Changes only by pull request. The PR edits `tokens.py` or the generators first, regenerates the tables, and updates this file and its change log in the same commit.
- Version numbers follow semantic versioning: **MAJOR** when an existing map would render differently (a colour value, a size, a rule), **MINOR** for additions (a new data type, ramp or product), **PATCH** for wording and corrections that change no rendered value.
- Every map project pins the version in its README (`cartospec: 1.0.0`). Upgrading a project to a new MAJOR version is a separate, reviewed change.

---

## 1. Purpose and scope

**Governed products**

| Code | Product | Typical size / format |
|---|---|---|
| `P-SHEET` | Printed map sheet, poster | A4–A3 at type scale 1.0; A2, A1, A0 with the type scale of 3.3 |
| `P-FIG` | Report or article figure | 160 mm (A4 text width) or 80 mm (one column) wide; PDF or PNG |
| `P-WEBIMG` | Static web image | e.g. 2880 × 1200 px (Adelaide); PNG or WebP |
| `P-WMS` | Map service | MapServer 8 (or QGIS Server, section 8.1) WMS / WMTS / OGC API Features |
| `P-WEBMAP` | Interactive web map | Mapbender 5 application on `P-WMS` |
| `P-GEO` | Georeferenced output | GeoTIFF (COG) or geospatial PDF |

**Out of scope:** analysis methods and data collection protocols; 3D scenes; vector-tile styling (MapLibre styles, a future MINOR version); slide and report typesetting beyond the map figure itself; a client's corporate design outside the map (the client's colours enter only through theme T1, section 4).

**Design thesis:** *The data speaks and the base listens: one saturated subject on a quiet, conventional ground, equally honest on paper and on screen.*

---

## 2. Cartographic principles

| # | Principle | Rationale (one sentence) | Manifestation rule | Violation example |
|---|---|---|---|---|
| 2.1 | **Visual hierarchy** | The reader should find the subject in under two seconds and the context only when looking for it. | Every map names four levels in its README: hero (one layer or layer group), supporting, context, left out. Only the hero uses a ramp from 4.5 or an accent; context layers use theme washes and neutrals. | Roads in saturated red and orange on a biodiversity map, competing with the species hexagons. |
| 2.2 | **Figure–ground** | A quiet base lets the subject advance without heavier symbols. | Base fills are the theme's light washes (section 4.2). The relief tint adds at most 35 % shadow (section 7.2). Base linework is ≤ 0.45 mm except roads at B4 and smaller scales. Hero fills are opaque; thin linework (water lines, boundaries, roads) is drawn above the hero (layer order 6.0.3). | Land-cover washes at full chroma so that hexagon colours cannot be told from vegetation. |
| 2.3 | **Contrast and legibility** | Text that cannot be read at arm's length or on a phone is decoration. | Text colour vs. the paper or halo behind it ≥ 4.5 : 1 (WCAG 2.1 AA), checked in the contrast table of 4.4. Minimum text size 5.5 pt on paper, 11 px on screen. A halo (buffer) is added only where a label crosses features, never as a habit on empty paper. | Credits set at 4.4 pt (Adelaide, Appendix A); water names at 3.69 : 1 (Kosiv, Appendix A). |
| 2.4 | **Colour semantics and restraint** | Conventions save the legend for the subject. | Water is blue with italic names, vegetation green, built-up warm grey, boundaries dashed neutrals. One accent colour per map, for one element (title rule or locator mark). Categorical maps ≤ 7 classes. No rainbow or spectral ramps; no red–green opposition. | A rainbow ramp for species richness; a second accent colour used for a north arrow. |
| 2.5 | **Data-ink economy** | Every mark costs attention. | No 3D, bevels or drop shadows on map symbols. Grid lines `n2` ≤ 0.1 mm. Legend shows the hero only (conventional layers explain themselves). No frame inside a frame. North arrow only where north is not up or the map is used outdoors. | A legend listing roads, rivers and woods on a thematic map; a decorative compass rose on a web figure. |
| 2.6 | **Honest representation** | A map must not claim more than its data supports. | Citizen-science records: title "species recorded", never "species present"; an observation-effort inset; cells under the minimum record count hatched, not coloured (6.7). Choropleths show rates or densities, never raw counts (6.10). Class breaks and their method are stated in the legend or note. Data date and source on every product. Uncertainty is shown where it is known (6.9). No more decimals than the measurement supports. | Colouring a hexagon with 2 records like one with 200; a choropleth of counts per district of different size. |
| 2.7 | **Accessibility** | About 1 in 12 men and 1 in 200 women have a colour-vision deficiency, and many readers use phones in daylight. | Only ramps that pass the check in 4.6. Categorical classes beyond 5, and any status or alert, are also told apart by shape, pattern or a label. Web images carry alt text; web applications set the page language. | Sensor status shown only as green / red dots. |
| 2.8 | **Portability (lockstep)** | A map published in two tools that looks different in each is two maps. | Every layer is either tier P (portable, renders the same in QGIS and MapServer) or tier Q (QGIS-only effects) with a tier-P fallback style named `<layer>__web` (6.0.1). The same token, size and expression appear in all three tools (tables in 4, 5 and 6). | A geometry-generator hexagon style published to MapServer without a fallback. |
| 2.9 | **Sensitivity and privacy** | A web map is a download service, whatever its look. | Raw occurrence points of species and personal locations are never served. Only aggregated layers go to `P-WMS` and `P-WEBMAP`, with `GetFeatureInfo` limited to the aggregate fields (6.7, 10.4). | Serving `species_list` per 500 m hexagon through WMS GetFeatureInfo. |

---

## 3. Projections, extents, scales

### 3.1 Coordinate reference systems

| Use | Rule | Examples |
|---|---|---|
| **Storage** (GeoPackage, PostGIS, rasters) | Projected, metric, conformal CRS of the area. Inside one UTM zone: the national ETRS89/UTM CRS in Europe, otherwise WGS 84 / UTM or the national grid. Areas wider than one zone (> 6° E–W): a Lambert conformal conic made for the map, stored as a PROJ string in the project and in the Mapfile. | Brandenburg: EPSG:25833 (ETRS89 / UTM 33N). Kosiv–Verkhovyna: EPSG:32635 (WGS 84 / UTM 35N). Adelaide: GDA2020 LCC, standard parallels 34.3° S and 35.6° S, centre 138.75° E / 34.95° S. |
| **Display / export (print)** | Same as storage. North arrow set to true north. | as above |
| **Web display** (`P-WMS`, `P-WEBMAP`) | EPSG:3857 plus the storage CRS when it has an EPSG code (Mapbender can only offer EPSG codes). For a custom LCC, offer the nearest EPSG grid instead (Adelaide: EPSG:7854, GDA2020 / MGA zone 54). | `wms_srs "EPSG:25833 EPSG:3857 EPSG:4326"` |
| **Data exchange** (GeoJSON, OGC API Features output) | EPSG:4326, coordinates rounded to 6 decimals (≈ 0.1 m). | — |
| **Locator inset** | Natural Earth 1:10 m, point-of-view file of the country mapped (`ne_10m_admin_0_countries_<iso3>`), so the borders shown are those recognised internationally; never the default de-facto file for disputed areas. | `ne_10m_admin_0_countries_ukr`, `…_deu` |

**Menu path:** Project ▸ Properties ▸ CRS. Set the project CRS before adding layers; reproject data into the storage CRS with Processing ▸ Toolbox ▸ Vector general ▸ Reproject layer (`native:reprojectlayer`), never "on the fly" for a delivered project.

### 3.2 Scale ladder and scale bands

All maps, layer visibility ranges, Mapbender zoom levels and tile grids use one ladder:

**1:1 000 · 1:2 500 · 1:5 000 · 1:10 000 · 1:25 000 · 1:50 000 · 1:100 000 · 1:250 000 · 1:500 000 · 1:1 000 000 · 1:2 500 000 · 1:5 000 000**

Visibility thresholds sit at the **geometric midpoint** between two ladder steps (rounded to two significant figures). A browser, MapServer and a tile grid may compute the same view's scale 5–10 % apart (96 dpi vs. the OGC 0.28 mm pixel); a threshold at the midpoint never flips because of that.

| Band | Reference scales | Shown when the scale denominator is | QGIS: Layer Properties ▸ Rendering ▸ Scale dependent visibility | MapServer |
|---|---|---|---|---|
| **B1** detail | 1:1 000 – 1:5 000 | < 7 000 | Minimum (exclusive) 1:7 000, Maximum (inclusive) none | `MAXSCALEDENOM 7000` |
| **B2** large | 1:10 000 – 1:25 000 | 7 000 – 35 000 | Minimum 1:35 000, Maximum 1:7 000 | `MINSCALEDENOM 7000` `MAXSCALEDENOM 35000` |
| **B3** medium | 1:50 000 – 1:100 000 | 35 000 – 160 000 | Minimum 1:160 000, Maximum 1:35 000 | `MINSCALEDENOM 35000` `MAXSCALEDENOM 160000` |
| **B4** small | 1:250 000 – 1:1 000 000 | 160 000 – 1 600 000 | Minimum 1:1 600 000, Maximum 1:160 000 | `MINSCALEDENOM 160000` `MAXSCALEDENOM 1600000` |
| **B5** overview | 1:2 500 000 and smaller | > 1 600 000 | Minimum none, Maximum 1:1 600 000 | `MINSCALEDENOM 1600000` |

Other midpoints, for class-level thresholds: 1 600 (1:1 000 / 1:2 500), 3 500, 70 000 (1:50 000 / 1:100 000), 350 000, 700 000 (1:500 000 / 1:1 000 000), 3 500 000.

Print maps use a **round scale from the ladder**. Comparable frames on one sheet share one scale and one scale bar. A print layout states the scale in words with its sheet size ("Scale 1:50 000 at A3").

### 3.3 Products, extents and reference scales

There are **no standard extents**: every project defines its own. The rules for defining them are fixed:

- Each output has a frame polygon in the project GeoPackage, named `frame_<product>` (e.g. `frame_a3_kosiv`, `frame_web`), and a spatial bookmark of the same name at the print scale (View ▸ Panels ▸ Spatial Bookmark Manager).
- Data is clipped to the frame buffered by 1 km or 5 mm at map scale, whichever is larger (Processing ▸ Vector geometry ▸ Buffer, then Vector overlay ▸ Clip).
- The map is judged at the print scale from its bookmark, never zoomed out.

| Product | Page / pixels | Reference scale rule | Type scale |
|---|---|---|---|
| `P-SHEET` A4–A3 | 297 × 210 / 420 × 297 mm | round ladder scale at which the subject fills the frame | 1.0 |
| `P-SHEET` A2 | 594 × 420 mm | same or one ladder step larger | 1.4 |
| `P-SHEET` A1 | 841 × 594 mm | same or one ladder step larger | 2.0 |
| `P-SHEET` A0 | 1189 × 841 mm | its own layout, never an enlarged A3 (enlarging scales every line and letter by 2.83) | 2.8 |
| `P-FIG` | 160 × ≤ 200 mm or 80 × ≤ 120 mm | ladder scale; if none fits, state "not to scale" and omit the scale bar | 1.0 (minimum sizes still apply at the printed width) |
| `P-WEBIMG` | width_px × height_px | layout width mm = width_px ÷ dpi × 25.4 (Adelaide: 2880 px at 190.5 dpi = 384 mm) | 1.0 at the layout's dpi |
| `P-WEBMAP` | screen | ladder (3.2); start extent = `frame_web` | px sizes from 5.2 |

**Type scale** multiplies every text size and every symbol size of the layout (not the map scale). Minimum sizes in this document refer to type scale 1.0.

### 3.4 Generalisation per scale band

Thresholds are set **on paper** and converted to ground units for each map: ground area (m²) = paper area (mm²) × 10⁻⁶ × S², ground length (m) = paper length (mm) × 10⁻³ × S, where S is the scale denominator.

| Rule | Paper threshold | At 1:25 000 | At 1:50 000 | At 1:100 000 | At 1:600 000 | Source of the value |
|---|---|---|---|---|---|---|
| Minimum lake / river-surface area | 0.35 mm² | 219 m² | 875 m² | 0.35 ha | 0.126 km² | Adelaide used 0.12 km² at 1:600 000 |
| Minimum building area (6.6) | 0.35 mm² | 219 m² | — | — | — | Ecovillage site sheets 2026-12-24: 35 m² at 1:10 000 |
| Minimum island area | 2 mm² | 1 250 m² | 0.5 ha | 2 ha | 0.72 km² | new; brand/overview products may raise it (Adelaide: 15 km²) |
| Minimum land-cover patch (sieve) | 16 mm² | 1 ha | 4 ha | 16 ha | 5.76 km² | Kosiv decision 2026-12-09: 4 ha at 1:50 000 |
| Line simplification tolerance | 0.2 mm | 5 m | 10 m | 20 m | 120 m | Kosiv habitat: 10 m at 1:50 000 |
| Smoothing after simplification | `native:smoothgeometry`, 3 iterations, offset 0.25 | — | — | — | — | Kosiv |
| Raster cell size for display rasters | 0.2–0.4 mm, never finer than the source | 5–10 m | 10–20 m | 20–40 m | 120–240 m | Kosiv DEM 20 m at 1:50 000; Adelaide 100 m relief at 1:600 000 (0.17 mm, accepted) |

| Feature class | B1 | B2 | B3 | B4 | B5 |
|---|---|---|---|---|---|
| Buildings (footprints) | yes | only if the story needs them | no | no | no |
| Paths, tracks | yes | yes | no | no | no |
| Unnamed streams | yes | yes | no | no | no |
| Named streams | yes | yes | yes | no | no |
| Rivers, canals | yes | yes | yes | yes | major only |
| Roads | all | to unclassified | to tertiary | motorway–secondary | motorway, trunk |
| Railways | yes | yes | yes | main lines | no |
| Places | all | all | to hamlet | city, town, (village) | city |
| Contours | yes (7.3) | yes | yes | no | no |
| Power lines, POIs | only if the story needs them | no | no | no | no |
