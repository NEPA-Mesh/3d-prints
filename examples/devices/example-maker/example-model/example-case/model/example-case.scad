// Example case: an open box. All dimensions are in millimeters.
inner = [60, 30, 15];
wall = 2;

difference() {
    cube([inner.x + 2 * wall, inner.y + 2 * wall, inner.z + wall]);
    translate([wall, wall, wall])
        cube([inner.x, inner.y, inner.z + 1]);
}
