#!/usr/bin/env python3
"""Edge clip for one Qwiic / STEMMA QT board on the arena PCB. One printed part,
no hardware.

Side view (the part is this profile, extruded along the PCB edge):

      jaw                     lip            lip
    ========#  spine        ##--            --##
    PCB ----#               ##  sensor board  ##   outer rail
    ========#===============##################
      jaw        base under the board

  - Two jaws grip the 1.6 mm arena PCB; a bump on each narrows the mouth so the
    clip springs onto the edge.
  - Outboard of the edge, the sensor board slides in like a drawer between two
    rails that hold it by its long edges. Two corner stops at the bed end keep
    it from sliding through and leave the connector free; a detent bump on the
    free rail at the open end keeps it from sliding back out.

Frame: x = outward from the PCB edge (edge at x = 0), y = up (PCB mid-plane at
y = 0), z = along the edge. Print as exported: profile on the bed, no supports.

Run:  python3 qwiic_edge_clip.py     (needs cadquery)
"""
import os

import cadquery as cq

# ---- what it clips to / holds -------------------------------------------------
PCB_T = 1.6                   # arena board
BOARD_W, BOARD_L, BOARD_T = 17.78, 25.4, 1.6    # sensor board (Adafruit 1.0 x 0.7 in)

# ---- clip (tune these) --------------------------------------------------------
JAW_DEPTH = 7.0               # how far the jaws reach onto the arena board
JAW_T = 1.8
SLOT = PCB_T + 0.1            # slot between the jaws
BUMP = 0.15                   # each jaw's bump narrows the mouth by this much
SPINE_T = 2.0
EDGE_GAP = 0.2                # spine to PCB edge
BASE_T = 1.8                  # under the sensor board
BOARD_SLOT = BOARD_T + 0.25   # rail slot height (first print at +0.05: board would not go in)
BOARD_SIDE_CLEAR = 0.25       # each side of the sensor board (first print: 0.15)
LIP = 0.7                     # how far each rail lip covers the board edge
LIP_T = 1.2
RAIL_T = 1.6                  # outer rail wall
STOP_T = 1.0                  # corner stops at the bed end
STOP_W = 4.0
DETENT = 0.6                  # bump on the free rail at the open end: 0.1 more than the side play
DETENT_GAP = 0.1              # board end to the start of the bump
DETENT_L = 3.0                # extra clip length for the bump and its entry ramp
LENGTH = BOARD_L + STOP_T + DETENT_GAP + DETENT_L
OVER_CLEAR = 2.5              # "over" version: deck underside above the arena board surface

Y_TOP = SLOT / 2 + JAW_T                      # top of the jaws / spine
Y_BOT = -Y_TOP
BOARD_Y0 = Y_BOT + BASE_T                     # underside of the sensor board
X_SPINE0, X_SPINE1 = EDGE_GAP, EDGE_GAP + SPINE_T
X_BOARD0 = X_SPINE1                           # channel between spine and outer rail
X_BOARD1 = X_BOARD0 + BOARD_W + 2 * BOARD_SIDE_CLEAR
Y_LIP0 = BOARD_Y0 + BOARD_SLOT
Y_LIP1 = Y_LIP0 + LIP_T


def rect(x0, x1, y0, y1, z0=0.0, z1=LENGTH):
    return (cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False)
            .translate((x0, y0, z0)))


def detent(x_wall, sgn, y0, y1):
    """Bump on a rail wall, just past the end of the seated board. Growing along +z (up, in
    the print) it rises at 45 deg, so it prints without support; the far side is a long
    entry ramp. sgn = direction the bump sticks out (+1 / -1 along x)."""
    z0 = STOP_T + BOARD_L + DETENT_GAP
    pts = [(x_wall, z0), (x_wall + sgn * DETENT, z0 + DETENT),
           (x_wall + sgn * DETENT, z0 + DETENT + 0.5), (x_wall, LENGTH)]
    return cq.Workplane("XZ").polyline(pts).close().extrude(y1 - y0).translate((0, y1, 0))


def clip():
    c = rect(-JAW_DEPTH, X_SPINE1, SLOT / 2, Y_TOP)                    # top jaw
    c = c.union(rect(-JAW_DEPTH, X_SPINE1, Y_BOT, -SLOT / 2))          # bottom jaw
    c = c.union(rect(X_SPINE0, X_SPINE1, Y_BOT, max(Y_TOP, Y_LIP1)))   # spine = inner rail
    for sgn in (-1, 1):                                                # mouth bumps
        c = c.union(cq.Workplane("XY").center(-JAW_DEPTH + 1.2, sgn * (SLOT / 2 + 0.6 - BUMP))
                    .circle(0.6).extrude(LENGTH))
    c = c.union(rect(X_SPINE1, X_BOARD1 + RAIL_T, Y_BOT, BOARD_Y0))     # base
    c = c.union(rect(X_BOARD1, X_BOARD1 + RAIL_T, Y_BOT, Y_LIP1))       # outer rail
    c = c.union(rect(X_BOARD1 - LIP, X_BOARD1 + RAIL_T, Y_LIP0, Y_LIP1))  # outer lip
    c = c.union(rect(X_SPINE0, X_BOARD0 + LIP, Y_LIP0, Y_LIP1))         # inner lip
    for x0 in (X_BOARD0, X_BOARD1 - STOP_W):                            # corner stops
        c = c.union(rect(x0, x0 + STOP_W, BOARD_Y0, Y_LIP0, 0, STOP_T))
    c = c.union(detent(X_BOARD1, -1, BOARD_Y0, Y_LIP0))                 # on the outer rail
    # lead-in on the jaws
    for sgn in (-1, 1):
        wedge = (cq.Workplane("XY").polyline([(-JAW_DEPTH - 0.1, sgn * (SLOT / 2 - 0.1)),
                                              (-JAW_DEPTH - 0.1, sgn * (SLOT / 2 + 0.9)),
                                              (-JAW_DEPTH + 0.9, sgn * (SLOT / 2 - 0.1))])
                 .close().extrude(LENGTH))
        c = c.cut(wedge)
    return c.clean()


