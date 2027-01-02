## G6 Teensy 10-14 Arena

Arena backplane with 10 panel columns on a 14-column circle, driven by a Teensy 4.1. Both revisions are 6-layer KiCad projects; each folder is self-contained and opens with `arena_10-14.kicad_pro`.

| Folder | Version | Date | Status |
|---|---|---|---|
| `arena_10-14_v1` | v1.0 | 2026-10-26 | Ordered, superseded |
| `arena_10-14_v2` | v2.0 | 2026-12-30 | TODO: not ordered yet |

### v1.0

Ordered at JLCPCB on 2026-10-26 (order W2026102707077816, 5 boards). Two boards have been assembled and tested. The design is superseded by v2; its folder is kept as a record of what was built and should not be changed.

### What changed in v2

- **Power input:** USB-C (FUSB302 PD controller) replaces the barrel jack. A TPS25982 eFuse limits the board to about 5.5 A and switches off above about 5.5 V input.
- **Panel logic supply:** separate 3.3 V regulator (AP2114H) for the SPI buffers; JP2 can switch them back to the Teensy's 3.3 V.
- **Analog inputs:** range is set in software through an I2C port expander: ±10 V (power-up default), ±5 V or 0–5 V. v1 is fixed at ±10 V.
- **Analog output:** the DAC runs from a 5 V reference (JP1 selects +5V instead) behind an I2C level shifter.
- **Digital I/O:** DIO 3 and DIO 4 added; the direction of all four is set through the port expander.
- **Test points and silkscreen:** labelled test points for the supply rails and analog signals; connector labels on both sides of the board.

Background and open questions are in issue #26.

### Folder contents

| Path | Content |
|---|---|
| `production/<version>/` | Files sent to the fab: gerber zip, BOM, placement |
| `assets/` | Schematic PDF, renders and 3D models of the board |
| `*.pretty`, `*.kicad_sym` | Project-local footprint and symbol libraries |

The Teensy 4.1 and the RB-0515D DC/DC converter (U82) are not part of the assembly BOM and are fitted by hand.

### Bench assembly (v2)

Hand steps after the assembled boards arrive from JLCPCB. They are not part of the order and change nothing in the files under `production/`.

1. **Teensy: cut the VUSB-to-VIN trace before it goes into the board.** The cut pads are on the underside of the Teensy 4.1. The solder bridge JP3 always connects the board `+5V` to the Teensy's VIN, so this cut is the only thing that keeps the 5 V of the host computer's USB port off the board `+5V`. A "cut VUSB→VIN on Teensy!" note on the silkscreen next to JP3 is the reminder. After the cut, the Teensy's USB port no longer powers it, and the board `+5V` is its only supply.
2. **Solder U82** (RB-0515D), which supplies ±15 V to the analog section.
3. **Plug in the Teensy.**

JP3 is bridged in copper and needs no work. It replaces the pin header and shunt J3 of earlier versions. To run the Teensy without board power, cut the bridge between the two pads; a blob of solder closes it again. Never power the arena with JP3 cut: the Teensy is then unpowered while the rest of the board is running, and powered parts drive into its unpowered pins.
