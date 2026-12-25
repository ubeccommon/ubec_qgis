
<!-- relief -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Relief (baked RGBA tint) | — | — | Multiband colour, no blend mode, 100 % | 0 – ∞ | section 7 |

<!-- landcover -->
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

<!-- water_polygons -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Sea | `"class" = 'sea'` | `("[class]" = "sea")` | Simple fill `sea`<br>Stroke `water_line` 0.12 mm = 0.91 mu | 0 – ∞ |  |
| Lake or river surface | `"class" IN ('lake','river','reservoir')` | `("[class]" IN "lake,river,reservoir")` | Simple fill `water_fill`<br>Stroke `water_line` 0.12 mm = 0.91 mu | 0 – ∞ |  |
| Intermittent or dry | `"class" = 'dry'` | `("[class]" = "dry")` | Simple fill `dry`<br>Stroke `water_line` 0.12 mm = 0.91 mu, dash 1.0/0.6 mm = 7.56/4.54 mu | 0 – ∞ |  |

<!-- water_lines -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| River | `"class" = 'river'` | `("[class]" = "river")` | Simple line `water_line` 0.45 mm = 3.4 mu, round cap/join | 0 – 1600000 |  |
| Canal | `"class" = 'canal'` | `("[class]" = "canal")` | Simple line `water_line` 0.35 mm = 2.65 mu, round cap/join | 0 – 1600000 |  |
| Stream (named) | `"class" = 'stream' AND "name" IS NOT NULL` | `("[class]" = "stream" AND "[name]" != "")` | Simple line `water_line` 0.18 mm = 1.36 mu, round cap/join | 0 – 160000 |  |
| Stream (unnamed) | `"class" = 'stream' AND "name" IS NULL` | `("[class]" = "stream" AND "[name]" = "")` | Simple line `water_line` 0.12 mm = 0.91 mu, round cap/join | 0 – 35000 |  |
| River or canal inside a water area (name only) | `"class" IN ('river_area','canal_area')` | `("[class]" IN "river_area,canal_area")` | Simple line `water_line` 0.45 mm = 3.4 mu, round cap/join, 0 % | 0 – 1600000 |  |
| Stream inside a water area (name only) | `"class" = 'stream_area' AND "name" IS NOT NULL` | `("[class]" = "stream_area" AND "[name]" != "")` | Simple line `water_line` 0.18 mm = 1.36 mu, round cap/join, 0 % | 0 – 160000 |  |

<!-- buildings -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Building | `"class" = 'building'` | `("[class]" = "building")` | Simple fill `n5` | 0 – 35000 |  |

<!-- protected_areas -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Protected area | `"protect_class" IS NOT NULL` | `("[protect_class]" != "")` | Simple fill `green_mid` 8 %<br>Stroke `green_mid` 0.5 mm = 3.78 mu, dash 3.0/1.5 mm = 22.68/11.34 mu, 80 % | 0 – 1600000 |  |

<!-- admin_boundaries -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Country | `"admin_level" = 2` | `([admin_level] = 2)` | Simple line `n2` 1.6 mm = 12.09 mu, round cap/join, 60 %<br>Simple line `ink` 0.6 mm = 4.54 mu, dash 4.0/1.0/0.6/1.0 mm = 30.24/7.56/4.54/7.56 mu, flat cap | 0 – ∞ |  |
| State / region | `"admin_level" = 4` | `([admin_level] = 4)` | Simple line `n5` 0.45 mm = 3.4 mu, dash 4.0/1.2/0.6/1.2 mm = 30.24/9.07/4.54/9.07 mu, flat cap | 0 – 3500000 |  |
| District | `"admin_level" = 6` | `([admin_level] = 6)` | Simple line `n4` 0.3 mm = 2.27 mu, dash 2.5/1.0 mm = 18.9/7.56 mu, flat cap | 0 – 700000 |  |
| Municipality | `"admin_level" = 8` | `([admin_level] = 8)` | Simple line `n4` 0.18 mm = 1.36 mu, dash 1.2/0.8 mm = 9.07/6.05 mu, flat cap | 0 – 70000 |  |

<!-- roads -->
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

<!-- roads_casing -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|


<!-- rail -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Railway | `"class" = 'rail'` | `("[class]" = "rail")` | Simple line `ink` 0.45 mm = 3.4 mu, round cap/join<br>Simple line `paper` 0.25 mm = 1.89 mu, dash 1.5/1.5 mm = 11.34/11.34 mu, flat cap | 0 – 1600000 |  |

