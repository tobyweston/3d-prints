# 3D prints

3D models designed in Claude sessions and printed on a Bambu Lab A1. See `README.md` for the layout and workflow.

## Printer

- Bambu Lab A1 (not the mini), build volume 256 x 256 x 256 mm, sliced in Bambu Studio.
- Nozzle size, filaments and AMS are not recorded yet. Ask when it affects the design, then record the answer here.

## Conventions

- Work in millimetres.
- One folder per object: `models/<kebab-case-name>/`. Start by copying `models/_template/`, and add a row to the index in `README.md`.
- Name exports after the model or part: `export/<name>.step`, `.stl`, `.3mf`. The Bambu Studio project is `export/<name>.bambu.3mf`.
- Overwrite files in place. Git history holds the versions.
- Record sizes that must fit something real in the model's README, marked measured or assumed.

## Save designs back to this repo

A design that lives only in an artifact or scratchpad is not saved. After each finished change:

1. Copy the editable source to `models/<name>/source/`. For a 3D Builds artifact, that is its `project/` folder: `design.json`, the part and assembly `.txt` files, and any imported originals. Leave out generated `.mesh`, `.result` and `.stress` files. For OpenSCAD, build123d or similar, it is the script.
2. Put fresh exports in `export/`, so they match the source.
3. Update the model's README, including the artifact link.

When the user reports how a print went, add it to that model's print log.
