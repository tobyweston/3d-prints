# Mini hifi amplifier case

A small case for a Raspberry Pi Zero W with an IQaudIO DigiAMP+ (2015 board) on top, a volume knob, a power light and an ON button. The knob and light sit on the [hifi control board](../hifi-control-board/).

- **Status:** designing. First concept, modelled only, nothing printed yet.
- **Claude artifact:** https://claude.ai/artifact/Q4M4arBSLS67X4dChDrzKp (private to the owner)

Don't print the full case yet. The power supply, speaker sockets and button are not chosen, and the front panel depends on the control board.

**The size may still change.** Dropping the separate speaker posts and using the amp's own connectors through the back would make it about 20 mm shallower, but you would have to open the case to change speaker wires. That choice is open.

## Key dimensions

| Dimension | Value (mm) | Why |
| --- | --- | --- |
| Case | 104 x 116 x 46, plus 5 feet | Packed tightly round the boards, sockets and ribbon |
| Amp holes, front to back | 49 | Estimated from photos |
| Gap between Pi and amp | 11 | Estimated from photos (about 10.5) |
| Tallest part on the amp | 12.5 | Estimated from photos |
| Knob diameter | 26 | Estimated from photos (24 to 28) |
| Volume control hole | 7.4 | Assumed |
| Volume control body height | 7 | Assumed. Sets the gap behind the front panel, so measure it before printing |
| Power light slot | 5.3 x 2.4 | Assumed 5 x 2 light |
| Button hole | 12.2 | Assumed |
| Speaker terminal holes | 8.2 | Assumed |
| Power socket hole | 12.2 | Assumed |

## Parts to buy

- 4 x M3 x 10 screws for the cover, from below
- 4 x M2.5 x 6 screws for the control board
- Momentary (push-to-make) ON button, speaker terminals, power socket and feet, once chosen

## Print settings

- **Files:** `export/mini-hifi-case-fit-test.3mf` first (about 16 g), then `export/mini-hifi-case.3mf`, which has all four parts on one plate
- **Material:** PETG, about 131 g. Grey base and cover (111 g), black front and back panels (20 g). Roughly £3.30 at £25/kg. Print the two colours separately: the file doesn't set colours.
- **Nozzle / layer height:** not chosen
- **Walls / infill:** 3 walls, 20%
- **Orientation:** as laid out in the 3MF
- **Supports / brim:** none expected

## Known limits

- In simulation, a 3 N press on the ON button slid the earlier, larger case. This one is lighter.
- It is a tight fit: about 7 mm between the speaker posts and the amp, 5.5 mm above the ribbon plug, and 1.7 mm between the space kept for the control board's plugs and the amp. Use a ribbon plug without a tall strain relief.
- Heat inside the case has not been tested, and a smaller case is likely to run warmer.
- From the back, the sockets are power, RIGHT, LEFT on the 2015 board. The newer version swaps left and right, so check the board's own markings.
- Have someone who knows electronics check the wiring before powering it in the case.

## Print log

| Date | Commit | Result | Change next time |
| --- | --- | --- | --- |
