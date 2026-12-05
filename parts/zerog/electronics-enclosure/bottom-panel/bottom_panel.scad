// Printed bottom panel for ZeroG's electronics enclosure on the Ender 5 Plus frame, in four tiles.
// The outline and screw slots are ZeroG's (SK_5Plus_BottomPanel.dxf, via outline.scad). The panel is cut on its
// two centre lines; each tile has an upstanding flange along its two cut edges, and neighbouring tiles bolt
// together flange to flange. Print each tile with the outside face on the bed, flanges up, no supports.
//
// The panel is symmetric about both centre lines, so there are two shapes: tile "A" (x < 0, y < 0) also fits the
// opposite corner turned half a turn, and tile "B" is its mirror image for the other two corners.

include <outline.scad>

tile = "A";            // "A", "B", or "all" for the assembled panel (viewing only)

thickness    = 3.0;    // sheet thickness the skirt's recess is made for
seam_gap     = 0.2;    // total gap between neighbouring tiles
flange_t     = 4.0;    // flange thickness
flange_h     = 10.0;   // flange height above the panel's inside face
flange_stop  = 24.0;   // flanges end this far from the panel's outer edge, clear of the skirt's mounting face
bolt_d       = 3.4;    // M3 clearance
bolt_z       = 5.5;    // bolt centre above the inside face
bolt_at      = [35, 125, 215];   // bolt positions along each half seam, from the panel centre

half_x = 265.25;       // half the panel's width and depth, from the DXF
half_y = 273.75;

module slot(s) {
  translate([s[0], s[1]]) rotate(s[4]) hull() {
    translate([-(s[2] - s[3]) / 2, 0]) circle(d = s[3], $fn = 24);
    translate([ (s[2] - s[3]) / 2, 0]) circle(d = s[3], $fn = 24);
  }
}

module panel_2d() {
  difference() {
    polygon(outline);
    for (s = slots) slot(s);
  }
}

// One flange standing on the inside face along a cut edge. It runs along +x from the panel centre, on the +y
// side of the seam; the callers turn and mirror it into place.
module flange(length) {
  difference() {
    translate([0, 0, thickness]) cube([length, flange_t, flange_h]);
    for (p = bolt_at) if (p < length - 6)
      translate([p, -1, thickness + bolt_z]) rotate([-90, 0, 0]) cylinder(d = bolt_d, h = flange_t + 2, $fn = 24);
  }
}

// Tile A: the x < 0, y < 0 quarter.
module tile_a() {
  g = seam_gap / 2;
  intersection() {
    linear_extrude(height = thickness) panel_2d();
    translate([-half_x - 1, -half_y - 1, -1]) cube([half_x + 1 - g, half_y + 1 - g, thickness + 2]);
  }
  // along the y = 0 seam, running out toward -x
  translate([-g, -g, 0]) mirror([1, 0, 0]) mirror([0, 1, 0]) flange(half_x - flange_stop);
  // along the x = 0 seam, running out toward -y
  translate([-g, -g, 0]) rotate([0, 0, -90]) mirror([0, 1, 0]) flange(half_y - flange_stop);
}

module tile_b() { mirror([1, 0, 0]) tile_a(); }

if (tile == "A") tile_a();
else if (tile == "B") tile_b();
else {
  tile_a(); tile_b();
  rotate([0, 0, 180]) { tile_a(); tile_b(); }
}
