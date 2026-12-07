# parrell-bead

A 3D-printable bead written in CadQuery: a sphere with a vertical hole and a flat top
and bottom so it sticks to the print bed. Set `diameter`, `flat_diameter` and
`hole_diameter` (mm) at the top of `bead.py`.

View in CQ-editor (press F5 to render):

    mamba run -n cadquery cq-editor bead.py

Export `bead.stl` and `bead.step`:

    mamba run -n cadquery python bead.py
