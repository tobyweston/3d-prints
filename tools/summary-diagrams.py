#!/usr/bin/env python3
"""Draws models/<name>/photos/summary.png, the picture of each model on the front page.

Usage: python3 tools/summary-diagrams.py [name ...]. With no name it draws them all.
Needs: pip install bpy cascadio trimesh cairosvg pillow
"""
import importlib.util, io, pathlib, sys, tempfile
from PIL import Image, ImageChops, ImageDraw, ImageFont
ROOT = pathlib.Path(__file__).resolve().parent.parent
MODELS = ROOT / "models"
W, H, STRIP = 1600, 860, 92
INK, GREY, RED = "#1d2126", "#59626c", "#c9482a"


def font(size, bold=False):
    for f in (f"/usr/share/fonts/opentype/inter/Inter-{'SemiBold' if bold else 'Regular'}.otf", f"DejaVuSans{'-Bold' if bold else ''}.ttf"):
        try: return ImageFont.truetype(f, size)
        except OSError: pass
    return ImageFont.load_default(size)


def step(name, *args, **kw):
    spec = importlib.util.spec_from_file_location("render_step", ROOT / "tools/render-step.py"); r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
    with tempfile.TemporaryDirectory() as t:
        out = pathlib.Path(t) / "r.png"; marks = r.render(str(MODELS / name / f"export/{name}.step"), out, *args, **kw)
        return Image.open(out).convert("RGBA").copy(), marks


def picture(path, crop=None):
    p = MODELS / path
    if p.suffix == ".svg":
        import cairosvg
        i = Image.open(io.BytesIO(cairosvg.svg2png(url=str(p), output_width=2000)))
    else: i = Image.open(p)
    i = i.convert("RGBA"); i = Image.alpha_composite(Image.new("RGBA", i.size, "white"), i)
    pale = Image.eval(ImageChops.darker(ImageChops.darker(*i.split()[:2]), i.split()[2]), lambda v: 255 if v > 245 else 0); i.paste("white", mask=pale)   # drop off-white backgrounds
    if crop: i = i.crop([round(v * (i.width, i.height)[k % 2]) for k, v in enumerate(crop)])
    return i, {}


def card(name, panels, facts):
    """panels: [(image, marks, box, labels)], box in card pixels, labels: [(mark or (x, y) from 0 to 1, text, note, x, y, side)]"""
    S = Image.new("RGB", (W, H), "white"); D = ImageDraw.Draw(S)
    for (img, marks), box, labels in panels:
        i = img.copy(); k = min((box[2] - box[0]) / i.width, (box[3] - box[1]) / i.height); i = i.resize((round(i.width * k), round(i.height * k)), Image.LANCZOS)
        ox, oy = box[0] + (box[2] - box[0] - i.width) // 2, box[1] + (box[3] - box[1] - i.height) // 2; S.paste(i, (ox, oy), i)
        for at, text, note, x, y, side in labels:
            u, v = marks[at] if isinstance(at, str) else at; px, py = ox + u * i.width, oy + v * i.height
            w = max(D.textlength(text, font(23, True)), D.textlength(note, font(18)))
            ex = x + w + 8 if side == "l" else x - 8
            D.line([ex, y + 15, px, py], fill=RED, width=2); D.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED)
            tx = lambda s, f: x + (w - D.textlength(s, f) if side == "l" else 0)
            D.text((tx(text, font(23, True)), y), text, INK, font(23, True)); D.text((tx(note, font(18)), y + 29), note, GREY, font(18))
    D.rectangle([0, H - STRIP, W, H], fill="#20262d"); col = W / len(facts)
    for n, (a, b) in enumerate(facts):
        D.text((col * n + 36, H - STRIP + 17), a, "white", font(24, True)); D.text((col * n + 36, H - STRIP + 51), b, "#cdd5dd", font(18))
    (MODELS / name / "photos").mkdir(exist_ok=True); S.quantize(256, dither=Image.Dither.FLOYDSTEINBERG).save(MODELS / name / "photos/summary.png", optimize=True); print(name)


