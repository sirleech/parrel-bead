# parrel-bead

A 3D-printable bead written in CadQuery: a sphere with a vertical hole and a flat top
and bottom so it sticks to the print bed. The top has a recess for a stopper knot.

Set these at the top of `bead.py`:

- `hole_diameter`: mm; the whole bead scales with it
- `diameter_percent`, `flat_percent`, `knot_hole_percent`, `knot_inset_percent`,
  `fillet_percent` (edge rounding radius, 0 to turn off):
  percentages of `hole_diameter`

View in CQ-editor (press F5 to render):

    mamba run -n cadquery cq-editor bead.py

Export `bead.stl` and `bead.step`:

    mamba run -n cadquery python bead.py

## License

[MIT](LICENSE)