def sensor_board():
    """Stand-in for the sensor board, in place (for checks and renderings)."""
    x0 = X_BOARD0 + BOARD_SIDE_CLEAR
    return rect(x0, x0 + BOARD_W, BOARD_Y0, BOARD_Y0 + BOARD_T, STOP_T, STOP_T + BOARD_L)


# ---- "over" version: the sensor board sits over (or, clip flipped, under) the arena board ----
OV_DECK0 = SLOT / 2 + max(OVER_CLEAR, JAW_T)       # deck underside
OV_BOARD_Y0 = OV_DECK0 + BASE_T                    # underside of the sensor board
OV_LIP0 = OV_BOARD_Y0 + BOARD_SLOT
OV_LIP1 = OV_LIP0 + LIP_T
OV_X1 = X_SPINE0                                   # channel: spine (outer rail) ... inboard rail
OV_X0 = OV_X1 - BOARD_W - 2 * BOARD_SIDE_CLEAR


def clip_over():
    """Same jaws; the sensor channel is on a deck cantilevered inboard, OVER_CLEAR above the
    arena board so it clears small parts. Flip the clip to put the sensor underneath."""
    c = rect(-JAW_DEPTH, X_SPINE1, SLOT / 2, OV_DECK0)                 # top jaw (solid to the deck)
    c = c.union(rect(-JAW_DEPTH, X_SPINE1, Y_BOT, -SLOT / 2))          # bottom jaw (the spring)
    c = c.union(rect(X_SPINE0, X_SPINE1, Y_BOT, OV_LIP1))              # spine = outer rail
    for sgn in (-1, 1):
        c = c.union(cq.Workplane("XY").center(-JAW_DEPTH + 1.2, sgn * (SLOT / 2 + 0.6 - BUMP))
                    .circle(0.6).extrude(LENGTH))
    c = c.union(rect(OV_X0 - RAIL_T, X_SPINE1, OV_DECK0, OV_BOARD_Y0))  # deck
    c = c.union(rect(OV_X0 - RAIL_T, OV_X0, OV_DECK0, OV_LIP1))         # inboard rail
    c = c.union(rect(OV_X0 - RAIL_T, OV_X0 + LIP, OV_LIP0, OV_LIP1))    # inboard lip
    c = c.union(rect(OV_X1 - LIP, X_SPINE1, OV_LIP0, OV_LIP1))          # outer lip
    for x0 in (OV_X0, OV_X1 - STOP_W):
        c = c.union(rect(x0, x0 + STOP_W, OV_BOARD_Y0, OV_LIP0, 0, STOP_T))
    c = c.union(detent(OV_X0, 1, OV_BOARD_Y0, OV_LIP0))                # on the inboard rail
    for sgn in (-1, 1):
        wedge = (cq.Workplane("XY").polyline([(-JAW_DEPTH - 0.1, sgn * (SLOT / 2 - 0.1)),
                                              (-JAW_DEPTH - 0.1, sgn * (SLOT / 2 + 0.9)),
                                              (-JAW_DEPTH + 0.9, sgn * (SLOT / 2 - 0.1))])
                 .close().extrude(LENGTH))
        c = c.cut(wedge)
    return c.clean()


def sensor_board_over():
    x0 = OV_X0 + BOARD_SIDE_CLEAR
    return rect(x0, x0 + BOARD_W, OV_BOARD_Y0, OV_BOARD_Y0 + BOARD_T, STOP_T, STOP_T + BOARD_L)


def arena_pcb(depth=30.0, margin=15.0):
    return rect(-depth, 0, -PCB_T / 2, PCB_T / 2, -margin, LENGTH + margin)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    c = clip()
    bb = c.val().BoundingBox()
    vol = lambda w: sum(s.Volume() for s in w.solids().vals())
    print(f"clip: solids {len(c.solids().vals())}  {vol(c) / 1000:.1f} cm3  "
          f"{bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm")
    print(f"mouth {SLOT - 2 * BUMP:.2f} mm for a {PCB_T} mm board; "
          f"clip vs sensor board {vol(c.intersect(sensor_board())):.4f} mm3; "
          f"clip vs arena PCB {vol(c.intersect(arena_pcb())):.3f} mm3 (the two bumps)")
    cq.exporters.export(c, os.path.join(here, "qwiic_edge_clip.step"))
    cq.exporters.export(c, os.path.join(here, "qwiic_edge_clip.stl"),
                        tolerance=0.01, angularTolerance=0.1)

    o = clip_over()
    bb = o.val().BoundingBox()
    print(f"over clip: solids {len(o.solids().vals())}  {vol(o) / 1000:.1f} cm3  "
          f"{bb.xlen:.1f} x {bb.ylen:.1f} x {bb.zlen:.1f} mm; reaches {-bb.xmin:.1f} mm onto the "
          f"arena board, deck {OV_DECK0 - PCB_T / 2:.1f} mm above it; "
          f"vs sensor board {vol(o.intersect(sensor_board_over())):.4f} mm3; "
          f"vs arena PCB {vol(o.intersect(arena_pcb())):.3f} mm3")
    cq.exporters.export(o, os.path.join(here, "qwiic_over_clip.step"))
    cq.exporters.export(o, os.path.join(here, "qwiic_over_clip.stl"),
                        tolerance=0.01, angularTolerance=0.1)
