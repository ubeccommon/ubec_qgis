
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
    «gen_project_product_v1»:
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
<<TOKENS_JSON>>
```

## Appendix C. Reference Mapfile (theme T2, generated, validated)

Generated by `gen_mapfile.py`; zero errors against the mappyfile MapServer 8.0 schema; rendered with `map2img` (MapServer 8.0.1) on synthetic test data at 1:25 000, 1:100 000 and 1:500 000 without errors; GetCapabilities parsed, and GetFeatureInfo on `obs_hex` returned only `n_obs` and `n_species` (text/html and text/plain) through `mapserv` with a MapServer 8 CONFIG file. Not yet rendered with MapServer 8.6 or with the real fonts (the test used DejaVu stand-ins for Source Sans / Source Serif and the real Alegreya Sans files). The hexagon class breaks are the Kosiv example; data paths and `[TBD]` metadata are placeholders.

```
<<MAPFILE>>```

## Appendix D. `symbols.sym`

```
<<SYMBOLS>>```

## Appendix E. Open questions and assets still needed

**Questions**

1. Language list beyond English (for 5.1 coverage and the `i18n` table): German, Ukrainian, Polish — others?
2. Erdpuls Müllrose: will its maps use T2 (conventional) or a T1 brand theme from Erdpuls colours?
3. Sensor network: which variables, units, reporting intervals and thresholds (legal or scientific) define `variable_thresholds` (6.8)?
4. Server: which host runs MapServer and Mapbender, and is it Docker (versions pinned in `docker-compose.yml`) or packages?
5. Geocoder for Mapbender search: public Nominatim within its usage policy, or a self-hosted instance?
6. Should the hexagon width rule (10 mm at reference scale) also decide the Kosiv 500 m vs 1 km question, i.e. 1 km when the map moves to 1:100 000?
7. Spacing of repeated line labels on print sheets. The `repeat_mm` of the water roles is 40 mm. On the ecovillage site sheets (A3, 1:10 000, QGIS 3.44) that put one stream name six times on a sheet, and the kit uses 120 mm as a recorded deviation. To decide: 120 mm for print products and 40 mm for screen products, or one value for both; MapServer's `REPEATDISTANCE` was not compared on the same data.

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
