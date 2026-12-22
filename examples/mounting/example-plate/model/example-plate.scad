// Example plate: a flat plate with four screw holes. All dimensions are in millimeters.
size = [60, 40, 4];
hole_diameter = 4.5;
hole_inset = 8;
$fn = 48;

difference() {
    cube(size);
    for (x = [hole_inset, size.x - hole_inset], y = [hole_inset, size.y - hole_inset])
        translate([x, y, -1])
            cylinder(d = hole_diameter, h = size.z + 2);
}
