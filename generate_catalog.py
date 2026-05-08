#!/usr/bin/env python3
"""
Tzi-ditindi (Bullroarer) Catalog Generator
Generates OpenSCAD files for a catalog of bullroarers with different shapes, 
widths, and serrated edges for aeroacoustic frequency testing.
"""

import os

SCAD_TEMPLATE = """// Tzi-ditindi (Bullroarer) Parametric Model
// Shape: {shape}
// Serrated: {is_serrated}
// All units in mm

module lenticular_profile(w, t) {{
    // Calculates the radius and distance for two intersecting circles
    // to create a sharp-edged double-convex (lenticular) airfoil
    R = (w*w + t*t) / (4 * t);
    d = 2 * R - t;
    intersection() {{
        translate([0, d/2, 0]) circle(r=R, $fn=200);
        translate([0, -d/2, 0]) circle(r=R, $fn=200);
    }}
}}

module half_diamond(w, t, h) {{
    linear_extrude(height=h, scale=0.1)
        lenticular_profile(w, t);
}}

module body_straight(w, t, l) {{
    linear_extrude(height=l)
        lenticular_profile(w, t);
}}

module body_diamond(w, t, l) {{
    // Bottom half: wide at z=l/2, point at z=0
    translate([0, 0, l/2])
        mirror([0, 0, 1])
        half_diamond(w, t, l/2);
        
    // Top half: wide at z=l/2, point at z=l
    translate([0, 0, l/2])
        half_diamond(w, t, l/2);
}}

module body_tapered(w, t, l) {{
    // Wide at bottom (z=0), narrow at top (z=l)
    // Scale 0.4 at the top ensures there is enough plastic for the hole
    linear_extrude(height=l, scale=0.4)
        lenticular_profile(w, t);
}}

module serrations(w, t, l, shape_type) {{
    count = 14;
    step = l / (count + 1);
    notch_r = {notch_r};
    
    for (i = [1 : count]) {{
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
    }}
}}

module bullroarer(length={length}, width={width}, thickness={thickness}, hole_dist={hole_dist}, hole_dia={hole_dia}, chamfer={chamfer}) {{
    difference() {{
        // Main body
        if ("{shape}" == "straight") {{
            body_straight(width, thickness, length);
        }} else if ("{shape}" == "diamond") {{
            body_diamond(width, thickness, length);
        }} else if ("{shape}" == "tapered") {{
            body_tapered(width, thickness, length);
        }}
        
        // Serrations
        if ({is_serrated_scad}) {{
            serrations(width, thickness, length, "{shape}");
        }}
        
        // Hole with chamfer to protect string
        // For diamond and tapered shapes, the top is narrower, so we must be careful with the hole size
        translate([0, 0, length - hole_dist]) {{
            rotate([90, 0, 0]) {{
                cylinder(d=hole_dia, h=thickness*4, center=true, $fn=50);
            }}
            // Chamfers on both sides using spheres
            translate([0, thickness/2, 0]) sphere(d=hole_dia + chamfer, $fn=50);
            translate([0, -thickness/2, 0]) sphere(d=hole_dia + chamfer, $fn=50);
        }}
    }}
}}

// Render the model
bullroarer();
"""

def generate_catalog():
    # Base parameters
    INCH_TO_MM = 25.4
    
    length_in = 8.0
    thickness_in = 0.25
    hole_dist_in = 0.75
    hole_dia_in = 0.20
    chamfer_in = 0.10
    notch_r_in = 0.12 # Radius of the scalloped serration cuts
    
    os.makedirs("scad_models", exist_ok=True)
    
    # We will generate a core set of combinations to avoid overwhelming the user
    variants = [
        # (Shape, Width, Serrated)
        ("straight", 2.0, False),
        ("straight", 2.0, True),
        ("diamond",  2.0, False),
        ("diamond",  2.0, True),
        ("diamond",  1.5, False),  # Thinner diamond for higher pitch
        ("diamond",  2.5, False),  # Wider diamond for lower pitch
        ("tapered",  2.0, False),
        ("tapered",  2.0, True),
    ]
    
    for shape, w, is_serrated in variants:
        serrated_str = "serrated" if is_serrated else "smooth"
        filename = f"scad_models/bullroarer_{shape}_{serrated_str}_{w:.1f}in.scad"
        
        content = SCAD_TEMPLATE.format(
            shape=shape,
            is_serrated=str(is_serrated),
            is_serrated_scad="true" if is_serrated else "false",
            length=length_in * INCH_TO_MM,
            width=w * INCH_TO_MM,
            thickness=thickness_in * INCH_TO_MM,
            hole_dist=hole_dist_in * INCH_TO_MM,
            hole_dia=hole_dia_in * INCH_TO_MM,
            chamfer=chamfer_in * INCH_TO_MM,
            notch_r=notch_r_in * INCH_TO_MM
        )
        
        with open(filename, "w") as f:
            f.write(content)
            
        print(f"Generated {filename}")

if __name__ == "__main__":
    generate_catalog()
    print("Catalog generation complete. Run 'make stl' to compile to STL.")