def cyd_desk_stand(n):
    look = {"Curved": "#34363b", "Slim": "#34363b", "CYD": "#d9b21f", "USB-C": "#e07b2a", "Socket cover": "#6d747d", "M3": "#c8ccd0", "Rubber": "#55585e"}
    screen = ("CYD", "#2d6aa8", lambda m: [i for i, (f, c) in enumerate(zip(m.face_normals, m.triangles_center)) if f @ (0, -.79, .62) > .99 and (c - m.bounds.mean(0)) @ (0, -.79, .62) > 2])
    whole = step(n, look, (30, 25), recolour=screen)
    back = step(n, look, (205, 28), recolour=screen, marks={"socket": ("USB-C", (0, 8, 2))})
    apart = step(n, look, (30, 14), {"Slim": (0, -95, 60), "CYD": (0, -48, 30), "USB-C": (0, 0, -28), "Socket cover": (0, 0, -46)}, recolour=screen, hide=("M3",),
                 marks={"front": ("Slim", (-38, 0, 24)), "board": ("CYD", (40, 0, 0)), "stand": ("Curved", (40, 25, -25)), "socket": ("USB-C", (3, 0, 0)), "cover": ("Socket cover", (8, 0, 0))})
    card(n, [(whole, (20, 20, 560, 400), []), (back, (20, 390, 560, 760), [("socket", "USB-C socket", "in the curved back", 560, 700, "r")]),
             (apart, (790, 30, 1410, 750), [("front", "Front", "hammered band", 660, 90, "l"), ("board", "Touchscreen", "ESP32, bought", 1420, 250, "r"), ("stand", "Stand", "holds the socket", 1420, 420, "r"), ("socket", "Socket board", "Adafruit 4090, bought", 1370, 560, "r"), ("cover", "Cover", "two screws, underneath", 1370, 680, "r")])],
         [("100 x 79 x 60 mm", "leans back 38 degrees"), ("69 g of black PETG", "three parts, no supports expected"), ("USB-C at the back", "two soldered wires to the board")])


def mini_hifi_case(n):
    look = {"Base": "#8b8f94", "Cover": "#8b8f94", "Front": "#2e3035", "Back": "#2e3035", "Digi": "#3a3d44", "Raspberry": "#3c8a56", "Control": "#2f7d4f", "Volume": "#2a2b2e", "Power light": "#58d68d", "Power button": "#c4c8cc", "4 mm": "#b8862f", "DC": "#3a3c40", "Stick": "#4a4c50", "M2.5": "#c9a548"}
    whole = step(n, look, (-32, 25))
    apart = step(n, look, (-32, 25), {"Cover": (0, 0, 85), "Front": (0, -60, 0), "Volume": (0, -95, 0), "Power": (0, -80, 0), "Control": (0, -38, 0), "Back": (0, 45, 0), "4 mm": (0, 65, 0), "DC": (0, 65, 0), "Digi": (0, 0, 22)},
                 marks={"cover": ("Cover", (40, 0, 20)), "amp": ("Digi", (22, -8, -6)), "pi": ("Raspberry", (-20, 0, 0)), "board": ("Control", (30, 0, 10)), "knob": ("Volume", (0, 0, 0)), "back": ("Back", (-40, 0, 10)), "panel": ("Front", (8, 0, -12)), "base": ("Base", (-45, 10, 0))})
    card(n, [(whole, (20, 60, 640, 740), []), (apart, (760, 30, 1460, 750), [("cover", "Cover", "air slots over the amp", 1395, 110, "r"), ("amp", "DigiAMP+", "Raspberry Pi under it", 1400, 290, "r"), ("board", "Control board", "knob, light, button", 1430, 440, "r"), ("knob", "Volume knob", "press to mute", 1450, 700, "r"), ("back", "Back panel", "power and speakers", 640, 210, "l"), ("panel", "Front panel", "slides into slots", 800, 690, "l"), ("base", "Base", "screws to the cover", 660, 560, "l")])],
         [("104 x 116 x 46 mm", "plus 5 mm feet"), ("132 g of PETG", "grey case, black panels"), ("Fits a Pi Zero W", "and a 2015 DigiAMP+")])


