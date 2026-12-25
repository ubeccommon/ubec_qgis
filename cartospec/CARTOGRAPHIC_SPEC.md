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

---

## 4. Color system

### 4.1 Themes

A map uses **exactly one theme** for its base and conventions, chosen in its README. Thematic ramps (4.4) are shared by all themes.

| Theme | Origin | Character | Use for |
|---|---|---|---|
| **T1 Brand duotone** | Adelaide brand map, two-colour theme (`--theme brand`) | Every colour is derived from two brand colours: a dark (`brand_dark`) and a light (`brand_light`), by the mixing rules below. Default inputs: `#0B2545` / `#8EC5E8` | client maps in the client's colours; covers, web hero images |
| **T2 Conventional** | Adelaide colour theme (`--theme colour`) plus topographic conventions | Warm paper, blue water, green vegetation, coloured roads | default for reference, education and citizen-science maps |
| **T3 Field journal** | Kosiv–Verkhovyna map | Warm cream paper, sepia ink, muted forest and meadow, terracotta accent | naturalist and field-guide maps, hand-drawn look (tier Q allowed for print) |

**T1 derivation rule** (from `palette()` in `build_brand_map_qgs.py`): `mix(a, b, t) = round(a + (b − a) × t)` per RGB channel. With inputs D = `brand_dark` and L = `brand_light`, W = `#FFFFFF`:
`paper = mix(L, W, 0.93)` · `sea = mix(L, W, 0.58)` · `shallow = mix(L, W, 0.85)` · `water_fill = mix(L, W, 0.30)` · `dry = mix(L, W, 0.78)` · `water_line = mix(L, D, 0.22)` · `water_text = mix(L, D, 0.50)` · `ink = D` · `ink_soft = mix(D, L, 0.42)`.
For a new client: compute these with `tokens.py`, then run the CVD check of 4.6 and the contrast table of 4.4 (`gen_tables.py`). **If `ink_soft` or `water_text` falls below 4.5 : 1 on `paper`, darken it along the OKLab lightness axis until it passes** and record the corrected value in the project README.

### 4.2 Semantic roles per theme

| Role | T1 | T2 | T3 | QGIS use |
|---|---|---|---|---|
| Paper / land | `paper` `#F7FBFD` | `paper` `#F7F3E7` | `paper` `#F3EAD3` | Layout page background; land polygon fill |
| Ink (text, neatline) | `#0B2545` | `#2B2824` | `#3E3128` | |
| Secondary ink | `#426889` | `#405064` | `#7A6250` | minor labels, credits, outlines |
| Sea | `#D0E7F5` | `#A7D2ED` | `#A8C3C1` | |
| Lakes, river surfaces | `#B0D6EF` | `#86BBDE` | `#A8C3C1` | |
| Water lines | `#71A2C4` | `#618FB1` | `#4F7F8C` | |
| Water names | `#4C7596` | `#426889` | `#40707D` (corrected, Appendix A) | italic serif |
| Forest / tree cover | — (no land cover in T1) | `#A3C293` | `#8C9A6B` | |
| Grassland / meadow | — | `#E2E7BF` | `#D6CF96` | |
| Built-up | — | `#DCCDC6` | `#DCDAD3` (`n2`) | |
| Wetland | — | `#A8D2C8` | `#A8C3C1` with hatch (6.1) | |
| Protected area line / fill | `#426889` dashed, fill 8 % | `#4E804B` dashed, fill 8 % | `#7A6250` dashed, fill 8 % | |
| Contours | `#426889` | `#86684D` | `#7A6250` | |
| Relief shadow (7.2) | `#0B2545` | `#2B2824` | `#3E3128` | |
| Roads | 4.3 T1 column | 4.3 T2 column | 4.3 T3 column | |
| Default hero ramp | `seq_brand` | `seq_ember` or `seq_green` | `seq_ember` | |
| Accent (one element) | `brand_dark` | `accent_terracotta` `#B5643C` | `accent` `#B5643C` | title rule, locator mark |

### 4.3 Road colours per theme

| Class | T1 (one colour family, width by class) | T2 fill / casing (Adelaide coloured roads) | T3 (ink, width by class) |
|---|---|---|---|
| motorway | `#0B2545`, casing `paper` | `#D8563F` / `#84291C` | `#3E3128` |
| trunk | `#0B2545`, casing `paper` | `#EB9440` / `#96551A` | `#3E3128` |
| primary | `mix(D, ink_soft, 0.35)` = `#1E3C5D` | `#F4D462` / `#9A8226` | `#3E3128` |
| secondary | `ink_soft` `#426889` | `#8A8072` (no casing) | `#3E3128` |
| tertiary | `ink_soft` | `paper` / `n4` `#8F8B82` | `#7A6250` |
| unclassified, local | `ink_soft` 70 % | `ink_soft` `#405064` | `#7A6250` |

Widths per band: 6.5.

### 4.4 Full palette and SLD / MapServer / CSS mapping

Generated from `tokens.py`. "RGB" is the exact Mapfile `COLOR` value; the SLD column is the SLD 1.0 `fill` (use `stroke` for lines); the CSS variable is defined in the Mapbender stylesheet (8.3).

#### T1 Brand duotone (from Adelaide, two-colour theme)

| Token | Hex (QGIS) | RGB (Mapfile `COLOR`) | SLD | CSS variable (Mapbender) | Use |
|---|---|---|---|---|---|
| `brand_dark` | `#0B2545` | `11 37 69` | `<CssParameter name="fill">#0B2545</CssParameter>` | `--cs-t1-brand-dark` | ink, title, top-class roads, relief shadow |
| `brand_light` | `#8EC5E8` | `142 197 232` | `<CssParameter name="fill">#8EC5E8</CssParameter>` | `--cs-t1-brand-light` | base of all derived tints |
| `paper` | `#F7FBFD` | `247 251 253` | `<CssParameter name="fill">#F7FBFD</CssParameter>` | `--cs-t1-paper` | land / page background |
| `sea` | `#D0E7F5` | `208 231 245` | `<CssParameter name="fill">#D0E7F5</CssParameter>` | `--cs-t1-sea` | sea and large lakes (> 50 mm² at map scale) |
| `shallow` | `#EEF6FC` | `238 246 252` | `<CssParameter name="fill">#EEF6FC</CssParameter>` | `--cs-t1-shallow` | coastal band, map background outside the subject area |
| `water_fill` | `#B0D6EF` | `176 214 239` | `<CssParameter name="fill">#B0D6EF</CssParameter>` | `--cs-t1-water-fill` | lakes, river surfaces |
| `dry` | `#E6F2FA` | `230 242 250` | `<CssParameter name="fill">#E6F2FA</CssParameter>` | `--cs-t1-dry` | salt pans, dry lakes, intermittent water |
| `water_line` | `#71A2C4` | `113 162 196` | `<CssParameter name="fill">#71A2C4</CssParameter>` | `--cs-t1-water-line` | rivers, streams, canals (lines) |
| `water_text` | `#4C7596` | `76 117 150` | `<CssParameter name="fill">#4C7596</CssParameter>` | `--cs-t1-water-text` | water names (italic) |
| `ink` | `#0B2545` | `11 37 69` | `<CssParameter name="fill">#0B2545</CssParameter>` | `--cs-t1-ink` | body text, labels, neatline (T1: also motorway and trunk) |
| `ink_soft` | `#426889` | `66 104 137` | `<CssParameter name="fill">#426889</CssParameter>` | `--cs-t1-ink-soft` | secondary text, minor labels, outlines, credits |
| `road_primary` | `#1E3C5D` | `30 60 93` | `<CssParameter name="fill">#1E3C5D</CssParameter>` | `--cs-t1-road-primary` | primary road fill |

#### T2 Conventional (Adelaide colour theme + topographic conventions)

| Token | Hex (QGIS) | RGB (Mapfile `COLOR`) | SLD | CSS variable (Mapbender) | Use |
|---|---|---|---|---|---|
| `paper` | `#F7F3E7` | `247 243 231` | `<CssParameter name="fill">#F7F3E7</CssParameter>` | `--cs-t2-paper` | land / page background |
| `sea` | `#A7D2ED` | `167 210 237` | `<CssParameter name="fill">#A7D2ED</CssParameter>` | `--cs-t2-sea` | sea and large lakes (> 50 mm² at map scale) |
| `shallow` | `#D4E9F6` | `212 233 246` | `<CssParameter name="fill">#D4E9F6</CssParameter>` | `--cs-t2-shallow` | coastal band, map background outside the subject area |
| `water_fill` | `#86BBDE` | `134 187 222` | `<CssParameter name="fill">#86BBDE</CssParameter>` | `--cs-t2-water-fill` | lakes, river surfaces |
| `water_line` | `#618FB1` | `97 143 177` | `<CssParameter name="fill">#618FB1</CssParameter>` | `--cs-t2-water-line` | rivers, streams, canals (lines) |
| `water_text` | `#426889` | `66 104 137` | `<CssParameter name="fill">#426889</CssParameter>` | `--cs-t2-water-text` | water names (italic) |
| `dry` | `#E8E9E0` | `232 233 224` | `<CssParameter name="fill">#E8E9E0</CssParameter>` | `--cs-t2-dry` | salt pans, dry lakes, intermittent water |
| `ink` | `#2B2824` | `43 40 36` | `<CssParameter name="fill">#2B2824</CssParameter>` | `--cs-t2-ink` | body text, labels, neatline (T1: also motorway and trunk) |
| `ink_soft` | `#405064` | `64 80 100` | `<CssParameter name="fill">#405064</CssParameter>` | `--cs-t2-ink-soft` | secondary text, minor labels, outlines, credits |
| `contour` | `#86684D` | `134 104 77` | `<CssParameter name="fill">#86684D</CssParameter>` | `--cs-t2-contour` | contour lines and labels (T2) |
| `lc_10_tree` | `#A3C293` | `163 194 147` | `<CssParameter name="fill">#A3C293</CssParameter>` | `--cs-t2-lc-10-tree` | tree cover |
| `lc_20_shrub` | `#C7D2A2` | `199 210 162` | `<CssParameter name="fill">#C7D2A2</CssParameter>` | `--cs-t2-lc-20-shrub` | shrubland |
| `lc_30_grass` | `#E2E7BF` | `226 231 191` | `<CssParameter name="fill">#E2E7BF</CssParameter>` | `--cs-t2-lc-30-grass` | grassland |
| `lc_40_crop` | `#F2E9C8` | `242 233 200` | `<CssParameter name="fill">#F2E9C8</CssParameter>` | `--cs-t2-lc-40-crop` | cropland |
| `lc_50_built` | `#DCCDC6` | `220 205 198` | `<CssParameter name="fill">#DCCDC6</CssParameter>` | `--cs-t2-lc-50-built` | built-up |
| `lc_60_bare` | `#ECE3D0` | `236 227 208` | `<CssParameter name="fill">#ECE3D0</CssParameter>` | `--cs-t2-lc-60-bare` | bare / sparse vegetation |
| `lc_70_snow` | `#FFFFFF` | `255 255 255` | `<CssParameter name="fill">#FFFFFF</CssParameter>` | `--cs-t2-lc-70-snow` | snow and ice |
| `lc_90_wetland` | `#A8D2C8` | `168 210 200` | `<CssParameter name="fill">#A8D2C8</CssParameter>` | `--cs-t2-lc-90-wetland` | herbaceous wetland |
| `lc_95_mangrove` | `#85B89E` | `133 184 158` | `<CssParameter name="fill">#85B89E</CssParameter>` | `--cs-t2-lc-95-mangrove` | mangroves |
| `lc_100_moss` | `#DFE5C6` | `223 229 198` | `<CssParameter name="fill">#DFE5C6</CssParameter>` | `--cs-t2-lc-100-moss` | moss and lichen |
| `road_motorway` | `#D8563F` | `216 86 63` | `<CssParameter name="fill">#D8563F</CssParameter>` | `--cs-t2-road-motorway` | motorway fill |
| `road_motorway_case` | `#84291C` | `132 41 28` | `<CssParameter name="fill">#84291C</CssParameter>` | `--cs-t2-road-motorway-case` | motorway casing |
| `road_trunk` | `#EB9440` | `235 148 64` | `<CssParameter name="fill">#EB9440</CssParameter>` | `--cs-t2-road-trunk` | trunk fill |
| `road_trunk_case` | `#96551A` | `150 85 26` | `<CssParameter name="fill">#96551A</CssParameter>` | `--cs-t2-road-trunk-case` | trunk casing |
| `road_primary` | `#F4D462` | `244 212 98` | `<CssParameter name="fill">#F4D462</CssParameter>` | `--cs-t2-road-primary` | primary road fill |
| `road_primary_case` | `#9A8226` | `154 130 38` | `<CssParameter name="fill">#9A8226</CssParameter>` | `--cs-t2-road-primary-case` | primary casing |
| `road_secondary` | `#8A8072` | `138 128 114` | `<CssParameter name="fill">#8A8072</CssParameter>` | `--cs-t2-road-secondary` | secondary (no casing) |

#### T3 Field journal (Kosiv–Verkhovyna)

| Token | Hex (QGIS) | RGB (Mapfile `COLOR`) | SLD | CSS variable (Mapbender) | Use |
|---|---|---|---|---|---|
| `paper` | `#F3EAD3` | `243 234 211` | `<CssParameter name="fill">#F3EAD3</CssParameter>` | `--cs-t3-paper` | land / page background |
| `ink` | `#3E3128` | `62 49 40` | `<CssParameter name="fill">#3E3128</CssParameter>` | `--cs-t3-ink` | body text, labels, neatline (T1: also motorway and trunk) |
| `ink_soft` | `#7A6250` | `122 98 80` | `<CssParameter name="fill">#7A6250</CssParameter>` | `--cs-t3-ink-soft` | secondary text, minor labels, outlines, credits |
| `forest` | `#8C9A6B` | `140 154 107` | `<CssParameter name="fill">#8C9A6B</CssParameter>` | `--cs-t3-forest` | forest wash |
| `grassland` | `#D6CF96` | `214 207 150` | `<CssParameter name="fill">#D6CF96</CssParameter>` | `--cs-t3-grassland` | meadow / polonyna wash |
| `water_line` | `#4F7F8C` | `79 127 140` | `<CssParameter name="fill">#4F7F8C</CssParameter>` | `--cs-t3-water-line` | rivers, streams, canals (lines) |
| `water_fill` | `#A8C3C1` | `168 195 193` | `<CssParameter name="fill">#A8C3C1</CssParameter>` | `--cs-t3-water-fill` | lakes, river surfaces |
| `water_text` | `#40707D` | `64 112 125` | `<CssParameter name="fill">#40707D</CssParameter>` | `--cs-t3-water-text` | water names (italic) |
| `accent` | `#B5643C` | `181 100 60` | `<CssParameter name="fill">#B5643C</CssParameter>` | `--cs-t3-accent` | title rule, locator mark, single highlight |

#### Neutrals (all themes)

| Token | Hex (QGIS) | RGB (Mapfile `COLOR`) | SLD | CSS variable (Mapbender) | Use |
|---|---|---|---|---|---|
| `n0` | `#FFFFFF` | `255 255 255` | `<CssParameter name="fill">#FFFFFF</CssParameter>` | `--cs-n0` | halo on dark fills only |
| `n1` | `#F2F1EC` | `242 241 236` | `<CssParameter name="fill">#F2F1EC</CssParameter>` | `--cs-n1` | UI panel background |
| `n2` | `#DCDAD3` | `220 218 211` | `<CssParameter name="fill">#DCDAD3</CssParameter>` | `--cs-n2` | grid lines, UI borders |
| `n3` | `#B9B6AD` | `185 182 173` | `<CssParameter name="fill">#B9B6AD</CssParameter>` | `--cs-n3` | disabled UI, minor boundaries |
| `n4` | `#8F8B82` | `143 139 130` | `<CssParameter name="fill">#8F8B82</CssParameter>` | `--cs-n4` | district boundaries |
| `n5` | `#67635B` | `103 99 91` | `<CssParameter name="fill">#67635B</CssParameter>` | `--cs-n5` | no-data hatching, municipal boundaries |
| `n6` | `#45423C` | `69 66 60` | `<CssParameter name="fill">#45423C</CssParameter>` | `--cs-n6` | UI secondary text |
| `n7` | `#26241F` | `38 36 31` | `<CssParameter name="fill">#26241F</CssParameter>` | `--cs-n7` | UI primary text |

#### Accents (all themes)

| Token | Hex (QGIS) | RGB (Mapfile `COLOR`) | SLD | CSS variable (Mapbender) | Use |
|---|---|---|---|---|---|
| `accent_terracotta` | `#B5643C` | `181 100 60` | `<CssParameter name="fill">#B5643C</CssParameter>` | `--cs-accent-terracotta` | title rule, locator mark (one element per map) |
| `alert` | `#C23B22` | `194 59 34` | `<CssParameter name="fill">#C23B22</CssParameter>` | `--cs-alert` | threshold exceedance (always with a symbol, never colour alone) |
| `highlight` | `#E69F00` | `230 159 0` | `<CssParameter name="fill">#E69F00</CssParameter>` | `--cs-highlight` | web selection / hover outline |
| `nodata_hatch` | `#67635B` | `103 99 91` | `<CssParameter name="fill">#67635B</CssParameter>` | `--cs-nodata-hatch` | hatching for "too few records" / no data |

#### Sequential ramps (canonical 5 classes; other class counts generated by OKLab resampling, `tokens.resample`)

| Ramp | N | Classes, lightest → darkest |
|---|---|---|
| `seq_ember` | 3 | `#EBC783` · `#C06C3F` · `#6F2A21` |
| `seq_ember` | 4 | `#EBC783` · `#D28950` · `#A95133` · `#6F2A21` |
| `seq_ember` | 5 | `#EBC783` · `#DDA05F` · `#C77543` · `#A44B30` · `#6F2A21` |
| `seq_ember` | 6 | `#EBC783` · `#DEA261` · `#CB7D48` · `#B25C38` · `#93402B` · `#6F2A21` |
| `seq_ember` | 7 | `#EBC783` · `#E0A866` · `#D28950` · `#C06C3F` · `#A95133` · `#8D3C29` · `#6F2A21` |
| `seq_brand` | 3 | `#CCE5F5` · `#5782A3` · `#0B2545` |
| `seq_brand` | 4 | `#CCE5F5` · `#73A4C6` · `#3C6182` · `#0B2545` |
| `seq_brand` | 5 | `#CCE5F5` · `#80B4D6` · `#5681A2` · `#2E5172` · `#0B2545` |
| `seq_brand` | 6 | `#CCE5F5` · `#91BFDD` · `#6896B8` · `#466E8F` · `#274869` · `#0B2545` |
| `seq_brand` | 7 | `#CCE5F5` · `#9BC5E1` · `#73A4C6` · `#5782A3` · `#3C6182` · `#224263` · `#0B2545` |
| `seq_green` | 3 | `#E3ECC0` · `#7AA761` · `#215C37` |
| `seq_green` | 4 | `#E3ECC0` · `#9BC07A` · `#5D8D52` · `#215C37` |
| `seq_green` | 5 | `#E3ECC0` · `#A9CA84` · `#78A55F` · `#4E804B` · `#215C37` |
| `seq_green` | 6 | `#E3ECC0` · `#B7D293` · `#8EB670` · `#699758` · `#467947` · `#215C37` |
| `seq_green` | 7 | `#E3ECC0` · `#BED79A` · `#9BC07A` · `#7AA761` · `#5D8D52` · `#407444` · `#215C37` |

#### Diverging ramp `div_coolwarm` (7 classes; for 5 classes use classes 2–6, for 3 classes classes 3–5)

| Class | 1 | 2 | 3 | 4 (midpoint) | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Hex | `#2B5C83` | `#6E9CC0` | `#B9D3E6` | `#F4F1E8` | `#EDCB97` | `#D58A4F` | `#9A3F27` |
| RGB | `43 92 131` | `110 156 192` | `185 211 230` | `244 241 232` | `237 203 151` | `213 138 79` | `154 63 39` |

#### Categorical ramp `cat_okabe_ito` (Okabe & Ito 2008; max 7 classes)

| Class | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| Name | orange | sky blue | bluish green | yellow | blue | vermillion | reddish purple |
| Hex | `#E69F00` | `#56B4E9` | `#009E73` | `#F0E442` | `#0072B2` | `#D55E00` | `#CC79A7` |
| RGB | `230 159 0` | `86 180 233` | `0 158 115` | `240 228 66` | `0 114 178` | `213 94 0` | `204 121 167` |

#### Colour-vision verification (computed, Machado 2009 at severity 1.0, CIEDE2000)

| Ramp | N | min adjacent ΔE normal | protan | deutan | tritan | min all-pairs (worst sim) | class 1 vs paper T1/T2/T3 | Result |
|---|---|---|---|---|---|---|---|---|
| `seq_ember` | 3 | 26.1 | 24.3 | 20.4 | 24.1 | 20.4 | 24.8/18.7/14.6 | pass (≥ 7) |
| `seq_ember` | 4 | 16.2 | 15.1 | 13.0 | 15.0 | 13.0 | 24.8/18.7/14.6 | pass (≥ 7) |
| `seq_ember` | 5 | 11.6 | 9.4 | 7.9 | 10.3 | 7.9 | 24.8/18.7/14.6 | pass (≥ 7) |
| `seq_ember` | 6 | 9.5 | 8.7 | 7.5 | 8.8 | 7.5 | 24.8/18.7/14.6 | pass (≥ 5) |
| `seq_ember` | 7 | 7.9 | 7.3 | 6.2 | 7.3 | 6.2 | 24.8/18.7/14.6 | pass (≥ 5) |
| `seq_brand` | 3 | 29.1 | 28.0 | 29.8 | 29.0 | 28.0 | 9.8/15.5/19.4 | pass (≥ 7) |
| `seq_brand` | 4 | 18.7 | 17.8 | 18.7 | 18.9 | 17.8 | 9.8/15.5/19.4 | pass (≥ 7) |
| `seq_brand` | 5 | 14.5 | 13.6 | 13.3 | 14.2 | 13.3 | 9.8/15.5/19.4 | pass (≥ 7) |
| `seq_brand` | 6 | 11.3 | 10.5 | 10.6 | 11.2 | 10.5 | 9.8/15.5/19.4 | pass (≥ 5) |
| `seq_brand` | 7 | 9.4 | 8.7 | 8.6 | 9.3 | 8.6 | 9.8/15.5/19.4 | pass (≥ 5) |
| `seq_green` | 3 | 21.9 | 19.9 | 20.9 | 24.8 | 19.9 | 17.4/12.3/9.9 | pass (≥ 7) |
| `seq_green` | 4 | 14.8 | 13.0 | 13.4 | 17.1 | 13.0 | 17.4/12.3/9.9 | pass (≥ 7) |
| `seq_green` | 5 | 11.4 | 10.7 | 10.9 | 12.1 | 10.7 | 17.4/12.3/9.9 | pass (≥ 7) |
| `seq_green` | 6 | 8.6 | 8.0 | 8.1 | 9.6 | 8.0 | 17.4/12.3/9.9 | pass (≥ 5) |
| `seq_green` | 7 | 7.2 | 6.5 | 6.7 | 8.2 | 6.5 | 17.4/12.3/9.9 | pass (≥ 5) |
| `div_coolwarm` | 7 | 16.7 | 14.9 | 14.0 | 16.9 | 14.0 | 50.7/52.7/53.9 | pass (≥ 5) |
| `cat_okabe_ito` | 7 | 34.7 | 28.0 | 32.1 | 12.2 | 11.1 | 35.1/30.2/26.9 | pass (≥ 10) |

