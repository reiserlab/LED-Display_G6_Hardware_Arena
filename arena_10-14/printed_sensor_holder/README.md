# Printed light-sensor holder for the 10-14 arena

Holds three Qwiic / STEMMA QT sensor boards on the arena axis, facing the panels, at ten selectable heights. It hangs from the printed top ring (`../printed_top`), so it centers itself.

![render](render_with_holder.png)

![overview](overview.png)

## Parts

| File | Part | Print |
|---|---|---|
| `sensor_spider_10-14.stl` | T-shaped bridge with a hub. Three notches underneath straddle the top ring at P2, at P9 and at the P5/P6 seam. | As exported, hub up. 215 × 122 × 27 mm, no supports (the notches are 9–11 mm bridges). |
| `sensor_wand_10-14.stl` | Plate for three boards side by side on a Ø10 mm post with ten pin holes. | As exported, pegs up. 60 × 163 × 9 mm, no supports. |
| `fiber_wand_10-14.stl` | Second stick for the same hub: a pinch clamp for the 6.35 mm barrel of an Ocean Optics CC-3 / CC-3-UV-S cosine corrector, on the same post with the same ten holes. | As exported. 16 × 160 × 14 mm, no supports. |
| `printed_sensor_holder_10-14.py` | Parametric source (CadQuery). Reads the ring dimensions from `../printed_top/printed_top_10-14.py` and checks both parts against the ring and the panels. | |

Also needed: one 3 mm pin for the hub (an M3 × 25 screw works) and, to fix the boards, M2.5 screws (two per board, they self-tap into the 2.1 mm pilot holes).

## Use

1. Put the top ring on the arena, then drop the spider onto it with its long bar across P2–P9 and the short arm on the P5/P6 seam.
2. Fit the boards upright on the wand: two pegs locate each board, two M2.5 screws hold it. The Qwiic connectors end up at the top and bottom of each board.
3. Slide the post up through the hub and push the pin through the hub and one post hole.

**Height.** Post hole 0 is the one nearest the sensors. Sensor center below the top edge of the top panel row:

| Hole | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| mm | 22.5 | 33.9 | 45.2 | 56.5 | 67.9 | 79.2 | 90.6 | 102.0 | 113.3 | 124.6 |

Holes 0, 4 and 8 are the centers of the three rows, 2 and 6 the row boundaries.

**Direction.** The hub has seven cross holes, 360/14° apart, so the sensors can face the center of any of the ten panel columns, or one of the four empty slots for a background reading. The sensors face along the pin.

**Sensor positions.** The middle sensor is on the arena axis; the outer two are 19.5 mm to either side. All three are at the same height and about 1 mm in front of the axis.

## Fiber wand (cosine corrector)

The two wands swap by pulling the hub pin; the spider stays on the arena. The fiber wand needs one M3 × 12 screw for the clamp (it self-taps into the far side).

1. Push the cosine corrector through the clamp bore from the post's rounded side, tip first, until the diffuser face is flush with the flat (bed) face of the clamp. The fiber and corrector stay screwed together.
2. Tighten the M3 screw until the barrel no longer turns. Do not overtighten.
3. Hang the wand in the hub with the flat face toward the panel to measure.

- The diffuser center is at the same height as the sensor centers for the same hole number, and on the arena axis like the middle sensor.
- The diffuser face is 2.5 mm in front of the arena axis; the sensor surfaces on the other wand are about 1 mm in front.
- **The fiber leaves straight back, toward the opposite side of the arena.** Facing P4 to P7, it runs out through the open back of the arena. Facing the other columns, it meets the opposite panels about 100 mm behind the diffuser, which is less than the bend radius a 400 µm fiber allows. Check the bend limit for your fiber before using those directions.
- Support the fiber outside the arena so its weight does not tilt the wand.

## Assumptions to check

- **Cosine corrector barrel 6.35 mm.** Taken from the Ocean Optics CC-3 series datasheet value, not measured on the lab's part. The bore is 6.6 mm with a pinch slit, and the grip is 14 mm long.

- **Board format.** 25.4 × 17.78 mm with four 2.5 mm holes on a 20.32 × 12.7 mm pattern and the sensor at the board center. This is measured from Adafruit's TSL2591 board file. The AS7343 (Adafruit 6477) and the VEML7700 are assumed to have the same outline; Adafruit's published VEML7700 file is an older 16.5 mm square board.
- **Bare boards.** The plate is flat, so boards with soldered header pins will not sit down.
- **Row pitch 45.4 mm.** This sets the hole spacing (a quarter of it) and which holes are row centers.
- **Nothing in the way.** The wand reaches 139 mm below the panel top edge at hole 9 and sticks 126 mm above it at hole 0.
