#!/usr/bin/env python3
"""Draw the labelled pictures for the hifi case guide.

python3 figures.py RENDERS, where RENDERS holds the plain CAD pictures:
closed, exploded, top, side, back and under (.png, 1280 x 960). Writes to img/.
"""
import base64, io, pathlib, sys
from PIL import Image

renders, out = pathlib.Path(sys.argv[1]), pathlib.Path(__file__).parent / "img"
FONT = 'font-family="Inter, Helvetica, Arial, sans-serif"'


def text(x, y, title, sub="", anchor="start", size=23):
    s = f'<text x="{x}" y="{y}" {FONT} font-size="{size}" font-weight="600" fill="#1d2126" text-anchor="{anchor}">{title}</text>'
    for i, line in enumerate(filter(None, sub.split("|"))):
        s += f'<text x="{x}" y="{y + 25 + 23 * i}" {FONT} font-size="{size - 4}" fill="#59626c" text-anchor="{anchor}">{line}</text>'
    return s


def leader(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#d0401f" stroke-width="2.5"/><circle cx="{x2}" cy="{y2}" r="6" fill="#d0401f"/>'


def label(x, y, title, sub, px, py, side):
    """side: which side of the picture the words sit on"""
    anchor, start = ("end", x + 10) if side == "left" else ("start", x - 10)
    return leader(start, y - 7, px, py) + text(x, y, title, sub, anchor)


def gap(x1, y1, x2, y2):
    return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="#d0401f" stroke-width="3" marker-start="url(#a)" marker-end="url(#a)"/>'


def picture(name, view, body, crop=(0, 0, 1280, 960)):
    im = Image.open(renders / f"{name}.png").convert("RGB")
    im = im.point(lambda v: 255 if v >= 249 else v).crop(crop)
    buf = io.BytesIO(); im.quantize(128).save(buf, "PNG", optimize=True)
    data = base64.b64encode(buf.getvalue()).decode()
    (out / f"{name}.svg").write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}"><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#d0401f"/></marker></defs>'
        f'<image x="{crop[0]}" y="{crop[1]}" width="{crop[2]-crop[0]}" height="{crop[3]-crop[1]}" href="data:image/png;base64,{data}"/>{body}</svg>')


picture("closed", "40 30 1200 900", "")
picture("exploded", "-60 30 1420 920",
    label(330, 130, "Cover", "grey PETG", 560, 150, "left") + label(1090, 300, "Back panel", "black PETG", 985, 480, "right")
    + label(330, 440, "DigiAMP+", "sits on the Pi and two posts", 640, 540, "left") + label(330, 535, "2 spacers", "M2.5 x 11 mm", 572, 548, "left")
    + label(330, 620, "Pi Zero W", "header toward the front", 620, 612, "left") + label(1010, 740, "Base", "grey PETG", 880, 690, "right")
    + label(1120, 400, "Speaker posts", "", 910, 500, "right") + label(1120, 590, "Power socket", "", 1075, 535, "right")
    + label(165, 720, "Front panel", "black PETG", 262, 690, "left") + label(165, 810, "ON button", "", 210, 780, "left") + label(165, 890, "Knob", "fits last", 320, 880, "left")
    + label(620, 850, "Control board", "", 470, 745, "right") + label(620, 905, "Volume control", "", 520, 780, "right"))
picture("top", "20 30 1240 900",
    label(300, 90, "Speaker posts", "|".join(["LEFT +, LEFT −,", "RIGHT +, RIGHT −", "from this side"]), 414, 95, "left") + label(980, 120, "Power socket", "behind the panel", 862, 200, "right")
    + label(980, 300, "Amp power jack", "needs a short lead", 752, 318, "right") + label(300, 330, "Speaker terminals", "on the amp", 540, 302, "left")
    + label(300, 480, "DigiAMP+", "Pi Zero is under it", 470, 520, "left") + label(300, 590, "P6, for the ribbon", "pin 1 end marked P6", 540, 553, "left")
    + label(980, 680, "Plugs on the board", "2.4 mm from the amp", 715, 675, "right") + label(300, 750, "ON button", "", 415, 730, "left")
    + label(980, 830, "Knob", "", 850, 860, "right") + label(300, 850, "Power light", "", 505, 786, "left"))
