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
# The path from each control, along the ribbon and through the amplifier, to the Pi. Ribbon wire 10 is at the top to keep the lines apart.
W, H, PITCH, TOP, LX, RX = 1365, 918, 37.5, 144, 985, 1029
WIRE = {10:("Ground","return path for everything","gnd",9),9:("Spare","for a small display later","opt",3),8:("Ground","return path for everything","gnd",9),7:("ON button","press to start the Pi","power",5),6:("Power light","lit while the amp has power","supply",1),
5:("Not used","5 V","free",2),4:("Knob","press in","knob",22),3:("Knob","turn right","knob",18),2:("Not used","the amp's own mute signal","free",15),1:("Knob","turn left","knob",16)}
SHORT = {"knob left":"knob, turn left","knob right":"knob, turn right","knob press":"knob, press in","amp control, display":"amp control, spare","infrared option":"spare, for a remote","from the amp":"from the amp"}
def rr(x, y, w, h, fill, stroke="none", r=7, extra=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" {extra}/>'
py = lambda n: TOP + (n - 1) // 2 * PITCH
wy = lambda n: 170 + (10 - n) * 72
b = [t(20, 42, "Which Pi pin does each control use?", 28, 700), t(20, 70, "Follow a colour from left to right. The ribbon plugs into the amplifier, and the amplifier passes each wire on to the Pi.", 15, c="#59626c")]
for x, a, s1, s2 in ((20, "start", "1. Control board", "what you touch or see"), (345, "middle", "2. Ribbon wire", "same number at both ends"), (512, "middle", "3. Amplifier", "header P6, same number"), (1007, "middle", "4. Raspberry Pi", "40-pin header, seen from above")):
    b += [t(x, 98, s1, 15, 700, a=a), t(x, 116, s2, 12, c="#59626c", a=a)] if x < 1000 else [t(x, 90, s1, 15, 700, a=a), t(x, 107, s2, 12, c="#59626c", a=a)]
b += [rr(470, 134, 84, 720, "#2b3037", r=10), rr(LX - 22, TOP - 20, RX - LX + 44, 20 * PITCH + 1, "#2b3037", r=8)]
lines, marks = [], []
for n, (who, what, k, target) in WIRE.items():
    y, c, idle = wy(n), C[k], k == "free"; dash = 'stroke-dasharray="3 7"' if idle else ""; w = 3 if idle else 5
    c = "#9aa2ab" if idle else c
    marks += [rr(20, y - 24, 215, 48, "#f4f6f8" if idle or k == "opt" else "#fff", c, extra='stroke-width="2"'), rr(20, y - 24, 9, 48, c, r=4), t(40, y - 3, who, 15, 700, "#59626c" if idle else "#1d2126"), t(40, y + 15, what, 12, c="#59626c")]
    ty = py(target); even = target % 2 == 0
    ey = ty + PITCH / 2 if even else ty; ex = LX + 9 if even else 772
    if n == 10: ey = ty - 4
    if n == 8: ey = ty + 4
    d = f"M235 {y}H568C668 {y} 668 {ey} 768 {ey}H{ex}" + (f"Q{RX - 14} {ey} {RX} {ty}" if even else "")
    lines += [f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w + 5}"/>' if not even else f'<path d="M235 {y}H568C668 {y} 668 {ey} 768 {ey}" fill="none" stroke="#fff" stroke-width="{w + 5}"/>', f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {dash}/>']
    for cx in (345, 512): marks += [f'<circle cx="{cx}" cy="{y}" r="17" fill="{c}" stroke="#fff" stroke-width="2"/>', t(cx, y + 5, str(n), 14, 700, "#fff", "middle")]
labels = []
for n, (name, use, k) in PI.items():
    y, odd = py(n), n % 2; used = n in (1, 3, 5, 9, 16, 18, 22); c = C[k]
    fill = {"free": "#f4f6f8", "gnd": "#e6e8eb"}.get(k, "#f7f0dd" if k == "amp" else "#fff"); edge = c if used else "none"
    use = SHORT.get(use, use) or "all grounds are joined" if n == 9 else SHORT.get(use, use)
    if n == 1: use = "power light"
    if n == 5: use = "ON button, amp control"
    x = 772 if odd else RX + 30
    labels += [rr(x, y - 13, 183, 26, fill, edge, 6, 'stroke-width="2"'), t(x + 8, y + 4.5, name.split(' S')[0], 11.5, 700, "#1d2126" if k != "free" else "#7a828b"), t(x + 176, y + 4.5, use, 10.5, 600 if used else 400, c if used and k != "gnd" else "#59626c", "end")]
    dot = c if k != "free" else "#8d959e"
    if k == "gnd": dot = "#000"
    labels += [f'<circle cx="{LX if odd else RX}" cy="{y}" r="13" fill="{dot}" stroke="#fff" stroke-width="1.5"/>', t(LX if odd else RX, y + 4, str(n), 11, 700, "#fff", "middle")]
# lines to the even pins run between the odd labels, so draw every line first and the labels on top
b += lines + labels + marks
b += [t(1262, TOP + 4, "Pin 1 end, by", 12, 600, "#59626c"), t(1262, TOP + 20, "the SD card", 12, 600, "#59626c")]
for i, (c, s) in enumerate((("#f7f0dd", "Used by the amplifier itself"), ("#f4f6f8", "Free"), ("#e6e8eb", "Ground"))): b += [rr(20 + i * 225, 884, 22, 16, c, "#c3c8ce", 4), t(50 + i * 225, 897, s, 12.5)]
b += [t(1345, 897, "The circles hold pin positions. GPIO numbers are different, and the software uses those.", 12.5, c="#59626c", a="end")]
(OUT / "ribbon-map.svg").write_text(svg(W, H, b))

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
b += box(300, 30, 190, 322, "DigiAMP+", ["sound in from the Pi", "sound chip and amplifier", "makes 5 V for the Pi", "", "P6: 10-pin header"]) + box(590, 260, 190, 92, "Pi Zero W", ["plugs in under the amp", "music player runs here"]) + box(590, 30, 190, 176, "Control board", ["volume knob", "power light", "ON button plug", "", "display option", "infrared option"], "#eef7f1", "#178a4c")
b += link(200, 76, 300, 76, C["supply"], "power", 250, 66) + link(300, 306, 200, 306, "#444c55", "speakers", 250, 296) + link(490, 76, 590, 76, "#c2571a", "ribbon", 540, 66) + link(490, 306, 590, 306, C["amp"], "40 pins", 540, 296)
(OUT / "system.svg").write_text(svg(800, 372, b))
