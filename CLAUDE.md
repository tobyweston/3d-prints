# 3D prints

3D models designed in Claude sessions and printed on a Bambu Lab A1. See `README.md` for the layout and workflow.

## Printer

- Bambu Lab A1 (not the mini), build volume 256 x 256 x 256 mm, sliced in Bambu Studio.
- Nozzle size, filaments and AMS are not recorded yet. Ask when it affects the design, then record the answer here.

## Conventions

- Work in millimetres.
- One folder per object: `models/<kebab-case-name>/`. Start by copying `models/_template/`, and add a section to `README.md` with a summary diagram. Add the diagram to `tools/summary-diagrams.py`, and redraw it with `python3 tools/summary-diagrams.py <name>` when the model changes.
- Name exports after the model or part: `export/<name>.step`, `.stl`, `.3mf`. The Bambu Studio project is `export/<name>.bambu.3mf`.
- Overwrite files in place. Git history holds the versions.
- Record sizes that must fit something real in the model's README, marked measured or assumed.

## Save designs back to this repo

A design that lives only in an artifact or scratchpad is not saved. After each finished change:

1. Copy the editable source to `models/<name>/source/`. For a 3D Builds artifact, that is its `project/` folder: `design.json`, the part and assembly `.txt` files, and any imported originals. Leave out generated `.mesh`, `.result` and `.stress` files. For OpenSCAD, build123d or similar, it is the script.
2. Put fresh exports in `export/`, so they match the source.
3. Update the model's README, including the artifact link.
4. Update the guide, `guides/<name>-guide.pdf`. Start a new one by copying `models/_template/guides/source/` to `models/<name>/guides/source/`, and build it with `python3 tools/build-guide.py <name>`. Don't copy `guide.css`: every guide shares the one in `_template`.

When the user reports how a print went, add it to that model's print log.

## Track work in GitHub issues

On trial from 1 January 2027, for this repo only. The issues hold what is happening and what comes next. Chats don't.

- One issue per outcome, such as "Print the CYD desk stand", with a "Next action", a "Done when" and a checklist.
- Every open issue has one state label: `status: inbox`, `status: next`, `status: doing` or `status: waiting on me`. "Me" is the user. Closed means done.
- `status: waiting on me` means work is stuck until the user does the next action. Write that action so they can do it without reading the chat.
- At most three issues in `doing`. Start nothing new while more than five are `waiting on me`. Say so if asked to.
- The "3D prints" board copies the issues, through `.github/workflows/board.yml`. Change the label, not the card: a card moved by hand goes back on the next run.

Read the issue before starting work on a model. When work stops:

1. Update the issue's next action, checklist and label.
2. Comment with what changed and what was decided, in a few lines.
3. Name the issue in the commit: `Refs #12`, or `Closes #12` only when its "Done when" is met.

Updating issues needs no separate yes. Commits and pushes still do, as below. Issues are public, so keep out names, photos of the home and network addresses.

## Commit and push

- Don't commit or push until the user says yes. They rely on you to tell them when it's time.
- Prompt them at each good save point: a design is finished or ready to print, a print result is logged, or work is about to stop with unsaved changes. Check first that source, exports and README match.
- Say what would be saved, in a sentence, and ask. One yes covers both the commit and the push, for those changes only.
- Work on the trunk: commit to `main` and push it, with no branch or pull request unless the user asks for one. Pull first, and never force-push. In a cloud thread, then tell the user to run `git pull` on their Mac.
- This repo is public. Before asking, check for personal details in the files, including photos.
