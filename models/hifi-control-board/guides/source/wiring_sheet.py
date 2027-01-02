#!/usr/bin/env python3
"""Draws the one-page wiring sheet, photos/wiring-sheet.png. Run after a wiring or label change."""
import base64, pathlib, cairosvg
HERE = pathlib.Path(__file__).parent; IMG = HERE / "img"; W, H = 1500, 1322
o = [f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" font-family="DejaVu Sans"><rect width="{W}" height="{H}" fill="#fff"/>']
def t(x, y, s, z=20, w="normal", c="#222", a="start"): o.append(f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}">{s}</text>')
def im(f, x, y, w): o.append(f'<image x="{x}" y="{y}" width="{w}" height="{w * 30 / 72}" xlink:href="data:image/png;base64,{base64.b64encode((IMG / f).read_bytes()).decode()}"/>')
t(40, 52, "Hifi control board v4.1: wiring", 32, "bold")
t(40, 84, "One 10-way ribbon joins the amp header P6 to the board. Nothing connects to the Pi itself.", 19, c="#555")
t(40, 138, "Amp header P6, seen from above", 20, "bold"); t(40, 164, "Pi 40-pin row at the bottom, amp chip at the top", 16, c="#555")
COL = {1: "#1f6fd1", 3: "#178a4c", 4: "#c2571a", 6: "#c62828", 7: "#7b3fb5", 8: "#333", 10: "#333"}
o.append('<rect x="90" y="190" width="380" height="160" rx="6" fill="#eee" stroke="#555"/>')
for i in range(5):
    for r in (0, 1):
        n = 2 * i + 1 + r; x, y = 432 - 76 * i, 232 + 76 * r
        o.append(f'<circle cx="{x}" cy="{y}" r="25" fill="{COL.get(n, "#bbb")}"/>'); t(x, y + 8, n, 22, "bold", "#fff", "middle")
t(480, 240, "Pin 1", 17, "bold"); t(480, 262, "nearest the chip,", 15); t(480, 282, "at the end marked P6", 15)
t(40, 386, "Grey pins are not used: 2 is the amp's mute, 5 is 5 V, 9 is spare for a display.", 16, c="#555")
t(720, 138, "What each wire does", 20, "bold")
for i, (n, s, d) in enumerate([(1, "GPIO23", "Volume knob, pin A"), (3, "GPIO24", "Volume knob, pin B"), (4, "GPIO25", "Knob press (other side to ground)"), (6, "3.3 V", "330 ohm resistor, then light (long leg, +)"), (7, "GPIO3", "ON button (other side to ground)"), ("8, 10", "Ground", "Knob, light (short leg, -), button")]):
    y = 178 + i * 36; o.append(f'<rect x="720" y="{y - 22}" width="62" height="29" rx="5" fill="{COL.get(n, "#333")}"/>'); t(751, y, n, 18, "bold", "#fff", "middle"); t(800, y, s, 18, "bold"); t(905, y, d, 18)
t(40, 440, "Front: knob, light and resistor fit on this side", 20, "bold"); im("board-front.png", 40, 456, 690)
t(770, 440, "Rear: ribbon connector and ON button plug fit on this side", 20, "bold"); im("board-rear.png", 770, 456, 690)
t(40, 796, "Before power goes on", 22, "bold")
for i, l in enumerate(["1. Trial fit: print the 72 mm fit plate. The volume control snaps in by its side tabs, so don't straighten them. The light drops in.",
    "2. Solder the resistor, ribbon connector and right-angle 2-pin plug. Put the volume control and light in, but don't solder them yet.",
    "3. Screw the board to the front panel. Put the washer and nut on the front of the panel and tighten the nut.",
    "4. Now solder the volume control and light, 3 seconds a pin at most. The light's short leg goes in the square hole marked -.",
    "5. Power off, ribbon on: use a multimeter to check P6 pin 1 reaches the knob's pin A, and P6 pin 6 reaches the resistor.",
    "6. Check there is no beep between 3.3 V (pin 6) and ground (pin 8), and none between 5 V (pin 5) and ground.",
    "7. The ribbon plug must cover all ten P6 pins. One row out can short the 3.3 V or 5 V supply to ground.",
    "8. Switch off at the wall before fitting or removing the ribbon. Connect the speakers before power."]): t(40, 832 + i * 32, l, 18)
t(40, 1122, "How the controls behave", 22, "bold")
for i, l in enumerate(["Knob: turn for volume, press to mute, hold for 3 seconds to shut the Pi down. This needs the software set up.",
    "Light: on whenever the amp has power, even after a shutdown. If it is lit, you haven't switched off at the wall.",
    "ON button: starts the Pi after a shutdown. It must spring back. Holding it while music plays only delays volume changes.",
    "To finish: hold the knob for 3 seconds, wait 30 seconds, then switch off at the wall.",
    "Status: checked in software only. Nothing here has been built or powered. Header pinout: IQaudIO User Guide v20, page 34."]): t(40, 1158 + i * 32, l, 18, c="#a33" if l.startswith("Status") else "#222")
o.append("</svg>")
cairosvg.svg2png(bytestring="\n".join(o).encode(), write_to=str(HERE.parent.parent / "photos/wiring-sheet.png"), output_width=2250)
