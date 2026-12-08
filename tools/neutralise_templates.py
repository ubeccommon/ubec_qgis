#!/usr/bin/env python3
"""Make the UBEC frame and grid templates independent of place and CRS.

Run from the repository root:  python3 tools/neutralise_templates.py [--check]

All templates:
  * fonts: IM FELL English (no Cyrillic) -> EB Garamond, DejaVu Sans (not SIL
    OFL) -> Source Sans 3. Lora keeps its family name; the kit now ships the
    static Lora files instead of the variable ones.
  * every layout item gets templateUuid="<its uuid>". QGIS drops item uuids when
    it loads a template and relinks items through templateUuid; without it the
    scale bar and wind rose lose their link to "Map".
Frames (ubec_qgis_frames/frames/**/*.qpt):
  * item "Map": drop the stored CRS, so the map takes the project CRS, and
    replace the stored extent by one of the same size centred on 0,0 (QGIS needs
    an extent of the right shape). Use "Set Map Extent to Match Main Canvas
    Extent" after creating the layout.
  * scale bar: label unit multiplier 1 (it was 1000 although the units are
    already km, so a linked bar drew 500 km and labelled it 0.5), and a
    data-defined segment size from the scale of "Map": a 1-2-2.5-5 value near
    the original segment length on paper. Recalculated on refresh and export.
  * pictures linked to the map (wind roses, north arrow): true north.
  * Kosiv key: the Carpathian placeholder ("meadow and polonyna", 100 m
    contours) becomes a neutral one, like the other placeholder texts.
Grids (ubec_qgis_frames/grids/**/*_grid.qpt):
  * drop the stored CRS of the grid item and centre its extent on 0,0 like the
    map's (extent, rotation and CRS already follow "Map" by data-defined values).
  * drop each grid's own CRS, so it draws in the map's CRS.
  * data-defined interval from the scale of "Map": a round value near the
    template's original spacing on paper (1-2-5 steps in metres or feet,
    second/minute/degree steps in degrees). The
    copperplate "steps" grid takes half the main interval.
  * annotations: kilometre figures in projected CRSs (as before), degrees and
    minutes in geographic CRSs.
  * grid names: "Steps of 500 m" -> "Half steps"; "Kilometres" and "Kilometre
    frame" -> "Coordinate frame" (the intervals now change with the scale).

The script is idempotent: running it again changes nothing.
"""
import math
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent / "ubec_qgis_frames"

# Expression pieces --------------------------------------------------------
# Paper spacing (mm) of the main grid is filled in per template.
INTERVAL_EXPR = (
    "with_variable('v', item_variables('Map'), "
    "with_variable('u', map_get(@v, 'map_units'), "
    "with_variable('m', {mm} * map_get(@v, 'map_scale') / 1000, "
    "with_variable('raw', CASE "
    "WHEN @u = 'degrees' THEN @m / (111320 * cos(radians(y(map_get(@v, 'map_extent_center'))))) "
    "WHEN @u LIKE '%feet%' OR @u LIKE '%foot%' THEN @m / 0.3048 "
    "ELSE @m END, "
    "with_variable('p', 10 ^ floor(log10(@raw)), "
    "with_variable('L', if(@u = 'degrees', "
    "array(1/3600, 2/3600, 5/3600, 10/3600, 15/3600, 30/3600, 1/60, 2/60, 5/60, 10/60, "
    "15/60, 30/60, 1, 2, 5, 10, 15, 30), "
    "array(@p, 2 * @p, 5 * @p, 10 * @p)), "
    "with_variable('d', array_foreach(@L, abs(ln(@element / @raw))), "
    "array_get(@L, array_find(@d, array_min(@d))))))))))"
)

SEGMENT_EXPR = (
    "with_variable('k', {mm} * map_get(item_variables('Map'), 'map_scale') / 1000000, "
    "with_variable('p', 10 ^ floor(log10(@k)), "
    "with_variable('L', array(@p, 2 * @p, 2.5 * @p, 5 * @p, 10 * @p), "
    "with_variable('d', array_foreach(@L, abs(ln(@element / @k))), "
    "array_get(@L, array_find(@d, array_min(@d)))))))"
)

