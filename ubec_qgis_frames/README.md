# UBEC map frames for QGIS print layouts

The frames of "Ask for a map" (gis.ubec.network/cartographer/), for your own maps in QGIS. Each look comes as two
files: the frame, and its coordinate grid. They are tied to no place and no coordinate system: the map takes the
project's CRS, the grid draws in the map's CRS, and grid interval and scale bar follow the map's scale. Tested in
QGIS 3.34 in UTM, Web Mercator, WGS 84, ETRS89/UTM, GDA2020/MGA, Quebec Lambert and NAD83 State Plane (US feet).

## 1. The frame (frames/<sheet>/*.qpt)

Layout Manager -> "New from template" -> "Specific" -> choose a frame .qpt -> Create. It holds the sheet, the map
item "Map", the frame's lines and decorations, a title, a scale bar, the wind rose and a note.

| Frame | Look |
|---|---|
| ubec_simple_* | the usual map: a black neat line, a line round the sheet |
| ubec_survey1930_* | Survey 1930: a fine line at the map, a heavy outer line |
| ubec_survey1930_stitch_* | the same inside the cross-stitch frame |
| ubec_copperplate1650_* | Copperplate 1650: fine and heavy lines, the quarters of the sky, a cartouche |
| ubec_copperplate1650_stitch_* | the same inside the cross-stitch frame |
| ubec_kosiv_* | Kosiv: the cross-stitch frame, the rosette |

Sheets: A5, A4, A3, A2, A1, A0, B4, B3, B2, B1, B0, Letter, Legal, Tabloid, ANSI-C, ANSI-D, ANSI-E, each landscape
and portrait. Everything on the sheet (lines, type, stitches) grows with the sheet, so an A0 looks like the A4 seen
closer; the map shows more ground at the same scale.

## 2. The coordinate grid (grids/<sheet>/*_grid.qpt)

In the layout: Layout -> "Add Items from Template..." -> the grid file of the same name. It adds an item
"Coordinate grid": a map item that draws no layers, only the coordinate frame (ticks and figures; on the copperplate
the black and white half-steps). Its extent, rotation and CRS follow the item "Map" (Item Properties ->
data-defined), so it pans, zooms and changes CRS with the map. It is saved at the same place and size as "Map": if you
move or resize "Map", move or resize "Coordinate grid" with it (QGIS has no expression for another item's position).
Leave it out for a map without a coordinate frame, or take another look's grid.

Grid settings (select "Coordinate grid" -> Grids):
- CRS: none set, so the grid draws in the map's CRS. For a graticule on a projected map, set the grid's CRS to
  EPSG:4326 (and the interval by hand).
- Interval: data-defined from the map's scale, a round value near the template's spacing on paper (about 20 mm on
  A3): 1-2-5 steps in metres or feet, seconds, minutes and degrees in geographic CRSs. At 1 : 50,000 that is 1 km.
  Override it by switching the data-defined interval off.
- Figures: in projected CRSs the last two figures of each kilometre (full kilometres on round 100 km lines, decimals
  for sub-kilometre steps; in feet CRSs the figures are thousands of feet); in geographic CRSs degrees and minutes
  (48°15′N).

## After creating a layout

1. Select "Map" -> "Set Map Extent to Match Main Canvas Extent", then type a scale. A template cannot know your
   canvas, so the map opens in the project's CRS on a placeholder centred on 0,0.
2. Replace the title and the notes; the cartouche, roses and stitch frames are pictures embedded in the frame.
3. The cross-stitch frames are sized to each sheet in whole stitches: keep the template's map size, or take the
   frame for the sheet you need.
4. The scale bar picks a round segment length (1-2-2.5-5) from the map's scale on refresh and on export; after
   zooming, press "Refresh view" to update its figures. Its length is always right, also before a refresh.
5. Wind roses and the north arrow point to true north, so they stay right in any CRS.

Templates can also go into your profile's `composer_templates` folder (Settings -> User Profiles -> Open Active
Profile Folder): the frames are then listed under "User templates".

## SVG (svg/)

The decorations as files: cross-stitch frames per sheet (svg/<sheet>/, the middle is empty), the copperplate
cartouche, and the three wind roses (arrow: Survey 1930; engraved: Copperplate 1650; rosette: Kosiv). A rose works as
a north arrow: Add Picture -> the SVG -> "Image rotation: Sync with map".

## Changing the templates (../tools/)

`tools/neutralise_templates.py` made the templates independent of place and CRS (it also added the `templateUuid`
QGIS needs to keep the scale bar and roses linked to "Map", and fixed the scale bar's label unit multiplier). It is
idempotent. `tools/test_templates.py` loads frames and grids in QGIS in several CRSs and places and checks grid
intervals, extents and scale bars:

    QT_QPA_PLATFORM=offscreen python3 tools/test_templates.py ubec_qgis_frames /tmp/ubec_test --render

## Fonts (fonts/)

All static (one file per weight), all SIL Open Font License 1.1, all with Ukrainian Cyrillic (tested with
"Ґава · Єнот · Їжак · Іволга · М’ята — Косів, Верховина, Черемош"). Install them before opening the templates, else
QGIS draws the text in another face (Linux: copy to ~/.local/share/fonts/ and run `fc-cache -f`).

| Font | Files | Used by | Source | Licence file |
|---|---|---|---|---|
| Old Standard TT | OldStandard-Regular/Italic/Bold.ttf | survey1930 | Old Standard project (Alexey Kryukov) | OFL-oldstandardtt.txt |
| EB Garamond | EBGaramond-Regular/Italic.otf | copperplate1650 | github.com/octaviopardo/EBGaramond12 (fonts/otf) | OFL-ebgaramond.txt |
| Lora | Lora-Regular/Italic/Bold.otf | kosiv | github.com/cyrealtype/Lora-Cyrillic (fonts/otf, v3.021) | OFL-lora.txt |
| Source Sans 3 | SourceSans3-Regular/Bold.otf | simple, copperplate half-step grid | github.com/adobe-fonts/source-sans (OTF, v3.052) | OFL-sourcesans3.md |

EB Garamond replaced IM FELL English (no Cyrillic), Source Sans 3 replaced DejaVu Sans (not SIL OFL), and the static
Lora files replaced the variable ones.

## Licence

Templates, SVGs and this README: © 2026 UBEC (Ubuntu Bioregional Economic Commons), CC BY-SA 4.0
(https://creativecommons.org/licenses/by-sa/4.0/, full text in ../LICENSE). Credit on a map: "Map frame: UBEC (Ubuntu
Bioregional Economic Commons), CC BY-SA 4.0, github.com/ubeccommon/ubec_qgis". The fonts in fonts/ keep their own SIL
Open Font License and are not covered by CC BY-SA.
