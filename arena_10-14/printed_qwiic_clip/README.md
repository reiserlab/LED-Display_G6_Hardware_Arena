# Qwiic sensor edge clip (10-14 arena)

One printed part, no hardware. Two spring jaws grip the edge of the 1.6 mm arena PCB; the
Adafruit Qwiic sensor board (25.4 x 17.78 x 1.6 mm) slides into a channel just outboard of the
edge, sensor side up, both JST connectors free.

![close-up](render_close.png)
![on the arena](render_context.png)

- `qwiic_edge_clip.py` - CadQuery model (all dimensions are parameters at the top); writes
  `qwiic_edge_clip.step` / `.stl`. 28.9 x 5.3 x 26.7 mm, 2.1 cm3.
- Print with the profile on the bed (the STL is already oriented): no supports, and the layers
  run along the jaws, so the spring does not load the layer bonds.
- Grip: the jaw mouth is 1.4 mm for a 1.6 mm board (`BUMP` = 0.15 per jaw). Too loose: raise
  `BUMP`. Too tight to push on: lower it.
- The jaws reach 7 mm onto the PCB (`JAW_DEPTH`) and are 26.7 mm long. The chosen edge location
  needs that strip free of parts on both faces.
- The sensor board slides in from the open end until it meets the two corner stops; it is held
  by friction in the channel (`BOARD_SLOT` 1.65 mm for a 1.6 mm board).

Not yet printed; the jaw and channel fits are untested.
