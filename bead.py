"""Bead: a sphere with a flat top and bottom so it sticks to the print bed.

Open in CQ-editor and press F5, or run with python to write bead.stl / bead.step.
All dimensions are in mm.
"""
from math import sqrt

import cadquery as cq

diameter = 20.0       # sphere diameter
flat_diameter = 10.0  # diameter of the flat circle on the top and bottom

if not 0 < flat_diameter < diameter:
    raise ValueError("flat_diameter must be between 0 and diameter")

# Height left after slicing off both caps so each flat has the requested size
height = sqrt(diameter**2 - flat_diameter**2)

# Keep the part of the sphere inside a slab, with the bottom flat sitting at Z=0
sphere = cq.Workplane("XY").sphere(diameter / 2)
slab = cq.Workplane("XY").box(diameter, diameter, height)
bead = sphere.intersect(slab).translate((0, 0, height / 2))

if "show_object" in globals():  # running inside CQ-editor
    show_object(bead, name="bead")
else:
    cq.exporters.export(bead, "bead.step")
    cq.exporters.export(bead, "bead.stl", tolerance=0.01, angularTolerance=0.1)
    print(f"valid: {bead.val().isValid()}")
    print(f"diameter {diameter:.2f} mm, height {height:.2f} mm, flats {flat_diameter:.2f} mm")