ANNOTATION_EXPR = (
    "if(@map_units = 'degrees', "
    "if(abs(@grid_number * 60 - round(@grid_number * 60)) > 1e-6, "
    "to_dms(@grid_number, @grid_axis, 0, 'suffix'), "
    "if(abs(@grid_number - round(@grid_number)) > 1e-6, "
    "to_dm(@grid_number, @grid_axis, 0, 'suffix'), "
    "to_string(abs(round(@grid_number))) || '°' || "
    "if(@grid_axis = 'x', if(@grid_number < 0, 'W', 'E'), if(@grid_number < 0, 'S', 'N')))), "
    "with_variable('a', abs(@grid_number) / 1000, "
    "if(@grid_number < 0, '-', '') || "
    "if(abs(@a - round(@a)) > 1e-9, to_string(round(@a % 100, 3)), "
    "if(round(@a) % 100 = 0, to_string(round(@a)), "
    "lpad(to_string(round(@a) % 100), 2, '0')))))"
)

MARK = "<!-- ubec: place and CRS independent -->"

FONT_MAP = {
    'fontFamily="IM FELL English"': 'fontFamily="EB Garamond"',
    'fontFamily="DejaVu Sans"': 'fontFamily="Source Sans 3"',
}

KEY_OLD = ('labelText="Green: wood. Yellow: meadow and polonyna.&#10;'
           'Fine lines: every 100 m of height. Waves: streams."')
KEY_NEW = 'labelText="What the colours, lines and symbols mean."' 


def xml_attr(s):
    return (s.replace("&", "&amp;").replace('"', "&quot;")
             .replace("<", "&lt;").replace(">", "&gt;"))


def dd_block(indent, props):
    """<LayoutObject> with data-defined properties, indented like its siblings."""
    lines = ['<LayoutObject>', '  <dataDefinedProperties>', '    <Option type="Map">',
             '      <Option type="QString" name="name" value="" />',
             '      <Option type="Map" name="properties">']
    for name, expr in props:
        lines += [f'        <Option type="Map" name="{name}">',
                  '          <Option type="bool" name="active" value="true" />',
                  f'          <Option type="QString" name="expression" value="{xml_attr(expr)}" />',
                  '          <Option type="int" name="type" value="3" />',
                  '        </Option>']
    lines += ['      </Option>', '      <Option type="QString" name="type" value="collection" />',
              '    </Option>', '  </dataDefinedProperties>', '</LayoutObject>']
    return "".join(f"{indent}{line}\n" for line in lines)


def neutral_extent(tag):
    e = dict(re.findall(r'(\w+)="([-\d.]+)"', tag))
    w = float(e["xmax"]) - float(e["xmin"]); h = float(e["ymax"]) - float(e["ymin"])
    return (f'<Extent xmin="{-w / 2:.3f}" ymin="{-h / 2:.3f}" '
            f'xmax="{w / 2:.3f}" ymax="{h / 2:.3f}" />')


def strip_map_extent_crs(s, item_id):
    """Centre <Extent/> on 0,0 and remove <crs>..</crs> in the map item with this id."""
    m = re.search(r'<LayoutItem type="65639"[^>]*\sid="%s"[^>]*>' % re.escape(item_id), s)
    if not m:
        raise ValueError(f"no map item {item_id!r}")
    start = m.end()
    end = s.index("</LayoutItem>", start)
    body = s[start:end]
    body = re.sub(r'<Extent [^>]*/>', lambda m: neutral_extent(m.group(0)), body, count=1)
    body = re.sub(r'\n[ \t]*<crs>.*?</crs>', "", body, count=1, flags=re.S)
    return s[:start] + body + s[end:], m.group(0)


def paper_spacing_mm(map_tag, extent_tag, interval):
    w_mm = float(re.search(r'\ssize="([\d.]+),', map_tag).group(1))
    ext = dict(re.findall(r'(\w+)="([-\d.]+)"', extent_tag))
    w_ground = float(ext["xmax"]) - float(ext["xmin"])
    return round(interval * w_mm / w_ground, 3)


def add_template_uuids(s):
    def fix(m):
        tag = m.group(0)
        if "templateUuid=" in tag:
            return tag
        u = re.search(r'\suuid="(\{[^"]+\})"', tag)
        return tag.replace(u.group(0), f'{u.group(0)} templateUuid="{u.group(1)}"', 1) if u else tag
    return re.sub(r'<LayoutItem [^>]*>', fix, s)


def swap_fonts(s):
    for old, new in FONT_MAP.items():
        s = s.replace(old, new)
    return s


