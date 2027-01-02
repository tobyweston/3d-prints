# Hifi speaker enclosure

A pair of small bookshelf speakers for the [mini hifi](../mini-hifi-case/), designed around the Tectonic TEBM65C20F-4 full-range driver. The box is 18 mm birch plywood. Only the bass port, and a plug that swaps with it, are printed.

- **Status:** designing. Modelled only: not built, printed or measured.
- **Claude artifact:** https://claude.ai/artifact/MkcAqzT2yBZ9nHoi5UqAQe (private to its owner)

**[Read the guide (PDF)](guides/hifi-speaker-enclosure-guide.pdf)**: driver background, review of the old box, predicted performance, cutting plan, build steps and tests.

![Predicted response](guides/source/img/response.svg)

**Test first:** pack the old box's slot with foam and listen. The model says its slot is tuned near 140 Hz and booms by 8 to 12 dB. If packing it changes nothing, don't build this yet.

## Key dimensions

| Dimension | Value (mm) | Why |
| --- | --- | --- |
| Outside | 176 W x 246 H x 216 D | About 4.7 litres of air inside |
| Port | 34 bore x 165 long | Tunes the box to about 56 Hz. Modelled |
| Driver rim | 108, in a 109 recess 4 deep | Diameter from a driver database, depth judged from a photo. **Measure** |
| Driver cut-out | 83 | Driver database. **Measure** |
| Driver screw circle | 96, 6 holes | From a photo, to about 1.5. **Mark from the driver** |
| Port and terminal holes | 54 | Assumed for the terminal cup. **Measure** |
| Plywood | 18 | Nominal. **Measure** |

One 1220 x 610 sheet makes the pair. The cutting plan is in the guide.

## Print settings

- **File:** `export/hifi-speaker-port-and-plug.3mf`, one port and one plug. Print it twice for the pair
- **Material:** black PETG. Port about 79 g, plug about 29 g, 216 g for the pair, about £4
- **Nozzle / layer height:** 0.4 / 0.2, assumed
- **Walls / infill:** 4 / 30%
- **Orientation:** flange flat on the bed
- **Supports / brim:** no supports, 5 mm brim on the port

## Files

- `source/`: the 3D Builds design
- `source/acoustics/model.py`: the bass model. `charts.py` redraws the guide's charts
- `export/hifi-speaker-enclosure.step`: the whole speaker, for other CAD programs
- `guides/`: the booklet. Rebuild it with `python3 tools/build-guide.py hifi-speaker-enclosure`

## Print log

| Date | Commit | Result | Change next time |
| --- | --- | --- | --- |
