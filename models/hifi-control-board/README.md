# Hifi control board

A 72 x 30 mm circuit board that carries the volume knob, power light and ON button for the [mini hifi case](../mini-hifi-case/). One 10-way ribbon joins it to header P6 on a 2015 IQaudIO DigiAMP+. Nothing connects to the Pi itself.

- **Status:** v4.1 board, designing. Checked in software only: not ordered, built or powered.
- **Claude artifact:** none. The design is a KiCad 7 board.

**[Read the guide (PDF)](guides/hifi-control-board-guide.pdf)**: background, pin maps, schematic, build steps, software and tests.

![Which Pi pin each control uses](photos/ribbon-map.png)

The same wiring as a [schematic](photos/schematic.png), and the whole board on a [one-page wiring sheet](photos/wiring-sheet.png).

[How it fits together](photos/how-it-fits-together.png), in the 104 x 116 x 46 mm case.

- **Power light:** lit whenever the amplifier has power, as a reminder to switch off at the wall. It stays lit after the Pi shuts down.
- **Knob:** turn for volume, press to mute, hold for 3 seconds to shut the Pi down.
- **ON button:** starts the Pi again after a shutdown.

Spare holes take an I2C display (J4) and an infrared receiver (J3 and J5). Leave them empty for now.

v4 moves the volume control's lug slots from 11.6 to 13.2 mm apart, to match the maker's drawing, and adds 2 mm to the right edge. Nothing else has moved. v4.1 only adds labels: a copyright line, the ribbon's pin list and the volume control's pin names. Don't use the 70 mm fit plates or order files from v1 to v3: the volume control may not fit them.

## Key dimensions

Positions are seen from the front, from the bottom left corner.

| Dimension | Value (mm) | Why |
| --- | --- | --- |
| Board | 72 x 30 x 1.6 | Fits behind the case's front panel, with 6 to spare beside the right edge and 3 to the cover's rails |
| Screw holes | (3, 3) (67, 3) (3, 27) (67, 27) | Match the case's pillars |
| Volume control | (62, 15) | Body 6.64 tall, measured with calipers, without the washer. Lugs 14.0 across, in 2.8 x 2.0 slots at 13.2 centres: from the Bourns PEC11R drawing. Photos scale to the same 14.0, but the part number is not confirmed |
| Power light | (6.12, 15) | Assumed 5 x 2, not measured |
| Panel to board gap | 6.8 | The 6.64 body plus 0.16 spare. The control's washer goes in front of the panel, under the nut |
| Ribbon connector, rear | (36, 15) | Keep 15 clear behind the board |
| ON button plug, rear | (18, 18) | Keep 15 clear behind the board |

## Parts to buy

- Right-angle 2-pin header for the ON button, 2.54 mm pitch. With a straight one, the plug would stand about 16.5 mm behind the board, over the 15 mm limit
- Momentary push button. A latching switch would block volume changes
- 10-way ribbon cable, about 10 cm, with plugs that have no strain-relief clip
- Shrouded 2 x 5 ribbon connector, 2.54 mm pitch
- 330 ohm resistor, and the volume control and power light listed above

## Files

- `guides/hifi-control-board-guide.pdf`: the instruction booklet. Rebuild it with `python3 tools/build-guide.py hifi-control-board`
- `source/hifi-control-board.kicad_sch`: the editable schematic
- `source/hifi-control-board.kicad_pcb`: the editable board
- `source/generate/`: the scripts that wrote both, for KiCad 7. `compare.py` checks that they agree, and `board_pictures.py` draws the guide's board pictures
- `source/software/`: settings and the knob program for the Pi. Not tested on the Pi
- `export/hifi-control-board-fit-plate.stl`: a printed dummy of the board, to check that the parts drop in
- `export/hifi-control-board-gerbers.zip`: files for a PCB maker. Don't order until the fit plate and breadboard both check out
- `photos/`: the wiring sheet, the pin map, the schematic and the assembly drawing

## Ordering the board

Print the fit plate first. Order only if the volume control snaps in and the light drops in. Don't straighten the volume control's side lugs: they flare outwards so that they grip the board.

Upload `export/hifi-control-board-gerbers.zip` as it is, with these settings:

| Setting | Value |
| --- | --- |
| Layers | 2 |
| Size | 72 x 30 mm |
| Material and thickness | FR-4, 1.6 mm |
| Copper | 1 oz |
| Finish | Lead-free HASL |
| Colour | Any |

## Assembly order

1. Solder the resistor, ribbon connector and right-angle header.
2. Put the volume control and light in their holes, but don't solder them yet.
3. Screw the board to the front panel's pillars and tighten the volume control's nut, with its washer in front of the panel.
4. Solder the volume control and light. Done in this order, a small height error doesn't strain the joints. The maker advises against hand soldering the control, so heat each pin for no more than 3 seconds and let it cool before the next.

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
- The software is written from documentation and has not run on the Pi. It is for a fresh install of Raspberry Pi OS Lite (32-bit) on a Zero W, because the old SD card is damaged. Music arrives over AirPlay, through Shairport Sync. Spotify plays on the phone and is sent to the Pi the same way, so the Pi is not a Spotify Connect speaker.
- Shutting down halts the Pi. The amplifier still has power, and the light stays on, until the supply is switched off.

## Print log

| Date | Commit | Result | Change next time |
| --- | --- | --- | --- |
