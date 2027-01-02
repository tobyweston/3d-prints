# CYD desk stand

A slim, laid-back desk stand for a "Cheap Yellow Display" (ESP32-2432S028, the version with USB-C and micro-USB). Smooth front with a hammered band along the bottom. The power cable is routed inside and leaves from the middle of the back.

- **Status:** designing. Modelled and simulated only, nothing printed yet.
- **Claude artifact:** https://claude.ai/artifact/9va1EWDJNsU1kStUUDFWEJ (private to the owner)

![Cable route](photos/cable-route.png)

**Guide:** [cyd-desk-stand-guide.pdf](guides/cyd-desk-stand-guide.pdf) covers measuring, buying, printing, building and faults. It is a draft until the stand has been printed.

## Key dimensions

| Dimension | Value (mm) | Why |
| --- | --- | --- |
| Case | 104 wide, 16.6 thick, about 60 tall with feet, 79 deep | Leans back 38 degrees |
| Board | 86 x 50 | Published size. The real board measures about 85 x 50 |
| Board screw holes | 78 x 42 between centres | Assumed from others' measurements |
| Micro-USB socket position | See the source | Estimated from a photo |
| Window | 60 x 45.6 | Lit picture is 57.6 x 43.2, published |
| Micro-USB plug head | 11 x 6 x 2 | From the cable's listing, not measured |
| Flat cable | 5.2 wide, 0.6 thick | From the cable's listing, not measured |
| Cable exit | 8 x 12.5 | Must pass the plug head |

See [board-dimensions.png](photos/board-dimensions.png) for the board sizes used, with the assumed one in orange. USB ports are on the left, seen from the front.

## Parts to buy

- 2 x M3 x 6 and 2 x M3 x 12 pan-head screws
- 4 x 10 mm rubber feet
- 16 cm flat micro-USB cable with a slim angled head, "up" end into the board
- Micro-USB female to USB-A male adapter, and a USB extension lead

The cable and adapter are not bought or tested yet, so sizes may still change.

## Assembly

1. Take the clear acrylic front and brass standoffs off the board.
2. Screw the board into the front shell with the two M3 x 6 screws, at the edge nearest the base.
3. Feed the cable out through the middle of the back, tuck it under the two clips, and plug it into the micro-USB socket.
4. Tilt the stand slightly so its three tongues go into the shell's bottom slots, then fit the two M3 x 12 screws from behind.

## Print settings

- **Files:** `export/cyd-desk-stand-fit-test.3mf` first, then `export/cyd-desk-stand.3mf`
- **Material:** black PETG, about 7 g for the fit test and 68 g for the case (roughly £1.70 at £25/kg)
- **Nozzle / layer height:** not chosen
- **Walls / infill:** 3 walls, 20%
- **Orientation:** as laid out in the 3MF. Front shell face down, stand on its side (104 mm tall)
- **Supports / brim:** no supports expected, brim on the stand

The fit test covers only the USB end of the front, so it does not test the cable clips.

## Known limits

In simulation, a 3 N tap at the top of the screen holds and 5 N tips it over.

## Print log

| Date | Commit | Result | Change next time |
| --- | --- | --- | --- |
