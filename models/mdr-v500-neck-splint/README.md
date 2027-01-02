# MDR-V500 neck splint

A clamp-on repair for Sony MDR-V500 headphones that have snapped at the neck, where the swivel barrel meets the arch over the earcup. It closes around the break with the wire still in place. The old part is not drilled, and the folding hinge is meant to keep working. The small swivel at the neck is lost.

- **Status:** designing. Modelled and simulated only, nothing printed yet.
- **Claude artifact:** https://claude.ai/artifact/3f5ar2rqyE996rC6C8bmZ1 (private to the owner)
- **Guide:** [guides/mdr-v500-neck-splint-guide.pdf](guides/mdr-v500-neck-splint-guide.pdf). Draft until the splint has been printed and fitted

![Summary](photos/summary.png)

The colours are only for telling the parts apart. Print it in black.

## Key dimensions

| Dimension | Value (mm) | Where it came from |
| --- | --- | --- |
| Barrel diameter | 14.06, and 13.12 at its bottom end | Measured |
| Barrel below the side stubs | 4.2 | Measured |
| Neck, arch to barrel | 11.94 | Measured on the good side |
| Neck width | 11.72 at the barrel, 10.7 at the break | Measured |
| Neck, front to back | 12.7 | Measured |
| Arch, front to back | 8 | Measured |
| Arch front to barrel, step back | 4.64 | Measured |
| Room between arch and cup | 1.45 | Measured |
| Empty track behind the arch | 2.0 wide, 2.17 deep | Measured |
| Track's outer wall | 1.5 | Measured in one reading, assumed the same all along |
| Arch thickness | 2.5 at the front, 7 at the back | Assumed, read by eye |
| Arch outside diameter | 67.7 | Assumed, from a ruler in a photo, good to about 1 mm |
| Room for epoxy | 0.35 a side | Chosen |

Overall, the splint is about 77 wide, 48 tall and 26 front to back.

## Parts to buy

Wait until a full draft print fits before buying these.

- 6 x M2 x 14 countersunk screws, 2 x M2 x 16 pan head and 2 x M3 x 20 pan head, with a nut for each
- Slow-setting two-part epoxy

## Print settings

| File in `export/` | What it is | PETG | Supports |
| --- | --- | --- | --- |
| `mdr-v500-neck-splint-fit-gauge.3mf` | Thin test copy of the front half, and both straps | 7 g | None |
| `mdr-v500-neck-splint.3mf` | Front half, neck clamp and two straps | 21 g | Front half only |
| `mdr-v500-neck-splint.step` | The splint on stand-ins for the headphone parts, for viewing | | |

- **Material:** PETG, black for the final print. About £0.53 for the splint and £0.18 for the gauge at £25/kg. Not PLA, which is likely to creep under the headband's constant squeeze
- **Nozzle / layer height:** nozzle not chosen, 0.2 mm layers
- **Walls / infill:** 4 walls and 100%. The gauge's big part uses 3 walls and 15%
- **Orientation:** as laid out in the 3MF. Front half face down, neck clamp on its back, straps flat side down
- **Supports / brim:** supports are on for the front half in the 3MF. No brim

## Strength

Computer estimates for solid PETG under a brief 4 kg pull or push at the earcup. The target is a factor of 2.

| Check | Factor |
| --- | --- |
| Pull outward | 2.02 |
| Push inward | 2.07 |
| Strap, tip end | 2.22 |
| Strap, neck end | 5.6 |
| Nut pockets, lower and upper | 2.91 and 3.53 |

There is nothing to spare. A poor print could break at about three quarters of that load. The checks leave out the epoxy, the screws, drops, repeated use and the old arch. Nobody qualified has checked the design.

## Known limits

- Only the epoxy is meant to stop the arch sliding down out of the splint, and PETG is hard to glue. Put the headphones on by the headband, not the cups.
- The model lets the cup tilt inward by only about 1.5 degrees. The cup in the model is a stand-in, so check this on the real one.
- Nothing has been tried on the headphones: fit, tilt, folding, and whether a screwdriver reaches the strap screws.

## If you'd rather find a spare

Sony's service manual for the MDR-V500DJ calls the arch "Hanger (R)", part 4-214-988-01. It looks to be discontinued. The [MDR-7505 service manual](https://www.manualslib.com/manual/690819/Sony-Mdr-7505.html?page=6) appears to list the same number, so a faulty MDR-7505 may also be a donor. Compare the arch in photos first.

## Print log

| Date | Commit | Result | Change next time |
| --- | --- | --- | --- |