def hifi_control_board(n):
    card(n, [(picture(f"{n}/guides/source/img/pulled-apart.png"), (10, 20, 1590, 756), [])],
         [("72 x 30 mm board", "two layers, 1.6 mm"), ("Knob, light, ON button", "on one 10-way ribbon"), ("Print a fit plate first", "4 g of PLA")])


def hifi_speaker_enclosure(n):
    card(n, [(picture(f"{n}/guides/source/img/hero.png"), (30, 40, 500, 740), []), (picture(f"{n}/guides/source/img/new-box.svg"), (520, 40, 1590, 740), [])],
         [("164 x 234 x 210 mm", "each, about 4.7 litres"), ("Birch plywood", "12 mm walls, 18 mm front"), ("216 g of black PETG", "ports and plugs for the pair")])


def kawaii_penguin_lamp(n):
    g = f"{n}/guides/source/img/"
    card(n, [(picture(g + "hero.jpg"), (30, 40, 640, 740), []), (picture(g + "section.jpg"), (800, 60, 1480, 740), [((.405, .07), "Coat", "navy", 690, 110, "l"), ((.302, .45), "Body", "white, glows", 670, 370, "l"), ((.5, .87), "LED puck", "bought", 1000, 690, "l"), ((.88, .86), "Ice pebble", "white", 1470, 560, "r")])],
         [("494 g of PETG", "white, navy, orange and black"), ("Five print plates", "one file for each"), ("Lit by an LED puck", "under the ice")])


SPLINT_LOOK = {"Your old": "#4a4d53", "Your earcup": "#73777f", "Neck splint": "#e07b2a", "Arch strap": "#2f9488", "Pan": "#b9bec4", "M2": "#b9bec4", "Hex": "#b9bec4"}   # Neck splint is the front, Neck splint_1 the neck clamp
SPLINT_APART = {"Neck splint": (0, -45, 0), "Neck splint_1": (0, 40, 0), "Arch strap": (0, 32, 0), "M2": (0, 52, 0), "Pan": (0, -62, 0), "Hex nut": (0, 56, 0), "Hex nut_1": (0, 56, 0), "Hex nut_2": (0, 56, 0), "Hex nut_3": (0, 56, 0), "Hex nut_4": (0, -54, 0), "Hex nut_5": (0, -54, 0), "Hex nut_6": (0, -54, 0), "Hex nut_7": (0, -54, 0), "Hex nut_8": (0, -54, 0), "Hex nut_9": (0, -54, 0)}


def mdr_v500_neck_splint(n):
    whole = step(n, SPLINT_LOOK, (28, 14))
    apart = step(n, SPLINT_LOOK, (50, 20), SPLINT_APART, hide=("Your earcup", "Your old folding"),
                 marks={"arch": ("Your old arch", (26, 0, 4)), "clamp": ("Neck splint_1", (4, 5, 4)), "barrel": ("Your old swivel", (0, 0, 14))})
    card(n, [(whole, (20, 30, 600, 750), []), (apart, (800, 40, 1420, 750), [((.08, .65), "Front half", "orange, outside", 640, 600, "l"), ("barrel", "Old barrel", "and broken neck", 760, 80, "l"), ("arch", "Old arch", "not drilled", 1060, 700, "r"), ("clamp", "Neck clamp", "orange, head side", 1400, 90, "r"), ((.806, .527), "Two straps", "ridge sits in the track", 1400, 500, "r")])],
         [("For a Sony MDR-V500", "broken neck above the earcup"), ("21 g of black PETG", "four parts, ten screws, epoxy"), ("Print the fit gauge first", "7 g, no supports")])


ALL = {f.__name__.replace("_", "-"): f for f in (cyd_desk_stand, hifi_control_board, hifi_speaker_enclosure, kawaii_penguin_lamp, mdr_v500_neck_splint, mini_hifi_case)}
if __name__ == "__main__":
    for name in sys.argv[1:] or ALL: ALL[name](name)
