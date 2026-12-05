// 5015 fan mount, right, 38 mm outlet: thin-wall fixes and the 1 mm seat move that the left mount already has.
// Coordinates are the STL's own; the part's lowest point is z = -3.0, so "bed" heights below are z + 3.
stock  = "source/5015_Fan_Mount_Right_stock.stl";
edited = "source/5015_Fan_Mount_Right_38mm_outlet_first_edit.stl";
zb = -3.0;                       // bed level in file coordinates
x0 = 19.69; x1 = 35.17;          // side faces of the blower outlet pocket

// channel wall put back to its stock profile where the edit had thinned it to one line (bed 30.3..50 mm).
// The bottom of the added strip is chamfered at 45 degrees from bed 29.4 mm so it prints without a ledge.
module wall_fill() {
  intersection() {
    translate([0, 0, zb + 29.4]) linear_extrude(height = 20.6)
      intersection() {
        projection(cut = true) translate([0, 0, -(zb + 40)]) import(stock, convexity = 10);
        translate([20.5, -42.2]) square([1.8, 3.9]);
      }
    translate([21.40, -40, zb + 29.4]) rotate([90, 0, 0]) linear_extrude(height = 20, center = true)
      polygon([[-5, 0], [0, 0], [5, 5], [5, 21], [-5, 21]]);
  }
}
// seat faces 1 mm deeper, as on the left: -36.75 -> -37.73 above the pocket floor, lip -33.73 -> -34.73 below it.
// The upper cut also takes the two 0.27 mm slivers at the mouth.
// From bed 30.3 mm up the pocket's corner at x0 now lies inside the head pocket of the M3 screw beside it
// (5.7 mm across, centre about x 18.2 y -39.8), so the two open into each other there, as on the left. Do not
// fill that corner: an earlier version of this file did, and put up to 1 mm of material where the screw head goes.
module seat_cut() {
  translate([x0, -37.73, zb + 15.2]) cube([x1 - x0, 4.73, 40.2]);
  translate([x0, -34.73, zb + 2.4])  cube([x1 - x0, 1.01, 12.8]);   // stops at the old lip face so the corner chamfer beyond it is untouched
}
// the side rail's end, left as a feather under 0.4 mm thick between the screw's head pocket and the seat cut
module rail_tip() { translate([17.5, -37.75, zb + 30.2]) cube([x0 - 17.5 + 0.01, 0.63, 25.2]); }

difference() {
  union() { import(edited, convexity = 10); wall_fill(); }
  seat_cut();
  rail_tip();
}
