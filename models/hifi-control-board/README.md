# Hifi control board

A 70 x 30 mm circuit board that carries the volume knob, power light and ON button plug for the [mini hifi case](../mini-hifi-case/). One 10-way ribbon joins it to header P6 on a 2015 IQaudIO DigiAMP+. Nothing connects to the Pi itself.

- **Status:** designing. Checked in software only: not ordered, built or powered.
- **Claude artifact:** none. The design is a KiCad 7 board.

![Wiring](photos/wiring-sheet.png)

[How it fits together](photos/how-it-fits-together.png). This was drawn with an earlier, larger case, so the spaces around the board are now tighter.

## Key dimensions

Positions are seen from the front, from the bottom left corner.

| Dimension | Value (mm) | Why |
| --- | --- | --- |
| Board | 70 x 30 x 1.6 | Fits behind the case's front panel |
| Screw holes | (3, 3) (67, 3) (3, 27) (67, 27) | Match the case's pillars |
| Volume control | (62, 15) | Assumed EC11-style, not measured |
| Power light | (6.12, 15) | Assumed 5 x 2, not measured |
| Ribbon connector, rear | (36, 15) | Keep 15 clear behind the board |
| ON button plug, rear | (18, 18) | Keep 15 clear behind the board |

## Files

- `source/hifi-control-board.kicad_pcb`: the editable board
- `export/hifi-control-board-fit-plate.stl`: a printed dummy of the board, to check that the parts drop in
- `export/hifi-control-board-gerbers.zip`: files for a PCB maker. Don't order until the fit plate and breadboard both check out

## Print settings (fit plate)

- **File:** `export/hifi-control-board-fit-plate.stl`
- **Material:** PLA, about 4 g
- **Nozzle / layer height:** not chosen
- **Walls / infill:** not chosen
- **Orientation:** flat
- **Supports / brim:** none

## Known limits

- The fit plate tests the fit, not the wiring. Try the wiring on a breadboard before ordering.
- The ribbon plug must cover all ten P6 pins. One row out can short 3.3 V or 5 V to ground.
- The software for volume and hold-to-shut-down is not written.
- The light stays on after shutdown until the power supply is off.

## Print log

| Date | Commit | Result | Change next time |
| --- | --- | --- | --- |
