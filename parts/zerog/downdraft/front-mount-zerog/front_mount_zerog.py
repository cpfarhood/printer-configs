#!/usr/bin/env python3
"""Builds the ZeroG version of DownDraft's 5015 low front mount and its logo LED parts.

Reads the unchanged Voron files under upstream/ and writes, next to this script:

  [a]_5015_Front_Mount_Low_ZeroG_Orbits.3mf    front mount + two-colour pattern: the logo as a sun, with its planets
  [c]_LED_Diffuser_ZeroG.stl                   logo diffuser with ZeroG ribs
  [o]_LED_Diffuser_Mask_ZeroG.stl              diffuser mask with one opening for the new diffuser
  preview.png                                  the pattern as seen from the front

Needs numpy, shapely (2.1 or newer), manifold3d and pillow:  pip install numpy shapely manifold3d pillow

Two coordinate systems are used. "Part" coordinates are the front mount's own, as in the Voron files:
the decorated face lies on the bed at z = -0.3 and is seen from below, and on the toolhead the part hangs
with its -y end (the logo) at the top and its two legs pointing down beside the nozzle. "Viewer" coordinates
are what you see standing in front of the printer: u = x, v = -y. The artwork is laid out in viewer
coordinates. (The Voron logo looks the same upside down, so it does not show which way up the part goes;
the render in the DownDraft repository does.)
"""
import math
import os
import random
import re
import struct
import zipfile

import numpy as np
import manifold3d as m3
import shapely
from manifold3d import CrossSection, Manifold, Mesh
from PIL import Image, ImageDraw
from shapely import affinity
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union

HERE = os.path.dirname(os.path.abspath(__file__))
CUTTERS = os.path.join(HERE, "upstream/STLs/Extras/Front_Mount_Cutter_Models")
LED = os.path.join(HERE, "upstream/STLs/Common_Parts/LED_Mounts/Logo_LED")

# ---- dimensions, mm -------------------------------------------------------------------------------

FACE_Z = -0.3            # the decorated face (bed side) of the front mount
INLAY_TOP = 0.3          # the pattern is 0.6 mm deep, three 0.2 mm layers; upstream's is 0.4 and let the main colour show through
POCKET_Z = 2.8           # floor of the pocket behind the logo, where the diffuser mask sits

# The ZeroG mark: the first polygon of docs/assets/images/logo-zerog.svg in github.com/ZeroGDesign/docs
# (commit 93efa7d), in SVG units with y pointing down.
MARK = [(238.7, 0.4), (203.6, 0.4), (196.6, 0.4), (153, 0.4), (37.4, 0.4), (0, 0.4), (0, 36), (0, 122.9),
        (37.4, 96.3), (37.4, 36), (153, 36), (0, 145.1), (0, 165), (119.2, 250), (238.7, 164.8), (238.7, 56.5),
        (130.2, 133.9), (213.1, 133.9), (118.6, 201.3), (56.5, 156.9), (238.7, 26.9)]
MARK_W, MARK_H = 238.7, 249.6

# The lit logo. 10.2 mm is the tallest mark whose outline, with the clearances below, stays 0.4 mm inside
# the mask's rim and 0.2 mm inside the top of the diffuser's base; the centre is nudged 0.2 mm for that.
LOGO_HEIGHT = 10.2
LOGO_CENTRE = (0.17, 94.2)        # viewer coordinates
LOGO_BACK_CHAMFER = 0.2           # lead-in for the diffuser's ribs on the pocket side
RIB_CLEARANCE = 0.1               # diffuser rib to logo cut, per side (upstream: about 0.09)
RIB_HEIGHT = 0.8                  # how far the ribs reach into the front mount (upstream: 0.8)
PLINTH_HEIGHT = 1.2               # diffuser step that fills the mask's opening (the mask floor is 1.2)
PLINTH_CLEARANCE = 0.05           # plinth to mask opening is this plus MASK_CLEARANCE, per side
MASK_CLEARANCE = 0.1

