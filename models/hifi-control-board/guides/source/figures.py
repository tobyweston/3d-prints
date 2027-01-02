#!/usr/bin/env python3
"""Draws the pin maps and the system diagram as SVG in img/. Run after a wiring change."""
import html, pathlib
OUT = pathlib.Path(__file__).parent / "img"
C = dict(knob="#1f6fd1", light="#178a4c", power="#7b3fb5", supply="#c62828", gnd="#333", amp="#8a6d1f", opt="#0d8a8a", free="#c3c8ce")
def svg(w, h, body): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Inter, Helvetica, Arial, sans-serif"><rect width="{w}" height="{h}" fill="#fff"/>{"".join(body)}</svg>'
def t(x, y, s, z=13, w=400, c="#1d2126", a="start"): return f'<text x="{x}" y="{y}" font-size="{z}" font-weight="{w}" fill="{c}" text-anchor="{a}">{html.escape(s)}</text>'
def pin(x, y, n, k, r=12): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C[k]}"/>' + t(x, y + 4, str(n), 11, 700, "#fff" if k != "free" else "#555", "middle")

# Raspberry Pi 40-pin header. number: (name, use, colour)
PI = {1:("3V3","amp","supply"),2:("5V","from the amp","supply"),3:("GPIO2 SDA","amp control, display","amp"),4:("5V","from the amp","supply"),5:("GPIO3 SCL","amp control, ON button","power"),6:("Ground","","gnd"),
7:("GPIO4","free","free"),8:("GPIO14","free","free"),9:("Ground","","gnd"),10:("GPIO15","free","free"),11:("GPIO17","infrared option","opt"),12:("GPIO18","amp sound","amp"),13:("GPIO27","free","free"),14:("Ground","","gnd"),
15:("GPIO22","amp mute","amp"),16:("GPIO23","knob left","knob"),17:("3V3","","supply"),18:("GPIO24","knob right","knob"),19:("GPIO10","free","free"),20:("Ground","","gnd"),21:("GPIO9","free","free"),22:("GPIO25","knob press","knob"),
23:("GPIO11","free","free"),24:("GPIO8","free","free"),25:("Ground","","gnd"),26:("GPIO7","free","free"),27:("ID_SD","amp identity chip","amp"),28:("ID_SC","amp identity chip","amp"),29:("GPIO5","free","free"),30:("Ground","","gnd"),
31:("GPIO6","free","free"),32:("GPIO12","free","free"),33:("GPIO13","free","free"),34:("Ground","","gnd"),35:("GPIO19","amp sound","amp"),36:("GPIO16","free","free"),37:("GPIO26","free","free"),38:("GPIO20","amp sound","amp"),39:("Ground","","gnd"),40:("GPIO21","amp sound","amp")}
b = ['<rect x="292" y="10" width="76" height="590" rx="8" fill="#eceff2"/>']
for n, (name, use, k) in PI.items():
    row, odd = (n - 1) // 2, n % 2; x, y = (312 if odd else 348), 26 + row * 29.4
    hot = n in (5, 16, 18, 22)
    b.append(pin(x, y, n, k))
    if odd: b += [t(280, y + 4, name, 12.5, 700 if hot else 500, a="end"), t(190, y + 4, use, 12.5, 700 if hot else 400, C[k] if k not in ("free", "gnd") else "#6a727b", "end")]
    else: b += [t(380, y + 4, name, 12.5, 700 if hot else 500), t(470, y + 4, use, 12.5, 700 if hot else 400, C[k] if k not in ("free", "gnd") else "#6a727b")]
(OUT / "pi-header.svg").write_text(svg(660, 612, b))

# Amp header P6, seen from above with the Pi header nearest you
P6 = {1:("GPIO23","knob left","knob"),2:("GPIO22","mute, not used","free"),3:("GPIO24","knob right","knob"),4:("GPIO25","knob press","knob"),5:("5V","not used","free"),6:("3V3","power light","supply"),7:("GPIO3 SCL","ON button","power"),8:("Ground","","gnd"),9:("GPIO2 SDA","display option","opt"),10:("Ground","","gnd")}
b = ['<rect x="30" y="72" width="600" height="104" rx="8" fill="#eceff2"/>', t(330, 18, "towards the amplifier chip", 12, 400, "#59626c", "middle"), t(330, 240, "towards the 40-pin row at the board's edge", 12, 400, "#59626c", "middle")]
for n, (name, use, k) in P6.items():
    col, odd = (n - 1) // 2, n % 2; x, y = 570 - col * 120, (100 if odd else 148)
    b.append(pin(x, y, n, k, 16)); ty = 46 if odd else 198
    b += [t(x, ty, name, 13, 700, a="middle"), t(x, ty + 16, use, 11.5, 400, "#59626c", "middle")]
b.append(t(640, 105, "Pin 1", 13, 700)); b.append(t(640, 122, "end marked P6", 11.5, 400, "#59626c"))
(OUT / "p6-header.svg").write_text(svg(740, 250, b))

# Whole system
def box(x, y, w, h, title, lines, fill="#f4f6f8", edge="#8a939c"):
    return [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{edge}" stroke-width="1.5"/>', t(x + 14, y + 26, title, 15, 700)] + [t(x + 14, y + 47 + i * 18, l, 12, 400, "#444c55") for i, l in enumerate(lines)]
def link(x1, y1, x2, y2, c, label, lx, ly, a="middle"): return [f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="4"/>', t(lx, ly, label, 12, 600, c, a)]
b = box(20, 30, 180, 92, "Power supply", ["12 to 19 V DC", "plugs into the amp only"]) + box(20, 260, 180, 92, "Speakers", ["left and right", "connect before power"])
b += box(300, 30, 190, 322, "DigiAMP+", ["sound in from the Pi", "sound chip and amplifier", "makes 5 V for the Pi", "", "P6: 10-pin header"]) + box(590, 260, 190, 92, "Pi Zero W", ["plugs in under the amp", "music player runs here"]) + box(590, 30, 190, 176, "Control board v3", ["volume knob", "power light", "ON button plug", "", "display option", "infrared option"], "#eef7f1", "#178a4c")
b += link(200, 76, 300, 76, C["supply"], "power", 250, 66) + link(300, 306, 200, 306, "#444c55", "speakers", 250, 296) + link(490, 76, 590, 76, "#c2571a", "ribbon", 540, 66) + link(490, 306, 590, 306, C["amp"], "40 pins", 540, 296)
(OUT / "system.svg").write_text(svg(800, 372, b))
