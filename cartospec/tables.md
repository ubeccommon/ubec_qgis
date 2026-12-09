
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