<!-- paths -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Track | `"class" = 'track'` | `("[class]" = "track")` | Simple line `ink_soft` 0.2 mm = 1.51 mu, dash 1.0/0.6 mm = 7.56/4.54 mu, flat cap | 0 – 35000 |  |
| Path / trail | `"class" IN ('path','footway','bridleway')` | `("[class]" IN "path,footway,bridleway")` | Simple line `ink_soft` 0.15 mm = 1.13 mu, dash 0.6/0.6 mm = 4.54/4.54 mu, flat cap | 0 – 35000 |  |

<!-- contours -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Index contour | `"is_index" = 1` | `([is_index] = 1)` | Simple line `contour` 0.2 mm = 1.51 mu, round cap/join, 75 % | 0 – 160000 |  |
| Contour | `"is_index" = 0` | `([is_index] = 0)` | Simple line `contour` 0.1 mm = 0.76 mu, round cap/join, 47 % | 0 – 160000 |  |

<!-- peaks -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Peak | `"ele" IS NOT NULL` | `("[ele]" != "")` | Simple marker triangle 1.4 mm = 10.58 mu, fill `ink`, stroke `paper` 0.15 mm = 1.13 mu | 0 – 160000 |  |

<!-- places -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| City | `"place" = 'city'` | `("[place]" = "city")` | Simple marker circle 2.6 mm = 19.65 mu, fill `paper`, stroke `ink` 0.5 mm = 3.78 mu | 0 – ∞ |  |
| Town | `"place" = 'town'` | `("[place]" = "town")` | Simple marker circle 1.4 mm = 10.58 mu, fill `ink`, stroke `paper` 0.2 mm = 1.51 mu | 0 – ∞ |  |
| Village | `"place" = 'village'` | `("[place]" = "village")` | Simple marker circle 0.8 mm = 6.05 mu, fill `ink_soft`, stroke `paper` 0.12 mm = 0.91 mu | 0 – 700000 |  |
| Hamlet | `"place" IN ('hamlet','locality')` | `("[place]" IN "hamlet,locality")` |  | 0 – 70000 |  |

<!-- obs_hex -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| 1–5 | `"n_obs" >= 5 AND "n_species" >= 1 AND "n_species" <= 5` | `([n_obs] >= 5 AND [n_species] >= 1 AND [n_species] <= 5)` | Simple fill `seq_ember_1`<br>Stroke `ink_soft` 0.1 mm = 0.76 mu, 40 % | 7000 – 1600000 |  |
| 6–9 | `"n_obs" >= 5 AND "n_species" >= 6 AND "n_species" <= 9` | `([n_obs] >= 5 AND [n_species] >= 6 AND [n_species] <= 9)` | Simple fill `seq_ember_2`<br>Stroke `ink_soft` 0.1 mm = 0.76 mu, 40 % | 7000 – 1600000 |  |
| 10–15 | `"n_obs" >= 5 AND "n_species" >= 10 AND "n_species" <= 15` | `([n_obs] >= 5 AND [n_species] >= 10 AND [n_species] <= 15)` | Simple fill `seq_ember_3`<br>Stroke `ink_soft` 0.1 mm = 0.76 mu, 40 % | 7000 – 1600000 |  |
| 16–25 | `"n_obs" >= 5 AND "n_species" >= 16 AND "n_species" <= 25` | `([n_obs] >= 5 AND [n_species] >= 16 AND [n_species] <= 25)` | Simple fill `seq_ember_4`<br>Stroke `ink_soft` 0.1 mm = 0.76 mu, 40 % | 7000 – 1600000 |  |
| 26 or more | `"n_obs" >= 5 AND "n_species" >= 26 AND "n_species" <= 9999` | `([n_obs] >= 5 AND [n_species] >= 26 AND [n_species] <= 9999)` | Simple fill `seq_ember_5`<br>Stroke `ink_soft` 0.1 mm = 0.76 mu, 40 % | 7000 – 1600000 |  |
| Fewer than 5 records | `"n_obs" BETWEEN 1 AND 4` | `([n_obs] >= 1 AND [n_obs] <= 4)` | Line pattern fill `nodata_hatch` 0.12 mm = 0.91 mu, spacing 1.0 mm = 7.56 mu, 45°, 69 %, clip lines to shape<br>Stroke `nodata_hatch` 0.12 mm = 0.91 mu, dash 0.8/0.5 mm = 6.05/3.78 mu, 59 % | 7000 – 1600000 |  |

