// Tzi-ditindi (Bullroarer) Parametric Model
// Shape: diamond
// Serrated: False
// All units in mm

module lenticular_profile(w, t) {
    // Calculates the radius and distance for two intersecting circles
    // to create a sharp-edged double-convex (lenticular) airfoil
    R = (w*w + t*t) / (4 * t);
    d = 2 * R - t;
    intersection() {
        translate([0, d/2, 0]) circle(r=R, $fn=200);
        translate([0, -d/2, 0]) circle(r=R, $fn=200);
    }
}

module half_diamond(w, t, h) {
    linear_extrude(height=h, scale=0.1)
        lenticular_profile(w, t);
}

module body_straight(w, t, l) {
    linear_extrude(height=l)
        lenticular_profile(w, t);
}

module body_diamond(w, t, l) {
    // Bottom half: wide at z=l/2, point at z=0
    translate([0, 0, l/2])
        mirror([0, 0, 1])
        half_diamond(w, t, l/2);
        
    // Top half: wide at z=l/2, point at z=l
    translate([0, 0, l/2])
        half_diamond(w, t, l/2);
}

module body_tapered(w, t, l) {
    // Wide at bottom (z=0), narrow at top (z=l)
    // Scale 0.4 at the top ensures there is enough plastic for the hole
    linear_extrude(height=l, scale=0.4)
        lenticular_profile(w, t);
}

module serrations(w, t, l, shape_type) {
    count = 14;
    step = l / (count + 1);
    notch_r = 3.0479999999999996;
    
    for (i = [1 : count]) {
        z = i * step;
        
        // Calculate the approximate width at this Z height based on the shape
        current_w = (shape_type == "straight") ? w :
                    (shape_type == "tapered") ? w * (1.0 - 0.6 * (z/l)) :
                    (shape_type == "diamond") ? ((z < l/2) ? w * (0.1 + 0.9*(z/(l/2))) : w * (1.0 - 0.9*((z-l/2)/(l/2)))) : w;
                    
        // Scalloped cuts (cylinders) on both edges
        translate([current_w/2, 0, z])
            rotate([90, 0, 0])
            cylinder(r=notch_r, h=t*4, center=true, $fn=30);
            
        translate([-current_w/2, 0, z])
            rotate([90, 0, 0])
            cylinder(r=notch_r, h=t*4, center=true, $fn=30);
    }
}

module bullroarer(length=203.2, width=38.099999999999994, thickness=6.35, hole_dist=19.049999999999997, hole_dia=5.08, chamfer=2.54) {
    difference() {
        // Main body
        if ("diamond" == "straight") {
            body_straight(width, thickness, length);
        } else if ("diamond" == "diamond") {
            body_diamond(width, thickness, length);
        } else if ("diamond" == "tapered") {
            body_tapered(width, thickness, length);
        }
        
        // Serrations
        if (false) {
            serrations(width, thickness, length, "diamond");
        }
        
        // Hole with chamfer to protect string
        // For diamond and tapered shapes, the top is narrower, so we must be careful with the hole size
        translate([0, 0, length - hole_dist]) {
            rotate([90, 0, 0]) {
                cylinder(d=hole_dia, h=thickness*4, center=true, $fn=50);
            }
            // Chamfers on both sides using spheres
            translate([0, thickness/2, 0]) sphere(d=hole_dia + chamfer, $fn=50);
            translate([0, -thickness/2, 0]) sphere(d=hole_dia + chamfer, $fn=50);
        }
    }
}

// Render the model
bullroarer();
