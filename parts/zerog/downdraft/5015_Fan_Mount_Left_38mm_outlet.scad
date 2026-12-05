// 5015 fan mount, left, 38 mm outlet: fixes to the part as first printed.
// Coordinates are the STL's own; the part's lowest point is z = -89.64, so "bed" heights below are z + 89.64.
printed = "source/5015_Fan_Mount_Left_38mm_outlet_as_printed.stl";
zb = -89.64;                     // bed level in file coordinates
x0 = -28.04; x1 = -12.44;        // side faces of the blower outlet pocket

// Two strips 0.2-0.4 mm thick left at the mouth by the earlier cuts (bed 40.4..42.1 mm). They hang in the air
// and print as strings. The box also takes a 0.1 mm film under the lip block at bed 42.0..42.1 mm.
module mouth_slivers() { translate([x0, -24.6, zb + 40.3]) cube([x1 - x0, 1.6, 1.839]); }

// The M3 screw beside the pocket has its head pocket (5.7 mm across, centre x -29.45 y -18.33, from bed 30.3 mm up)
// 0.2 mm from the side of the air channel once the relief cut raised the channel's roof past it. That wall does
// not print. This strip thickens it to 1.1 mm from the channel side; its underside is chamfered at 45 degrees.
// It narrows the channel by 0.85 mm on this side between bed 29.4 mm and the relief's roof.
module screw_wall() {
  translate([0, -17.5, zb]) rotate([90, 0, 0]) linear_extrude(height = 2.9)   // y -20.4 (seat face) .. -17.5
    polygon([[-26.55, 29.25], [-25.55, 30.25], [-25.55, 38.2], [-26.55, 38.2]]);
}

difference() {
  union() { import(printed, convexity = 10); screw_wall(); }
  mouth_slivers();
}