def do_frame(s):
    s = swap_fonts(s)
    s = s.replace(KEY_OLD, KEY_NEW)
    if MARK in s:
        return s
    s = add_template_uuids(s)
    s, _ = strip_map_extent_crs(s, "Map")

    def scalebar(m):
        tag, body = m.group(1), m.group(2)
        assert 'unitType="km"' in tag, tag
        seg_mm = float(re.search(r'segmentMillimeters="([\d.]+)"', tag).group(1))
        mult = float(re.search(r'numMapUnitsPerScaleBarUnit="([\d.]+)"', tag).group(1))
        units = float(re.search(r'numUnitsPerSegment="([\d.]+)"', tag).group(1))
        tag = re.sub(r'numMapUnitsPerScaleBarUnit="[\d.]+"', 'numMapUnitsPerScaleBarUnit="1"', tag)
        tag = re.sub(r'numUnitsPerSegment="[\d.]+"', f'numUnitsPerSegment="{units / mult:g}"', tag)
        indent = re.search(r'\n([ \t]*)<FrameColor', body).group(1)
        body = body + dd_block(indent, [("dataDefinedScalebarSegmentWidth", SEGMENT_EXPR.format(mm=seg_mm))])
        return tag + body + indent[:-2] + "</LayoutItem>"
    s = re.sub(r'(<LayoutItem type="65646"[^>]*>)(.*?\n)[ \t]*</LayoutItem>', scalebar, s, flags=re.S)

    def picture(m):
        tag = m.group(0)
        if 'mapUuid="{' in tag:
            tag = re.sub(r'northMode="\d"', 'northMode="1"', tag)
        return tag
    s = re.sub(r'<LayoutItem type="65640"[^>]*>', picture, s)
    return s.replace("<Layout ", MARK + "\n<Layout ", 1)


def do_grid(s):
    s = swap_fonts(s)
    if MARK in s:
        return s
    s = add_template_uuids(s)
    ext_tag = re.search(r'<Extent [^>]*/>', s).group(0)
    s, map_tag = strip_map_extent_crs(s, "Coordinate grid")

    grids = list(re.finditer(r'<ComposerMapGrid [^>]*>', s))
    main = [g for g in grids if 'showAnnotation="1"' in g.group(0)] or grids
    main_interval = float(re.search(r'intervalX="([\d.]+)"', main[0].group(0)).group(1))
    mm = paper_spacing_mm(map_tag, ext_tag, main_interval)
    main_expr = INTERVAL_EXPR.format(mm=mm)

    out, pos = [], 0
    for g in grids:
        tag = g.group(0)
        interval = float(re.search(r'intervalX="([\d.]+)"', tag).group(1))
        ratio = interval / main_interval
        expr = main_expr if math.isclose(ratio, 1) else f"({main_expr}) * {ratio:g}"
        tag = (tag.replace('name="Steps of 500 m"', 'name="Half steps"')
                  .replace('name="Kilometres"', 'name="Coordinate frame"')
                  .replace('name="Kilometre frame"', 'name="Coordinate frame"'))
        new_tag = tag.replace(
            re.search(r'annotationExpression="[^"]*"', tag).group(0),
            f'annotationExpression="{xml_attr(ANNOTATION_EXPR)}"')
        end = s.index("</ComposerMapGrid>", g.end())
        body = s[g.end():end]
        body = re.sub(r'\n[ \t]*<spatialrefsys .*?</spatialrefsys>', "", body, count=1, flags=re.S)
        indent = re.search(r'\n([ \t]*)<text-style', body).group(1)
        body = body.rstrip(" \t") + dd_block(indent, [("dataDefinedMapGridIntervalX", expr), ("dataDefinedMapGridIntervalY", expr)]) + indent[:-2]
        out.append(s[pos:g.start()] + new_tag + body)
        pos = end
    out.append(s[pos:])
    s = "".join(out)
    return s.replace("<Layout ", MARK + "\n<Layout ", 1)


def main():
    check = "--check" in sys.argv
    changed = 0
    for f in sorted(ROOT.glob("frames/*/*.qpt")) + sorted(ROOT.glob("grids/*/*.qpt")):
        s = f.read_text(encoding="utf-8")
        new = do_grid(s) if f.parent.parent.name == "grids" else do_frame(s)
        if new != s:
            changed += 1
            if not check:
                f.write_text(new, encoding="utf-8")
    print(f"{'would change' if check else 'changed'}: {changed} templates")
    return 1 if (check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())
