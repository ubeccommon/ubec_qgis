# ubec_qgis

Shared QGIS assets for UBEC maps. Download them when a QGIS project needs them.

## Contents

| Folder | What |
|---|---|
| `ubec_qgis_frames/` | Print-layout frames from "Ask for a map" (gis.ubec.network/cartographer/): 6 looks × 17 sheets × landscape/portrait, matching coordinate grids, roses, cross-stitch borders, cartouche and fonts. See [ubec_qgis_frames/README.md](ubec_qgis_frames/README.md). |

### Frame looks

| Frame | Look | Font |
|---|---|---|
| `ubec_simple_*` | black neat line, sheet line | DejaVu Sans |
| `ubec_survey1930_*` | fine line at the map, heavy outer line | Old Standard TT |
| `ubec_survey1930_stitch_*` | the same inside the cross-stitch frame | Old Standard TT |
| `ubec_copperplate1650_*` | fine + heavy lines, quarters of the sky, cartouche | IM FELL English |
| `ubec_copperplate1650_stitch_*` | the same inside the cross-stitch frame | IM FELL English |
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

The templates open at 1:50,000 on Verkhovyna in EPSG:32635 (WGS 84 / UTM 35N). Outside 24–30° E, set the grid CRS to your UTM zone.

## Known gaps

- **IM FELL English** (copperplate frames) has no Cyrillic: Ukrainian titles fall back to another font.
- **Lora** is included as a variable font; static files work more reliably in QGIS.
- **DejaVu Sans** (simple frame) is under the Bitstream Vera / DejaVu licence, not SIL OFL.
- Placeholder text in the templates is English.
- Stated for QGIS 3.28 or newer; not yet tested in the QGIS 4.x line.

## Licences

| What | Licence |
|---|---|
| Templates (`.qpt`), SVGs (roses, cartouche, cross-stitch frames) and READMEs | © 2026 UBEC (Ubuntu Bioregional Economic Commons), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), full text in [LICENSE](LICENSE) |
| Fonts in `ubec_qgis_frames/fonts/` (Old Standard TT, IM FELL English, Lora) | SIL Open Font License 1.1, licence files beside them. **Not** covered by CC BY-SA |
| DejaVu Sans (used by the simple frame, not included) | Bitstream Vera / DejaVu licence |

### Credit on maps that use a frame

Put this in the map's credits block:

> Map frame: UBEC (Ubuntu Bioregional Economic Commons), CC BY-SA 4.0, github.com/ubeccommon/ubec_qgis

ShareAlike: if you change the templates or SVGs and share the result, share it under CC BY-SA 4.0 too.