<!-- obs_effort -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| 1–4 | `"n_obs" >= 1 AND "n_obs" <= 4` | `([n_obs] >= 1 AND [n_obs] <= 4)` | Simple fill `effort_1`<br>Stroke `paper` 0.1 mm = 0.76 mu | 7000 – ∞ |  |
| 5–9 | `"n_obs" >= 5 AND "n_obs" <= 9` | `([n_obs] >= 5 AND [n_obs] <= 9)` | Simple fill `effort_2`<br>Stroke `paper` 0.1 mm = 0.76 mu | 7000 – ∞ |  |
| 10–24 | `"n_obs" >= 10 AND "n_obs" <= 24` | `([n_obs] >= 10 AND [n_obs] <= 24)` | Simple fill `effort_3`<br>Stroke `paper` 0.1 mm = 0.76 mu | 7000 – ∞ |  |
| 25–49 | `"n_obs" >= 25 AND "n_obs" <= 49` | `([n_obs] >= 25 AND [n_obs] <= 49)` | Simple fill `effort_4`<br>Stroke `paper` 0.1 mm = 0.76 mu | 7000 – ∞ |  |
| 50 or more | `"n_obs" >= 50 AND "n_obs" <= 999999` | `([n_obs] >= 50 AND [n_obs] <= 999999)` | Simple fill `effort_5`<br>Stroke `paper` 0.1 mm = 0.76 mu | 7000 – ∞ |  |

<!-- sensors -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Value class 1 | `"stale" = 0 AND "value_class" = 1` | `("[stale]" = "0" AND [value_class] = 1)` | Simple marker data-defined shape from field `symbol` 3.0 mm = 22.68 mu, fill `seq_brand_1`, stroke `ink` 0.3 mm = 2.27 mu | 0 – 1600000 |  |
| Value class 2 | `"stale" = 0 AND "value_class" = 2` | `("[stale]" = "0" AND [value_class] = 2)` | Simple marker data-defined shape from field `symbol` 3.0 mm = 22.68 mu, fill `seq_brand_2`, stroke `ink` 0.3 mm = 2.27 mu | 0 – 1600000 |  |
| Value class 3 | `"stale" = 0 AND "value_class" = 3` | `("[stale]" = "0" AND [value_class] = 3)` | Simple marker data-defined shape from field `symbol` 3.0 mm = 22.68 mu, fill `seq_brand_3`, stroke `ink` 0.3 mm = 2.27 mu | 0 – 1600000 |  |
| Value class 4 | `"stale" = 0 AND "value_class" = 4` | `("[stale]" = "0" AND [value_class] = 4)` | Simple marker data-defined shape from field `symbol` 3.0 mm = 22.68 mu, fill `seq_brand_4`, stroke `ink` 0.3 mm = 2.27 mu | 0 – 1600000 |  |
| Value class 5 | `"stale" = 0 AND "value_class" = 5` | `("[stale]" = "0" AND [value_class] = 5)` | Simple marker data-defined shape from field `symbol` 3.0 mm = 22.68 mu, fill `seq_brand_5`, stroke `ink` 0.3 mm = 2.27 mu | 0 – 1600000 |  |
| No current reading | `"stale" = 1` | `("[stale]" = "1")` | Simple marker data-defined shape from field `symbol` 3.0 mm = 22.68 mu, fill `paper`, stroke `n5` 0.3 mm = 2.27 mu | 0 – 1600000 |  |

<!-- routes -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Route | `"kind" IN ('route','transect')` | `("[kind]" IN "route,transect")` | Simple line `paper` 1.4 mm = 10.58 mu, round cap/join<br>Simple line `accent_terracotta` 0.8 mm = 6.05 mu, round cap/join<br>Marker line every 25 mm = 188.98 mu, chevron 1.6 mm = 12.09 mu `paper`, rotate with line | 0 – 160000 |  |

<!-- stations -->
| Class | QGIS rule expression | MapServer `EXPRESSION` | QGIS symbol (mm, theme T2 token) | Visible 1:… (min – max denominator) | Note |
|---|---|---|---|---|---|
| Station | `"num" IS NOT NULL` | `("[num]" != "")` | Simple marker circle 4.0 mm = 30.24 mu, fill `ink`, stroke `paper` 0.3 mm = 2.27 mu | 0 – 160000 |  |