# Sizes on the section sit on white plates so that they can be read over the dark parts
def size(x, y, words, w):
    return f'<rect x="{x - w / 2}" y="{y - 19}" width="{w}" height="26" rx="4" fill="#fff" stroke="#d0401f"/>' + text(x, y, words, "", "middle", 20)


picture("side", "30 210 1220 540",
    text(40, 250, "Front") + text(1240, 250, "Back", "", "end")
    + gap(260, 600, 313, 600) + size(287, 632, "6.8", 46) + gap(735, 489, 735, 574) + size(735, 540, "11, assumed", 130)
    + gap(443, 470, 461, 470) + size(452, 442, "2.4", 46) + gap(913, 440, 966, 440) + size(940, 416, "about 7", 84)
    + gap(543, 305, 543, 347) + size(590, 333, "5.5", 46) + gap(210, 715, 1116, 715) + size(663, 722, "116", 52), (0, 210, 1280, 690))
picture("back", "40 150 1200 680",
    "".join(f'<text x="{x}" y="{y}" {FONT} font-size="{s}" font-weight="600" fill="#fff" text-anchor="middle">{t}</text>' for x, y, s, t in
        [(236, 345, 34, "12-19V"), (541, 345, 34, "RIGHT"), (962, 345, 34, "LEFT"), (219, 612, 34, "DC"), (435, 606, 44, "−"), (646, 606, 44, "+"), (856, 606, 44, "−"), (1067, 606, 44, "+")]), (0, 180, 1280, 780))

picture("under", "320 30 640 900", "", (320, 30, 960, 930))

# The fit test, drawn from the sizes in fit_test.part.txt. Y points up in the part.
S, W = 6, []
X, Y = lambda x: (x + 37) * S + 250, lambda y: (68 - y) * S + 20
W.append(f'<path fill-rule="evenodd" fill="#3a3f45" d="M{X(-37)} {Y(68)}H{X(37)}V{Y(-32)}H{X(-37)}ZM{X(-22)} {Y(32)}V{Y(-8)}H{X(22)}V{Y(32)}Z"/>')
for x, y, d in [(-29, -22.5, 2.8), (29, -22.5, 2.8), (-29, .5, 2.8), (29, .5, 2.8), (-29, 26.5, 2.8), (29, 26.5, 2.8), (-26, 57, 7.4), (0, 57, 8.2), (22, 57, 12.2), (22, 41, 12.2)]:
    W.append(f'<circle cx="{X(x)}" cy="{Y(y)}" r="{d / 2 * S}" fill="#fff"/>')
W.append(f'<rect x="{X(-14.65)}" y="{Y(58.2)}" width="{5.3 * S}" height="{2.4 * S}" fill="#fff"/>')
for x, d in [(-26, 2.1), (-8, 2.7)]:
    W.append(f'<circle cx="{X(x)}" cy="{Y(41)}" r="{4.5 * S}" fill="#6b727a"/><circle cx="{X(x)}" cy="{Y(41)}" r="{d / 2 * S}" fill="#fff"/>')
W += [label(215, 60, "Volume control", "7.4 mm", X(-26), Y(57), "left"), label(215, 175, "M2.5 screw post", "", X(-26), Y(41), "left"),
      label(215, 235, "M3 screw post", "", X(-8), Y(41), "left"), label(215, 290, "Amp, back holes", "", X(-29), Y(26.5), "left"),
      label(215, 440, "Pi, back holes", "", X(-29), Y(.5), "left"), label(215, 575, "Pi and amp, front holes", "", X(-29), Y(-22.5), "left"),
      label(730, 35, "Power light slot", "5.3 x 2.4 mm", X(-12), Y(57), "right"), label(730, 115, "Speaker post", "8.2 mm", X(0), Y(57), "right"),
      label(730, 195, "ON button", "12.2 mm", X(22), Y(57), "right"), label(730, 275, "Power socket", "12.2 mm", X(22), Y(41), "right")]
(out / "fit-test.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="-50 0 990 640">{"".join(W)}</svg>')
