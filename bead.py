"""Bead: a sphere with a hole through it and a flat top and bottom for the print bed.

Open in CQ-editor and press F5, or run with python to write bead.stl / bead.step.
hole_diameter is in mm; every other setting is a percentage of it.
"""
from math import sqrt

import cadquery as cq

hole_diameter = 6.0         # hole through the middle, in mm; sets the size of the bead

# All percentages of hole_diameter
diameter_percent = 333.0    # sphere diameter
flat_percent = 220.0        # width of the top and bottom flats
knot_hole_percent = 180.0   # width of the knot recess in the top
knot_inset_percent = 87.0   # depth of that recess
fillet_percent = 12.4       # radius that rounds the hard edges; 0 turns it off

if hole_diameter <= 0:
    raise ValueError("hole_diameter must be greater than 0")
if not 100 < knot_hole_percent < flat_percent < diameter_percent:
    raise ValueError("need 100 < knot_hole_percent < flat_percent < diameter_percent")

diameter = hole_diameter * diameter_percent / 100
flat_diameter = hole_diameter * flat_percent / 100
knot_hole_diameter = hole_diameter * knot_hole_percent / 100
knot_hole_inset = hole_diameter * knot_inset_percent / 100
fillet_radius = hole_diameter * fillet_percent / 100

# The ledge the knot sits on is rounded on both edges, so each gets at most half of it
max_fillet_percent = (knot_hole_percent - 100) / 4
if not 0 <= fillet_percent < max_fillet_percent:
    raise ValueError(f"fillet_percent must be at least 0 and below {max_fillet_percent:g}")

# Height left after slicing off both caps so each flat has the requested size
height = sqrt(diameter**2 - flat_diameter**2)

if not 0 < knot_hole_inset < height:
    raise ValueError(
        f"knot inset is {knot_hole_inset:.2f} mm; it must be less than the bead height ({height:.2f})"
    )

# Keep the part of the sphere inside a slab, with the bottom flat sitting at Z=0
sphere = cq.Workplane("XY").sphere(diameter / 2)
slab = cq.Workplane("XY").box(diameter, diameter, height)
bead = sphere.intersect(slab).translate((0, 0, height / 2))

# Drill down the vertical axis: the through hole plus the knot recess at the top,
# which faces up on the bed so it prints without supports
bead = bead.faces(">Z").workplane().cboreHole(hole_diameter, knot_hole_diameter, knot_hole_inset)

# The hard edges are the ones around the flat faces (top, bottom and knot ledge)
if fillet_radius:
    bead = bead.faces("%PLANE").edges().fillet(fillet_radius)

if "show_object" in globals():  # running inside CQ-editor
    show_object(bead, name="bead")
else:
    cq.exporters.export(bead, "bead.step")
    cq.exporters.export(bead, "bead.stl", tolerance=0.01, angularTolerance=0.1)
    print(f"valid: {bead.val().isValid()}")
    print(f"hole {hole_diameter:.2f} mm, diameter {diameter:.2f} mm, height {height:.2f} mm")
    print(f"flats {flat_diameter:.2f} mm, knot hole {knot_hole_diameter:.2f} mm, "
          f"inset {knot_hole_inset:.2f} mm, fillet {fillet_radius:.2f} mm")
