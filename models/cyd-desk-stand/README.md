# CYD desk stand

A slim, laid-back desk stand for a "Cheap Yellow Display" (ESP32-2432S028, the version with USB-C and micro-USB). Smooth front with a hammered band along the bottom. Power comes in through a USB-C socket in a smooth swell at the back, wired to the board's P1 socket.

- **Status:** designing. Modelled and simulated only, nothing printed yet.
- **Claude artifact:** https://claude.ai/artifact/9va1EWDJNsU1kStUUDFWEJ (private to the owner)

![The back, with the USB-C socket](guides/source/img/swell.png)

**Guide:** [cyd-desk-stand-guide.pdf](guides/cyd-desk-stand-guide.pdf) covers measuring, a shopping list with UK suppliers, wiring, printing, building and faults. It is a draft until the stand has been printed.

## Key dimensions

| Dimension | Value (mm) | Why |
| --- | --- | --- |
| Case | 100 wide, 16.6 thick, about 60 tall with feet, 79 deep | Leans back 38 degrees |
| Board | 86 x 50 | Published size. The real board measures about 85 x 50 |
| Board screw holes | 78 x 42 between centres | Assumed from others' measurements |
| P1 socket position | Centre 9 from the board's middle, front 1.7 in from its edge | Assumed from a photo |
| Room in front of P1 | About 5 | Assumed to be enough for the plug and two wires |
| Window | 60 x 45.6 | Lit picture is 57.6 x 43.2, published |
| USB-C socket board | 20.4 x 14.2 x 5 | From a shop's page, not measured |
| Socket past that board's edge | 1.2 | Assumed |
| USB-C plug opening | 14.5 wide | For an ordinary straight plug |

See [board-dimensions.png](photos/board-dimensions.png) for the board sizes used, with the assumed one in orange. USB ports are on the left, seen from the front.

## Parts to buy

- Adafruit 4090 USB-C breakout (downstream, with 5.1k resistors)
- 4-pin, 1.25 mm pitch plug with wires (Molex PicoBlade, often sold as "JST MX 1.25")
- 4 x M3 x 6 and 2 x M3 x 12 pan-head screws
- 4 x 10 mm stick-on rubber feet

The guide's shopping list has suppliers, search terms and prices. None of these parts has been bought or tried yet, so sizes may still change.

## Wiring

P1 VIN to VBUS, and P1 GND to GND. Cut back and insulate TX and RX. Go by the printed labels, not the wire colours, and check with a multimeter before plugging into the board. Never power P1 and the board's own USB sockets at the same time.

The back socket carries power only. Load software before closing the case, or over Wi-Fi.

## Print settings

- **Files:** the two fit tests and the trial cover first, then the case

| File in `export/` | What it is | PETG |
| --- | --- | --- |
| `cyd-desk-stand-fit-test.3mf` | USB end of the front shell: board, screws, room for the P1 plug | 6 g |
| `cyd-desk-stand-usb-c-fit-test.3mf` | Swell at the back: socket board and USB-C plug | 9 g |
| `cyd-desk-stand-socket-cover.3mf` | Socket cover on its own | 3 g |
| `cyd-desk-stand.3mf` | The full case: shell, stand and cover | 69 g |

- **Material:** black PETG, roughly £1.70 for the case at £25/kg
- **Nozzle / layer height:** not chosen
- **Walls / infill:** 3 walls, 20%
- **Orientation:** as laid out in the 3MF. Front shell face down, stand on its side (100 mm tall), cover flat
- **Supports / brim:** no supports expected, brim on the stand

## Known limits

In simulation, a 3 N tap at the top of the screen holds and 5 N tips it over.

## Print log

| Date | Commit | Result | Change next time |
| --- | --- | --- | --- |
