# 3D prints

Things I design with Claude and print on a Bambu Lab A1.

## Layout

```
models/
  _template/         copy this to start a new model
  <model-name>/      one folder per object, kebab-case
    README.md        what it is, key sizes, print settings, print log
    source/          the editable design
    export/          STEP / STL / 3MF, and the Bambu Studio project
    photos/          optional
    guides/          PDF instruction booklet, with its source
tools/
  build-guide.py     rebuilds a guide's PDF
```

`source/` is what matters most: exports can be regenerated from it, but not the other way round.

## Workflow

1. **Design** in a Claude session: describe the object, what it must fit, and the sizes you've measured.
2. **Save** the source and exports into `models/<model-name>/`.
3. **Slice** in Bambu Studio. Save the project as `export/<model-name>.bambu.3mf` to keep the plate layout and settings.
4. **Print**, then add a line to the model's print log.
5. **Commit.** Git history holds the versions, so there are no `_v2` files.

## What's next

Each print has an issue with one next action. Start with the first list.

- [Waiting on me](https://github.com/tobyweston/3d-prints/issues?q=is%3Aissue+is%3Aopen+label%3A%22status%3A+waiting+on+me%22)
- [Doing](https://github.com/tobyweston/3d-prints/issues?q=is%3Aissue+is%3Aopen+label%3A%22status%3A+doing%22), three at most
- [Next](https://github.com/tobyweston/3d-prints/issues?q=is%3Aissue+is%3Aopen+label%3A%22status%3A+next%22)
- [Inbox](https://github.com/tobyweston/3d-prints/issues?q=is%3Aissue+is%3Aopen+label%3A%22status%3A+inbox%22)
- [Done](https://github.com/tobyweston/3d-prints/issues?q=is%3Aissue+is%3Aclosed)

## Models

| Model | What it is | Status |
| --- | --- | --- |
| [CYD desk stand](models/cyd-desk-stand/) | Slim desk stand for an ESP32-2432S028 touchscreen | Designing, not printed |
| [Hifi control board](models/hifi-control-board/) | Circuit board for the hifi's knob, light and button, with a printed fit plate | Designing, not built |
| [Hifi speaker enclosure](models/hifi-speaker-enclosure/) | Birch plywood speakers with a printed bass port, for Tectonic BMR drivers | Designing, not built |
| [Kawaii penguin lamp](models/kawaii-penguin-lamp/) | Two penguins on an ice pebble, lit by an LED puck | Designing, not printed |
| [Mini hifi case](models/mini-hifi-case/) | Case for a Pi Zero and DigiAMP+ amplifier | Designing, not printed |

## Licence

Unless a model's README says otherwise, everything here is licensed under [CC BY 4.0](LICENSE). You can share, adapt and sell it, as long as you credit [tobyweston](https://github.com/tobyweston), link to this repo and the licence, and say if you changed anything.
