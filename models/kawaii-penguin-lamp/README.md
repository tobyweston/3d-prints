# Kawaii penguin lamp

A mummy penguin and her daughter leaning together on an ice pebble, lit from inside by an LED puck.

- **Status:** designing. Modelled only, not known to have been printed.
- **Claude artifact:** https://claude.ai/artifact/JqCbvpjWa3jR7AcTLz3dPw (private to the owner)
- **Guide:** [guides/kawaii-penguin-lamp-guide.pdf](guides/kawaii-penguin-lamp-guide.pdf). Draft: nothing in it has been tried on a real print

![Render](photos/render.png)

## Key dimensions

| Dimension | Value (mm) | Why |
| --- | --- | --- |
| Ice pebble | 194 x 138 x 35 | Largest part, fits the A1's bed |
| LED puck | 59.5 wide, 18 high | Assumed, for Bambu's LED Lamp Kit 001. Measure yours first |
| Puck clearance | 0.5 | Assumed |
| Cable | 2.5 to 4 thick | Assumed. The clamp is drawn for this range |

If the puck or cable differs, change the sizes on the floor part before printing anything.

## Parts to buy

- Bambu LED Lamp Kit 001
- 17 x M3 x 8 countersunk self-tapping screws
- 5 V USB charger, UKCA or CE marked
- Superglue gel as a backup, and a small cable tie for a thin cable

The assembly steps are in the artifact's Build it tab, saved as `source/build_it.tab.txt`.

## Print settings

PETG throughout, about 494 g before supports, roughly £12 at £25/kg. One file for each plate:

| File in `export/` | Parts | Colour | Filament |
| --- | --- | --- | --- |
| `kawaii-penguin-lamp-plate-1.3mf` | Ice pebble, mummy body and ring | White | 286 g |
| `kawaii-penguin-lamp-plate-2.3mf` | Floor, daughter body and ring, cable clamp | White | 84 g |
| `kawaii-penguin-lamp-plate-3.3mf` | Both coats | Navy | 117 g |
| `kawaii-penguin-lamp-plate-4.3mf` | Feet and beaks | Orange | 13 g |
| `kawaii-penguin-lamp-plate-5.3mf` | Eyes | Black | 2 g |

- **Nozzle / layer height:** nozzle not chosen. Eyes and beaks are drawn for 0.12 mm layers
- **Walls / infill:** set for each part in the 3MF. Coats need 5 walls and 40%
- **Orientation:** as laid out in the 3MF
- **Supports / brim:** supports on the two coats only, under the flipper tips

Use an opaque white, and hold a 2 mm test square over a torch first. Print the daughter and her feet as a trial before the rest. There is no STEP export, because STEP leaves out the feet.

## Safety

- It is a lamp, not a toy. Keep it away from children under 3, and keep it and its cable at least 1 m from a cot or small child's bed.
- Heat has not been measured. Stay with it for the first hour, and stop using it if any part gets more than slightly warm.
- Flipper tips could snap in a fall. Check for cracks and loose pieces after any knock.
- It has not been tested to any toy or lighting standard.

## Print log

| Date | Commit | Result | Change next time |
| --- | --- | --- | --- |