#### Text contrast on paper (WCAG 2.1 ratio, label colour vs theme paper, before halo)

| Theme | ink | ink_soft | water_text | Minimum |
|---|---|---|---|---|
| T1 | 14.78 | 5.65 | 4.70 | 4.5 |
| T2 | 13.22 | 7.42 | 5.30 | 4.5 |
| T3 | 10.46 | 4.75 | 4.57 | 4.5 |

### 4.5 Usage rules by data type

| Data type | Ramp | Classes | Rule |
|---|---|---|---|
| Counts, richness, density, any quantity that only increases | sequential: `seq_ember` (warm, default for biodiversity), `seq_brand` (T1), `seq_green` (vegetation, positive environmental indicators) | 5 (canonical); 3–7 allowed | Light = low, dark = high. Never reverse. |
| Values with a meaningful midpoint (anomaly, change, deviation from a limit or a mean) | `div_coolwarm` | 7, 5 or 3 (odd) | Midpoint class = the meaningful value (0, the mean, the legal limit), stated in the legend. Blue = below, warm = above. |
| Unordered categories (station type, land use type, species group) | `cat_okabe_ito` | ≤ 7 | Classes 6 and 7 also get a distinct shape or pattern. Yellow `#F0E442` and orange `#E69F00` markers always carry an `ink` outline ≥ 0.2 mm (contrast on paper 1.1–2.2 : 1). |
| Observation effort, data density, any "how much we looked" layer | `effort_5` = neutrals `n2`–`n6` | 5 | Grey, so that effort never competes with the hero. |
| No data / too few records | `nodata_hatch` hatching (6.7) | — | Never a grey fill, never a ramp colour, never left blank when "blank" could read as zero. |
| Threshold exceedance, alarms | `alert` `#C23B22` | — | Fill only, always together with a shape or label; never as text colour (4.44 : 1 on T3 paper). |
| Selection, hover (web only) | `highlight` `#E69F00` | — | 2 px outline in Mapbender (8.3). |

**Semantic conventions (all themes):** water blue and its names italic serif; vegetation green; built-up warm grey; boundaries in `ink` / neutrals, dashed; human-made linework (roads, rail) in the road colours of 4.3; relief as a tint of the theme's ink (7.2).

**Accent:** at most one accent colour per map, used for one element. `accent_terracotta` (3.9 : 1 on T2 paper) is **not a text colour**.

### 4.6 Colour-vision verification and required redundancy

Every ramp was simulated for protanomaly, deuteranomaly and tritanomaly (Machado et al. 2009, severity 1.0) and compared with CIEDE2000. Pass criteria: adjacent classes ΔE₀₀ ≥ 7 for ≤ 5 classes and ≥ 5 for 6–7 classes in normal vision and in every simulation; categorical: every pair ≥ 10 in every simulation; class 1 vs. each theme's paper ≥ 6.

| Requirement | When |
|---|---|
| Shape or pattern redundancy | categorical maps with > 5 classes; any status (on/off, stale, alarm); any red vs. green distinction (avoid it altogether) |
| Direct labels instead of a legend | ≤ 4 categories that fit on the map |
| Re-run the check (`python3 -I cartospec/gen_tables.py`) | any new ramp, any T1 client colours, any change in `tokens.py` |

The table "Colour-vision verification" and the text-contrast table in 4.4 are the computed results for v1.0.0. Two ramps were rebuilt during this check and are corrected here: `seq_brand` (lightness steps were 9 / 9 / 26 / 36 L*; now even 19 L* steps) and `seq_green` (lightest class was 6.3 ΔE from T3 paper; now ≥ 9.9).

---

## 5. Typography

### 5.1 Font sets

Only fonts under SIL OFL 1.1, CC0, CC BY 4.0 or the GUST Font License; static OTF files; downloaded from the foundry's own repository; never from fonts.google.com, the Google Fonts API, the `googlefonts` GitHub organisation or any aggregator, and no families published by Google (Open Sans, Roboto, Noto and similar). **QGIS: Settings ▸ Options ▸ Fonts ▸ uncheck "Automatically download missing, freely licensed fonts"** (that download uses Google Fonts).

| Set | Families | Files (static OTF) | Official source | Licence |
|---|---|---|---|---|
| **Workhorse** (default; T1, T2) | Source Sans 3 (labels, legend, credits), Source Serif 4 (title, water names) | `SourceSans3-Regular.otf`, `SourceSans3-It.otf`, `SourceSans3-Semibold.otf`, `SourceSans3-Bold.otf`; `SourceSerif4-Regular.otf`, `SourceSerif4-It.otf`, `SourceSerif4-Semibold.otf`, `SourceSerif4-Bold.otf` | github.com/adobe-fonts/source-sans, github.com/adobe-fonts/source-serif (folder `OTF/` of the latest release) | SIL OFL 1.1 (`LICENSE.md` in each repository) |
| **Field journal** (T3) | Alegreya (title, panel titles, water names), Alegreya Sans (labels, legend, credits) | `Alegreya-Regular.otf`, `Alegreya-Italic.otf`, `Alegreya-Bold.otf`; `AlegreyaSans-Regular.otf`, `AlegreyaSans-Italic.otf`, `AlegreyaSans-Medium.otf`, `AlegreyaSans-Bold.otf` | github.com/huertatipografica/Alegreya (tag v2.008, `fonts/otf/`), github.com/huertatipografica/Alegreya-Sans (`fonts/otf/`) | SIL OFL 1.1 (`OFL.txt`) |
| **UBEC frame fonts** (only with the matching UBEC frame) | Old Standard TT, EB Garamond, Lora, Source Sans 3 | in `ubec_qgis_frames/fonts/` of github.com/ubeccommon/ubec_qgis | SIL OFL 1.1 |
| **Other scripts** `[TBD: needs the language list]` | Arabic: Vazirmatn (github.com/rastikerdar/vazirmatn); CJK: Source Han Sans (github.com/adobe-fonts/source-han-sans) | static OTF | as named | SIL OFL 1.1 |

Coverage: Source Sans 3, Source Serif 4, Alegreya and Alegreya Sans cover Latin (incl. German and Polish), Greek and Cyrillic incl. Ukrainian. Before a project commits to a set, render this test string in every weight it uses, in QGIS and with `map2img`:
`Ґава · Єнот · Їжак · Іволга · М’ята — Косів, Верховина · Müllrose, Schlaubetal, Oder-Spree · Łęknica, Słubice · Ærø`

**Install on Debian (one command; installs to `~/.local/share/fonts/cartospec/` for QGIS and copies to `/usr/local/share/fonts/cartospec/` for MapServer; stops if any file is missing).** Untested here: the workspace that wrote this spec cannot reach GitHub.

```bash
set -e; T=$(mktemp -d); cd "$T"; \
curl -fsSL -o ss.zip https://github.com/adobe-fonts/source-sans/archive/refs/heads/release.zip; \
curl -fsSL -o sf.zip https://github.com/adobe-fonts/source-serif/archive/refs/heads/release.zip; \
curl -fsSL -o al.zip https://github.com/huertatipografica/Alegreya/archive/refs/tags/v2.008.zip; \
curl -fsSL -o as.zip https://github.com/huertatipografica/Alegreya-Sans/archive/HEAD.zip; \
for z in *.zip; do unzip -q -o "$z"; done; \
F="SourceSans3-Regular SourceSans3-It SourceSans3-Semibold SourceSans3-Bold SourceSerif4-Regular SourceSerif4-It SourceSerif4-Semibold SourceSerif4-Bold Alegreya-Regular Alegreya-Italic Alegreya-Bold AlegreyaSans-Regular AlegreyaSans-Italic AlegreyaSans-Medium AlegreyaSans-Bold"; \
mkdir -p ~/.local/share/fonts/cartospec; for f in $F; do p=$(find . -path '*OTF*' -name "$f.otf" -o -path '*otf*' -name "$f.otf" | head -1); [ -n "$p" ] || { echo "MISSING $f.otf"; exit 1; }; cp "$p" ~/.local/share/fonts/cartospec/; done; \
find . \( -name 'LICENSE.md' -o -name 'OFL.txt' \) -exec sh -c 'cp "$1" ~/.local/share/fonts/cartospec/"$(echo "$1" | cut -d/ -f2)-$(basename "$1")"' _ {} \; ; \
sudo mkdir -p /usr/local/share/fonts/cartospec && sudo cp ~/.local/share/fonts/cartospec/* /usr/local/share/fonts/cartospec/; \
fc-cache -f; fc-list : family style | grep -E 'Source Sans 3|Source Serif 4|Alegreya' | sort -u; cd; rm -rf "$T"
```

### 5.2 Role table (QGIS · MapServer · CSS side by side)

Sizes are for type scale 1.0 (A4–A3 sheets and figures). Text sizes are multiples of 0.5 pt so that MapServer `SIZE` (an integer) is exact at `DEFRESOLUTION 192` (`SIZE` = pt × 2, measured per font in Appendix F). The MapServer halo (`OUTLINEWIDTH`) of each role is the measured value of `halo_calibration.json`, shown for both font sets; it is never computed from the halo in mm. QGIS: Label / text item ▸ Text: size unit **Points**; Buffer: size unit **Millimeters**, colour `paper`, opacity 80 %, "Fill buffer interior" on. Letter spacing: Text ▸ Spacing ▸ Letter (points). Case: Text ▸ Type case. Web (CSS) size in px = pt × 1.3333; minimum on screen 11 px. The MapServer colour values shown are theme T2; for T1 and T3 use the same token from 4.4.

| Role | Workhorse font (QGIS) | Field-journal font | Size pt | Size mm | Tracking pt | Case | Colour | Opacity | Halo (QGIS buffer, colour `paper`, 80 %) | MapServer `FONT` | `SIZE` mu | `OUTLINEWIDTH` (Workhorse / Field journal, measured) | `COLOR` / `OUTLINECOLOR` | QGIS priority = `PRIORITY` | Use |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `title` | Source Serif 4 Bold | Alegreya Bold | 24 | 8.47 | 0 | Sentence | `ink` | 100 % | none | `sf4-bold` / `alg-bold` | 48 | — | `43 40 36` / — | — | layout |
| `subtitle` | Source Sans 3 Regular | Alegreya Sans Regular | 11 | 3.88 | 0 | Sentence | `ink_soft` | 100 % | none | `ss3-regular` / `algs-regular` | 22 | — | `64 80 100` / — | — | layout |
| `panel_title` | Source Serif 4 Italic | Alegreya Italic | 11 | 3.88 | 0 | Sentence | `ink` | 100 % | none | `sf4-italic` / `alg-italic` | 22 | — | `43 40 36` / — | — | layout |
| `legend_title` | Source Sans 3 Semibold | Alegreya Sans Medium | 8 | 2.82 | 0 | Sentence | `ink` | 100 % | none | `ss3-semibold` / `algs-medium` | 16 | — | `43 40 36` / — | — | layout |
| `legend_label` | Source Sans 3 Regular | Alegreya Sans Regular | 7 | 2.47 | 0 | Sentence | `ink` | 100 % | none | `ss3-regular` / `algs-regular` | 14 | — | `43 40 36` / — | — | layout |
| `note` | Source Sans 3 Regular | Alegreya Sans Regular | 7 | 2.47 | 0 | Sentence | `ink_soft` | 100 % | none | `ss3-regular` / `algs-regular` | 14 | — | `64 80 100` / — | — | layout: how-to-read, annotations |
| `credits` | Source Sans 3 Regular | Alegreya Sans Regular | 5.5 | 1.94 | 0 | Sentence | `ink_soft` | 100 % | none | `ss3-regular` / `algs-regular` | 11 | — | `64 80 100` / — | — | layout: minimum size on the sheet |
| `scale_text` | Source Sans 3 Regular | Alegreya Sans Regular | 7 | 2.47 | 0 | Sentence | `ink` | 100 % | none | `ss3-regular` / `algs-regular` | 14 | — | `43 40 36` / — | — | layout: "Scale 1:50 000 at A3" |
| `scalebar_numbers` | Source Sans 3 Regular | Alegreya Sans Regular | 6.5 | 2.29 | 0 | Sentence | `ink` | 100 % | none | `ss3-regular` / `algs-regular` | 13 | — | `43 40 36` / — | — | layout |
| `north_letter` | Source Sans 3 Semibold | Alegreya Sans Medium | 7 | 2.47 | 0 | UPPER | `ink` | 100 % | none | `ss3-semibold` / `algs-medium` | 14 | — | `43 40 36` / — | — | layout |
| `grid_label` | Source Sans 3 Regular | Alegreya Sans Regular | 5.5 | 1.94 | 0 | Sentence | `ink_soft` | 100 % | none | `ss3-regular` / `algs-regular` | 11 | — | `64 80 100` / — | — | layout: outer edges only |
| `place_city` | Source Sans 3 Semibold | Alegreya Sans Medium | 11 | 3.88 | 1.5 | UPPER | `ink` | 100 % | 1.0 mm | `ss3-semibold` / `algs-medium` | 22 | 19 / 18 | `43 40 36` / `#F7F3E7CC` | 10 | feature |
| `place_town` | Source Sans 3 Regular | Alegreya Sans Regular | 8 | 2.82 | 0 | Sentence | `ink` | 100 % | 0.7 mm | `ss3-regular` / `algs-regular` | 16 | 11 / 11 | `43 40 36` / `#F7F3E7CC` | 8 | feature |
| `place_village` | Source Sans 3 Regular | Alegreya Sans Regular | 6.5 | 2.29 | 0 | Sentence | `ink` | 100 % | 0.5 mm | `ss3-regular` / `algs-regular` | 13 | 8 / 8 | `43 40 36` / `#F7F3E7CC` | 4 | feature |
| `place_hamlet` | Source Sans 3 Regular | Alegreya Sans Regular | 6 | 2.12 | 0 | Sentence | `ink_soft` | 100 % | 0.5 mm | `ss3-regular` / `algs-regular` | 12 | 7 / 7 | `64 80 100` / `#F7F3E7CC` | 2 | feature |
| `water_large` | Source Serif 4 Italic | Alegreya Italic | 10 | 3.53 | 2.4 | Sentence | `water_text` | 100 % | none | `sf4-italic` / `alg-italic` | 20 | — | `66 104 137` / — | 7 | feature: sea, gulf, lake > 50 mm² |
| `water_lake` | Source Serif 4 Italic | Alegreya Italic | 7 | 2.47 | 0 | Sentence | `water_text` | 100 % | none | `sf4-italic` / `alg-italic` | 14 | — | `66 104 137` / — | 5 | feature: inside the lake |
| `water_river` | Source Serif 4 Italic | Alegreya Italic | 7 | 2.47 | 0.3 | Sentence | `water_text` | 100 % | 0.5 mm | `sf4-italic` / `alg-italic` | 14 | 7 / 7 | `66 104 137` / `#F7F3E7CC` | 6 | feature: curved along line |
| `water_stream` | Source Serif 4 Italic | Alegreya Italic | 6 | 2.12 | 0.2 | Sentence | `water_text` | 100 % | 0.5 mm | `sf4-italic` / `alg-italic` | 12 | 7 / 7 | `66 104 137` / `#F7F3E7CC` | 3 | feature: curved along line |
| `landform_large` | Source Sans 3 Regular | Alegreya Sans Regular | 8.5 | 3.00 | 2.6 | UPPER | `ink_soft` | 75 % | none | `ss3-regular` / `algs-regular` | 17 | — | `#405064BF` / — | 5 | feature: range, peninsula, region |
| `landform_small` | Source Sans 3 Regular | Alegreya Sans Regular | 6 | 2.12 | 0.8 | UPPER | `ink_soft` | 80 % | none | `ss3-regular` / `algs-regular` | 12 | — | `#405064CC` / — | 1 | feature: hill, island, small area |
| `peak` | Source Sans 3 Regular | Alegreya Sans Regular | 6 | 2.12 | 0 | Sentence | `ink` | 100 % | 0.5 mm | `ss3-regular` / `algs-regular` | 12 | 7 / 7 | `43 40 36` / `#F7F3E7CC` | 5 | feature: name; elevation 5.5 pt below |
| `contour_label` | Source Sans 3 Regular | Alegreya Sans Regular | 5.5 | 1.94 | 0 | Sentence | `ink_soft` | 100 % | 0.4 mm | `ss3-regular` / `algs-regular` | 11 | 6 / 6 | `64 80 100` / `#F7F3E7CC` | 1 | feature: index contours only |
| `protected_area` | Source Sans 3 Italic | Alegreya Sans Italic | 7 | 2.47 | 0.5 | Sentence | `green_dark` | 100 % | 0.5 mm | `ss3-italic` / `algs-italic` | 14 | 7 / 7 | `33 92 55` / `#F7F3E7CC` | 4 | feature |
| `admin_area` | Source Sans 3 Regular | Alegreya Sans Regular | 7 | 2.47 | 1.5 | UPPER | `ink_soft` | 70 % | none | `ss3-regular` / `algs-regular` | 14 | — | `#405064B2` / — | 3 | feature: district / state names |
| `road_ref` | Source Sans 3 Semibold | Alegreya Sans Medium | 5.5 | 1.94 | 0 | Sentence | `ink` | 100 % | 0.5 mm | `ss3-semibold` / `algs-medium` | 11 | 10 / 8 | `43 40 36` / `#F7F3E7CC` | 2 | feature |
| `thematic_value` | Source Sans 3 Semibold | Alegreya Sans Medium | 6.5 | 2.29 | 0 | Sentence | `ink` | 100 % | 0.6 mm | `ss3-semibold` / `algs-medium` | 13 | 12 / 10 | `43 40 36` / `#F7F3E7CC` | 9 | feature: values beside thematic symbols |
| `station_number` | Source Sans 3 Semibold | Alegreya Sans Medium | 6.5 | 2.29 | 0 | Sentence | `paper` | 100 % | none | `ss3-semibold` / `algs-medium` | 13 | — | `247 243 231` / — | 10 | feature: digits inside station marker |

**Placement defaults (QGIS ▸ Labels ▸ Placement | MapServer `LABEL`):**

| Geometry | QGIS | MapServer |
|---|---|---|
| Point | Cartographic, "Around point", distance 0.6 mm **from symbol bounds**, position priority TR, TL, BR, BL, R, L, T, B | `POSITION AUTO`, `OFFSET` = (marker radius + 0.6 mm) in mu (city 11, town 7, village 5) |
| Line | Curved, "On line" for rivers (italic), "Above line" for roads; repeat 40 mm, names along watercourses on printed products (`P-SHEET`, `P-FIG`) 120 mm (since 2.0.0; `tools/spec_to_qgis.py --product print`), `P-WEBIMG` keeps 40 mm; max angle between curved characters 20° inside / 20° outside | `ANGLE FOLLOW`, `REPEATDISTANCE 302` (40 mm), `MAXOVERLAPANGLE 22.5` |
| Polygon | "Horizontal" inside; "Curved" for long water bodies; only if the label fits (Rendering ▸ "Only draw labels which fit completely within feature") | `POSITION CC`, `MINFEATURESIZE AUTO` |
| All | Rendering ▸ Show all labels off; "Discourage labels from covering features" on for point layers; Obstacles: hero layer is an obstacle with high weight | `BUFFER 8` (1 mm), `PARTIALS FALSE`, `FORCE FALSE`, `PRIORITY` as in the table |

**Accepted difference D1:** MapServer has no letter-spacing (tracking) option. Tracked roles (`place_city`, `water_large`, `landform_large`, `landform_small`, `admin_area`, `protected_area`, `water_river`, `water_stream`) render untracked in `P-WMS`. This is the only accepted typographic difference between QGIS and MapServer.

### 5.3 MapServer FONTSET

