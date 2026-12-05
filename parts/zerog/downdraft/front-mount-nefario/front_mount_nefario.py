#!/usr/bin/env python3
"""Builds the Dr. Nefario version of DownDraft's 5015 low front mount and its logo LED parts.

Uses the build script and the unchanged Voron files of the ZeroG version in ../front-mount-zerog, and
writes, next to this script:

  [a]_5015_Front_Mount_Low_Nefario.3mf    front mount + two-colour drawing of Dr. Nefario
  [c]_LED_Diffuser_Nefario.stl            logo diffuser with two round ribs
  [o]_LED_Diffuser_Mask_Nefario.stl       diffuser mask with one opening for the new diffuser
  preview.png                             the drawing as seen from the front

The lit logo is the pair of lenses in his goggles. The drawing is made for a white mount with a black inlay:
the plate is his lab coat, and the fan opening sits in his chest. Everything is laid out in viewer
coordinates (u = x, v = -y of the part: what you see standing in front of the printer); see the other script
for the two coordinate systems. The figure is drawn about u = 0 and one half is mirrored, bar the buttons.

Needs numpy, shapely (2.1 or newer), manifold3d and pillow:  pip install numpy shapely manifold3d pillow
"""
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "front-mount-zerog"))

import front_mount_zerog as zg                       # noqa: E402
from shapely import affinity                         # noqa: E402
from shapely.geometry import LineString, Point, Polygon, box   # noqa: E402
from shapely.ops import unary_union                  # noqa: E402

# ---- dimensions, mm, viewer coordinates -----------------------------------------------------------

# The lit logo: the two lenses of his goggles. 5.6 mm lenses 6.8 mm apart are about the largest pair whose
# outline, with the clearances of the other script, stays inside the diffuser's base and the mask's rim.
LENS = 5.6
LENS_SPACING = 6.8
GOGGLES_AT = (0.0, 95.75)
FRAME = 1.3                       # width of the goggle frame, drawn right up to the lens cuts

BOLD, LINE, FINE = 0.9, 0.8, 0.7  # line widths: the head, the coat, the face
CLEAR = 0.8                       # main colour kept between a part of the figure and what passes behind it
RIM = 0.9                         # the drawing stops this far short of the plate's edge

COLOURS = ("#F3F2ED", "#1D1D20")  # main and inlay, for the preview and the 3MF display colours


# ---- drawing helpers ------------------------------------------------------------------------------

def smooth(points, rounds=4, closed=False):
    """Chaikin corner cutting: a smooth curve through the neighbourhood of the control points."""
    pts = [tuple(p) for p in points]
    for _ in range(rounds):
        pairs = list(zip(pts, pts[1:] + pts[:1])) if closed else list(zip(pts, pts[1:]))
        new = [] if closed else [pts[0]]
        for a, b in pairs:
            new += [(a[0] * 0.75 + b[0] * 0.25, a[1] * 0.75 + b[1] * 0.25), (a[0] * 0.25 + b[0] * 0.75, a[1] * 0.25 + b[1] * 0.75)]
        if not closed:
            new.append(pts[-1])
        pts = new
    return pts


def stroke(points, width, rounds=4):
    """A smooth line through the neighbourhood of `points`, with round ends."""
    return LineString(smooth(points, rounds)).buffer(width / 2, quad_segs=6)


def blob(points, rounds=4):
    """A smooth closed shape round the control points."""
    return Polygon(smooth(points, rounds, closed=True))


def flip(geom):
    return affinity.scale(geom, xfact=-1, yfact=1, origin=(0, 0))


def both(geom):
    return unary_union([geom, flip(geom)])


def sides(points):
    """A closed outline from its right half, listed from the top of the centre line to the bottom."""
    return points + [(-u, v) for u, v in reversed(points[1:-1])]


# ---- the head -------------------------------------------------------------------------------------

def lenses():
    return unary_union([Point(GOGGLES_AT[0] + s * LENS_SPACING / 2, GOGGLES_AT[1]).buffer(LENS / 2, 48) for s in (-1, 1)])


def head():
    """Returns his head as (what it covers, what is drawn)."""
    # a tall bald dome, widest at the goggles, sagging to jowls and a small chin
    skull = blob(sides([(0, 104.75), (3.6, 104.6), (6.6, 102.7), (7.9, 99.4), (8.1, 96.0), (7.9, 92.6),
                        (7.3, 89.4), (6.4, 86.6), (4.7, 84.4), (2.3, 83.4), (0, 83.3)]))
    outline = skull.difference(skull.buffer(-BOLD))
    frames = lenses().buffer(FRAME, 48)

    ear = affinity.scale(Point(8.9, 92.0).buffer(1.0, 32), 2.0, 2.5)
    ear = ear.difference(affinity.scale(Point(8.9, 92.0).buffer(1.0, 32), 2.0 - FINE, 2.5 - FINE))
    ear = ear.union(stroke([(8.6, 93.1), (9.4, 92.3), (8.9, 91.2)], 0.5, 2))          # the fold inside it

    # what is left of his hair: three wisps a side, sticking out above the ears
    wisps = [Polygon([(7.5, 97.0), (7.8, 98.9), (11.4, 97.3)]),
             Polygon([(7.5, 99.0), (7.0, 100.9), (11.1, 100.5)]),
             Polygon([(6.8, 101.0), (5.8, 102.6), (9.7, 103.2)])]

    brow = unary_union([stroke([(-3.1, 100.9), (0, 101.4), (3.1, 100.9)], 0.6), stroke([(-2.0, 102.5), (0, 102.8), (2.0, 102.5)], 0.6)])
    nose = stroke([(-1.4, 93.0), (-1.5, 90.6), (-1.3, 88.9), (0, 87.9), (1.3, 88.9), (1.5, 90.6), (1.4, 93.0)], FINE, 3)
    mouth = stroke([(-3.0, 86.5), (-1.6, 85.8), (0, 85.6), (1.6, 85.8), (3.0, 86.5)], FINE)

    behind = both(unary_union([ear] + wisps)).difference(skull)
    drawn = unary_union([outline, frames, behind, brow, nose, mouth])
    return unary_union([skull, behind]), drawn


