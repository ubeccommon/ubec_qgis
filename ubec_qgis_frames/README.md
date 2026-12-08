# UBEC map frames for QGIS print layouts

The frames of "Ask for a map" (gis.ubec.network/cartographer/), for your own maps in QGIS 3.28 or newer. Each look
comes as two files: the frame, and its coordinate grid.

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
"Coordinate grid": a map item that draws no layers, only the coordinate frame (kilometre ticks and figures; on the
copperplate the black and white steps of 500 m). Its place, size, extent, rotation and CRS follow the item "Map"
(Item Properties -> data-defined), so it can stand on any layout whose map item has the id "Map", and it moves and
zooms with the map. Leave it out for a map without a coordinate frame, or take another look's grid.

Grid settings (select "Coordinate grid" -> Grids): UTM zone 35N (EPSG:32635), every 1000 m, the last two figures of
each kilometre. Elsewhere than 24-30 deg E set the grid's CRS to your UTM zone; for a wider map a larger interval.

## After creating a layout

1. Select "Map" -> "Set Map Extent to Match Main Canvas Extent", or type a scale (they open at 1 : 50,000 on
   Verkhovyna, in UTM zone 35N so the kilometre grid stands square).
2. Replace the title and the notes; the cartouche, roses and stitch frames are pictures embedded in the frame.
3. The cross-stitch frames are sized to each sheet in whole stitches: keep the template's map size, or take the
   frame for the sheet you need.

Templates can also go into your profile's `composer_templates` folder (Settings -> User Profiles -> Open Active
Profile Folder): the frames are then listed under "User templates".

## SVG (svg/)

The decorations as files: cross-stitch frames per sheet (svg/<sheet>/, the middle is empty), the copperplate
cartouche, and the three wind roses (arrow: Survey 1930; engraved: Copperplate 1650; rosette: Kosiv). A rose works as
a north arrow: Add Picture -> the SVG -> "Image rotation: Sync with map".

## Fonts (fonts/)

Old Standard TT, IM FELL English and Lora, under the SIL Open Font License (licences beside them). Install them
before opening the templates, else QGIS draws the text in another face. The simple frame uses DejaVu Sans.

## Licence

Templates, SVGs and this README: © 2026 UBEC (Ubuntu Bioregional Economic Commons), CC BY-SA 4.0
(https://creativecommons.org/licenses/by-sa/4.0/, full text in ../LICENSE). Credit on a map: "Map frame: UBEC (Ubuntu
Bioregional Economic Commons), CC BY-SA 4.0, github.com/ubeccommon/ubec_qgis". The fonts in fonts/ keep their own SIL
Open Font License and are not covered by CC BY-SA.
