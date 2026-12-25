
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

<<COLOR_TABLES>>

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

<<TYPO_TABLE>>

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
<<FONTSET>>```

Mapbender UI fonts are served as WOFF2 from the same OTF files (8.3): `python3 -m fontTools.ttLib.woff2 compress -o SourceSans3-Regular.woff2 SourceSans3-Regular.otf` (needs `pip install fonttools brotli`).