# ---- the coat -------------------------------------------------------------------------------------

def coat(face):
    """Returns the lab coat, gloves and boots: everything below the head."""
    edge = zg.outline(face)
    (fan, fan_r) = max(((p.centroid.coords[0], (p.area / 3.14159265) ** 0.5) for p in map(Polygon, zg.outline_holes(face))),
                       key=lambda c: c[1])

    # collar: two flaps from the jaw down to the fan opening; shoulders: from the collar out to the arms
    collar = stroke([(7.7, 86.6), (8.7, 83.8), (10.0, 80.6)], LINE, 2)
    shoulder = stroke([(11.3, 89.1), (15.0, 89.2), (19.8, 87.7), (23.0, 85.2), (23.8, 82.4), (23.8, 80.5)], LINE)

    # the outside of each arm follows the plate's edge down to the cuff
    arm = edge.buffer(-RIM).difference(edge.buffer(-RIM - LINE)).intersection(box(20, 61.5, 40, 81.5))
    sleeve = stroke([(20.6, 73.8), (22.6, 68.5), (25.6, 61.9)], LINE, 2)

    # long rubber gloves from the cuff down, one colour
    glove = blob([(25.2, 62.3), (32.1, 62.3), (32.0, 57.0), (31.4, 55.4), (32.3, 53.2), (31.6, 49.8), (28.8, 48.4),
                  (26.2, 49.6), (25.6, 51.4), (24.0, 52.2), (23.8, 54.0), (25.6, 54.6), (26.6, 55.8), (25.9, 58.5)], 3)

    # boots: the two legs of the plate
    boots = edge.buffer(-RIM).intersection(box(0, 30, 40, 43.4))

    half = unary_union([collar, shoulder, arm, sleeve, glove, boots])

    # buttons down one side, round the fan opening
    buttons = unary_union([Point(zg.polar(fan, fan_r + 3.6, a)).buffer(0.85, 20) for a in (49, 29, 9)])
    return unary_union([both(half), buttons]).intersection(edge.buffer(-RIM))


def nefario(face):
    covers, drawn = head()
    return unary_union([coat(face).difference(covers.buffer(CLEAR)), drawn])


# ---- main -----------------------------------------------------------------------------------------

def main():
    blank = zg.load_upstream()
    plate, _ = zg.zerog_plate(blank, lenses())
    face = max(zg.polys(zg.mirror(zg.section(plate, zg.FACE_Z + 0.01))), key=lambda p: p.area)
    face = Polygon(face.exterior, [r for r in face.interiors if Polygon(r).area > 0.05])    # no zero-width slits
    pattern = zg.tidy(nefario(face), face)

    print("front mount")
    zg.check("with the lens cuts, no drawing", plate)
    # the frames run up to the lens cuts: carry them a little way into the cuts, so no skin of the main colour is left there
    main_body, inlay = zg.split(plate, pattern.union(lenses().buffer(0.05)))
    title = "[a]_5015_Front_Mount_Low_Nefario"
    zg.check(title + " Main", main_body)
    zg.check(title + " Inlay", inlay)
    zg.write_3mf(os.path.join(HERE, title + ".3mf"), title, [("Main", "main", main_body), ("Inlay", "inlay", inlay)],
                 colours=dict(zip(("main", "inlay"), COLOURS)), added="Dr. Nefario drawing and goggle lenses")

    print("logo LED parts")
    d, _ = zg.diffuser(lenses())
    k, _ = zg.mask(lenses())
    zg.check("[c]_LED_Diffuser_Nefario.stl", d)
    zg.check("[o]_LED_Diffuser_Mask_Nefario.stl", k)
    zg.write_stl(os.path.join(HERE, "[c]_LED_Diffuser_Nefario.stl"), d)
    zg.write_stl(os.path.join(HERE, "[o]_LED_Diffuser_Mask_Nefario.stl"), k)

    zg.preview(os.path.join(HERE, "preview.png"), face, [("Dr_Nefario", pattern)], lenses(),
               colours={"Dr_Nefario": COLOURS}, background="#8E959C", lit="#FFD95A")


if __name__ == "__main__":
    main()
