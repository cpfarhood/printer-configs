// The eight glass deck brackets in place on the Ender 5 Plus / Hydra frame, for viewing only.
// Frame parts are plain blocks at the positions read from ZeroG's Hydra assembly CAD (CAD/Hydra_5Plus.zip).
// World coordinates: x left to right, y front to rear, z up from the underside of the frame.

include <glass_deck_bracket.scad>
part = "none";

post_h = 170;           // the corner posts are 510 mm tall; cut short here so they do not hide the deck

alu   = [0.75, 0.76, 0.78];
dark  = [0.13, 0.13, 0.14];
red   = "firebrick";

module box(a, b) { translate(a) cube([b[0] - a[0], b[1] - a[1], b[2] - a[2]]); }
module both_x() { children(); mirror([1, 0, 0]) children(); }
module both_y() { children(); mirror([0, 1, 0]) children(); }

module frame() {
  color(alu) {
    both_x() box([249, -277.5, 0], [269, 277.5, 20]);                    // bottom ring, left and right
    both_y() box([-249, 257.5, 0], [249, 277.5, 20]);                    // bottom ring, front and rear
    both_x() both_y() box([229, 257.5, 20], [269, 277.5, 20 + post_h]);  // corner posts
    box([-10, 257.5, 20], [10, 277.5, 20 + post_h]);                     // rear centre upright
  }
}

module skirt() {
  color(red) {
    both_x() box([249, -227.5, -60], [269, 227.5, 0]);
    both_y() box([-219, 257.5, -60], [219, 277.5, 0]);
  }
  color(dark) both_x() both_y() {
    box([219, 227.5, -60], [269, 277.5, 0]);
    translate([244, 252.5, -90]) cylinder(d = 38, h = 30, $fn = 48);
  }
}

// Z drives: the two front corner motor mounts, the rear one, and their leadscrews
module z_drives() {
  color(dark) {
    both_x() box([189, -277, 20], [268.5, -193.5, 68]);
    box([-40, 207, 20], [57.5, 277, 44]);
  }
  color(alu) {
    both_x() translate([226.85, -228.35, 20]) cylinder(d = 8, h = post_h, $fn = 24);
    translate([0, 233.35, 20]) cylinder(d = 8, h = post_h, $fn = 24);
  }
  color(dark) both_x() box([233, -257.5, 20], [245, -249.4, 20 + post_h]);   // front Z rails
  color(dark) box([-6, 249.4, 20], [6, 257.5, 20 + post_h]);                 // rear Z rail
}

// The magnet clips for the enclosure panels, on top of the bottom ring
module clips() {
  color(dark) {
    both_x() for (y = [-98.12, 126.62]) box([249, y, 20], [268.5, y + 36, 31]);
    both_x() box([76, -277, 20], [112, -257.5, 31]);
    both_x() box([116.5, 257, 20], [152.5, 276.5, 31]);
  }
}

module glass() {
  color([0.10, 0.11, 0.12], 0.92)
    box([-glass_x / 2, -glass_y / 2, 20 + seat_h], [glass_x / 2, glass_y / 2, 20 + seat_h + glass_t]);
}

// A printed bracket with its tab turned over the glass. The STLs are used here because they draw cleanly.
module placed(stl, r) {
  color(red) import(stl, convexity = 10);
  color(dark) translate([edge(r) - insert_back, 0, top]) import("glass_deck_tab.stl", convexity = 10);
}
module side_bracket() { placed("glass_deck_bracket_side.stl", reach_side); }
module end_bracket()  { placed("glass_deck_bracket_end.stl", reach_end); }

// Bracket positions (centre of each bracket), as listed in the README
side_y  = [-160, 100];
front_x = 150;
rear_x  = 180;

module brackets() {
  for (y = side_y) {
    translate([-249, y, 20]) side_bracket();
    translate([249, y, 20]) rotate(180) side_bracket();
  }
  for (x = [-front_x, front_x]) translate([x, -257.5, 20]) rotate(90) end_bracket();
  for (x = [-rear_x, rear_x]) translate([x, 257.5, 20]) rotate(-90) end_bracket();
}

frame();
skirt();
z_drives();
clips();
glass();
brackets();