# Where the stock LED parts sit, found by matching their Voron logo bars to the front mount's cuts and their
# outlines to the pocket (only one way round fits):
#   diffuser file:  x = -u + 13.4609,  y = -v - 255.7935   (bars up in the file, towards the face when fitted)
#   mask file:      x = -u + 1.3194,   y =  v - 128.8067   (floor down in the file, against the pocket floor)
DIFFUSER_AT = (13.4609, -255.7935)
MASK_AT = (1.3194, -128.8067)
DIFFUSER_BASE_TOP = 3.2           # z in the diffuser file where the stock logo bars start

# The pattern, viewer coordinates
MIN_MAIN, MIN_INLAY = 0.6, 0.4    # narrower slivers of either colour are merged into the other
RIM = 0.9                         # the pattern stops this far short of the plate's edge

# Orbits: the lit logo is the sun. Orbit radius, angle round the logo, planet diameter, kind. The angles are
# picked to put each planet on a clear piece of the plate; the radii are not to any scale.
ORBIT_LINE = 0.7
SUN_RING = (8.6, 0.9)             # radius and line width of the ring round the logo
PLANETS = [(13.5, 200, 1.9, "plain"),       # Mercury
           (19.0, -27, 2.7, "plain"),       # Venus
           (25.5, 214, 2.9, "moon"),        # Earth
           (32.5, -44, 2.3, "plain"),       # Mars
           (42.5, 232, 5.4, "bands"),       # Jupiter
           (50.5, -58, 3.8, "ringed"),      # Saturn
           (56.5, 247, 3.2, "plain"),       # Uranus
           (59.5, -66.9, 3.0, "plain")]     # Neptune
BELT_RADIUS, BELT_PITCH = 37.5, 1.9         # the asteroid belt: a row of dots between Mars and Jupiter
PLANET_HALO = 0.9                           # main colour kept clear round each planet

COLOURS = {"main": "#28282C", "inlay": "#E34234"}          # preview and 3MF display colours only


# ---- mesh and polygon helpers ---------------------------------------------------------------------

