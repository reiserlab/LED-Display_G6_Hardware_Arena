# Qwiic sensor edge clip (10-14 arena)

One printed part, no hardware. Two spring jaws grip the edge of the 1.6 mm arena PCB; the
Adafruit Qwiic sensor board (25.4 x 17.78 x 1.6 mm) slides into a channel just outboard of the
edge, sensor side up, both JST connectors free.

![close-up](render_close.png)
![on the arena](render_context.png)

- `qwiic_edge_clip.py` - CadQuery model (all dimensions are parameters at the top); writes
  `qwiic_edge_clip.step` / `.stl`. 28.9 x 5.3 x 28.7 mm, 2.2 cm3.
- Print with the profile on the bed (the STL is already oriented): no supports, and the layers
  run along the jaws, so the spring does not load the layer bonds.
- Grip: the jaw mouth is 1.4 mm for a 1.6 mm board (`BUMP` = 0.15 per jaw). Too loose: raise
  `BUMP`. Too tight to push on: lower it.
- The jaws reach 7 mm onto the PCB (`JAW_DEPTH`) and are 28.7 mm long. The chosen edge location
  needs that strip free of parts on both faces.
- The sensor board slides in from the open end, like a drawer, until it meets the two corner
  stops (`BOARD_SLOT` 1.65 mm for a 1.6 mm board). A detent bump on the free rail at the open
  end (`DETENT` 0.5 mm, 0.2 mm more than the side play) clicks behind the board so it cannot
  slide back out; push the rail aside slightly to release it. The bump rises at 45 degrees in
  the print direction, so it still needs no supports.

Not yet printed; the jaw and channel fits are untested.

## Over-the-board version (`qwiic_over_clip.step` / `.stl`)

Same jaws, but the sensor channel sits on a deck cantilevered inboard, so the sensor board is
over the arena PCB instead of hanging off the edge. Flip the clip and the sensor is underneath,
facing down.

![over the board, and a second clip flipped](render_over_top.png)
![the flipped clip seen from below](render_over_underside.png)

- 21.7 x 10.7 x 28.7 mm, 2.7 cm3; same drawer rails and detent; overhangs the PCB edge by only 2.2 mm and reaches 19.5 mm
  onto the board. Same print orientation, no supports.
- Inboard of the 7 mm jaws the deck is 2.5 mm above the PCB surface (`OVER_CLEAR`), so it
  clears small SMD parts. Raise `OVER_CLEAR` for taller parts.
- Only the jaw on the far side from the sensor flexes; the sensor-side jaw is solid up to the deck.

Not yet printed.
