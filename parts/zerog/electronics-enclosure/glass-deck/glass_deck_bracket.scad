// Brackets that carry the Ender 5 Plus's original glass bed as the deck (top panel) of ZeroG's electronics
// enclosure, in place of the cut sheet. Each bracket bolts to the top slot of a bottom frame extrusion with two
// M5 screws and T-nuts and reaches inward to a ledge the glass rests on; a shoulder locates the glass edge, and
// a turn tab on an M3 heat-set insert swings over the glass to keep it down.
//
// Styled after ZeroG's skirt: a tapered arm with raised side rails and chevron cut-outs pointing at the glass.
// Prints flat, underside on the bed, no supports.
// Coordinates: x runs inward from the extrusion's inner face, y along the extrusion, z up from its top.

part = "side";          // "side", "end", "tab", "demo" (one bracket with glass and extrusion), or "none"

// Glass and where it sits. Sizes are the nominal Ender 5 Plus plate: measure yours.
glass_x      = 377;     // glass size across the printer (left to right)
glass_y      = 370;     // glass size front to back
glass_t      = 4.0;
seat_h       = 4.0;     // glass underside above the extrusion top; also the thickness of the ledge under it

// Frame, from ZeroG's Hydra assembly CAD: clear opening between the bottom extrusions.
opening_x    = 498;
opening_y    = 515;

clearance    = 0.5;     // gap between the glass edge and the shoulder
seat_len     = 12;      // how far the ledge runs under the glass
base_w       = 19;      // how much of the 20 mm extrusion top the bracket covers
half_base    = 22;      // half the bracket's width at the extrusion
half_tip     = 15;      // half its width at the glass
corner       = 5;       // chamfer on the two outer corners
web_t        = 6.0;     // plate thickness
rail_w       = 6.0;     // raised rails along both edges
rail_h       = 12.0;
edge_chamfer = 1.0;     // chamfer along the rails' outer top edges
boss_len     = 16;      // pad behind the shoulder that carries the turn tab
boss_extra   = 0.3;     // pad stands this far above the glass so the tab turns freely
slide        = 3.0;     // adjustment either way in the M5 slots
m5_d         = 5.5;
m5_pitch     = 16;      // spacing of the two M5 screws along the extrusion
insert_d     = 4.7;     // hole for an M3 x 5 x 4 heat-set insert, the size ZeroG's own parts use
insert_depth = 6.0;
insert_back  = 6.5;     // insert centre behind the shoulder
chevron_w    = 4.0;     // chevron slot width, measured along the arm
chevron_span = 9.0;     // half the chevron's spread
chevron_at   = [20, 32, 44];   // apex positions along the arm; ones too close to the pad are left out
tab_t        = 3.0;

reach_side = (opening_x - glass_x) / 2;       // extrusion inner face to glass edge, left and right
reach_end  = (opening_y - glass_y) / 2;       // the same, front and rear
top        = seat_h + glass_t + boss_extra;   // top of the pad

// Every module below takes the reach r and works out the rest from it.
function edge(r)     = r - clearance;         // shoulder face
function tip(r)      = r + seat_len;
function rail_end(r) = edge(r) - boss_len;    // rails stop where the pad starts

module outline(r) {
  polygon([
    [-base_w, -(half_base - corner)], [-base_w + corner, -half_base], [0, -half_base], [rail_end(r), -half_tip],
    [tip(r), -half_tip], [tip(r), half_tip], [rail_end(r), half_tip], [0, half_base], [-base_w + corner, half_base],
    [-base_w, half_base - corner]
  ]);
}

module slab(r, x0, x1, h) {
  intersection() {
    linear_extrude(height = h) outline(r);
    translate([x0, -50, -1]) cube([x1 - x0, 100, h + 2]);
  }
}

// The two rails: a band along each long edge, ramped at both ends and chamfered along the outer top edge.
module rails(r) {
  intersection() {
    linear_extrude(height = rail_h) difference() {
      outline(r);
      offset(delta = -rail_w) outline(r);
      translate([-base_w - 1, -(half_base - rail_w)]) square([rail_w + 1.1, 2 * (half_base - rail_w)]);
    }
    // side profile: 45 degree ramps up from the plate at the back and down to the pad at the front
    rotate([90, 0, 0]) translate([0, 0, -50]) linear_extrude(height = 100) polygon([
      [-base_w, 0], [-base_w, web_t], [-base_w + (rail_h - web_t), rail_h],
      [rail_end(r) - (rail_h - top), rail_h], [rail_end(r), top], [rail_end(r), 0]
    ]);
    // envelope that narrows toward the top, giving the chamfer
    union() {
      linear_extrude(height = rail_h - edge_chamfer) outline(r);
      for (i = [0 : 3]) translate([0, 0, rail_h - edge_chamfer + i * edge_chamfer / 4])
        linear_extrude(height = edge_chamfer / 4 + 0.01) offset(delta = -(i + 1) * edge_chamfer / 4) outline(r);
    }
  }
}

module chevron(a) {
  h = chevron_span; s = chevron_w;
  polygon([[a, 0], [a - h, h], [a - h - s, h], [a - s, 0], [a - h - s, -h], [a - h, -h]]);
}

module bracket(r) {
  difference() {
    union() {
      slab(r, -base_w, edge(r), web_t);            // plate: over the extrusion and along the arm
      slab(r, rail_end(r), edge(r), top);          // pad for the tab
      slab(r, edge(r) - 0.01, tip(r) + 1, seat_h); // ledge under the glass
      rails(r);
    }
    // two M5 slots, long across the extrusion
    for (y = [-m5_pitch / 2, m5_pitch / 2]) hull() for (dx = [-slide, slide])
      translate([-10 + dx, y, -1]) cylinder(d = m5_d, h = web_t + 2, $fn = 32);
    // chevrons through the plate
    translate([0, 0, -1]) linear_extrude(height = web_t + 2)
      for (a = chevron_at) if (a <= rail_end(r) - 3) chevron(a);
    // heat-set insert for the turn tab
    translate([edge(r) - insert_back, 0, top - insert_depth]) cylinder(d = insert_d, h = insert_depth + 1, $fn = 32);
    // relief so the glass edge seats on the ledge, not in the corner
    translate([edge(r) - 0.3, -50, seat_h - 0.3]) cube([0.6, 100, 0.6]);
  }
}

// Turn tab: an arrowhead that swings over the glass. Its hole is at the origin.
module tab() {
  difference() {
    linear_extrude(height = tab_t)
      polygon([[-6, -3], [-3, -6], [10, -6], [18, 0], [10, 6], [-3, 6], [-6, 3]]);
    translate([0, 0, -1]) cylinder(d = 3.4, h = tab_t + 2, $fn = 24);
    translate([0, 0, -1]) linear_extrude(height = tab_t + 2)
      polygon([[14, 0], [10.5, 3.5], [8.5, 3.5], [12, 0], [8.5, -3.5], [10.5, -3.5]]);
  }
}

// A bracket with its tab turned over the glass, for the assembly views.
module bracket_with_tab(r) {
  color("firebrick") bracket(r);
  color([0.12, 0.12, 0.12]) translate([edge(r) - insert_back, 0, top]) tab();
}

if (part == "tab") tab();
else if (part == "end") bracket(reach_end);
else if (part == "side") bracket(reach_side);
else if (part == "demo") {
  bracket_with_tab(reach_side);
  color("lightblue", 0.45) translate([reach_side, -70, seat_h]) cube([70, 140, glass_t]);
  color("silver") translate([-20, -70, -20]) cube([20, 140, 20]);
}