`server/fontset.txt` (aliases are fixed; the folder is the server's):

```
ss3-regular    /usr/local/share/fonts/cartospec/SourceSans3-Regular.otf
ss3-italic     /usr/local/share/fonts/cartospec/SourceSans3-It.otf
ss3-semibold   /usr/local/share/fonts/cartospec/SourceSans3-Semibold.otf
ss3-bold       /usr/local/share/fonts/cartospec/SourceSans3-Bold.otf
sf4-regular    /usr/local/share/fonts/cartospec/SourceSerif4-Regular.otf
sf4-italic     /usr/local/share/fonts/cartospec/SourceSerif4-It.otf
sf4-semibold   /usr/local/share/fonts/cartospec/SourceSerif4-Semibold.otf
sf4-bold       /usr/local/share/fonts/cartospec/SourceSerif4-Bold.otf
alg-regular    /usr/local/share/fonts/cartospec/Alegreya-Regular.otf
alg-italic     /usr/local/share/fonts/cartospec/Alegreya-Italic.otf
alg-bold       /usr/local/share/fonts/cartospec/Alegreya-Bold.otf
algs-regular   /usr/local/share/fonts/cartospec/AlegreyaSans-Regular.otf
algs-italic    /usr/local/share/fonts/cartospec/AlegreyaSans-Italic.otf
algs-medium    /usr/local/share/fonts/cartospec/AlegreyaSans-Medium.otf
algs-bold      /usr/local/share/fonts/cartospec/AlegreyaSans-Bold.otf
```

Mapbender UI fonts are served as WOFF2 from the same OTF files (8.3): `python3 -m fontTools.ttLib.woff2 compress -o SourceSans3-Regular.woff2 SourceSans3-Regular.otf` (needs `pip install fonttools brotli`).

---

## 6. Symbolization per data type

The tables in this section are generated by `gen_mapfile.py` from the same data as the reference Mapfile (Appendix C), so the QGIS column, the MapServer column and the Mapfile cannot drift apart. Colours are tokens (4.4); the values shown are theme T2; `seq_ember_3` means class 3 of the 5-class ramp `seq_ember`, `effort_2` class 2 of `effort_5`. Sizes: mm in QGIS ("Millimeters"), mu in MapServer (mu = mm × 7.5591, `DEFRESOLUTION 192`; Appendix F).

### 6.0 Rules for all layers

#### 6.0.1 Tiers

| Tier | Allowed in QGIS | Allowed in MapServer | Products |
|---|---|---|---|
| **P (portable)** | simple fill, simple line (incl. dash pattern, offset), simple marker (circle, square, triangle, diamond), SVG marker from the project's `symbols/`, line pattern fill, marker line, rule-based renderer with expressions from 6.0.2, categorised / graduated renderers, raster paletted / pseudocolour (discrete) / multiband colour, labels with buffer, scale-dependent visibility | everything in Appendix C | all |
| **Q (QGIS-only)** | geometry generators (incl. `wave_randomized()`), shapeburst fill, draw effects (blur, glow, shadow), blend modes on vector layers, label masks, paper textures, interpolated (non-discrete) raster ramps with alpha | — | `P-SHEET`, `P-FIG`, `P-WEBIMG` only |

A tier-Q layer must have a tier-P style saved as `styles/<layer>__web.qml` (and the matching Mapfile classes) before it goes to `P-WMS`. The project README lists the tier of each layer.

**PDF note:** blend modes and draw effects make QGIS rasterise the whole map item in a PDF export. Print products that must stay vector use tier P, or accept rasterisation at 300 dpi.

#### 6.0.2 Expressions (QGIS ↔ MapServer)

Rule filters use only this subset, so each translates mechanically. Anything that needs other functions (dates, overlays, arrays, string building) is computed **in the data** (a GeoPackage field or a PostGIS view), never in the style.

| Meaning | QGIS | MapServer `EXPRESSION` |
|---|---|---|
| text equals | `"class" = 'river'` | `("[class]" = "river")` |
| text in list | `"class" IN ('lake','river')` | `("[class]" IN "lake,river")` |
| number compare | `"n_obs" >= 5` | `([n_obs] >= 5)` |
| range | `"n_obs" BETWEEN 1 AND 4` | `([n_obs] >= 1 AND [n_obs] <= 4)` |
| and / or / not | `AND`, `OR`, `NOT` | `AND`, `OR`, `NOT` |
| empty text | `"name" IS NULL` | `("[name]" = "")` |
| raster value | value in the paletted / pseudocolour class | `([pixel] = 10)` |

Field names: lower-case `snake_case` ASCII; fields used in rules are `INTEGER` or `TEXT`, never `REAL` compared for equality.

#### 6.0.3 Layer order (bottom to top)

1. paper / land polygon (QGIS layout background or `land` layer)
2. land cover (6.2)
3. sea, lakes, river surfaces (6.1)
4. relief tint (7.2)
5. protected-area fill (6.3)
6. **hero polygons** (6.7, 6.9, 6.10)
7. boundaries (6.4)
8. water lines (6.1)
9. buildings (6.6)
10. paths, rail, road casings, road fills (6.5)
11. routes (6.12)
12. **hero points and lines** (6.8, 6.11)
13. places, stations (6.6, 6.13)
14. labels (drawn last by both QGIS and MapServer)

#### 6.0.4 Required schema

Validated with `ogrinfo -so <file>.gpkg <layer>` (13.4). Optional per-language name fields: `name_en`, `name_de`, `name_uk`, `name_pl`, … (9.5).

| Layer | Geometry | Required fields |
|---|---|---|
| `water_polygons` | Polygon | `name` TEXT, `class` TEXT ∈ {sea, lake, river, reservoir, dry} |
| `water_lines` | LineString | `name` TEXT, `class` TEXT ∈ {river, canal, stream, river_area, canal_area, stream_area} (the `_area` values: the part inside a mapped water area, 6.1) |
| `buildings` | Polygon | `class` TEXT = building |
| `landcover` | raster Byte | ESA WorldCover class codes (other sources reclassified, 6.2) |
| `protected_areas` | Polygon | `name` TEXT, `protect_class` TEXT, `designation` TEXT |
| `admin_boundaries` | LineString | `name` TEXT, `admin_level` INTEGER ∈ {2, 4, 6, 8} |
| `roads` | LineString | `name` TEXT, `ref` TEXT, `class` TEXT ∈ {motorway, trunk, primary, secondary, tertiary, unclassified} (`*_link` mapped to its parent) |
| `rail` | LineString | `name` TEXT, `class` TEXT = rail |
| `paths` | LineString | `name` TEXT, `class` TEXT ∈ {track, path, footway, bridleway} |
| `places` | Point | `name` TEXT, `place` TEXT ∈ {city, town, village, hamlet, locality} |
| `peaks` | Point | `name` TEXT, `ele` INTEGER (m) |
| `contours` | LineString | `elev` INTEGER (m), `is_index` INTEGER ∈ {0, 1} |
| `obs` | Point | raw records; **never served** |
| `obs_hex` | Polygon | `n_obs` INTEGER, `n_species` INTEGER (server copy without `species_list`) |
| `sensors_latest` | Point (view) | `station_id` TEXT, `station_type` TEXT ∈ {water, air, soil, weather}, `symbol` TEXT ∈ {circle, square, triangle, diamond}, `variable` TEXT, `value` REAL, `unit` TEXT, `observed_at` TEXT (ISO 8601, UTC), `value_class` INTEGER 1–5, `stale` INTEGER ∈ {0, 1} |
| `units_stats` | Polygon | `unit_id` TEXT, `name` TEXT, `numerator` REAL, `denominator` REAL, `value` REAL (rate), `value_class` INTEGER (0 = no data) |
| `prop_points` | Point | `value` REAL, `size_mm` REAL, `size_mu` REAL (6.11) |
| `routes` | LineString | `name` TEXT, `kind` TEXT ∈ {route, transect} |
| `stations` | Point | `num` TEXT, `name` TEXT |
| `frame_<product>` | Polygon | `name` TEXT, `scale` INTEGER |
| `i18n` | no geometry | `key` TEXT, one TEXT column per language code (9.5) |

### 6.1 Water

Lakes and sea are filled; their outline is a hairline in `water_line`. Water names are always italic serif in `water_text`. Lake names are placed inside the lake; river names follow the line.

**`water_polygons`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Sea | `"class" = 'sea'` | `("[class]" = "sea")` | Simple fill `sea`<br>Stroke `water_line` 0.12 mm = 0.91 mu | 0 – ∞ |  |
| Lake or river surface | `"class" IN ('lake','river','reservoir')` | `("[class]" IN "lake,river,reservoir")` | Simple fill `water_fill`<br>Stroke `water_line` 0.12 mm = 0.91 mu | 0 – ∞ |  |
| Intermittent or dry | `"class" = 'dry'` | `("[class]" = "dry")` | Simple fill `dry`<br>Stroke `water_line` 0.12 mm = 0.91 mu, dash 1.0/0.6 mm = 7.56/4.54 mu | 0 – ∞ |  |

**`water_lines`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| River | `"class" = 'river'` | `("[class]" = "river")` | Simple line `water_line` 0.45 mm = 3.4 mu, round cap/join | 0 – 1600000 |  |
| Canal | `"class" = 'canal'` | `("[class]" = "canal")` | Simple line `water_line` 0.35 mm = 2.65 mu, round cap/join | 0 – 1600000 |  |
| Stream (named) | `"class" = 'stream' AND "name" IS NOT NULL` | `("[class]" = "stream" AND "[name]" != "")` | Simple line `water_line` 0.18 mm = 1.36 mu, round cap/join | 0 – 160000 |  |
| Stream (unnamed) | `"class" = 'stream' AND "name" IS NULL` | `("[class]" = "stream" AND "[name]" = "")` | Simple line `water_line` 0.12 mm = 0.91 mu, round cap/join | 0 – 35000 |  |
| River or canal inside a water area (name only) | `"class" IN ('river_area','canal_area')` | `("[class]" IN "river_area,canal_area")` | Simple line `water_line` 0.45 mm = 3.4 mu, round cap/join, 0 % | 0 – 1600000 |  |
| Stream inside a water area (name only) | `"class" = 'stream_area' AND "name" IS NOT NULL` | `("[class]" = "stream_area" AND "[name]" != "")` | Simple line `water_line` 0.18 mm = 1.36 mu, round cap/join, 0 % | 0 – 160000 |  |


- **A watercourse inside a mapped water area** (since 2.0.0). Where `water_polygons` holds the surface of a river, canal or lake, the centre line of the watercourse is not drawn on top of it. Data preparation cuts every `water_lines` feature at the edge of the union of `water_polygons` (QGIS: Vector overlay ▸ Intersection and Difference, `native:intersection`, `native:difference`); the part inside keeps its `name` and gets the class `river_area`, `canal_area` or `stream_area`, the part outside keeps its class. The `_area` classes have a line of 0 % opacity and the label of their class, so the name still follows the river. Parts shorter than 1 m are dropped. Data without `_area` values renders as before.

- **Wetland (T3):** wetland fill `#A8C3C1` 60 % plus a line pattern fill `water_line` 0.12 mm (0.91 mu), spacing 1.2 mm (9.07 mu), 0°. Tier P.
- **Coastal band (tier Q):** Adelaide draws a pale band along the coast with an outer-glow effect on the land layer (spread 1.6 mm, blur 2.4 mm, colour `shallow`, 90 %). Tier-P fallback: a polygon layer `shallow_band` = buffer(land, 1.6 mm × S / 1000 m) minus land, filled with `shallow`, drawn under the land.

### 6.2 Land cover

Land cover is a **context** wash at 100 % opacity. Categorical rasters are resampled with nearest neighbour only (QGIS: Layer Properties ▸ Symbology ▸ Resampling ▸ Nearest neighbour; MapServer `PROCESSING "RESAMPLE=NEAREST"`). Vector land cover is sieved to the minimum patch of 3.4 before polygonising.

**`landcover`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Tree cover | `pixel value = 10` | `([pixel] = 10)` | Simple fill `lc_10_tree` | 0 – ∞ |  |
| Shrubland | `pixel value = 20` | `([pixel] = 20)` | Simple fill `lc_20_shrub` | 0 – ∞ |  |
| Grassland | `pixel value = 30` | `([pixel] = 30)` | Simple fill `lc_30_grass` | 0 – ∞ |  |
| Cropland | `pixel value = 40` | `([pixel] = 40)` | Simple fill `lc_40_crop` | 0 – ∞ |  |
| Built-up | `pixel value = 50` | `([pixel] = 50)` | Simple fill `lc_50_built` | 0 – ∞ |  |
| Bare or sparse vegetation | `pixel value = 60` | `([pixel] = 60)` | Simple fill `lc_60_bare` | 0 – ∞ |  |
| Snow and ice | `pixel value = 70` | `([pixel] = 70)` | Simple fill `lc_70_snow` | 0 – ∞ |  |
| Water | `pixel value = 80` | `([pixel] = 80)` | Simple fill `water_fill` | 0 – ∞ |  |
| Herbaceous wetland | `pixel value = 90` | `([pixel] = 90)` | Simple fill `lc_90_wetland` | 0 – ∞ |  |
| Mangroves | `pixel value = 95` | `([pixel] = 95)` | Simple fill `lc_95_mangrove` | 0 – ∞ |  |
| Moss and lichen | `pixel value = 100` | `([pixel] = 100)` | Simple fill `lc_100_moss` | 0 – ∞ |  |


**Water comes from one source** (since 2.0.0). On a map that draws `water_polygons`, the water cells of the land-cover raster (code 80) are given the class of their neighbouring cells in data preparation, before the sieve of 3.4, so that no blocky water patch lies beside a river drawn from vector data. The README says so; a pond that is missing in the vector source then does not show. A map without vector water keeps code 80 and its `water_fill`.

Other land-cover sources are reclassified to the WorldCover codes before styling (Processing ▸ Raster analysis ▸ Reclassify by table, `native:reclassifybytable`):

| WorldCover code | CORINE Land Cover (CLC level 2/3) | ATKIS Basis-DLM (object type) | OSM tags |
|---|---|---|---|
| 10 tree cover | 3.1 forests (311–313) | AX_Wald | `landuse=forest`, `natural=wood` |
| 20 shrubland | 322, 323, 324 | AX_Gehoelz | `natural=scrub`, `natural=heath` |
| 30 grassland | 231, 321 | AX_Landwirtschaft (Grünland) | `landuse=meadow`, `natural=grassland`, `landuse=grass` |
| 40 cropland | 2.1 arable land (211–213), 2.4 | AX_Landwirtschaft (Ackerland) | `landuse=farmland` |
| 50 built-up | 1.1, 1.2, 1.3, 1.4 | AX_Wohnbauflaeche, AX_IndustrieUndGewerbeflaeche, AX_FlaecheGemischterNutzung | `landuse=residential`, `industrial`, `commercial`, `retail` |
| 60 bare / sparse | 331, 332, 333 | AX_Heide, AX_Unland | `natural=bare_rock`, `natural=sand` |
| 80 water | 5.1, 5.2 | AX_Fliessgewaesser, AX_StehendesGewaesser | `natural=water` |
| 90 herbaceous wetland | 4.1 (411, 412) | AX_Moor, AX_Sumpf | `natural=wetland` |

`[TBD: verify the ATKIS object types and Grünland/Ackerland attribute values against the Basis-DLM schema of the Land when the first German project uses ATKIS.]`

### 6.3 Protected areas

**`protected_areas`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Protected area | `"protect_class" IS NOT NULL` | `("[protect_class]" != "")` | Simple fill `green_mid` 8 %<br>Stroke `green_mid` 0.5 mm = 3.78 mu, dash 3.0/1.5 mm = 22.68/11.34 mu, 80 % | 0 – 1600000 |  |


- Use OSM `boundary=protected_area` or the official national / EEA data, not WDPA (its terms restrict commercial use).
- **Inner band (tier Q):** a second line `green_mid` 2.0 mm at 20 % with offset −1.0 mm (inside), giving the area a soft inner edge in print. Not used in `P-WMS`.
- Theme T1 and T3: replace `green_mid` with `ink_soft` (4.2).

### 6.4 Administrative boundaries

**`admin_boundaries`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Country | `"admin_level" = 2` | `([admin_level] = 2)` | Simple line `n2` 1.6 mm = 12.09 mu, round cap/join, 60 %<br>Simple line `ink` 0.6 mm = 4.54 mu, dash 4.0/1.0/0.6/1.0 mm = 30.24/7.56/4.54/7.56 mu, flat cap | 0 – ∞ |  |
| State / region | `"admin_level" = 4` | `([admin_level] = 4)` | Simple line `n5` 0.45 mm = 3.4 mu, dash 4.0/1.2/0.6/1.2 mm = 30.24/9.07/4.54/9.07 mu, flat cap | 0 – 3500000 |  |
| District | `"admin_level" = 6` | `([admin_level] = 6)` | Simple line `n4` 0.3 mm = 2.27 mu, dash 2.5/1.0 mm = 18.9/7.56 mu, flat cap | 0 – 700000 |  |
| Municipality | `"admin_level" = 8` | `([admin_level] = 8)` | Simple line `n4` 0.18 mm = 1.36 mu, dash 1.2/0.8 mm = 9.07/6.05 mu, flat cap | 0 – 70000 |  |


The country boundary has a 1.6 mm `n2` underlay at 60 % so it reads above any fill. Boundaries that coincide with a river are drawn anyway (the river is drawn above them, 6.0.3).

### 6.5 Transport

Road casings are drawn under all road fills: QGIS Layer Properties ▸ Symbology ▸ Advanced ▸ **Symbol levels** (every casing layer below every fill layer); MapServer: the separate layer `roads_casing` in the same `GROUP "roads"` (Appendix C). Fill and casing widths for theme T2:

**`roads`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Motorway (B2–B1) | `"class" = 'motorway'` | `("[class]" = "motorway")` | Simple line `road_motorway_case` 1.62 mm = 12.25 mu, round cap/join<br>Simple line `road_motorway` 1.12 mm = 8.47 mu, round cap/join | 0 – 35000 | casing: layer `roads_casing` |
| Motorway (B3) | `"class" = 'motorway'` | `("[class]" = "motorway")` | Simple line `road_motorway_case` 1.3 mm = 9.83 mu, round cap/join<br>Simple line `road_motorway` 0.9 mm = 6.8 mu, round cap/join | 35000 – 160000 | casing: layer `roads_casing` |
| Motorway (B4) | `"class" = 'motorway'` | `("[class]" = "motorway")` | Simple line `road_motorway_case` 0.92 mm = 6.95 mu, round cap/join<br>Simple line `road_motorway` 0.62 mm = 4.69 mu, round cap/join | 160000 – 1600000 | casing: layer `roads_casing` |
| Trunk (B2–B1) | `"class" = 'trunk'` | `("[class]" = "trunk")` | Simple line `road_trunk_case` 1.38 mm = 10.43 mu, round cap/join<br>Simple line `road_trunk` 0.94 mm = 7.11 mu, round cap/join | 0 – 35000 | casing: layer `roads_casing` |
| Trunk (B3) | `"class" = 'trunk'` | `("[class]" = "trunk")` | Simple line `road_trunk_case` 1.1 mm = 8.31 mu, round cap/join<br>Simple line `road_trunk` 0.75 mm = 5.67 mu, round cap/join | 35000 – 160000 | casing: layer `roads_casing` |
| Trunk (B4) | `"class" = 'trunk'` | `("[class]" = "trunk")` | Simple line `road_trunk_case` 0.76 mm = 5.74 mu, round cap/join<br>Simple line `road_trunk` 0.5 mm = 3.78 mu, round cap/join | 160000 – 1600000 | casing: layer `roads_casing` |
| Primary (B2–B1) | `"class" = 'primary'` | `("[class]" = "primary")` | Simple line `road_primary_case` 1.12 mm = 8.47 mu, round cap/join<br>Simple line `road_primary` 0.75 mm = 5.67 mu, round cap/join | 0 – 35000 | casing: layer `roads_casing` |
| Primary (B3) | `"class" = 'primary'` | `("[class]" = "primary")` | Simple line `road_primary_case` 0.9 mm = 6.8 mu, round cap/join<br>Simple line `road_primary` 0.6 mm = 4.54 mu, round cap/join | 35000 – 160000 | casing: layer `roads_casing` |
| Primary (B4) | `"class" = 'primary'` | `("[class]" = "primary")` | Simple line `road_primary_case` 0.56 mm = 4.23 mu, round cap/join<br>Simple line `road_primary` 0.34 mm = 2.57 mu, round cap/join | 160000 – 1600000 | casing: layer `roads_casing` |
| Secondary (B2–B1) | `"class" = 'secondary'` | `("[class]" = "secondary")` | Simple line `road_secondary` 0.56 mm = 4.23 mu, round cap/join | 0 – 35000 |  |
| Secondary (B3) | `"class" = 'secondary'` | `("[class]" = "secondary")` | Simple line `road_secondary` 0.45 mm = 3.4 mu, round cap/join | 35000 – 160000 |  |
| Secondary (B4) | `"class" = 'secondary'` | `("[class]" = "secondary")` | Simple line `road_secondary` 0.2 mm = 1.51 mu, round cap/join | 160000 – 1600000 |  |
| Tertiary (B2–B1) | `"class" = 'tertiary'` | `("[class]" = "tertiary")` | Simple line `n4` 0.69 mm = 5.22 mu, round cap/join<br>Simple line `paper` 0.44 mm = 3.33 mu, round cap/join | 0 – 35000 | casing: layer `roads_casing` |
| Tertiary (B3) | `"class" = 'tertiary'` | `("[class]" = "tertiary")` | Simple line `n4` 0.55 mm = 4.16 mu, round cap/join<br>Simple line `paper` 0.35 mm = 2.65 mu, round cap/join | 35000 – 160000 | casing: layer `roads_casing` |
| Unclassified (B2–B1) | `"class" = 'unclassified'` | `("[class]" = "unclassified")` | Simple line `ink_soft` 0.25 mm = 1.89 mu, round cap/join | 0 – 35000 |  |
| Unclassified (B3) | `"class" = 'unclassified'` | `("[class]" = "unclassified")` | Simple line `ink_soft` 0.2 mm = 1.51 mu, round cap/join | 35000 – 160000 |  |

**`rail`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Railway | `"class" = 'rail'` | `("[class]" = "rail")` | Simple line `ink` 0.45 mm = 3.4 mu, round cap/join<br>Simple line `paper` 0.25 mm = 1.89 mu, dash 1.5/1.5 mm = 11.34/11.34 mu, flat cap | 0 – 1600000 |  |

**`paths`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Track | `"class" = 'track'` | `("[class]" = "track")` | Simple line `ink_soft` 0.2 mm = 1.51 mu, dash 1.0/0.6 mm = 7.56/4.54 mu, flat cap | 0 – 35000 |  |
| Path / trail | `"class" IN ('path','footway','bridleway')` | `("[class]" IN "path,footway,bridleway")` | Simple line `ink_soft` 0.15 mm = 1.13 mu, dash 0.6/0.6 mm = 4.54/4.54 mu, flat cap | 0 – 35000 |  |


| Class | T1 width (B4; B3 = × 1.45; B2 = × 1.8) | T3 width (B3; B2 = × 1.25) |
|---|---|---|
| motorway | 0.66 mm, casing `paper` 0.96 mm | 0.7 mm |
| trunk | 0.44 mm, casing `paper` 0.74 mm | 0.6 mm |
| primary | 0.26 mm | 0.5 mm |
| secondary | 0.14 mm | 0.35 mm |
| tertiary | 0.12 mm at B3 and larger; not drawn at B4 | 0.25 mm |
| unclassified, local | — | 0.15 mm |

T1 widths are the Adelaide brand-road widths; the casing is fill + 0.30 mm. T3 widths are the Kosiv classes (Головна, Другорядна, Третьорядна, Місцева дорога).

### 6.6 Settlements

Place points from the Adelaide rules; built-up areas come from land cover (6.2) at B2–B3 and are not drawn at B4 and smaller.

**`places`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| City | `"place" = 'city'` | `("[place]" = "city")` | Simple marker circle 2.6 mm = 19.65 mu, fill `paper`, stroke `ink` 0.5 mm = 3.78 mu | 0 – ∞ |  |
| Town | `"place" = 'town'` | `("[place]" = "town")` | Simple marker circle 1.4 mm = 10.58 mu, fill `ink`, stroke `paper` 0.2 mm = 1.51 mu | 0 – ∞ |  |
| Village | `"place" = 'village'` | `("[place]" = "village")` | Simple marker circle 0.8 mm = 6.05 mu, fill `ink_soft`, stroke `paper` 0.12 mm = 0.91 mu | 0 – 700000 |  |
| Hamlet | `"place" IN ('hamlet','locality')` | `("[place]" IN "hamlet,locality")` |  | 0 – 70000 |  |


Peaks (data schema 3.3: `name`, `ele`), drawn from B3 to B1 with the `peak` role:

**`peaks`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Peak | `"ele" IS NOT NULL` | `("[ele]" != "")` | Simple marker triangle 1.4 mm = 10.58 mu, fill `ink`, stroke `paper` 0.15 mm = 1.13 mu | 0 – 160000 |  |


**Buildings** (since 2.0.0) are footprints in one flat fill, neutral `n5`, without an outline, drawn above the water lines and below paths and roads, in bands B1 and B2 only and, in B2, only when the story needs them (3.4). The smallest building drawn is 0.35 mm² on paper (3.4: 35 m² at 1:10 000). They carry no label. The sheet or the README names the source, its date, the smallest area drawn and, for OpenStreetMap, that buildings may be missing (11).

**`buildings`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Building | `"class" = 'building'` | `("[class]" = "building")` | Simple fill `n5` | 0 – 35000 |  |


Label size steps with the place class only (`place` field). Population may decide `town` vs `village` where the source mixes them: city ≥ 100 000, town ≥ 5 000, village ≥ 200, hamlet < 200 `[TBD: country-specific thresholds where the source has no place class]`.

### 6.7 Biodiversity records (citizen science)

Rules from the Kosiv–Verkhovyna map, now binding:

1. **Never points.** Records are aggregated into hexagons (Processing ▸ Vector creation ▸ Create grid, type Hexagon). Hexagon width across flats = **10 mm at the reference scale** (500 m at 1:50 000, 1 km at 1:100 000).
2. Counts are computed in the data (`n_obs`, `n_species`), never in the renderer for a delivered or served layer.
3. **Minimum 5 records** per coloured hexagon. Hexagons with 1–4 records are hatched ("Fewer than 5 records"); hexagons with 0 records are left unfilled, and the note on the map says so.
4. **Class breaks** (the one value an agent may fit to the data, 13.2): five classes from `seq_ember`; breaks = the 20 / 40 / 60 / 80 % quantiles of `n_species` among coloured hexagons, rounded to whole numbers up to 10, steps of 5 up to 30, steps of 10 above; the last class open ("26 or more"). Breaks and counts per class are appended to `class_breaks.txt`.
5. **Title** says "species recorded", never "species present". An **observation-effort inset** at 4 × the main scale denominator (1:200 000 for a 1:50 000 map) shows records per hexagon in `effort_5` greys: 1–4, 5–9, 10–24, 25–49, 50 or more.
6. If log(`n_species`) and log(`n_obs`) correlate with r > 0.7, the note says that colour largely reflects observation effort (Kosiv: r = 0.89).
7. **Sensitive species:** GBIF filter coordinate uncertainty ≤ 250 m (drops records that GBIF blurs). `species_list` stays in the project GeoPackage for map tips; the served layer carries only `n_obs` and `n_species` (`gml_include_items "n_obs,n_species"`).
8. Kosiv's hand-drawn hexagon (geometry generator with `wave_randomized(…, $id)`, hatching drawn as clipped geometry) is tier Q; the rows below are its tier-P `__web` style.

**`obs_hex`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| 1–5 | `"n_obs" >= 5 AND "n_species" >= 1 AND "n_species" <= 5` | `([n_obs] >= 5 AND [n_species] >= 1 AND [n_species] <= 5)` | Simple fill `seq_ember_1`<br>Stroke `ink_soft` 0.1 mm = 0.76 mu, 40 % | 7000 – 1600000 |  |
| 6–9 | `"n_obs" >= 5 AND "n_species" >= 6 AND "n_species" <= 9` | `([n_obs] >= 5 AND [n_species] >= 6 AND [n_species] <= 9)` | Simple fill `seq_ember_2`<br>Stroke `ink_soft` 0.1 mm = 0.76 mu, 40 % | 7000 – 1600000 |  |
| 10–15 | `"n_obs" >= 5 AND "n_species" >= 10 AND "n_species" <= 15` | `([n_obs] >= 5 AND [n_species] >= 10 AND [n_species] <= 15)` | Simple fill `seq_ember_3`<br>Stroke `ink_soft` 0.1 mm = 0.76 mu, 40 % | 7000 – 1600000 |  |
| 16–25 | `"n_obs" >= 5 AND "n_species" >= 16 AND "n_species" <= 25` | `([n_obs] >= 5 AND [n_species] >= 16 AND [n_species] <= 25)` | Simple fill `seq_ember_4`<br>Stroke `ink_soft` 0.1 mm = 0.76 mu, 40 % | 7000 – 1600000 |  |
| 26 or more | `"n_obs" >= 5 AND "n_species" >= 26 AND "n_species" <= 9999` | `([n_obs] >= 5 AND [n_species] >= 26 AND [n_species] <= 9999)` | Simple fill `seq_ember_5`<br>Stroke `ink_soft` 0.1 mm = 0.76 mu, 40 % | 7000 – 1600000 |  |
| Fewer than 5 records | `"n_obs" BETWEEN 1 AND 4` | `([n_obs] >= 1 AND [n_obs] <= 4)` | Line pattern fill `nodata_hatch` 0.12 mm = 0.91 mu, spacing 1.0 mm = 7.56 mu, 45°, 69 %, clip lines to shape<br>Stroke `nodata_hatch` 0.12 mm = 0.91 mu, dash 0.8/0.5 mm = 6.05/3.78 mu, 59 % | 7000 – 1600000 |  |

**`obs_effort`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| 1–4 | `"n_obs" >= 1 AND "n_obs" <= 4` | `([n_obs] >= 1 AND [n_obs] <= 4)` | Simple fill `effort_1`<br>Stroke `paper` 0.1 mm = 0.76 mu | 7000 – ∞ |  |
| 5–9 | `"n_obs" >= 5 AND "n_obs" <= 9` | `([n_obs] >= 5 AND [n_obs] <= 9)` | Simple fill `effort_2`<br>Stroke `paper` 0.1 mm = 0.76 mu | 7000 – ∞ |  |
| 10–24 | `"n_obs" >= 10 AND "n_obs" <= 24` | `([n_obs] >= 10 AND [n_obs] <= 24)` | Simple fill `effort_3`<br>Stroke `paper` 0.1 mm = 0.76 mu | 7000 – ∞ |  |
| 25–49 | `"n_obs" >= 25 AND "n_obs" <= 49` | `([n_obs] >= 25 AND [n_obs] <= 49)` | Simple fill `effort_4`<br>Stroke `paper` 0.1 mm = 0.76 mu | 7000 – ∞ |  |
| 50 or more | `"n_obs" >= 50 AND "n_obs" <= 999999` | `([n_obs] >= 50 AND [n_obs] <= 999999)` | Simple fill `effort_5`<br>Stroke `paper` 0.1 mm = 0.76 mu | 7000 – ∞ |  |


`obs_effort` reads the same table as `obs_hex` and is `STATUS OFF` in the Mapfile: it is drawn only in insets (QGIS: its own map theme "effort"; `P-WMS`: a separate WMS layer, never in the default layer list).

### 6.8 Sensor stations (IoT, environmental monitoring)

- **Shape = station type** (circle water, square air, triangle soil, diamond weather), from the field `symbol`. **Fill = latest value class** 1–5 from `seq_brand` (or a project ramp from 4.5). **Hollow marker** (`paper` fill, `n5` outline) = no reading within 2 × the reporting interval (`stale = 1`). Status is therefore never colour alone.
- Value classes and staleness are computed in a database view, so QGIS and MapServer read the same field. PostGIS example:

```sql
CREATE OR REPLACE VIEW sensors_latest AS
SELECT s.station_id, s.station_type,
       CASE s.station_type WHEN 'water' THEN 'circle' WHEN 'air' THEN 'square'
                           WHEN 'soil' THEN 'triangle' ELSE 'diamond' END AS symbol,
       m.variable, m.value, m.unit, to_char(m.observed_at AT TIME ZONE 'UTC', 'YYYY-MM-DD"T"HH24:MI:SS"Z"') AS observed_at,
       width_bucket(m.value, t.breaks) AS value_class,                       -- breaks: numeric[] of 4 inner breaks
       (now() - m.observed_at > 2 * s.report_interval)::int AS stale,
       s.geom
FROM stations s
JOIN LATERAL (SELECT * FROM measurements WHERE station_id = s.station_id ORDER BY observed_at DESC LIMIT 1) m ON true
JOIN variable_thresholds t USING (variable);
```

  `variable_thresholds.breaks` per variable: `[TBD: needs the variable list and the legal or scientific thresholds for each (e.g. nitrate, water temperature, PM2.5)]`. When a threshold is a legal limit, use `div_coolwarm` with the limit as midpoint instead of `seq_brand`.
- Values beside the marker (`thematic_value` role, value + unit) only at B1–B2.

**`sensors`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Value class 1 | `"stale" = 0 AND "value_class" = 1` | `("[stale]" = "0" AND [value_class] = 1)` | Simple marker data-defined shape from field `symbol` 3.0 mm = 22.68 mu, fill `seq_brand_1`, stroke `ink` 0.3 mm = 2.27 mu | 0 – 1600000 |  |
| Value class 2 | `"stale" = 0 AND "value_class" = 2` | `("[stale]" = "0" AND [value_class] = 2)` | Simple marker data-defined shape from field `symbol` 3.0 mm = 22.68 mu, fill `seq_brand_2`, stroke `ink` 0.3 mm = 2.27 mu | 0 – 1600000 |  |
| Value class 3 | `"stale" = 0 AND "value_class" = 3` | `("[stale]" = "0" AND [value_class] = 3)` | Simple marker data-defined shape from field `symbol` 3.0 mm = 22.68 mu, fill `seq_brand_3`, stroke `ink` 0.3 mm = 2.27 mu | 0 – 1600000 |  |
| Value class 4 | `"stale" = 0 AND "value_class" = 4` | `("[stale]" = "0" AND [value_class] = 4)` | Simple marker data-defined shape from field `symbol` 3.0 mm = 22.68 mu, fill `seq_brand_4`, stroke `ink` 0.3 mm = 2.27 mu | 0 – 1600000 |  |
| Value class 5 | `"stale" = 0 AND "value_class" = 5` | `("[stale]" = "0" AND [value_class] = 5)` | Simple marker data-defined shape from field `symbol` 3.0 mm = 22.68 mu, fill `seq_brand_5`, stroke `ink` 0.3 mm = 2.27 mu | 0 – 1600000 |  |
| No current reading | `"stale" = 1` | `("[stale]" = "1")` | Simple marker data-defined shape from field `symbol` 3.0 mm = 22.68 mu, fill `paper`, stroke `n5` 0.3 mm = 2.27 mu | 0 – 1600000 |  |


### 6.9 Continuous measured surfaces (interpolated rasters)

| Item | QGIS | MapServer |
|---|---|---|
| Renderer | Singleband pseudocolour, **Interpolation: Discrete**, classes = the ramp from 4.5, breaks rounded as in 6.7 rule 4 or fixed thresholds | `CLASS` per break: `EXPRESSION ([pixel] >= a AND [pixel] < b)`, `STYLE COLOR` = ramp class |
| Resampling | Bilinear (zoomed in), Average (zoomed out) | `PROCESSING "RESAMPLE=BILINEAR"` |
| Uncertainty | separate mask raster (1 = standard error above `[TBD: threshold per variable]`) drawn above: paletted, 1 → `paper` at 60 % | `CLASS EXPRESSION ([pixel] = 1) STYLE COLOR <paper> OPACITY 60 END` |
| Isolines (optional) | `gdal_contour` at the class breaks, `ink_soft` 0.15 mm (1.13 mu), labels `contour_label` | `STYLE COLOR <ink_soft> WIDTH 1.13` |
| Sample points | shown as `ink` dots 0.8 mm (6.05 mu) so readers see where the surface is supported | `SYMBOL "circle" SIZE 6.05` |

### 6.10 Choropleth maps (statistics per administrative unit)

- Only rates, proportions or densities (`value = numerator / denominator`); counts go to proportional symbols (6.11).
- Classes ≤ 5 (7 at most), from the sequential or diverging ramp; method (quantile, natural breaks, equal interval, manual) and breaks stated in the legend. `value_class` is computed in the data.
- Unit outlines `paper` 0.2 mm (1.51 mu), so neighbouring classes stay separate; the administrative boundary layer (6.4) above.
- No data (`value_class = 0`): `nodata_hatch` hatching exactly as in 6.7.

| Class | QGIS rule | MapServer `EXPRESSION` | Symbol |
|---|---|---|---|
| 1…N | `"value_class" = i` | `([value_class] = i)` | fill ramp class i; stroke `paper` 0.2 mm = 1.13 mu |
| No data | `"value_class" = 0` | `([value_class] = 0)` | hatch `nodata_hatch` 0.12 mm = 0.68 mu, spacing 1.0 mm = 5.67 mu, 45°, 69 % |

### 6.11 Proportional symbols (counts)

- Circle **area** proportional to the value: diameter_mm = 12 × √(value / v_ref), where v_ref is the largest value shown in the legend (fixed for a map series so sizes compare); minimum 1.5 mm.
- `size_mm` and `size_mu` (= size_mm × 7.5591) are computed in the data. QGIS: Simple marker, Size data-defined by field `size_mm`, unit Millimeters. MapServer: `SIZE [size_mu]`.
- Fill: class 4 of the map's ramp at 70 %; stroke `paper` 0.3 mm (2.27 mu).
- Order: largest drawn first (QGIS: Symbology ▸ Advanced ▸ Control feature rendering order, `"value"` descending; MapServer: the PostGIS `DATA` query ends with `ORDER BY value DESC`).
- Legend: three nested circles at v_ref, v_ref/4 and v_ref/16 (round numbers).

### 6.12 Routes and transects

**`routes`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Route | `"kind" IN ('route','transect')` | `("[kind]" IN "route,transect")` | Simple line `paper` 1.4 mm = 10.58 mu, round cap/join<br>Simple line `accent_terracotta` 0.8 mm = 6.05 mu, round cap/join<br>Marker line every 25 mm = 188.98 mu, chevron 1.6 mm = 12.09 mu `paper`, rotate with line | 0 – 160000 |  |


The chevrons point in the digitised direction; digitise routes in walking order.

### 6.13 Learning stations and numbered points

**`stations`**

| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Station | `"num" IS NOT NULL` | `("[num]" != "")` | Simple marker circle 4.0 mm = 30.24 mu, fill `ink`, stroke `paper` 0.3 mm = 2.27 mu | 0 – 160000 |  |


The number sits centred in the marker (`station_number` role, `paper` on `ink`, 8.3 : 1 or better in every theme). The station list (number, name) goes in the layout or the web feature info, never as a crowded set of labels.

### 6.14 Labels and collisions

- Priority order (high → low): hero values (9) · city (10) · town (8) · large water (7) · rivers (6) · peaks, lakes, large landforms (5) · villages, protected areas (4) · admin areas, streams (3) · hamlets, road refs (2) · contours, small landforms (1).
- One name per feature: QGIS "Merge connected lines to avoid duplicate labels" on for rivers and roads; MapServer: one feature per named river in the data (dissolve by name beforehand, as Kosiv does).
- Labels never cross the neatline or the map frame; in `P-WMS`, labels near tile edges are suppressed (`labelcache_map_edge_buffer -10`, 10.5) and MapCache meta-tiles prevent cut labels.
- Label masks (QGIS ▸ Labels ▸ Mask) are tier Q; the tier-P equivalent is the buffer.
- Contour labels are not drawn over hero polygons (Kosiv): QGIS rule `NOT overlay_intersects('obs_hex', "n_obs" > 0)` (tier Q); for `P-WMS` contour labels are switched off at the hero's scale band.

### 6.15 SLD

SLD is an **exchange** format (importing into QGIS via Layer Properties ▸ Style ▸ Load Style, or offering styles to third-party clients). The Mapfile is authoritative for MapServer and the `.qml` for QGIS; both are generated from this document. SLD 1.0 cannot express hatch spacing, label tracking, symbol levels or rule-based scale bands portably: those layers have no SLD. Example for the coloured classes of `obs_hex` (theme T2):

```xml
<?xml version="1.0" encoding="UTF-8"?>
<StyledLayerDescriptor version="1.0.0" xmlns="http://www.opengis.net/sld"
    xmlns:ogc="http://www.opengis.net/ogc" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://www.opengis.net/sld http://schemas.opengis.net/sld/1.0.0/StyledLayerDescriptor.xsd">
  <NamedLayer><Name>obs_hex</Name><UserStyle><Title>Species recorded per hexagon (cartospec 1.0.0, T2)</Title>
    <FeatureTypeStyle>
      <!-- one Rule per class; breaks from class_breaks.txt; example: Kosiv 2026-12-08 -->
      <Rule><Name>1-5</Name>
        <ogc:Filter><ogc:And>
          <ogc:PropertyIsGreaterThanOrEqualTo><ogc:PropertyName>n_obs</ogc:PropertyName><ogc:Literal>5</ogc:Literal></ogc:PropertyIsGreaterThanOrEqualTo>
          <ogc:PropertyIsBetween><ogc:PropertyName>n_species</ogc:PropertyName>
            <ogc:LowerBoundary><ogc:Literal>1</ogc:Literal></ogc:LowerBoundary><ogc:UpperBoundary><ogc:Literal>5</ogc:Literal></ogc:UpperBoundary>
          </ogc:PropertyIsBetween></ogc:And></ogc:Filter>
        <MaxScaleDenominator>1600000</MaxScaleDenominator>
        <PolygonSymbolizer>
          <Fill><CssParameter name="fill">#EBC783</CssParameter></Fill>
          <Stroke><CssParameter name="stroke">#405064</CssParameter><CssParameter name="stroke-width">0.36</CssParameter>
                  <CssParameter name="stroke-opacity">0.40</CssParameter></Stroke>
        </PolygonSymbolizer></Rule>
      <!-- classes 2-5: same structure, fill #DDA05F, #C77543, #A44B30, #6F2A21 -->
    </FeatureTypeStyle></UserStyle></NamedLayer>
</StyledLayerDescriptor>
```

SLD widths are in screen pixels of the OGC standard size 0.28 mm: px = mm ÷ 0.28 (0.1 mm → 0.36). `[TBD: generator spec_to_sld.py to write the SLD of every tier-P layer from gen_mapfile.py data.]`

---

## 7. Terrain and base mapping

**Rule: the base recedes, the subject advances.** Relief, land cover and water fills are context: low chroma, no labels unless they orient the reader, never in the legend.

### 7.1 Elevation sources

| Source | Resolution | Licence and attribution | Use |
|---|---|---|---|
| Copernicus DEM GLO-30 / GLO-90 | 30 m / 90 m | Free licence; credit: "© DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018 provided under COPERNICUS by the European Union and ESA; all rights reserved". It is a **surface model** (trees, buildings): smooth it before shading (7.2) | default worldwide (Kosiv GLO-30, Adelaide GLO-90) |
| Brandenburg DGM 1 m (LGB) | 1 m | Datenlizenz Deutschland – Namensnennung 2.0; credit "© GeoBasis-DE/LGB (year), dl-de/by-2-0, Daten geändert" | Brandenburg projects at B1–B3 (terrain model, no smoothing for trees needed) |
| Other national terrain models | — | `[TBD: per country, licence checked before use]` | — |

### 7.2 Hillshade recipe (baked tint, all products)

The relief is a **tint baked into an RGBA GeoTIFF**: the theme's shadow colour on shaded slopes, transparent on flat ground, white on lit slopes. QGIS and MapServer display the same file without any blend mode, so print PDFs stay vector and the web looks like print. (Replaces Kosiv's Multiply 30 % and generalises Adelaide's tint, Appendix A.)

| Step | Value |
|---|---|
| 1. Resample DEM to the display cell size (3.4) | cubic spline: `gdalwarp -r cubicspline -tr <cell> <cell> -t_srs <storage CRS> dem.tif dem_display.tif` |
| 2. Smooth (surface models only) | Gaussian filter, σ = 0.8 mm × S / 1000 m (40 m at 1:50 000, Kosiv): `scripts/smooth_hillshade.py` of the Kosiv project is the reference implementation (`scipy.ndimage.gaussian_filter`) |
| 3. Hillshade | multidirectional, altitude 45°, z-factor from the table below: `gdaldem hillshade -multidirectional -alt 45 -z <z> -compute_edges dem_smooth.tif hillshade.tif` |
| 4. Statistics | p2, median and p98 of `hillshade.tif` inside the frame: `python3 -c "import numpy as n;from osgeo import gdal;a=gdal.Open('hillshade.tif').ReadAsArray().astype(float);a=a[a>0];print(*n.percentile(a,[2,50,98]).round())"` |
| 5. Colour table `relief_tint.txt` | `nv 0 0 0 0` · `0 <shadow r g b> 89` · `<p2> <shadow r g b> 89` · `<median> 255 255 255 0` · `<p98> 255 255 255 64` · `255 255 255 255 64` (alpha 89 = 35 % shadow, 64 = 25 % light) |
| 6. Bake | `gdaldem color-relief -alpha -of COG -co COMPRESS=DEFLATE hillshade.tif relief_tint.txt relief_tint.tif` |
| 7. Display | QGIS: Multiband colour (R 1, G 2, B 3, alpha band 4), resampling Bilinear / Average, blend Normal, opacity 100 %. MapServer: `PROCESSING "RESAMPLE=BILINEAR"`, `PROCESSING "BANDS=1,2,3,4"` (Appendix C, layer `relief`) |

Shadow colour (step 5) = the theme's relief shadow (4.2): T1 `11 37 69`, T2 `43 40 36`, T3 `62 49 40`.

| Relief of the map area | z-factor B2–B3 | z-factor B4–B5 |
|---|---|---|
| mountains (local relief > 600 m) | 1.0 | 1.5 |
| hills (150–600 m) | 1.5 | 2.0 |
| lowland (< 150 m, e.g. Brandenburg) | 2.0 | 3.0 (Adelaide) |

**Review rule:** in the 100 % view of the exported PDF, the relief must not grey the washes or compete with the hero (Kosiv Stage 4: Multiply 45 % was too heavy, 30 % right). If it does, lower the alphas in steps of 13 (5 %); never raise them above 89 / 64.

### 7.3 Contours

Contours come from the **unsmoothed** DEM (`gdal_contour -a elev -i <interval> dem_display.tif contours.gpkg`), then simplified (0.1 mm × S / 1000 m) and smoothed (`native:smoothgeometry`, 3 iterations, offset 0.25). Index contour = every 5th line (`is_index = 1`).

| Scale | Lowland (< 150 m relief) | Hills | Mountains |
|---|---|---|---|
| 1:10 000 | 1 m (index 5 m) | 2.5 m (12.5 m) | 5 m (25 m) |
| 1:25 000 | 2.5 m (12.5 m) | 5 m (25 m) | 10 m (50 m) |
| 1:50 000 | 5 m (25 m) | 10 m (50 m) | 50 m (250 m) (Kosiv) |
| 1:100 000 | 10 m (50 m) | 20 m (100 m) | 100 m (500 m) |
| B4, B5 | no contours; relief tint only (Adelaide) | | |

| Line | QGIS | MapServer |
|---|---|---|
| Index contour | `contour` token 0.20 mm, 75 % | `COLOR <contour> WIDTH 1.51 OPACITY 75` |
| Contour | `contour` token 0.10 mm, 47 % | `COLOR <contour> WIDTH 0.76 OPACITY 47` |
| Label | index contours only, `contour_label` role, curved on line, every 60 mm, uphill-reading | `ANGLE FOLLOW`, `REPEATDISTANCE 454`, `TEXT "[elev]"` |

Contours never look like roads: thinner than the thinnest road of the band and transparent (Kosiv Stage 4).

### 7.4 Base layer styling summary

| Layer | Opacity | Labels | Legend |
|---|---|---|---|
| Land cover | 100 % (washes are already light) | no | only when land cover is the hero |
| Water fills | 100 % | names (6.1) | no |
| Relief tint | baked alpha (7.2) | no | no |
| Contours | 47 % / 75 % | index only | no |
| External base maps (WMS of a mapping agency, e.g. TopPlusOpen) | only in `P-WEBMAP` as a switchable background, never under a print map | their own | attribution only |

---

## 8. Interactive maps (Mapbender)

### 8.1 Stack decision

| Situation | Map server behind Mapbender |
|---|---|
| All published layers are tier P (6.0.1) | **MapServer 8.6** (default): fast, stable, styles from Appendix C |
| A published layer needs tier Q in the web (rare) | QGIS Server of the same or a newer version than the desktop that saved the project (Docker tag `qgis/qgis-server:3.44` for 3.44 projects); route A below |
| Client already runs one of them | the client's server; this spec still applies |

- **Route A (QGIS Server):** QGIS2Mapbender plugin (WhereGroup; 1.2.2 current, check its QGIS version range before installing) uploads the project and creates the application through the Mapbender API. Server needs Mapbender ≥ 4.1.3, `api_upload_dir` configured, a template application with a layerset `main`, and a user with `access_api`, `upload_files`, `view_sources`.
- **Route B (MapServer, default):** the Mapfile is generated (Appendix C), the WMS registered by console and the application imported from a YAML file (8.4, 8.5).
- Mapbender version: **5.0.x** (5.0.2 current, 2026-10-21). Note for 5.0: source definitions use the key `type` instead of `class`; the Copyright element is merged into the HTML element; Sass variables became CSS variables. Check `docs/UPGRADING.md` of github.com/mapbender/mapbender before each upgrade.

### 8.2 Standard elements and required values

Option **key names** are taken from an export of a reference application on the target server (`bin/console mapbender:application:export <slug> --format=yaml`), never guessed. The **values** below are fixed by this spec.

| Element | Class (verify in the export) | Region | Required values |
|---|---|---|---|
| Map | `Mapbender\CoreBundle\Element\Map` | content | layerset `main`; srs = storage CRS (3.1) if it has an EPSG code, else `EPSG:3857`; otherSrs `EPSG:3857`, `EPSG:4326` (and the storage CRS); scales = ladder 3.2 from 1:2 500 000 to 1:1 000 (or the project's subset); start extent = bbox of `frame_web`; max extent = start extent + 20 % on each side; tile size 512 |
| Layer tree | `Mapbender\CoreBundle\Element\Layertree` | sidepane | layer titles = `wms_title` (language of the application); hero group first and open; base layers last; `obs_effort` and other inset layers not listed |
| Legend | `Mapbender\CoreBundle\Element\Legend` | sidepane | hero layers only (GetLegendGraphic of MapServer, 10.4); layer titles shown |
| Feature info | `Mapbender\CoreBundle\Element\FeatureInfo` | toolbar | only layers with `GetFeatureInfo` enabled (aggregates, sensors, stations); max. 10 features; highlight colour `highlight` `#E69F00`, 2 px |
| Scale bar | `Mapbender\CoreBundle\Element\ScaleBar` | content (bottom left) | metric; max width 200 px |
| Scale display | `Mapbender\CoreBundle\Element\ScaleDisplay` | footer | prefix "1 :" with thin space thousands separator |
| Coordinates | `Mapbender\CoreBundle\Element\CoordinatesDisplay` | footer | storage CRS, 0 decimals for metric CRS, 5 for EPSG:4326 |
| Overview | `Mapbender\CoreBundle\Element\Overview` | content (bottom right) | layerset `overview` = `landcover` + `water_polygons` only; collapsed on start |
| Print | `Mapbender\PrintBundle\Element\PrintClient` | toolbar | templates A4 portrait / landscape, A3 landscape `[TBD: print templates .odg/.pdf with the 5.2 roles and the credits field]`; quality 150 and 300 dpi; scales from the ladder; legend on; credits text = 11.2 template |
| Search | `Mapbender\CoreBundle\Element\SimpleSearch` | toolbar | `[TBD: geocoder; public Nominatim only within the OSMF usage policy (max. 1 request/s, identifying User-Agent)]` |
| Geolocation | `Mapbender\CoreBundle\Element\GpsPosition` | toolbar | only for field-use applications; no automatic start; zoom to accuracy |
| Credits | `Mapbender\CoreBundle\Element\HTMLElement` (5.0: includes Copyright) | footer | every data source of the visible layers + fonts (11.2), always visible, links to the licences |

### 8.3 UI styling

The web UI uses the same tokens and fonts as print. Fonts are self-hosted WOFF2 under `public/fonts/cartospec/` (5.3), never loaded from a CDN. Stylesheet for theme T2 (T1 / T3: replace the values from 4.4); paste into Backend ▸ Applications ▸ ⟨application⟩ ▸ CSS:

```css
/* cartospec 1.0.0, theme T2 */
@font-face { font-family: "Source Sans 3"; font-weight: 400; font-style: normal; font-display: swap;
  src: url("/fonts/cartospec/SourceSans3-Regular.woff2") format("woff2"); }
@font-face { font-family: "Source Sans 3"; font-weight: 400; font-style: italic; font-display: swap;
  src: url("/fonts/cartospec/SourceSans3-It.woff2") format("woff2"); }
@font-face { font-family: "Source Sans 3"; font-weight: 600; font-style: normal; font-display: swap;
  src: url("/fonts/cartospec/SourceSans3-Semibold.woff2") format("woff2"); }
:root {
  --cs-paper: #F7F3E7; --cs-ink: #2B2824; --cs-ink-soft: #405064;
  --cs-n1: #F2F1EC; --cs-n2: #DCDAD3; --cs-n6: #45423C; --cs-n7: #26241F;
  --cs-highlight: #E69F00; --cs-accent: #B5643C;
  /* Mapbender 5 variables (names from docs/UPGRADING.md) */
  --sidepane-background-color: var(--cs-n1);
  --sidepane-text-color: var(--cs-n7);
  --sidepane-border-color: var(--cs-n2);
  /* [TBD: map toolbar, button and popup variables after reading the Mapbender 5.0 core stylesheet] */
}
body, .mb-element, .popup, input, button, select { font-family: "Source Sans 3", sans-serif; font-size: 14px; }
```

UI text: `n7` on `n1` = 13.7 : 1, `n6` on `n1` = 8.9 : 1 (WCAG AA for all sizes). Minimum UI font size 13 px; map labels follow 5.2 (≥ 11 px).

### 8.4 Application skeleton (YAML for `mapbender:application:import`)

Values marked `«…»` are filled from the project; keys marked `# verify` are checked against the reference export (8.2).

```yaml
parameters:
  applications:
    «gen_project_product_v2»:
      title: "«Project title» – «product» (generated, cartospec 1.0.0)"
      description: "«one sentence: what, where, data date»"
      published: false                       # a human publishes after section 12
      template: Mapbender\CoreBundle\Template\Fullscreen
      layersets:
        main:
          «project»_wms:
            type: wms                        # Mapbender 5: 'type' replaces 'class'
            title: "«Project» WMS"
            url: "https://«host»/ows/«project»?"   # public, no credentials
            version: "1.3.0"
            format: image/png
            info_format: text/html
            transparent: true
            tiled: false                     # verify
            opacity: 100
            layers:                          # verify structure in export
              obs_hex: { name: obs_hex, title: "Species recorded per hexagon", visible: true, queryable: true }
              roads:   { name: roads, title: "Roads", visible: true, queryable: false }
              landcover: { name: landcover, title: "Land cover", visible: true, queryable: false }
        overview:
          «project»_overview: { type: wms, title: "Overview", url: "https://«host»/ows/«project»?", version: "1.3.0", format: image/png, layers: { landcover: { name: landcover } } }
      elements:
        content:
          map:
            class: Mapbender\CoreBundle\Element\Map
            layersets: [main]                # verify: 'layerset' or 'layersets'
            srs: "EPSG:25833"
            otherSrs: ["EPSG:3857", "EPSG:4326"]
            extents:
              start: [«xmin», «ymin», «xmax», «ymax»]
              max:   [«xmin − 20 %», «ymin − 20 %», «xmax + 20 %», «ymax + 20 %»]
            scales: [2500000, 1000000, 500000, 250000, 100000, 50000, 25000, 10000, 5000, 2500, 1000]
            tileSize: 512
          scalebar: { class: Mapbender\CoreBundle\Element\ScaleBar, target: map }
          overview: { class: Mapbender\CoreBundle\Element\Overview, target: map, layerset: overview }
        sidepane:
          layertree: { class: Mapbender\CoreBundle\Element\Layertree, title: "Layers", target: map }
          legend:    { class: Mapbender\CoreBundle\Element\Legend, title: "Legend", target: map }
        toolbar:
          featureinfo: { class: Mapbender\CoreBundle\Element\FeatureInfo, title: "Information", target: map }
          print:       { class: Mapbender\PrintBundle\Element\PrintClient, title: "Print", target: map }
        footer:
          scaledisplay: { class: Mapbender\CoreBundle\Element\ScaleDisplay, target: map }
          coordinates:  { class: Mapbender\CoreBundle\Element\CoordinatesDisplay, target: map }
          credits:      { class: Mapbender\CoreBundle\Element\HTMLElement, content: "«credits HTML from 11.2»" }
```

### 8.5 Service registration and generated applications (rules for scripts and agents)

1. **Console only, no database writes.** Mapbender tables are never written with SQL or edited with `psql`. Everything goes through `bin/console` or the backend.
2. **Register a WMS:** validate, then add, then note the source id:
   `bin/console mapbender:wms:parse:url --validate "https://«host»/ows/«project»?SERVICE=WMS&REQUEST=GetCapabilities&VERSION=1.3.0" && bin/console mapbender:wms:add "https://«host»/ows/«project»?SERVICE=WMS&REQUEST=GetCapabilities&VERSION=1.3.0"`
   After a Mapfile change: `bin/console mapbender:wms:reload:url «id» "«same URL»"`; check with `bin/console mapbender:wms:show «id»`.
3. **Applications:** generated YAML is imported, never copied into `config/applications/` (a console-format YAML is not valid there): `bin/console mapbender:application:import «file».yaml`. Review copy: `bin/console mapbender:application:export «slug» --format=yaml > «slug».export.yaml`. Variants: `bin/console mapbender:application:clone «slug»`.
4. **Naming:** slug `gen_«project»_«product»_v«spec MAJOR»`, characters `a–z 0–9 _`, ≤ 40; title as in 8.4; Mapfile alias = `«project»` (or `«project»_«lang»`, 9.5).
5. **Replacing an application:** import under a new slug (`…_v1b`), test, then switch links and delete the old one in the backend. Never overwrite a published application in place.
6. **Security:** generated applications reference only public WMS of our own MapServer. Sources that need credentials are registered by a human in the backend; credentials never appear in YAML, in the repository or in URLs. Where a source's URL or credentials must stay hidden, enable Mapbender's OWS proxy for that instance (`proxy: true`, verify key). `GetFeatureInfo` only for aggregated, sensor and station layers (10.4).
7. **Publication:** imported with `published: false`; a human sets it public after the checklist (section 12).

---

## 9. QGIS implementation standards

### 9.1 Project folder

```
<project>/
  README.md                     theme, font set, products, hero/supporting/context/left out, tiers, deviations, cartospec version
  <project>.qgz                 relative paths (Project ▸ Properties ▸ General ▸ Save paths: Relative)
  data/<project>.gpkg           all vector data, storage CRS, named layers; frames; i18n table
  data/raster/*.tif             COG (DEFLATE), storage CRS: dem_display, hillshade, relief_tint, landcover
  styles/<layer>.qml            tier P or Q style; styles/<layer>__web.qml tier-P fallback
  layouts/<product>.qpt         one per output
  scripts/build_project.py      builds the project; calls build_layout.py
  scripts/build_layout.py       complete layout, also runs on an existing project
  server/<project>.map  fontset.txt  symbols.sym  templates/<layer>.html  mapbender/<slug>.yaml
  exports/                      PDF / PNG / GeoTIFF of each release
  data_sources.txt              every fetch: date, query/URL, counts, licence
  class_breaks.txt              hero breaks per run
```

No temporary layers, no shapefiles, no absolute paths. Multi-user or server projects keep the data in PostGIS (same layer names).

### 9.2 Layer naming

- **Layer ids and GeoPackage table names:** English `snake_case` from 6.0.4 (`water_lines`, `obs_hex`). Scripts and macros find layers by these names.
- **Displayed layer names and legend labels:** in the map's language (Kosiv: Ukrainian legend, English layer ids).
- Groups: `Hero`, `Supporting`, `Context`, `Insets (layout only)` (switched off).

### 9.3 Styles and layouts as templates

- Every layer style is saved as `styles/<layer>.qml` (Layer Properties ▸ Style ▸ Save Style ▸ QGIS Layer Style File, categories: Symbology, Labels, Rendering) and loaded by `build_project.py`.
- Layouts are built by `scripts/build_layout.py` and saved as `layouts/<product>.qpt` (Layout ▸ Save as Template). Where a UBEC frame suits the map, start from the frame's `.qpt` in `ubec_qgis_frames/`, keep the map item id `Map` (the grids depend on it) and credit the frame (11.1).
- **Layout standard (every `P-SHEET`, `P-FIG`, `P-WEBIMG`):** neatline: double rule, outer 0.5 mm at 5 mm from the paper edge, inner 0.15 mm 1.2 mm inside it, locked; every other item ≥ 0.5 mm inside the inner line · honest title + subtitle (what, where, data source) · map frame(s) at a ladder scale; comparable frames share one scale and one scale bar · grid (km ticks in projected CRS, degrees in geographic), labels on outer edges only · legend for the hero only (plain patches where map symbols use geometry generators) · scale bar with round segments in the right units (label unit multiplier 1) + scale statement · north arrow to true north (2.5) · locator in internationally recognised borders (3.1) · effort inset and how-to-read note for citizen-science data · credits block (11.2). `P-WEBIMG` may drop title, legend and locator; never the credits.

### 9.4 Expression conventions

- Field names in double quotes, strings in single quotes: `"class" = 'river'`.
- Rule filters only from 6.0.2. Tier-Q expressions (`overlay_*`, `wave_randomized`, `geometry generators`) only in print styles.
- Project variables hold the parameters of a map: `@map_lang`, `@min_records` (default 5), `@hex_width_m`.
- Virtual fields are allowed for exploration; delivered and served layers get real fields (Kosiv: `n_obs`, `n_species`).

### 9.5 Multilingual maps

- English first; every name and every layout text can exist in several languages.
- **Feature names:** fields `name_<lang>` (from OSM `name:<lang>`); label expression `coalesce(attribute(@feature, 'name_' || @map_lang), "name")`.
- **Layout text:** a non-spatial table `i18n` (key, en, de, uk, pl, …) in the GeoPackage; text items use `[% attribute(get_feature('i18n', 'key', 'title'), @map_lang) %]`. One layout serves every language; set `@map_lang` (Project ▸ Properties ▸ Variables) and export.
- **MapServer:** one Mapfile per language, generated with `TEXT "[name_<lang>]"` and `wms_title` in that language, alias `«project»_«lang»`; MapServer's `ows_languages` / `wms_title.<iso639-2>` metadata carry the other languages in GetCapabilities.
- **Mapbender:** one application per language (`…_en`, `…_de`), or Mapbender's own UI translation where it covers the text.
- Fonts must cover every language of the project (5.1 test string).

### 9.6 Export settings per medium

| Medium | QGIS path | Settings |
|---|---|---|
| Print PDF (`P-SHEET`, printer or print shop) | Layout ▸ Export as PDF | Layout ▸ Layout Properties ▸ Export resolution **300 dpi**; "Always export as vectors" on; "Rasterize whole layout" off; Text export: "Always export text as text objects"; "Create geospatial PDF" off; Image compression: lossless. Colour: sRGB (Project ▸ Properties ▸ Colors ▸ colour model RGB, ICC profile sRGB IEC61966-2.1 `[TBD: verify the menu in 3.44]`). CMYK only after a test print at the printer (PDF/X conversion by the print shop). Full-bleed products: page enlarged by 3 mm per side, nothing important within 5 mm of the trim. |
| Report figure (`P-FIG`) | Layout ▸ Export as PDF or Image | PDF as above at the printed width; PNG 300 dpi, sRGB |
| Web image (`P-WEBIMG`) | Layout ▸ Export as Image | layout dpi = width_px ÷ (layout width mm ÷ 25.4) (Adelaide 190.5 dpi → 2880 × 1200 px); PNG, then `oxipng -o 4`; ≤ 1 MB for inline images, ≤ 3 MB for hero images; also WebP quality 85; alt text in the README |
| Georeferenced raster (`P-GEO`) | Processing ▸ Raster tools ▸ Convert map to raster (`native:rasterize`) | map units per pixel = 0.0847 mm × S / 1000 (300 dpi); then `gdal_translate -of COG -co COMPRESS=DEFLATE` |
| Geospatial PDF (`P-GEO`) | Layout ▸ Export as PDF ▸ "Create geospatial PDF" on | only on request; checked in a PDF viewer that reads it |

Before release: open every export at 100 % (section 12). A preview from test data is labelled "test data" in its file name.

---

## 10. MapServer implementation standards

### 10.1 Server CONFIG (MapServer 8: required)

```
CONFIG
  ENV
    MS_MAP_PATTERN "^/srv/mapserver/maps/[a-z0-9_]+\.map$"
    MS_ERRORFILE "/var/log/mapserver/ms_error.log"
  END
  MAPS
    "«project»" "/srv/mapserver/maps/«project».map"
  END
END
```

Services are called through the alias only (`/ows/«project»` → `mapserv?map=«project»`), never with a file path in the URL.

### 10.2 MAP level

| Setting | Value | Why |
|---|---|---|
| `PROJECTION` | `"init=epsg:«storage»"` or the PROJ string of a custom CRS (3.1) | |
| `UNITS` | `METERS` | |
| `RESOLUTION` / `DEFRESOLUTION` | **96 / 192** | widths and symbol sizes in mu (mm × 7.5591); label `SIZE` = pt × 2, an integer for half-point sizes; `OUTLINEWIDTH` per role from `halo_calibration.json` (Appendix F); MapServer scales to any output dpi (Mapbender print sends `map_resolution`) |
| `SIZE` / `MAXSIZE` | 1600 1131 / 8192 | MAXSIZE allows A3 print at 300 dpi tiles |
| `IMAGECOLOR` | theme `paper` | |
| `FONTSET` / `SYMBOLSET` | `"fontset.txt"` (5.3) / `"symbols.sym"` (Appendix D) | aliases fixed by this spec |
| `SHAPEPATH` | `"../data"` (relative) or a PostGIS `CONNECTION` per layer | |
| `OUTPUTFORMAT` | PNG `AGG/PNG`, `IMAGEMODE RGBA`, `TRANSPARENT ON`; JPEG `AGG/JPEG` quality 88 for opaque base requests | no palette PNG (8-bit) for thematic layers: it shifts token colours |
| `WEB METADATA` | see 10.3 | |

### 10.3 Service metadata (GetCapabilities quality)

Required in `WEB METADATA`: `ows_title`, `ows_abstract` (what, where, for whom, data date), `ows_onlineresource`, `ows_srs` (storage CRS, EPSG:3857, EPSG:4326), `ows_keywordlist`, `ows_contactorganization`, `ows_contactelectronicmailaddress`, `ows_accessconstraints`, `ows_fees`, `ows_enable_request "GetCapabilities GetMap GetLegendGraphic"`, `ows_languages` with `ows_title.<lang>` for each further language, `labelcache_map_edge_buffer "-10"`.

Required in each `LAYER METADATA`: `wms_title`, `wms_abstract`, `wms_attribution_title` and `wms_attribution_onlineresource` (11.1), `wms_enable_request` (adds `GetFeatureInfo` only where allowed), `gml_include_items` and `wms_include_items` (explicit list; empty for layers without feature info).

### 10.4 Layer rules

- `STATUS ON` for map layers, `OFF` for inset-only layers (`obs_effort`), `DEFAULT` never.
- Every layer has its own `PROJECTION` block.
- Opacity of a whole layer: `COMPOSITE OPACITY n END` (MapServer 8 removed `LAYER OPACITY`); opacity of one style: `STYLE OPACITY`; label colour with alpha as `"#RRGGBBAA"`.
- Rasters: `PROCESSING "RESAMPLE=NEAREST"` for categorical, `"RESAMPLE=BILINEAR"` for continuous and relief, `"BANDS=1,2,3,4"` for the RGBA relief tint; no `SCALE=AUTO` on categorical data.
- Layers that allow feature info have `GetFeatureInfo` in `wms_enable_request`, an explicit `gml_include_items` / `wms_include_items` list and a `TEMPLATE "templates/<layer>.html"` (MapServer answers GetFeatureInfo only for layers with a template; the template's first line is `<!-- MapServer Template -->` and it shows only the listed fields). Allowed: `obs_hex` → `n_obs,n_species`; `sensors` → station fields; `stations` → `num,name`; nothing else. Raw `obs` is never a layer.
- Road casings: separate layer in the same `GROUP` (6.5).
- Scale ranges: `MINSCALEDENOM` / `MAXSCALEDENOM` from 3.2, on the layer (band) and on classes (thresholds inside a band).
- Labels: `PARTIALS FALSE`, `BUFFER 8`, `PRIORITY` from 5.2, sizes from 5.2.

### 10.5 Caching (tiles)

- Thematic layers that change (sensors, recent records): uncached WMS.
- Base and slow layers: MapCache with a grid on the ladder. Resolutions (m/px, OGC 0.28 mm) = S × 0.00028: 700 · 280 · 140 · 70 · 28 · 14 · 7 · 2.8 · 1.4 · 0.7 · 0.28 for 1:2 500 000 … 1:1 000.
- Meta-tiles 4 × 4 with a meta-buffer of 20 px (labels not cut at tile edges), PNG 24-bit, `expires` 604 800 s (7 days) for base layers, 3 600 s for citizen-science aggregates.
- Grids: one in the storage CRS and `GoogleMapsCompatible` (EPSG:3857).

```xml
<grid name="cs_«storage_epsg»">
  <srs>EPSG:«storage_epsg»</srs><units>m</units>
  <extent>«xmin» «ymin» «xmax» «ymax»</extent>
  <resolutions>700 280 140 70 28 14 7 2.8 1.4 0.7 0.28</resolutions>
  <size>256 256</size>
</grid>
```

---

## 11. Attribution and licensing

### 11.1 Attribution line per source

| Source | Licence | Attribution line (print and web) | Link (web) |
|---|---|---|---|
| OpenStreetMap | ODbL 1.0 | © OpenStreetMap contributors | openstreetmap.org/copyright |
| Copernicus DEM GLO-30 / GLO-90 | Copernicus DEM licence | Relief: © DLR e.V. 2010–2014 and © Airbus Defence and Space GmbH 2014–2018, provided under COPERNICUS by the European Union and ESA; all rights reserved | spacedata.copernicus.eu |
| ESA WorldCover 2021 v200 | CC BY 4.0 | Land cover © ESA WorldCover project / Contains modified Copernicus Sentinel data (2021) processed by ESA WorldCover consortium | esa-worldcover.org |
| GBIF occurrence data | per record (CC0, CC BY, CC BY-NC); commercial products keep only CC0 and CC BY | GBIF.org (dd Month yyyy) GBIF Occurrence Download https://doi.org/10.15468/dl.«id» — or the DOI of a registered derived dataset `[TBD: register before publishing]` | gbif.org/derived-dataset |
| Natural Earth | public domain | Natural Earth (locator) | naturalearthdata.com |
| Natura 2000 (EEA) | CC BY 4.0, copyright holder DG Environment | Natura 2000 data: European Environment Agency / DG Environment, CC BY 4.0 | eea.europa.eu |
| LGB Brandenburg (DGM, ATKIS, ALKIS, DOP) | dl-de/by-2-0 | © GeoBasis-DE/LGB (year), dl-de/by-2-0, Daten geändert | govdata.de/dl-de/by-2-0 |
| BKG (VG250, DLM250, TopPlusOpen …) | dl-de/by-2-0 (TopPlusOpen: own wording) | © GeoBasis-DE / BKG (year of last data download) dl-de/by-2-0 — on the web "BKG" links to bkg.bund.de and "dl-de/by-2-0" to the licence text | bkg.bund.de |
| Own sensor / project data | `[TBD: needs owner and licence per project]` | «Organisation», «licence», «year» | — |
| Fonts | SIL OFL 1.1 | Fonts: Source Sans 3, Source Serif 4 (Adobe) — or Alegreya, Alegreya Sans (Huerta Tipográfica) — SIL OFL 1.1 | — |
| UBEC frame elements | CC BY-SA 4.0 | Map frame: UBEC (Ubuntu Bioregional Economic Commons), CC BY-SA 4.0, github.com/ubeccommon/ubec_qgis | — (for client work, tell the client the frame elements are BY-SA) |

### 11.2 Licence statement template (published maps)

```
Data: «source line 1»; «source line 2»; … Projection: «CRS name», EPSG:«code».
Fonts: «font set», SIL OFL 1.1. Map: «author», «organisation», «year». Licence of this map: «CC BY 4.0 | CC BY-SA 4.0 if a BY-SA element or ODbL-derived database is shared | all rights reserved».
```

Print: in the credits block, `credits` role (5.5 pt, never smaller; wrap rather than shrink). Web: the Mapbender HTML element (8.2) and `wms_attribution_*` per layer.

### 11.3 Provenance rule

Every rendered map can list its data provenance: each layer's source is in `data_sources.txt` (date, query or URL, record counts, licence) and in its `wms_attribution_*` metadata, and the credits block is generated from those entries. A layer without a provenance entry is not exported or served.

---

## 12. Quality checklist before release

Run on the **exported** files (PDF at 100 %, PNG at 100 %, live WMS / Mapbender), not on the canvas. Every item is pass / fail; any fail blocks the release.

| # | Check | How |
|---|---|---|
| 1 | Theme, font set, products, hero and tiers named in the README; cartospec version pinned | read README |
| 2 | Only tokens used | `python3 -I cartospec/tools/token_audit.py cartospec/tokens.json <project>.qgz styles/*.qml server/*.map` → all OK |
| 3 | Only allowed fonts in project and server | `unzip -p <project>.qgz '*.qgs' \| grep -o 'fontFamily="[^"]*"' \| sort -u` lists only the font set; `fc-list : family \| grep -Ei 'open sans\|roboto\|noto'` empty in `cartospec` folders |
| 4 | No text below 5.5 pt (print) / 11 px (web) | layout item list + 5.2 table |
| 5 | Label collisions: no overlapping labels, no label across the neatline or a frame edge | PDF at 100 % |
| 6 | Halos legible: every label crossing features has its buffer; no halo on empty paper | PDF at 100 % |
| 7 | Contrast: label colours from 4.4 contrast table (≥ 4.5 : 1) | table |
| 8 | Legend complete for the hero and matching the symbology (classes, breaks, hatch, "no records" note) | compare legend with layer style |
| 9 | Honest title and note ("recorded", effort inset, minimum records, method of class breaks) | read |
| 10 | CRS correct: storage CRS on every layer, project CRS = storage CRS | 13.4 steps 1–2 (each layer prints `ID["EPSG",«storage»]]`, each raster `EPSG:«storage»`) |
| 11 | Scale correct: map frame at a ladder scale, scale bar measured against a known distance, scale statement with sheet size | measure in the PDF |
| 12 | North arrow true north (where shown); grid labels on outer edges only | PDF |
| 13 | Locator uses the point-of-view Natural Earth file | layer source |
| 14 | Generalisation matches 3.4 for the band | spot checks |
| 15 | Attribution complete: one line per source in `data_sources.txt`, fonts, frame credit; DOI placeholders replaced | credits block vs `data_sources.txt` |
| 16 | Nothing sensitive served: no raw `obs`, no `species_list`, feature info only on allowed fields | `curl "<wms>?SERVICE=WMS&REQUEST=GetFeatureInfo&…&LAYERS=obs_hex&QUERY_LAYERS=obs_hex&INFO_FORMAT=text/plain"` shows only `n_obs`, `n_species` |
| 17 | Mapfile valid and renders | 13.4 steps 3–4 |
| 18 | Stack consistency: MapServer render vs QGIS export of the same extent and size, labels off, passes the image diff (mean ΔE₀₀ ≤ 3, p95 ≤ 10) | 13.4 step 5 |
| 19 | GetCapabilities complete: title, abstract, attribution and SRS for every layer | 13.4 step 6 |
| 20 | Mapbender app matches the QGIS export at one ladder scale (same layers, same order, same colours by eye; scale shown identical) and shows the credits | open both side by side |

---

## 13. Agent execution contract

This section is addressed to any AI agent that generates maps, styles or configuration from this document.

### 13.1 Fixed (never invent, never change)

- Colours: only tokens from Appendix B, in the theme the project README names. A colour not in Appendix B is an error (`token_audit.py`).
- Fonts: only the font sets and files of 5.1 and the FONTSET aliases of 5.3. Never download, install or reference any other font; never a Google font.
- Sizes: every mm / pt / mu value in sections 5–7; the type scale of 3.3.
- Scales: the ladder and thresholds of 3.2; map frames only at ladder scales.
- Symbol structure: the classes, expressions and layer order of section 6 and Appendix C.
- Licences and attribution lines: section 11. Never omit or shorten an attribution.
- `[TBD]` values: never filled by an agent. Stop and list them in the output.

### 13.2 Decided autonomously

- **Class breaks** fitted to the actual data distribution, by the method of 6.7 rule 4 (or the method the README names), within the specified ramp and class count, written to `class_breaks.txt` with counts per class.
- Number of classes between 3 and 7 where the README does not fix it, using the CVD-verified variants of 4.4.
- Generalisation tolerances computed from the paper thresholds of 3.4 for the map's scale.
- Hillshade statistics (p2, median, p98) and z-factor from 7.2.
- Label offsets in mu from 5.2 for marker sizes in section 6.
- Extents: `frame_web` bbox and the 20 % max extent for Mapbender (8.2).

### 13.3 Validated before any output is delivered

1. CRS of every layer = storage CRS; project CRS = storage CRS.
2. Schema of every layer = 6.0.4.
3. Licence and attribution present for every layer (11.3).
4. Token audit and font check pass (12 #2, #3).
5. Mapfile valid and rendering; image diff passes (13.4).
6. Checklist (section 12) run; results reported item by item, with what could not be checked and why (e.g. "not tested against live data").

### 13.4 Validation steps (exact commands)

```bash
# 1 schema and CRS of every vector layer
for l in $(ogrinfo -q -so data/«p».gpkg | awk -F': ' '{print $2}' | cut -d' ' -f1); do echo "[$l] $(ogrinfo -so data/«p».gpkg "$l" | grep -E '^Geometry: |^[a-z_]+: |^    ID\["EPSG",[0-9]+\]\]$' | sed 's/^ *//' | tr '\n' ' ')"; done
# 2 CRS of rasters
for r in data/raster/*.tif; do echo "$r $(gdalsrsinfo -o epsg "$r" | tr -d '\n')"; done
# 3 Mapfile against the MapServer 8 schema
python3 -I -c "import mappyfile,sys;e=mappyfile.validate(mappyfile.open(sys.argv[1]),version=8.0);print(e or 'valid');sys.exit(bool(e))" server/«p».map
# 4 render with MapServer (extent = frame_web bbox, size of the QGIS reference)
map2img -m server/«p».map -o /tmp/ms.png -s 1600 1131 -e «xmin» «ymin» «xmax» «ymax» -all_debug 1 2>&1 | grep -iE 'error|warn' ; test -s /tmp/ms.png
# 5 same extent and size from QGIS (labels off in both), then the image diff
#   QGIS reference (QGIS's Python), same styles as the Mapfile:
python3 cartospec/tools/spec_to_qgis.py cartospec/out/styles.json --gpkg «p».gpkg --rasters data/raster --render /tmp/qgis.png --extent «xmin» «ymin» «xmax» «ymax» --size 1600 1131 --no-labels
#   MapServer without labels: a copy of the Mapfile without its LABEL blocks (labels are compared visually, item 5 of section 12)
python3 -I cartospec/tools/image_diff.py /tmp/qgis.png /tmp/ms.png --paper "«theme paper hex»" --heatmap /tmp/diff.png
# 6 GetCapabilities: every layer has title, abstract, attribution
curl -s "https://«host»/ows/«p»?SERVICE=WMS&REQUEST=GetCapabilities&VERSION=1.3.0" > /tmp/caps.xml && xmllint --noout /tmp/caps.xml && \
xmllint --xpath "//*[local-name()='Layer'][*[local-name()='Name']][not(*[local-name()='Attribution'])]/*[local-name()='Name']/text()" /tmp/caps.xml   # must list only the service root and GROUP names (e.g. roads)
# 7 tokens and fonts
python3 -I cartospec/tools/token_audit.py cartospec/tokens.json «p».qgz styles/*.qml server/«p».map
```

`image_diff.py` and `token_audit.py` are in `cartospec/tools/` (tested on the reference Mapfile: an identical render gives ΔE 0 and passes; a colour off by 10 RGB levels passes the diff but fails the token audit; a wrong class colour fails both).

### 13.5 Reporting

An agent's delivery message states: which spec version was applied; the theme and font set; every autonomous decision of 13.2 with its values; every `[TBD]` met; the result of each validation step; what was not tested (live data, real fonts, printer).

---

## Appendix A. Review of the current projects (2026-12-09)

Findings from the Kosiv–Verkhovyna map (Stage 4, third round) and the Adelaide brand map, against this specification. "Correction" is the rule of this spec that replaces the current practice.

| # | Project | Finding | Principle | Correction in this spec |
|---|---|---|---|---|
| A1 | Adelaide | Built with **Open Sans**, a Google font, which the project rules exclude | 5.1 | Workhorse set (Source Sans 3 + Source Serif 4); rebuild with `--font "Source Sans 3"` |
| A2 | Adelaide | Credits at **4.4–4.8 pt**, below the 5.5 pt minimum | 2.3 | `credits` role 5.5 pt; wrap the credit text over more lines instead of shrinking it |
| A3 | Kosiv | Water names in `#4F7F8C` reach only **3.69 : 1** on `#F3EAD3` | 2.3 | T3 `water_text` = `#40707D` (4.57 : 1, same hue) |
| A4 | Kosiv vs Adelaide | Two different relief methods: Multiply 30 % (forces a rasterised map item in PDF, differs in MapServer) and a live tint | 2.8 | One method: baked RGBA tint (7.2), shadow ≤ 35 %, light ≤ 25 % |
| A5 | Kosiv | Hexagons, hatching and fills use geometry generators (`wave_randomized`) — tier Q, no web fallback | 2.8 | `obs_hex__web.qml` and the Mapfile classes of 6.7 before any web publication |
| A6 | Adelaide | Coastal band by an outer-glow effect — tier Q | 2.8 | `shallow_band` polygon as tier-P fallback (6.1) |
| A7 | both | Generalisation thresholds in ground units (Adelaide 0.12 km² lakes at 1:600 000; Kosiv 4 ha patches at 1:50 000), not comparable across scales | 3.4 | Paper thresholds (0.35 mm², 16 mm²) that reproduce both values |
| A8 | both | Text sizes only in pt; no mm or MapServer equivalent; several sizes not on half points (Adelaide 7.2, 5.6, 4.6 pt) | 2.8 | Role table 5.2 with pt, mm, mu; half-point sizes |
| A9 | both | No neutral grey scale, no categorical or diverging ramp, no CVD record | 2.7 | 4.4 neutrals, ramps and computed CVD table |
| A10 | Kosiv | `species_list` per 500 m hexagon exists in the GeoPackage | 2.9 | Never in a served layer (6.7 rule 7, 10.4); documented already in the Kosiv README |
| A11 | Kosiv | Index contours originally read like roads (fixed in Stage 4) | 2.2 | 7.3 contour widths and opacities, now binding |
| A12 | Adelaide | Custom LCC cannot be offered by Mapbender | 3.1 | Web in EPSG:3857 + EPSG:7854; LCC for print only |
| A13 | both | No Mapfile, Mapbender application or server metadata yet | 8, 10 | First publication follows Appendix C and 8.4–8.5 |
| A14 | Kosiv | Palette, fonts, honest title, effort inset, minimum records, neatline, locator in point-of-view borders | — | Kept as written: they define theme T3 and rules 6.7 and 9.3 |
| A15 | Adelaide | Brand palette from two inputs, coloured roads, scale statement "at A3", website layout by dpi | — | Kept: theme T1 derivation, T2 roads, 3.3 rules |

## Appendix B. Machine-readable tokens (`tokens.json`)

```json
{
 "version": "2.0.0",
 "themes": {
  "t1_brand_duotone": {
   "inputs": {
    "brand_dark": "#0B2545",
    "brand_light": "#8EC5E8"
   },
   "colors": {
    "brand_dark": "#0B2545",
    "brand_light": "#8EC5E8",
    "paper": "#F7FBFD",
    "sea": "#D0E7F5",
    "shallow": "#EEF6FC",
    "water_fill": "#B0D6EF",
    "dry": "#E6F2FA",
    "water_line": "#71A2C4",
    "water_text": "#4C7596",
    "ink": "#0B2545",
    "ink_soft": "#426889",
    "road_primary": "#1E3C5D"
   }
  },
  "t2_conventional": {
   "colors": {
    "paper": "#F7F3E7",
    "sea": "#A7D2ED",
    "shallow": "#D4E9F6",
    "water_fill": "#86BBDE",
    "water_line": "#618FB1",
    "water_text": "#426889",
    "dry": "#E8E9E0",
    "ink": "#2B2824",
    "ink_soft": "#405064",
    "contour": "#86684D",
    "lc_10_tree": "#A3C293",
    "lc_20_shrub": "#C7D2A2",
    "lc_30_grass": "#E2E7BF",
    "lc_40_crop": "#F2E9C8",
    "lc_50_built": "#DCCDC6",
    "lc_60_bare": "#ECE3D0",
    "lc_70_snow": "#FFFFFF",
    "lc_90_wetland": "#A8D2C8",
    "lc_95_mangrove": "#85B89E",
    "lc_100_moss": "#DFE5C6",
    "road_motorway": "#D8563F",
    "road_motorway_case": "#84291C",
    "road_trunk": "#EB9440",
    "road_trunk_case": "#96551A",
    "road_primary": "#F4D462",
    "road_primary_case": "#9A8226",
    "road_secondary": "#8A8072"
   }
  },
  "t3_field_journal": {
   "colors": {
    "paper": "#F3EAD3",
    "ink": "#3E3128",
    "ink_soft": "#7A6250",
    "forest": "#8C9A6B",
    "grassland": "#D6CF96",
    "water_line": "#4F7F8C",
    "water_fill": "#A8C3C1",
    "water_text": "#40707D",
    "accent": "#B5643C"
   }
  }
 },
 "neutral": {
  "n0": "#FFFFFF",
  "n1": "#F2F1EC",
  "n2": "#DCDAD3",
  "n3": "#B9B6AD",
  "n4": "#8F8B82",
  "n5": "#67635B",
  "n6": "#45423C",
  "n7": "#26241F"
 },
 "accent": {
  "accent_terracotta": "#B5643C",
  "alert": "#C23B22",
  "highlight": "#E69F00",
  "nodata_hatch": "#67635B"
 },
 "ramps": {
  "seq_ember_3": [
   "#EBC783",
   "#C06C3F",
   "#6F2A21"
  ],
  "seq_ember_4": [
   "#EBC783",
   "#D28950",
   "#A95133",
   "#6F2A21"
  ],
  "seq_ember_5": [
   "#EBC783",
   "#DDA05F",
   "#C77543",
   "#A44B30",
   "#6F2A21"
  ],
  "seq_ember_6": [
   "#EBC783",
   "#DEA261",
   "#CB7D48",
   "#B25C38",
   "#93402B",
   "#6F2A21"
  ],
  "seq_ember_7": [
   "#EBC783",
   "#E0A866",
   "#D28950",
   "#C06C3F",
   "#A95133",
   "#8D3C29",
   "#6F2A21"
  ],
  "seq_brand_3": [
   "#CCE5F5",
   "#5782A3",
   "#0B2545"
  ],
  "seq_brand_4": [
   "#CCE5F5",
   "#73A4C6",
   "#3C6182",
   "#0B2545"
  ],
  "seq_brand_5": [
   "#CCE5F5",
   "#80B4D6",
   "#5681A2",
   "#2E5172",
   "#0B2545"
  ],
  "seq_brand_6": [
   "#CCE5F5",
   "#91BFDD",
   "#6896B8",
   "#466E8F",
   "#274869",
   "#0B2545"
  ],
  "seq_brand_7": [
   "#CCE5F5",
   "#9BC5E1",
   "#73A4C6",
   "#5782A3",
   "#3C6182",
   "#224263",
   "#0B2545"
  ],
  "seq_green_3": [
   "#E3ECC0",
   "#7AA761",
   "#215C37"
  ],
  "seq_green_4": [
   "#E3ECC0",
   "#9BC07A",
   "#5D8D52",
   "#215C37"
  ],
  "seq_green_5": [
   "#E3ECC0",
   "#A9CA84",
   "#78A55F",
   "#4E804B",
   "#215C37"
  ],
  "seq_green_6": [
   "#E3ECC0",
   "#B7D293",
   "#8EB670",
   "#699758",
   "#467947",
   "#215C37"
  ],
  "seq_green_7": [
   "#E3ECC0",
   "#BED79A",
   "#9BC07A",
   "#7AA761",
   "#5D8D52",
   "#407444",
   "#215C37"
  ],
  "div_coolwarm_7": [
   "#2B5C83",
   "#6E9CC0",
   "#B9D3E6",
   "#F4F1E8",
   "#EDCB97",
   "#D58A4F",
   "#9A3F27"
  ],
  "div_coolwarm_5": [
   "#6E9CC0",
   "#B9D3E6",
   "#F4F1E8",
   "#EDCB97",
   "#D58A4F"
  ],
  "div_coolwarm_3": [
   "#B9D3E6",
   "#F4F1E8",
   "#EDCB97"
  ],
  "cat_okabe_ito_7": [
   "#E69F00",
   "#56B4E9",
   "#009E73",
   "#F0E442",
   "#0072B2",
   "#D55E00",
   "#CC79A7"
  ],
  "effort_5": [
   "#DCDAD3",
   "#B9B6AD",
   "#8F8B82",
   "#67635B",
   "#45423C"
  ]
 }
}
```

## Appendix C. Reference Mapfile (theme T2, generated, validated)

Generated by `gen_mapfile.py`; zero errors against the mappyfile MapServer 8.0 schema; rendered with `map2img` (MapServer 8.0.1) on synthetic test data at 1:25 000, 1:100 000 and 1:500 000 without errors; GetCapabilities parsed, and GetFeatureInfo on `obs_hex` returned only `n_obs` and `n_species` (text/html and text/plain) through `mapserv` with a MapServer 8 CONFIG file. Not yet rendered with MapServer 8.6 or with the real fonts (the test used DejaVu stand-ins for Source Sans / Source Serif and the real Alegreya Sans files). The hexagon class breaks are the Kosiv example; data paths and `[TBD]` metadata are placeholders.

```
MAP
  NAME "cartospec_example"
  # theme T2 conventional; generated by gen_mapfile.py from CARTOGRAPHIC_SPEC.md v1.2.0
  EXTENT 380000 5760000 480000 5840000
  UNITS METERS
  SIZE 1600 1131
  MAXSIZE 8192
  RESOLUTION 96
  DEFRESOLUTION 192
  IMAGECOLOR 247 243 231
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
  LAYER
    NAME "landcover"
    TYPE RASTER
    STATUS ON
    DATA "raster/landcover.tif"
    PROJECTION
      "init=epsg:25833"
    END
    PROCESSING "RESAMPLE=NEAREST"
    METADATA
      "wms_title" "Land cover"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "ESA WorldCover 2021 v200, CC BY 4.0"
      "wms_attribution_onlineresource" "https://esa-worldcover.org"
      "wms_enable_request" "GetMap GetLegendGraphic"
    END
    CLASS
      NAME "Tree cover"
      EXPRESSION ([pixel] = 10)
      STYLE
        COLOR 163 194 147
      END
    END
    CLASS
      NAME "Shrubland"
      EXPRESSION ([pixel] = 20)
      STYLE
        COLOR 199 210 162
      END
    END
    CLASS
      NAME "Grassland"
      EXPRESSION ([pixel] = 30)
      STYLE
        COLOR 226 231 191
      END
    END
    CLASS
      NAME "Cropland"
      EXPRESSION ([pixel] = 40)
      STYLE
        COLOR 242 233 200
      END
    END
    CLASS
      NAME "Built-up"
      EXPRESSION ([pixel] = 50)
      STYLE
        COLOR 220 205 198
      END
    END
    CLASS
      NAME "Bare or sparse vegetation"
      EXPRESSION ([pixel] = 60)
      STYLE
        COLOR 236 227 208
      END
    END
    CLASS
      NAME "Snow and ice"
      EXPRESSION ([pixel] = 70)
      STYLE
        COLOR 255 255 255
      END
    END
    CLASS
      NAME "Water"
      EXPRESSION ([pixel] = 80)
      STYLE
        COLOR 134 187 222
      END
    END
    CLASS
      NAME "Herbaceous wetland"
      EXPRESSION ([pixel] = 90)
      STYLE
        COLOR 168 210 200
      END
    END
    CLASS
      NAME "Mangroves"
      EXPRESSION ([pixel] = 95)
      STYLE
        COLOR 133 184 158
      END
    END
    CLASS
      NAME "Moss and lichen"
      EXPRESSION ([pixel] = 100)
      STYLE
        COLOR 223 229 198
      END
    END
  END
  LAYER
    NAME "water_polygons"
    TYPE POLYGON
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "water_polygons"
    PROJECTION
      "init=epsg:25833"
    END
    METADATA
      "wms_title" "Sea, lakes and river surfaces"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "© OpenStreetMap contributors, ODbL"
      "wms_attribution_onlineresource" "https://www.openstreetmap.org/copyright"
      "wms_enable_request" "GetMap GetLegendGraphic"
      "gml_include_items" "name,class"
      "wms_include_items" "name,class"
    END
    CLASS
      NAME "Sea"
      EXPRESSION ("[class]" = "sea")
      STYLE
        COLOR 167 210 237
      END
      STYLE
        OUTLINECOLOR 97 143 177
        WIDTH 0.91
      END
      LABEL
        FONT "sf4-italic"
        SIZE 20
        COLOR 66 104 137
        POSITION CC
        MINFEATURESIZE AUTO
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 7
        TEXT "[name]"
      END
    END
    CLASS
      NAME "Lake or river surface"
      EXPRESSION ("[class]" IN "lake,river,reservoir")
      STYLE
        COLOR 134 187 222
      END
      STYLE
        OUTLINECOLOR 97 143 177
        WIDTH 0.91
      END
      LABEL
        FONT "sf4-italic"
        SIZE 14
        COLOR 66 104 137
        POSITION CC
        MINFEATURESIZE AUTO
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 5
        TEXT "[name]"
      END
    END
    CLASS
      NAME "Intermittent or dry"
      EXPRESSION ("[class]" = "dry")
      STYLE
        COLOR 232 233 224
      END
      STYLE
        OUTLINECOLOR 97 143 177
        WIDTH 0.91
        PATTERN 7.56 4.54 END
        LINECAP BUTT
      END
    END
  END
  LAYER
    NAME "relief"
    TYPE RASTER
    STATUS ON
    DATA "raster/relief_tint.tif"
    PROJECTION
      "init=epsg:25833"
    END
    PROCESSING "RESAMPLE=BILINEAR"
    PROCESSING "BANDS=1,2,3,4"
    COMPOSITE
      OPACITY 100
    END
    METADATA
      "wms_title" "Relief shading"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "Copernicus DEM, © DLR e.V. / Airbus, provided under COPERNICUS by the EU and ESA"
      "wms_attribution_onlineresource" "https://spacedata.copernicus.eu"
      "wms_enable_request" "GetMap GetLegendGraphic"
    END
    CLASS
      NAME "Relief"
    END
  END
  LAYER
    NAME "contours"
    TYPE LINE
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "contours"
    PROJECTION
      "init=epsg:25833"
    END
    MAXSCALEDENOM 160000
    METADATA
      "wms_title" "Contours"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "Copernicus DEM, © DLR e.V. / Airbus, provided under COPERNICUS by the EU and ESA"
      "wms_attribution_onlineresource" "https://spacedata.copernicus.eu"
      "wms_enable_request" "GetMap GetLegendGraphic"
      "gml_include_items" "elev"
      "wms_include_items" "elev"
    END
    CLASS
      NAME "Index contour"
      EXPRESSION ([is_index] = 1)
      STYLE
        COLOR 134 104 77
        WIDTH 1.51
        LINECAP ROUND
        LINEJOIN ROUND
        OPACITY 75
      END
      LABEL
        FONT "ss3-regular"
        SIZE 11
        COLOR 64 80 100
        OUTLINECOLOR "#F7F3E7CC"
        OUTLINEWIDTH 6
        ANGLE FOLLOW
        REPEATDISTANCE 454
        MAXOVERLAPANGLE 22.5
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 1
        TEXT "[elev]"
      END
    END
    CLASS
      NAME "Contour"
      EXPRESSION ([is_index] = 0)
      STYLE
        COLOR 134 104 77
        WIDTH 0.76
        LINECAP ROUND
        LINEJOIN ROUND
        OPACITY 47
      END
    END
  END
  LAYER
    NAME "protected_areas"
    TYPE POLYGON
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "protected_areas"
    PROJECTION
      "init=epsg:25833"
    END
    MAXSCALEDENOM 1600000
    METADATA
      "wms_title" "Protected areas"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "Natura 2000, EEA / DG ENV, CC BY 4.0"
      "wms_attribution_onlineresource" "https://www.eea.europa.eu"
      "wms_enable_request" "GetMap GetLegendGraphic"
      "gml_include_items" "name,protect_class,designation"
      "wms_include_items" "name,protect_class,designation"
    END
    CLASS
      NAME "Protected area"
      EXPRESSION ("[protect_class]" != "")
      STYLE
        COLOR 78 128 75
        OPACITY 8
      END
      STYLE
        OUTLINECOLOR 78 128 75
        WIDTH 3.78
        PATTERN 22.68 11.34 END
        LINECAP BUTT
        OPACITY 80
      END
      LABEL
        FONT "ss3-italic"
        SIZE 14
        COLOR 33 92 55
        OUTLINECOLOR "#F7F3E7CC"
        OUTLINEWIDTH 7
        POSITION CC
        MINFEATURESIZE AUTO
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 4
        TEXT "[name]"
      END
    END
  END
  LAYER
    NAME "obs_hex"
    TYPE POLYGON
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "obs_hex"
    PROJECTION
      "init=epsg:25833"
    END
    MINSCALEDENOM 7000
    MAXSCALEDENOM 1600000
    METADATA
      "wms_title" "Species recorded per hexagon"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "GBIF.org, derived dataset [TBD: DOI]"
      "wms_attribution_onlineresource" "https://www.gbif.org/derived-dataset"
      "wms_enable_request" "GetMap GetLegendGraphic GetFeatureInfo"
      "gml_include_items" "n_obs,n_species"
      "wms_include_items" "n_obs,n_species"
    END
    TEMPLATE "templates/obs_hex.html"
    CLASS
      NAME "1–5"
      EXPRESSION ([n_obs] >= 5 AND [n_species] >= 1 AND [n_species] <= 5)
      STYLE
        COLOR 235 199 131
      END
      STYLE
        OUTLINECOLOR 64 80 100
        WIDTH 0.76
        OPACITY 40
      END
    END
    CLASS
      NAME "6–9"
      EXPRESSION ([n_obs] >= 5 AND [n_species] >= 6 AND [n_species] <= 9)
      STYLE
        COLOR 221 160 95
      END
      STYLE
        OUTLINECOLOR 64 80 100
        WIDTH 0.76
        OPACITY 40
      END
    END
    CLASS
      NAME "10–15"
      EXPRESSION ([n_obs] >= 5 AND [n_species] >= 10 AND [n_species] <= 15)
      STYLE
        COLOR 199 117 67
      END
      STYLE
        OUTLINECOLOR 64 80 100
        WIDTH 0.76
        OPACITY 40
      END
    END
    CLASS
      NAME "16–25"
      EXPRESSION ([n_obs] >= 5 AND [n_species] >= 16 AND [n_species] <= 25)
      STYLE
        COLOR 164 75 48
      END
      STYLE
        OUTLINECOLOR 64 80 100
        WIDTH 0.76
        OPACITY 40
      END
    END
    CLASS
      NAME "26 or more"
      EXPRESSION ([n_obs] >= 5 AND [n_species] >= 26 AND [n_species] <= 9999)
      STYLE
        COLOR 111 42 33
      END
      STYLE
        OUTLINECOLOR 64 80 100
        WIDTH 0.76
        OPACITY 40
      END
    END
    CLASS
      NAME "Fewer than 5 records"
      EXPRESSION ([n_obs] >= 1 AND [n_obs] <= 4)
      STYLE
        SYMBOL "hatch"
        COLOR 103 99 91
        SIZE 7.56
        WIDTH 0.91
        ANGLE 45
        OPACITY 69
      END
      STYLE
        OUTLINECOLOR 103 99 91
        WIDTH 0.91
        PATTERN 6.05 3.78 END
        LINECAP BUTT
        OPACITY 59
      END
    END
  END
  LAYER
    NAME "obs_effort"
    TYPE POLYGON
    STATUS OFF
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "obs_hex"
    PROJECTION
      "init=epsg:25833"
    END
    MINSCALEDENOM 7000
    METADATA
      "wms_title" "Observation effort (records per hexagon)"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "GBIF.org, derived dataset [TBD: DOI]"
      "wms_attribution_onlineresource" "https://www.gbif.org/derived-dataset"
      "wms_enable_request" "GetMap GetLegendGraphic"
      "gml_include_items" "n_obs"
      "wms_include_items" "n_obs"
    END
    CLASS
      NAME "1–4"
      EXPRESSION ([n_obs] >= 1 AND [n_obs] <= 4)
      STYLE
        COLOR 220 218 211
      END
      STYLE
        OUTLINECOLOR 247 243 231
        WIDTH 0.76
      END
    END
    CLASS
      NAME "5–9"
      EXPRESSION ([n_obs] >= 5 AND [n_obs] <= 9)
      STYLE
        COLOR 185 182 173
      END
      STYLE
        OUTLINECOLOR 247 243 231
        WIDTH 0.76
      END
    END
    CLASS
      NAME "10–24"
      EXPRESSION ([n_obs] >= 10 AND [n_obs] <= 24)
      STYLE
        COLOR 143 139 130
      END
      STYLE
        OUTLINECOLOR 247 243 231
        WIDTH 0.76
      END
    END
    CLASS
      NAME "25–49"
      EXPRESSION ([n_obs] >= 25 AND [n_obs] <= 49)
      STYLE
        COLOR 103 99 91
      END
      STYLE
        OUTLINECOLOR 247 243 231
        WIDTH 0.76
      END
    END
    CLASS
      NAME "50 or more"
      EXPRESSION ([n_obs] >= 50 AND [n_obs] <= 999999)
      STYLE
        COLOR 69 66 60
      END
      STYLE
        OUTLINECOLOR 247 243 231
        WIDTH 0.76
      END
    END
  END
  LAYER
    NAME "admin_boundaries"
    TYPE LINE
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "admin_boundaries"
    PROJECTION
      "init=epsg:25833"
    END
    METADATA
      "wms_title" "Administrative boundaries"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "© OpenStreetMap contributors, ODbL"
      "wms_attribution_onlineresource" "https://www.openstreetmap.org/copyright"
      "wms_enable_request" "GetMap GetLegendGraphic"
    END
    CLASS
      NAME "Country"
      EXPRESSION ([admin_level] = 2)
      STYLE
        COLOR 220 218 211
        WIDTH 12.09
        LINECAP ROUND
        LINEJOIN ROUND
        OPACITY 60
      END
      STYLE
        COLOR 43 40 36
        WIDTH 4.54
        PATTERN 30.24 7.56 4.54 7.56 END
        LINECAP BUTT
      END
    END
    CLASS
      NAME "State / region"
      MAXSCALEDENOM 3500000
      EXPRESSION ([admin_level] = 4)
      STYLE
        COLOR 103 99 91
        WIDTH 3.4
        PATTERN 30.24 9.07 4.54 9.07 END
        LINECAP BUTT
      END
    END
    CLASS
      NAME "District"
      MAXSCALEDENOM 700000
      EXPRESSION ([admin_level] = 6)
      STYLE
        COLOR 143 139 130
        WIDTH 2.27
        PATTERN 18.9 7.56 END
        LINECAP BUTT
      END
    END
    CLASS
      NAME "Municipality"
      MAXSCALEDENOM 70000
      EXPRESSION ([admin_level] = 8)
      STYLE
        COLOR 143 139 130
        WIDTH 1.36
        PATTERN 9.07 6.05 END
        LINECAP BUTT
      END
    END
  END
  LAYER
    NAME "water_lines"
    TYPE LINE
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "water_lines"
    PROJECTION
      "init=epsg:25833"
    END
    MAXSCALEDENOM 1600000
    METADATA
      "wms_title" "Rivers, canals and streams"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "© OpenStreetMap contributors, ODbL"
      "wms_attribution_onlineresource" "https://www.openstreetmap.org/copyright"
      "wms_enable_request" "GetMap GetLegendGraphic"
      "gml_include_items" "name,class"
      "wms_include_items" "name,class"
    END
    CLASS
      NAME "River"
      EXPRESSION ("[class]" = "river")
      STYLE
        COLOR 97 143 177
        WIDTH 3.4
        LINECAP ROUND
        LINEJOIN ROUND
      END
      LABEL
        FONT "sf4-italic"
        SIZE 14
        COLOR 66 104 137
        OUTLINECOLOR "#F7F3E7CC"
        OUTLINEWIDTH 7
        ANGLE FOLLOW
        REPEATDISTANCE 302
        MAXOVERLAPANGLE 22.5
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 6
        TEXT "[name]"
      END
    END
    CLASS
      NAME "Canal"
      EXPRESSION ("[class]" = "canal")
      STYLE
        COLOR 97 143 177
        WIDTH 2.65
        LINECAP BUTT
        LINEJOIN ROUND
      END
      LABEL
        FONT "sf4-italic"
        SIZE 14
        COLOR 66 104 137
        OUTLINECOLOR "#F7F3E7CC"
        OUTLINEWIDTH 7
        ANGLE FOLLOW
        REPEATDISTANCE 302
        MAXOVERLAPANGLE 22.5
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 6
        TEXT "[name]"
      END
    END
    CLASS
      NAME "Stream (named)"
      MAXSCALEDENOM 160000
      EXPRESSION ("[class]" = "stream" AND "[name]" != "")
      STYLE
        COLOR 97 143 177
        WIDTH 1.36
        LINECAP ROUND
        LINEJOIN ROUND
      END
      LABEL
        FONT "sf4-italic"
        SIZE 12
        COLOR 66 104 137
        OUTLINECOLOR "#F7F3E7CC"
        OUTLINEWIDTH 7
        ANGLE FOLLOW
        REPEATDISTANCE 302
        MAXOVERLAPANGLE 22.5
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 3
        TEXT "[name]"
      END
    END
    CLASS
      NAME "Stream (unnamed)"
      MAXSCALEDENOM 35000
      EXPRESSION ("[class]" = "stream" AND "[name]" = "")
      STYLE
        COLOR 97 143 177
        WIDTH 0.91
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "River or canal inside a water area (name only)"
      EXPRESSION ("[class]" IN "river_area,canal_area")
      STYLE
        COLOR 97 143 177
        WIDTH 3.4
        LINECAP ROUND
        LINEJOIN ROUND
        OPACITY 0
      END
      LABEL
        FONT "sf4-italic"
        SIZE 14
        COLOR 66 104 137
        OUTLINECOLOR "#F7F3E7CC"
        OUTLINEWIDTH 7
        ANGLE FOLLOW
        REPEATDISTANCE 302
        MAXOVERLAPANGLE 22.5
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 6
        TEXT "[name]"
      END
    END
    CLASS
      NAME "Stream inside a water area (name only)"
      MAXSCALEDENOM 160000
      EXPRESSION ("[class]" = "stream_area" AND "[name]" != "")
      STYLE
        COLOR 97 143 177
        WIDTH 1.36
        LINECAP ROUND
        LINEJOIN ROUND
        OPACITY 0
      END
      LABEL
        FONT "sf4-italic"
        SIZE 12
        COLOR 66 104 137
        OUTLINECOLOR "#F7F3E7CC"
        OUTLINEWIDTH 7
        ANGLE FOLLOW
        REPEATDISTANCE 302
        MAXOVERLAPANGLE 22.5
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 3
        TEXT "[name]"
      END
    END
  END
  LAYER
    NAME "buildings"
    TYPE POLYGON
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "buildings"
    PROJECTION
      "init=epsg:25833"
    END
    MAXSCALEDENOM 35000
    METADATA
      "wms_title" "Buildings"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "© OpenStreetMap contributors, ODbL"
      "wms_attribution_onlineresource" "https://www.openstreetmap.org/copyright"
      "wms_enable_request" "GetMap GetLegendGraphic"
      "gml_include_items" "class"
      "wms_include_items" "class"
    END
    CLASS
      NAME "Building"
      EXPRESSION ("[class]" = "building")
      STYLE
        COLOR 103 99 91
      END
    END
  END
  LAYER
    NAME "paths"
    TYPE LINE
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "paths"
    PROJECTION
      "init=epsg:25833"
    END
    MAXSCALEDENOM 35000
    METADATA
      "wms_title" "Paths and tracks"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "© OpenStreetMap contributors, ODbL"
      "wms_attribution_onlineresource" "https://www.openstreetmap.org/copyright"
      "wms_enable_request" "GetMap GetLegendGraphic"
    END
    CLASS
      NAME "Track"
      EXPRESSION ("[class]" = "track")
      STYLE
        COLOR 64 80 100
        WIDTH 1.51
        PATTERN 7.56 4.54 END
        LINECAP BUTT
      END
    END
    CLASS
      NAME "Path / trail"
      EXPRESSION ("[class]" IN "path,footway,bridleway")
      STYLE
        COLOR 64 80 100
        WIDTH 1.13
        PATTERN 4.54 4.54 END
        LINECAP BUTT
      END
    END
  END
  LAYER
    NAME "rail"
    TYPE LINE
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "rail"
    PROJECTION
      "init=epsg:25833"
    END
    MAXSCALEDENOM 1600000
    METADATA
      "wms_title" "Railways"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "© OpenStreetMap contributors, ODbL"
      "wms_attribution_onlineresource" "https://www.openstreetmap.org/copyright"
      "wms_enable_request" "GetMap GetLegendGraphic"
    END
    CLASS
      NAME "Railway"
      EXPRESSION ("[class]" = "rail")
      STYLE
        COLOR 43 40 36
        WIDTH 3.4
        LINECAP BUTT
        LINEJOIN ROUND
      END
      STYLE
        COLOR 247 243 231
        WIDTH 1.89
        PATTERN 11.34 11.34 END
        LINECAP BUTT
      END
    END
  END
  LAYER
    NAME "roads_casing"
    GROUP "roads"
    TYPE LINE
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "roads"
    PROJECTION
      "init=epsg:25833"
    END
    MAXSCALEDENOM 1600000
    METADATA
      "wms_title" "Road casings (drawn under all road fills)"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "© OpenStreetMap contributors, ODbL"
      "wms_attribution_onlineresource" "https://www.openstreetmap.org/copyright"
      "wms_enable_request" "GetMap"
      "gml_include_items" ""
      "wms_include_items" ""
    END
    CLASS
      NAME "Motorway (B2–B1) casing"
      MAXSCALEDENOM 35000
      EXPRESSION ("[class]" = "motorway")
      STYLE
        COLOR 132 41 28
        WIDTH 12.25
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Motorway (B3) casing"
      MINSCALEDENOM 35000
      MAXSCALEDENOM 160000
      EXPRESSION ("[class]" = "motorway")
      STYLE
        COLOR 132 41 28
        WIDTH 9.83
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Motorway (B4) casing"
      MINSCALEDENOM 160000
      MAXSCALEDENOM 1600000
      EXPRESSION ("[class]" = "motorway")
      STYLE
        COLOR 132 41 28
        WIDTH 6.95
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Trunk (B2–B1) casing"
      MAXSCALEDENOM 35000
      EXPRESSION ("[class]" = "trunk")
      STYLE
        COLOR 150 85 26
        WIDTH 10.43
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Trunk (B3) casing"
      MINSCALEDENOM 35000
      MAXSCALEDENOM 160000
      EXPRESSION ("[class]" = "trunk")
      STYLE
        COLOR 150 85 26
        WIDTH 8.31
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Trunk (B4) casing"
      MINSCALEDENOM 160000
      MAXSCALEDENOM 1600000
      EXPRESSION ("[class]" = "trunk")
      STYLE
        COLOR 150 85 26
        WIDTH 5.74
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Primary (B2–B1) casing"
      MAXSCALEDENOM 35000
      EXPRESSION ("[class]" = "primary")
      STYLE
        COLOR 154 130 38
        WIDTH 8.47
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Primary (B3) casing"
      MINSCALEDENOM 35000
      MAXSCALEDENOM 160000
      EXPRESSION ("[class]" = "primary")
      STYLE
        COLOR 154 130 38
        WIDTH 6.8
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Primary (B4) casing"
      MINSCALEDENOM 160000
      MAXSCALEDENOM 1600000
      EXPRESSION ("[class]" = "primary")
      STYLE
        COLOR 154 130 38
        WIDTH 4.23
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Tertiary (B2–B1) casing"
      MAXSCALEDENOM 35000
      EXPRESSION ("[class]" = "tertiary")
      STYLE
        COLOR 143 139 130
        WIDTH 5.22
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Tertiary (B3) casing"
      MINSCALEDENOM 35000
      MAXSCALEDENOM 160000
      EXPRESSION ("[class]" = "tertiary")
      STYLE
        COLOR 143 139 130
        WIDTH 4.16
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
  END
  LAYER
    NAME "roads"
    GROUP "roads"
    TYPE LINE
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "roads"
    PROJECTION
      "init=epsg:25833"
    END
    MAXSCALEDENOM 1600000
    METADATA
      "wms_title" "Roads"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "© OpenStreetMap contributors, ODbL"
      "wms_attribution_onlineresource" "https://www.openstreetmap.org/copyright"
      "wms_enable_request" "GetMap GetLegendGraphic"
      "gml_include_items" "name,ref,class"
      "wms_include_items" "name,ref,class"
    END
    CLASS
      NAME "Motorway (B2–B1)"
      MAXSCALEDENOM 35000
      EXPRESSION ("[class]" = "motorway")
      STYLE
        COLOR 216 86 63
        WIDTH 8.47
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Motorway (B3)"
      MINSCALEDENOM 35000
      MAXSCALEDENOM 160000
      EXPRESSION ("[class]" = "motorway")
      STYLE
        COLOR 216 86 63
        WIDTH 6.8
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Motorway (B4)"
      MINSCALEDENOM 160000
      MAXSCALEDENOM 1600000
      EXPRESSION ("[class]" = "motorway")
      STYLE
        COLOR 216 86 63
        WIDTH 4.69
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Trunk (B2–B1)"
      MAXSCALEDENOM 35000
      EXPRESSION ("[class]" = "trunk")
      STYLE
        COLOR 235 148 64
        WIDTH 7.11
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Trunk (B3)"
      MINSCALEDENOM 35000
      MAXSCALEDENOM 160000
      EXPRESSION ("[class]" = "trunk")
      STYLE
        COLOR 235 148 64
        WIDTH 5.67
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Trunk (B4)"
      MINSCALEDENOM 160000
      MAXSCALEDENOM 1600000
      EXPRESSION ("[class]" = "trunk")
      STYLE
        COLOR 235 148 64
        WIDTH 3.78
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Primary (B2–B1)"
      MAXSCALEDENOM 35000
      EXPRESSION ("[class]" = "primary")
      STYLE
        COLOR 244 212 98
        WIDTH 5.67
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Primary (B3)"
      MINSCALEDENOM 35000
      MAXSCALEDENOM 160000
      EXPRESSION ("[class]" = "primary")
      STYLE
        COLOR 244 212 98
        WIDTH 4.54
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Primary (B4)"
      MINSCALEDENOM 160000
      MAXSCALEDENOM 1600000
      EXPRESSION ("[class]" = "primary")
      STYLE
        COLOR 244 212 98
        WIDTH 2.57
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Secondary (B2–B1)"
      MAXSCALEDENOM 35000
      EXPRESSION ("[class]" = "secondary")
      STYLE
        COLOR 138 128 114
        WIDTH 4.23
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Secondary (B3)"
      MINSCALEDENOM 35000
      MAXSCALEDENOM 160000
      EXPRESSION ("[class]" = "secondary")
      STYLE
        COLOR 138 128 114
        WIDTH 3.4
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Secondary (B4)"
      MINSCALEDENOM 160000
      MAXSCALEDENOM 1600000
      EXPRESSION ("[class]" = "secondary")
      STYLE
        COLOR 138 128 114
        WIDTH 1.51
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Tertiary (B2–B1)"
      MAXSCALEDENOM 35000
      EXPRESSION ("[class]" = "tertiary")
      STYLE
        COLOR 247 243 231
        WIDTH 3.33
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Tertiary (B3)"
      MINSCALEDENOM 35000
      MAXSCALEDENOM 160000
      EXPRESSION ("[class]" = "tertiary")
      STYLE
        COLOR 247 243 231
        WIDTH 2.65
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Unclassified (B2–B1)"
      MAXSCALEDENOM 35000
      EXPRESSION ("[class]" = "unclassified")
      STYLE
        COLOR 64 80 100
        WIDTH 1.89
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
    CLASS
      NAME "Unclassified (B3)"
      MINSCALEDENOM 35000
      MAXSCALEDENOM 160000
      EXPRESSION ("[class]" = "unclassified")
      STYLE
        COLOR 64 80 100
        WIDTH 1.51
        LINECAP ROUND
        LINEJOIN ROUND
      END
    END
  END
  LAYER
    NAME "routes"
    TYPE LINE
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "routes"
    PROJECTION
      "init=epsg:25833"
    END
    MAXSCALEDENOM 160000
    METADATA
      "wms_title" "Routes and transects"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "[TBD: project data owner and licence]"
      "wms_attribution_onlineresource" "[TBD: URL]"
      "wms_enable_request" "GetMap GetLegendGraphic"
      "gml_include_items" "name,kind"
      "wms_include_items" "name,kind"
    END
    CLASS
      NAME "Route"
      EXPRESSION ("[kind]" IN "route,transect")
      STYLE
        COLOR 247 243 231
        WIDTH 10.58
        LINECAP ROUND
        LINEJOIN ROUND
      END
      STYLE
        COLOR 181 100 60
        WIDTH 6.05
        LINECAP ROUND
        LINEJOIN ROUND
      END
      STYLE
        SYMBOL "chevron"
        SIZE 12.09
        COLOR 247 243 231
        WIDTH 2.27
        GAP -188.98
        ANGLE AUTO
      END
    END
  END
  LAYER
    NAME "peaks"
    TYPE POINT
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "peaks"
    PROJECTION
      "init=epsg:25833"
    END
    MAXSCALEDENOM 160000
    METADATA
      "wms_title" "Peaks"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "© OpenStreetMap contributors, ODbL"
      "wms_attribution_onlineresource" "https://www.openstreetmap.org/copyright"
      "wms_enable_request" "GetMap GetLegendGraphic"
      "gml_include_items" "name,ele"
      "wms_include_items" "name,ele"
    END
    CLASS
      NAME "Peak"
      EXPRESSION ("[ele]" != "")
      STYLE
        SYMBOL "triangle"
        SIZE 10.58
        COLOR 43 40 36
        OUTLINECOLOR 247 243 231
        WIDTH 1.13
      END
      LABEL
        FONT "ss3-regular"
        SIZE 12
        COLOR 43 40 36
        OUTLINECOLOR "#F7F3E7CC"
        OUTLINEWIDTH 7
        POSITION AUTO
        OFFSET 10 10
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 5
        TEXT "[name]"
      END
    END
  END
  LAYER
    NAME "places"
    TYPE POINT
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "places"
    PROJECTION
      "init=epsg:25833"
    END
    METADATA
      "wms_title" "Places"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "© OpenStreetMap contributors, ODbL"
      "wms_attribution_onlineresource" "https://www.openstreetmap.org/copyright"
      "wms_enable_request" "GetMap GetLegendGraphic"
      "gml_include_items" "name,place"
      "wms_include_items" "name,place"
    END
    CLASS
      NAME "City"
      EXPRESSION ("[place]" = "city")
      STYLE
        SYMBOL "circle"
        SIZE 19.65
        COLOR 247 243 231
        OUTLINECOLOR 43 40 36
        WIDTH 3.78
      END
      LABEL
        FONT "ss3-semibold"
        SIZE 22
        COLOR 43 40 36
        OUTLINECOLOR "#F7F3E7CC"
        OUTLINEWIDTH 19
        POSITION AUTO
        OFFSET 14 14
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 10
        TEXT (upper("[name]"))
      END
    END
    CLASS
      NAME "Town"
      EXPRESSION ("[place]" = "town")
      STYLE
        SYMBOL "circle"
        SIZE 10.58
        COLOR 43 40 36
        OUTLINECOLOR 247 243 231
        WIDTH 1.51
      END
      LABEL
        FONT "ss3-regular"
        SIZE 16
        COLOR 43 40 36
        OUTLINECOLOR "#F7F3E7CC"
        OUTLINEWIDTH 11
        POSITION AUTO
        OFFSET 10 10
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 8
        TEXT "[name]"
      END
    END
    CLASS
      NAME "Village"
      MAXSCALEDENOM 700000
      EXPRESSION ("[place]" = "village")
      STYLE
        SYMBOL "circle"
        SIZE 6.05
        COLOR 64 80 100
        OUTLINECOLOR 247 243 231
        WIDTH 0.91
      END
      LABEL
        FONT "ss3-regular"
        SIZE 13
        COLOR 43 40 36
        OUTLINECOLOR "#F7F3E7CC"
        OUTLINEWIDTH 8
        POSITION AUTO
        OFFSET 6 6
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 4
        TEXT "[name]"
      END
    END
    CLASS
      NAME "Hamlet"
      MAXSCALEDENOM 70000
      EXPRESSION ("[place]" IN "hamlet,locality")
      LABEL
        FONT "ss3-regular"
        SIZE 12
        COLOR 64 80 100
        OUTLINECOLOR "#F7F3E7CC"
        OUTLINEWIDTH 7
        POSITION CC
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 2
        TEXT "[name]"
      END
    END
  END
  LAYER
    NAME "sensors"
    TYPE POINT
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "sensors_latest"
    PROJECTION
      "init=epsg:25833"
    END
    MAXSCALEDENOM 1600000
    METADATA
      "wms_title" "Sensor stations (latest value)"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "[TBD: project data owner and licence]"
      "wms_attribution_onlineresource" "[TBD: URL]"
      "wms_enable_request" "GetMap GetLegendGraphic GetFeatureInfo"
      "gml_include_items" "station_id,station_type,variable,value,unit,observed_at"
      "wms_include_items" "station_id,station_type,variable,value,unit,observed_at"
    END
    TEMPLATE "templates/sensors.html"
    CLASS
      NAME "Value class 1"
      EXPRESSION ("[stale]" = "0" AND [value_class] = 1)
      STYLE
        SYMBOL [symbol]
        SIZE 22.68
        COLOR 204 229 245
        OUTLINECOLOR 43 40 36
        WIDTH 2.27
      END
    END
    CLASS
      NAME "Value class 2"
      EXPRESSION ("[stale]" = "0" AND [value_class] = 2)
      STYLE
        SYMBOL [symbol]
        SIZE 22.68
        COLOR 128 180 214
        OUTLINECOLOR 43 40 36
        WIDTH 2.27
      END
    END
    CLASS
      NAME "Value class 3"
      EXPRESSION ("[stale]" = "0" AND [value_class] = 3)
      STYLE
        SYMBOL [symbol]
        SIZE 22.68
        COLOR 86 129 162
        OUTLINECOLOR 43 40 36
        WIDTH 2.27
      END
    END
    CLASS
      NAME "Value class 4"
      EXPRESSION ("[stale]" = "0" AND [value_class] = 4)
      STYLE
        SYMBOL [symbol]
        SIZE 22.68
        COLOR 46 81 114
        OUTLINECOLOR 43 40 36
        WIDTH 2.27
      END
    END
    CLASS
      NAME "Value class 5"
      EXPRESSION ("[stale]" = "0" AND [value_class] = 5)
      STYLE
        SYMBOL [symbol]
        SIZE 22.68
        COLOR 11 37 69
        OUTLINECOLOR 43 40 36
        WIDTH 2.27
      END
    END
    CLASS
      NAME "No current reading"
      EXPRESSION ("[stale]" = "1")
      STYLE
        SYMBOL [symbol]
        SIZE 22.68
        COLOR 247 243 231
        OUTLINECOLOR 103 99 91
        WIDTH 2.27
      END
    END
  END
  LAYER
    NAME "stations"
    TYPE POINT
    STATUS ON
    CONNECTIONTYPE OGR
    CONNECTION "cartospec_example.gpkg"
    DATA "stations"
    PROJECTION
      "init=epsg:25833"
    END
    MAXSCALEDENOM 160000
    METADATA
      "wms_title" "Learning stations"
      "wms_abstract" "[TBD: one-sentence abstract per layer]"
      "wms_attribution_title" "[TBD: project data owner and licence]"
      "wms_attribution_onlineresource" "[TBD: URL]"
      "wms_enable_request" "GetMap GetLegendGraphic GetFeatureInfo"
      "gml_include_items" "num,name"
      "wms_include_items" "num,name"
    END
    TEMPLATE "templates/stations.html"
    CLASS
      NAME "Station"
      EXPRESSION ("[num]" != "")
      STYLE
        SYMBOL "circle"
        SIZE 30.24
        COLOR 43 40 36
        OUTLINECOLOR 247 243 231
        WIDTH 2.27
      END
      LABEL
        FONT "ss3-semibold"
        SIZE 13
        COLOR 247 243 231
        POSITION CC
        FORCE TRUE
        BUFFER 8
        PARTIALS FALSE
        PRIORITY 10
        TEXT "[num]"
      END
    END
  END
END
```

## Appendix D. `symbols.sym`

```
SYMBOLSET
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
```

## Appendix E. Open questions and assets still needed

**Questions**

1. Language list beyond English (for 5.1 coverage and the `i18n` table): German, Ukrainian, Polish — others?
2. Erdpuls Müllrose: will its maps use T2 (conventional) or a T1 brand theme from Erdpuls colours?
3. Sensor network: which variables, units, reporting intervals and thresholds (legal or scientific) define `variable_thresholds` (6.8)?
4. Server: which host runs MapServer and Mapbender, and is it Docker (versions pinned in `docker-compose.yml`) or packages?
5. Geocoder for Mapbender search: public Nominatim within its usage policy, or a self-hosted instance?
6. Should the hexagon width rule (10 mm at reference scale) also decide the Kosiv 500 m vs 1 km question, i.e. 1 km when the map moves to 1:100 000?

**Assets**

1. Erdpuls logo (SVG) and any brand colours (hex), if T1 is wanted.
2. A Mapbender 5 reference application export (`bin/console mapbender:application:export «slug» --format=yaml`) from the target server, to fix element key names in 8.2 and 8.4.
3. The Mapbender 5 core stylesheet variable list (or access to the instance), for the remaining CSS variables in 8.3.
4. Print templates (`.odg` + `.pdf`) used by the target Mapbender, to restyle with the 5.2 roles.
5. Exports of the latest Kosiv and Adelaide layouts (PDF), to re-check Appendix A after the corrections.
6. Licence and owner statements for Erdpuls / UBEC sensor and observation data.

**Next tools to write** (not part of this version): `spec_to_sld.py` (6.15). Since 1.2.0 `tools/spec_to_qgis.py` writes the tier-P `.qml` styles and the QGIS reference render for 13.4 step 5. Still open from 1.2.0: the peak elevation as a second line 5.5 pt below the name (role `peak`) is not in the reference Mapfile; QGIS repeats curved line labels more often than MapServer at the same `repeat` distance (seen on the test data).

## Appendix F. MapServer sizes measured (`DEFRESOLUTION 192`)

Measured 2026-12-19 with MapServer version 8.6.7 PROJ version 9.9 GDAL version 3.13, AGG/PNG output at `RESOLUTION 96`, `DEFRESOLUTION 192`, by `tools/calibrate_halo.py` (results in `halo_calibration.json`). Re-measure after a change of a role's font, size or halo, or of the MapServer version.

**Widths and symbol sizes.** A line `WIDTH 30` is drawn 15.0 px wide at 96 dpi (3.97 mm): mu = mm × 7.5591, as `DEFRESOLUTION / 25.4` predicts. At 144 the same line is 20.0 px (5.30 mm), mu = mm × 5.666.

**Label size.** Cap height of "H" at `SIZE` = 2 × 36, against the font's OS/2 cap height; `SIZE` per pt (expected 2.0): `alg-bold` 1.988, `alg-italic` 1.97, `algs-italic` 1.982, `algs-medium` 1.988, `algs-regular` 1.985, `sf4-bold` 2.075, `sf4-italic` 1.949, `ss3-italic` 2.044, `ss3-regular` 2.044, `ss3-semibold` 2.044. All within 5 %: `SIZE` = pt × 2 holds at 192. At 144 the same rule gives `SIZE` per pt 1.49 (Alegreya Sans): every label drawn about 35 % too large (1.0.0).

**Halo.** MapServer's `OUTLINEWIDTH` is a stroke centred on the glyph outline; each unit adds about 0.25 px of halo at 192, but part of the stroke lies under the glyph, and that part grows with the text size (about 0.4 px at `SIZE 18`, nearly 2 px at `SIZE 48`; at `SIZE 160` no halo shows below `OUTLINEWIDTH 28`). No formula maps the QGIS buffer in mm to `OUTLINEWIDTH`, so each role is measured in both font sets: text "I      I      I      I" at the role's `SIZE`, black, red outline; on the row through the middle of the stems the red coverage ((R − G) / 255) summed over 8 edges gives the halo radius. The value nearest the role's halo is kept; every role lies within 0.1 mm. On italic stems the horizontal width overstates the radius by about 2 %.

| Role | Size pt | Halo mm | Workhorse: `OUTLINEWIDTH` → halo drawn | Field journal: `OUTLINEWIDTH` → halo drawn |
|---|---|---|---|---|
| `place_city` | 11 | 1.0 | `ss3-semibold` 19 → 1.00 mm | `algs-medium` 18 → 0.94 mm |
| `place_town` | 8 | 0.7 | `ss3-regular` 11 → 0.68 mm | `algs-regular` 11 → 0.71 mm |
| `place_village` | 6.5 | 0.5 | `ss3-regular` 8 → 0.48 mm | `algs-regular` 8 → 0.50 mm |
| `place_hamlet` | 6 | 0.5 | `ss3-regular` 7 → 0.48 mm | `algs-regular` 7 → 0.50 mm |
| `water_river` | 7 | 0.5 | `sf4-italic` 7 → 0.47 mm | `alg-italic` 7 → 0.52 mm |
| `water_stream` | 6 | 0.5 | `sf4-italic` 7 → 0.50 mm | `alg-italic` 7 → 0.52 mm |
| `peak` | 6 | 0.5 | `ss3-regular` 7 → 0.48 mm | `algs-regular` 7 → 0.50 mm |
| `contour_label` | 5.5 | 0.4 | `ss3-regular` 6 → 0.37 mm | `algs-regular` 6 → 0.39 mm |
| `protected_area` | 7 | 0.5 | `ss3-italic` 7 → 0.49 mm | `algs-italic` 7 → 0.50 mm |
| `road_ref` | 5.5 | 0.5 | `ss3-semibold` 10 → 0.50 mm | `algs-medium` 8 → 0.48 mm |
| `thematic_value` | 6.5 | 0.6 | `ss3-semibold` 12 → 0.61 mm | `algs-medium` 10 → 0.59 mm |
