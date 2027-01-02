# 3D prints

Things I design with Claude and print on a Bambu Lab A1.

## Models

### [CYD desk stand](models/cyd-desk-stand/)

A slim desk stand for an ESP32-2432S028 touchscreen, the "Cheap Yellow Display". It is powered through a USB-C socket at the back.

[![CYD desk stand: summary diagram](models/cyd-desk-stand/photos/summary.png)](models/cyd-desk-stand/)

**Status:** designing, not printed. [Guide (PDF)](models/cyd-desk-stand/guides/cyd-desk-stand-guide.pdf)

### [Mini hifi case](models/mini-hifi-case/)

A case for a Pi Zero W and DigiAMP+ amplifier. The control board and speakers below go with it.

[![Mini hifi case: summary diagram](models/mini-hifi-case/photos/summary.png)](models/mini-hifi-case/)

**Status:** designing, not printed. Its size may still change. [Guide (PDF)](models/mini-hifi-case/guides/mini-hifi-case-guide.pdf)

### [Hifi control board](models/hifi-control-board/)

A circuit board for the hifi's volume knob, power light and ON button.

[![Hifi control board: summary diagram](models/hifi-control-board/photos/summary.png)](models/hifi-control-board/)

**Status:** designing, not built. [Guide (PDF)](models/hifi-control-board/guides/hifi-control-board-guide.pdf)

### [Hifi speaker enclosure](models/hifi-speaker-enclosure/)

Birch plywood speakers with a printed bass port, for Tectonic BMR drivers.

[![Hifi speaker enclosure: summary diagram](models/hifi-speaker-enclosure/photos/summary.png)](models/hifi-speaker-enclosure/)

**Status:** designing, not built. [Guide (PDF)](models/hifi-speaker-enclosure/guides/hifi-speaker-enclosure-guide.pdf)

### [Kawaii penguin lamp](models/kawaii-penguin-lamp/)

Two penguins on an ice pebble, lit from inside by an LED puck.

[![Kawaii penguin lamp: summary diagram](models/kawaii-penguin-lamp/photos/summary.png)](models/kawaii-penguin-lamp/)

**Status:** designing, not printed. [Guide (PDF)](models/kawaii-penguin-lamp/guides/kawaii-penguin-lamp-guide.pdf)

### [MDR-V500 neck splint](models/mdr-v500-neck-splint/)

A clamp-on repair for Sony MDR-V500 headphones that have snapped at the neck above an earcup.

[![MDR-V500 neck splint: summary diagram](models/mdr-v500-neck-splint/photos/summary.png)](models/mdr-v500-neck-splint/)

**Status:** designing, not printed. [Guide (PDF)](models/mdr-v500-neck-splint/guides/mdr-v500-neck-splint-guide.pdf)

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
  build-guide.py       rebuilds a guide's PDF
  summary-diagrams.py  redraws the pictures on this page
```

`source/` is what matters most: exports can be regenerated from it, but not the other way round.

## Workflow

1. **Design** in a Claude session: describe the object, what it must fit, and the sizes you've measured.
2. **Save** the source and exports into `models/<model-name>/`.
3. **Slice** in Bambu Studio. Save the project as `export/<model-name>.bambu.3mf` to keep the plate layout and settings.
4. **Print**, then add a line to the model's print log.
5. **Commit.** Git history holds the versions, so there are no `_v2` files.

## Licence

Unless a model's README says otherwise, everything here is licensed under [CC BY 4.0](LICENSE). You can share, adapt and sell it, as long as you credit [tobyweston](https://github.com/tobyweston), link to this repo and the licence, and say if you changed anything.
