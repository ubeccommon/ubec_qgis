# ubec_qgis

Shared QGIS assets for UBEC maps. Download them when a QGIS project needs them.

## Contents

| Folder | What |
|---|---|
| `ubec_qgis_frames/` | Print-layout frames from "Ask for a map" (gis.ubec.network/cartographer/): 6 looks × 17 sheets × landscape/portrait, matching coordinate grids, roses, cross-stitch borders, cartouche and fonts. See [ubec_qgis_frames/README.md](ubec_qgis_frames/README.md). |
| `tools/` | `neutralise_templates.py` (makes the templates independent of place and CRS), `test_templates.py` (checks them in QGIS). |
| `cartospec/` | `CARTOGRAPHIC_SPEC.md`: the binding cartographic specification for QGIS, MapServer and Mapbender work (themes, colour tokens, fonts, scales, symbols, reference Mapfile, release checklist, agent contract), with the scripts that generate its tables and the checking tools. See [cartospec/README.md](cartospec/README.md). |

### Frame looks

| Frame | Look | Font |
|---|---|---|
| `ubec_simple_*` | black neat line, sheet line | Source Sans 3 |
| `ubec_survey1930_*` | fine line at the map, heavy outer line | Old Standard TT |
| `ubec_survey1930_stitch_*` | the same inside the cross-stitch frame | Old Standard TT |
| `ubec_copperplate1650_*` | fine + heavy lines, quarters of the sky, cartouche | EB Garamond |
| `ubec_copperplate1650_stitch_*` | the same inside the cross-stitch frame | EB Garamond |
| `ubec_kosiv_*` | cross-stitch frame, rosette | Lora |

Sheets: A5, A4, A3, A2, A1, A0, B4, B3, B2, B1, B0, Letter, Legal, Tabloid, ANSI-C, ANSI-D, ANSI-E.

## Download

Everything (about 68 MB):

```bash
git clone --depth 1 https://github.com/ubeccommon/ubec_qgis.git ~/projects/ubec_qgis
```

Only the sheet a project needs (here A3), plus the roses, fonts and READMEs:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/ubeccommon/ubec_qgis.git ~/projects/ubec_qgis && cd ~/projects/ubec_qgis && git sparse-checkout set ubec_qgis_frames/frames/A3 ubec_qgis_frames/grids/A3 ubec_qgis_frames/svg/A3 ubec_qgis_frames/fonts
```

Add another sheet later: `git sparse-checkout add ubec_qgis_frames/frames/A0 ubec_qgis_frames/grids/A0 ubec_qgis_frames/svg/A0`

Update: `git -C ~/projects/ubec_qgis pull`

Without git: GitHub → Code → Download ZIP.

## Use in QGIS

1. Install the fonts in `ubec_qgis_frames/fonts/` (Linux: copy to `~/.local/share/fonts/` and run `fc-cache -f`).
2. Layout Manager → New from template → Specific → a frame `.qpt` from `ubec_qgis_frames/frames/<sheet>/` → Create.
3. Optional coordinate grid: Layout → Add Items from Template… → the matching `_grid.qpt` from `ubec_qgis_frames/grids/<sheet>/`. It follows the map item with the id `Map`.
4. To list the frames under "User templates", copy the sheets you use into your profile's `composer_templates` folder (Settings → User Profiles → Open Active Profile Folder).

The templates are tied to no place and no coordinate system: the map takes the project's CRS, the grid draws in the map's CRS, and the grid interval and scale bar follow the map's scale (kilometre figures in projected CRSs, degrees and minutes in geographic ones). After creating a layout, select "Map" → **Set Map Extent to Match Main Canvas Extent** and type a scale; a template cannot know your canvas, so the map opens on a placeholder centred on 0,0.

## Known gaps

- Placeholder text in the templates is English.
- The coordinate grid follows the map's extent, rotation and CRS, but not its position: if you move or resize "Map", move or resize "Coordinate grid" with it.
- Tested headless in QGIS 3.34 (all 204 frames with their grids, nine CRSs and places); not yet opened in the desktop app of 3.40 or 4.x.

## Licences

| What | Licence |
|---|---|
| Templates (`.qpt`), SVGs (roses, cartouche, cross-stitch frames) and READMEs | © 2026 UBEC (Ubuntu Bioregional Economic Commons), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), full text in [LICENSE](LICENSE) |
| Fonts in `ubec_qgis_frames/fonts/` (Old Standard TT, EB Garamond, Lora, Source Sans 3) | SIL Open Font License 1.1, licence files beside them. **Not** covered by CC BY-SA |
| `cartospec/` (specification text, generators, tools, reference Mapfile) | © 2026 UBEC, CC BY-SA 4.0, as above |

### Credit on maps that use a frame

Put this in the map's credits block:

> Map frame: UBEC (Ubuntu Bioregional Economic Commons), CC BY-SA 4.0, github.com/ubeccommon/ubec_qgis

ShareAlike: if you change the templates or SVGs and share the result, share it under CC BY-SA 4.0 too.