def read_3mf_bodies(path):
    with zipfile.ZipFile(path) as z:
        text = z.read("3D/3dmodel.model").decode("utf-8")
    out = []
    for attrs, body in re.findall(r"<object\b([^>]*)>(.*?)</object>", text, re.S):
        name = re.search(r'name="([^"]*)"', attrs).group(1)
        vs = np.array(re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', body), dtype=np.float64)
        ts = np.array(re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', body), dtype=np.uint32)
        out.append((name, Manifold(Mesh(vert_properties=vs.astype(np.float32), tri_verts=ts))))
    return out


def read_stl(path):
    rec = np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")])
    with open(path, "rb") as f:
        f.seek(80)
        n = struct.unpack("<I", f.read(4))[0]
        d = np.frombuffer(f.read(n * 50), dtype=rec)
    v = d["v"].reshape(-1, 3).astype(np.float64)
    uniq, inv = np.unique(np.round(v, 5), axis=0, return_inverse=True)
    return Manifold(Mesh(vert_properties=uniq.astype(np.float32), tri_verts=inv.reshape(-1, 3).astype(np.uint32)))


def arrays(m):
    me = m.to_mesh()
    return np.asarray(me.vert_properties)[:, :3].astype(np.float64), np.asarray(me.tri_verts)


def write_stl(path, m):
    v, t = arrays(m)
    tri = v[t]
    nrm = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    ln = np.linalg.norm(nrm, axis=1)
    ln[ln == 0] = 1
    d = np.zeros(len(tri), dtype=np.dtype([("n", "<3f4"), ("v", "<9f4"), ("a", "<u2")]))
    d["n"] = nrm / ln[:, None]
    d["v"] = tri.reshape(-1, 9)
    with open(path, "wb") as f:
        f.write(b"\0" * 80)
        f.write(struct.pack("<I", len(tri)))
        f.write(d.tobytes())


def write_3mf(path, title, objects, colours=None, added="ZeroG logo and pattern"):
    """objects: list of (name, colour key, manifold). One 3MF object per entry, as in the upstream files."""
    colours = colours or COLOURS
    keys = list(colours)
    xml = ['<?xml version="1.0" encoding="utf-8"?>',
           '<model xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" unit="millimeter" xml:lang="en-US">',
           ' <metadata name="Title">%s</metadata>' % title,
           ' <metadata name="Designer">Voron Design (DownDraft); %s added for cpfarhood/printer-configs</metadata>' % added,
           ' <metadata name="LicenseTerms">See README.md beside this file</metadata>',
           ' <resources>', '  <basematerials id="1">']
    xml += ['   <base name="%s" displaycolor="%s"/>' % (k, colours[k]) for k in keys]
    xml.append('  </basematerials>')
    for i, (name, key, m) in enumerate(objects):
        v, t = arrays(m)
        xml.append('  <object id="%d" name="%s" type="model" pid="1" pindex="%d"><mesh><vertices>' % (i + 2, name, keys.index(key)))
        xml += ['   <vertex x="%.5f" y="%.5f" z="%.5f"/>' % tuple(p) for p in v]
        xml.append('  </vertices><triangles>')
        xml += ['   <triangle v1="%d" v2="%d" v3="%d"/>' % tuple(p) for p in t]
        xml.append('  </triangles></mesh></object>')
    xml.append(' </resources>')
    xml.append(' <build>')
    xml += ['  <item objectid="%d"/>' % (i + 2) for i in range(len(objects))]
    xml += [' </build>', '</model>']
    def put(z, name, data):      # fixed date, so a rebuild gives the same file
        info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
        info.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(info, data)

    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        put(z, "[Content_Types].xml",
                   '<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
                   '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        put(z, "_rels/.rels",
                   '<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        put(z, "3D/3dmodel.model", "\n".join(xml))


def polys(geom):
    if geom.is_empty:
        return []
    if isinstance(geom, Polygon):
        return [geom]
    return [p for g in getattr(geom, "geoms", []) for p in polys(g)]


def extrude(geom, z0, z1):
    rings = []
    for p in polys(geom):
        p = shapely.geometry.polygon.orient(p, 1.0)
        rings.append(np.array(p.exterior.coords[:-1]))
        rings += [np.array(r.coords[:-1]) for r in p.interiors]
    return CrossSection(rings, m3.FillRule.EvenOdd).extrude(z1 - z0).translate((0, 0, z0))


def section(m, z):
    """Cross-section of a solid at height z."""
    out = Polygon()
    rings = [Polygon(np.asarray(c)).buffer(0) for c in m.slice(z).to_polygons() if len(c) >= 3]
    for p in sorted(rings, key=lambda p: -p.area):
        out = out.symmetric_difference(p)
    return out


def chamfer(geom, z_wide, z_narrow, size):
    """Solid that widens `geom` by `size` at z_wide and by nothing at z_narrow (a 45 degree chamfer cutter).
    Built as the union of one convex hull per triangle of the outline, which is exact for any outline."""
    parts = []
    for p in polys(geom):
        for tri in polys(shapely.constrained_delaunay_triangles(p)):
            wide = np.array(tri.buffer(size, quad_segs=3).exterior.coords[:-1])
            narrow = np.array(tri.exterior.coords[:-1])
            pts = np.vstack([np.column_stack([wide, np.full(len(wide), z_wide)]),
                             np.column_stack([narrow, np.full(len(narrow), z_narrow)])])
            parts.append(Manifold.hull_points(pts.astype(np.float64)))
    return Manifold.batch_boolean(parts, m3.OpType.Add)


def mirror(geom):
    """viewer <-> part"""
    return affinity.scale(geom, xfact=1, yfact=-1, origin=(0, 0))


def to_diffuser(geom):
    """viewer -> the diffuser file's coordinates"""
    return affinity.translate(affinity.rotate(geom, 180, origin=(0, 0)), *DIFFUSER_AT)


def to_mask(geom):
    """viewer -> the mask file's coordinates"""
    return affinity.translate(affinity.scale(geom, xfact=-1, yfact=1, origin=(0, 0)), *MASK_AT)


def mark(height, cu, cv):
    """The ZeroG mark, upright, in viewer coordinates."""
    s = height / MARK_H
    return Polygon([((x - MARK_W / 2) * s + cu, (0.4 + MARK_H / 2 - y) * s + cv) for x, y in MARK])


def solids(m):
    """Drops the zero-volume specks a cut can leave where two surfaces only touch."""
    return Manifold.compose([c for c in m.decompose() if c.volume() > 1e-3])


def check(name, m):
    assert m.status() == m3.Error.NoError, (name, m.status())
    assert m.volume() > 0, name
    print("  %-44s %9.2f mm3  %6d triangles" % (name, m.volume(), m.num_tri()))


# ---- the front mount ------------------------------------------------------------------------------

def load_upstream():
    """The patternless front mount: Voron's Hex pattern model with its pattern bodies joined back on."""
    bodies = read_3mf_bodies(os.path.join(CUTTERS, "[a]_5015_Front_Mount_Low_Hex.3mf"))
    return Manifold.batch_boolean([m for n, m in bodies], m3.OpType.Add)


def zerog_plate(blank, shape=None):
    """The patternless mount with the Voron logo filled in and the ZeroG mark cut through instead
    (or `shape`, another logo in viewer coordinates)."""
    window = box(-9, -102, 9, -86)
    voron = window.difference(section(blank, FACE_Z + 0.01))            # widest part of the old cuts
    filled = blank + extrude(voron.buffer(0.05), FACE_Z, POCKET_Z)
    assert window.difference(section(filled, 1.0)).area < 1e-6
    assert abs(section(filled, POCKET_Z + 0.2).area - section(blank, POCKET_Z + 0.2).area) < 1e-3   # pocket untouched
    logo = mirror(shape or mark(LOGO_HEIGHT, *LOGO_CENTRE))
    cutter = extrude(logo, FACE_Z - 1, POCKET_Z + 1) + chamfer(logo, POCKET_Z + 0.01, POCKET_Z - LOGO_BACK_CHAMFER, LOGO_BACK_CHAMFER + 0.01)
    return filled - cutter, logo


def tidy(pattern, face):
    """Removes what a 0.4 mm nozzle cannot draw: thin slivers of the main colour left between lines become
    inlay, and thin scraps of inlay (line ends clipped by a hole, say) are dropped."""
    pattern = pattern.intersection(face)
    main = face.difference(pattern)
    thin = main.difference(main.buffer(-MIN_MAIN / 2).buffer(MIN_MAIN / 2))
    edge = Polygon(max(polys(face), key=lambda p: p.area).exterior).exterior
    thin = unary_union([p for p in polys(thin) if p.area > 0.02 and p.distance(edge) > 0.01])   # the rim keeps its main colour
    pattern = pattern.union(thin.buffer(0.02)).intersection(face)
    keep = pattern.buffer(-MIN_INLAY / 2).buffer(MIN_INLAY / 2).intersection(pattern)
    return unary_union([p for p in polys(keep) if p.area > 0.5])


def outline(face):
    return Polygon(max(polys(face), key=lambda p: p.area).exterior)


def polar(c, r, deg):
    return (c[0] + r * math.cos(math.radians(deg)), c[1] + r * math.sin(math.radians(deg)))


def ring(c, r, w):
    return Point(c).buffer(r + w / 2, 96).difference(Point(c).buffer(r - w / 2, 96))


def orbits(face):
    sun = LOGO_CENTRE
    rnd = random.Random(3)
    bodies, halos = [], []
    for r, a, d, kind in PLANETS:
        c = polar(sun, r, a)
        body = Point(c).buffer(d / 2, 32)
        halo = Point(c).buffer(d / 2 + PLANET_HALO, 32)
        if kind == "moon":
            m = polar(c, d / 2 + 1.5, 35)
            body = body.union(Point(m).buffer(0.6, 16))
            halo = halo.union(Point(m).buffer(0.6 + PLANET_HALO - 0.1, 16))
        if kind == "bands":
            cut = unary_union([box(c[0] - 4, c[1] + y - 0.35, c[0] + 4, c[1] + y + 0.35) for y in (-1.0, 0.75)])
            body = body.difference(affinity.rotate(cut, 12, origin=c))
        if kind == "ringed":       # the ring passes in front of the planet below its middle and behind it above
            e = Point(c).buffer(1.0, 48)
            rg = affinity.rotate(affinity.scale(e, 4.1, 1.5, origin=c).difference(affinity.scale(e, 3.35, 0.95, origin=c)), 24, origin=c)
            front = affinity.rotate(box(c[0] - 6, c[1] - 6, c[0] + 6, c[1] - 0.4), 24, origin=c)
            body = body.union(rg.difference(Point(c).buffer(d / 2 + 0.55, 32))).union(rg.intersection(front))
            halo = halo.union(affinity.rotate(affinity.scale(e, 5.0, 2.4, origin=c), 24, origin=c))
        bodies.append(body)
        halos.append(halo)
    halos = unary_union(halos)
    inside = outline(face).buffer(-RIM)
    lines = unary_union([ring(sun, *SUN_RING)] + [ring(sun, r, ORBIT_LINE) for r, *_ in PLANETS])
    lines = lines.difference(halos).intersection(inside).intersection(face)
    lines = [p for p in polys(lines) if p.area > 1.5]              # no stubs between a planet and the edge
    belt, room = [], face.buffer(-0.6).intersection(inside).difference(halos)
    for k in range(int(math.pi * BELT_RADIUS / BELT_PITCH)):       # the lower half of the circle
        dot = Point(polar(sun, BELT_RADIUS + rnd.uniform(-0.7, 0.7), 180 + math.degrees(k * BELT_PITCH / BELT_RADIUS)))
        dot = dot.buffer(rnd.uniform(0.5, 0.65), 12)
        if room.contains(dot):
            belt.append(dot)
    return unary_union(lines + belt + [b.intersection(inside) for b in bodies])


def outline_holes(face):
    return max(polys(face), key=lambda p: p.area).interiors


def split(plate, pattern_viewer):
    """Front mount and inlay bodies for one pattern."""
    pat = mirror(pattern_viewer)
    inlay = solids(extrude(pat, FACE_Z, INLAY_TOP) ^ plate)
    main = solids(plate - extrude(pat, FACE_Z - 1, INLAY_TOP))
    assert abs(main.volume() + inlay.volume() - plate.volume()) < 0.05
    assert (main ^ inlay).volume() < 1e-3
    return main, inlay


# ---- logo LED parts -------------------------------------------------------------------------------

def diffuser(shape=None):
    stock = read_stl(os.path.join(LED, "[c]_LED_Diffuser.stl"))
    lo, hi = stock.bounding_box()[:3], stock.bounding_box()[3:]
    base = stock ^ Manifold.cube((hi[0] - lo[0] + 2, hi[1] - lo[1] + 2, DIFFUSER_BASE_TOP - lo[2] + 1)).translate((lo[0] - 1, lo[1] - 1, lo[2] - 1))
    logo = to_diffuser(shape or mark(LOGO_HEIGHT, *LOGO_CENTRE))
    plinth = logo.convex_hull.buffer(-PLINTH_CLEARANCE, join_style=2)
    top = Polygon(section(stock, DIFFUSER_BASE_TOP - 0.01).exterior).buffer(0.2).buffer(-0.2)
    assert top.buffer(-0.1).contains(plinth), "plinth too close to the edge of the diffuser's base"
    z1 = DIFFUSER_BASE_TOP + PLINTH_HEIGHT
    ribs = logo.buffer(-RIB_CLEARANCE, join_style=2)
    return base + extrude(plinth, DIFFUSER_BASE_TOP - 0.2, z1) + extrude(ribs, z1 - 0.2, z1 + RIB_HEIGHT), stock


def mask(shape=None):
    stock = read_stl(os.path.join(LED, "[o]_LED_Diffuser_Mask.stl"))
    floor = max(polys(section(stock, 0.6)), key=lambda p: p.area)
    outline = Polygon(max(polys(section(stock, 0.02)), key=lambda p: p.area).exterior)
    holes = unary_union([Polygon(r).buffer(0.5) for r in floor.interiors]).intersection(outline)
    logo = to_mask(shape or mark(LOGO_HEIGHT, *LOGO_CENTRE))
    opening = logo.convex_hull.buffer(MASK_CLEARANCE, join_style=2)
    rim = Polygon(polys(section(stock, 2.5))[0].interiors[0])
    assert rim.buffer(-0.3).contains(opening), "opening too close to the mask's rim"
    return stock + extrude(holes, 0, 1.2) - extrude(opening, -1, 1.2 + 0.01), stock


# ---- preview --------------------------------------------------------------------------------------

def preview(path, face, variants, logo, colours=None, background="#F2F2F2", lit="#FFF4D6"):
    """colours: optional {variant name: (main, inlay)} for sheets that are not in the default pair."""
    pp, margin = 14, 3
    x0, y0, x1, y1 = face.bounds
    w, h = int((x1 - x0 + 2 * margin) * pp), int((y1 - y0 + 2 * margin) * pp)
    cols = min(len(variants), 3)
    rows = -(-len(variants) // cols)
    sheet = Image.new("RGB", (w * cols, (h + 40) * rows), background)

    def px(c):
        return ((c[0] - x0 + margin) * pp, (y1 - c[1] + margin) * pp)

    def paint(im, geom, colour):
        layer = Image.new("1", im.size, 0)
        d = ImageDraw.Draw(layer)
        for p in sorted(polys(geom), key=lambda p: -p.area):      # largest first, so a shape inside a ring survives
            d.polygon([px(c) for c in p.exterior.coords], fill=1)
            for r in p.interiors:
                if Polygon(r).area > 0.01:
                    d.polygon([px(c) for c in r.coords], fill=0)
        im.paste(Image.new("RGB", im.size, colour), (0, 0), layer)

    for i, (name, pattern) in enumerate(variants):
        im = Image.new("RGB", (w, h), background)
        main_colour, inlay_colour = (colours or {}).get(name, (COLOURS["main"], COLOURS["inlay"]))
        paint(im, face.union(logo), main_colour)
        paint(im, pattern.intersection(face), inlay_colour)
        paint(im, logo, lit)
        col, row = i % cols, i // cols
        sheet.paste(im, (col * w, row * (h + 40)))
        ImageDraw.Draw(sheet).text((col * w + 12, row * (h + 40) + h + 12), name.replace("_", " "), fill="#333333")
    sheet.save(path)


# ---- main -----------------------------------------------------------------------------------------

def main():
    blank = load_upstream()
    plate, _ = zerog_plate(blank)
    face_v = mirror(section(plate, FACE_Z + 0.01))
    variants = [("Orbits", tidy(orbits(face_v), face_v))]

    print("front mount")
    check("upstream, pattern filled in", blank)
    check("with the ZeroG logo, no pattern", plate)
    for name, pattern in variants:
        main_body, inlay = split(plate, pattern)
        title = "[a]_5015_Front_Mount_Low_ZeroG_%s" % name
        check(title + " Main", main_body)
        check(title + " Inlay", inlay)
        write_3mf(os.path.join(HERE, title + ".3mf"), title, [("Main", "main", main_body), ("Inlay", "inlay", inlay)])

    print("logo LED parts")
    d, d_stock = diffuser()
    k, k_stock = mask()
    check("[c]_LED_Diffuser.stl (upstream)", d_stock)
    check("[c]_LED_Diffuser_ZeroG.stl", d)
    check("[o]_LED_Diffuser_Mask.stl (upstream)", k_stock)
    check("[o]_LED_Diffuser_Mask_ZeroG.stl", k)
    write_stl(os.path.join(HERE, "[c]_LED_Diffuser_ZeroG.stl"), d)
    write_stl(os.path.join(HERE, "[o]_LED_Diffuser_Mask_ZeroG.stl"), k)

    preview(os.path.join(HERE, "preview.png"), face_v, variants, mark(LOGO_HEIGHT, *LOGO_CENTRE))


if __name__ == "__main__":
    main()
