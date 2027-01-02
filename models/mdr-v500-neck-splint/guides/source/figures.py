#!/usr/bin/env python3
"""Draws the pictures in this guide from the STEP and 3MF exports. Run from anywhere. Needs: pip install bpy cascadio trimesh pillow"""
import importlib.util, pathlib, sys, tempfile
import trimesh
ROOT = pathlib.Path(__file__).resolve().parents[4]; N = "mdr-v500-neck-splint"
spec = importlib.util.spec_from_file_location("s", ROOT / "tools/summary-diagrams.py"); sys.argv = ["", N]; s = importlib.util.module_from_spec(spec); spec.loader.exec_module(s)
from PIL import Image
IMG = pathlib.Path(__file__).parent / "img"
def save(i, name):
    i = i.crop(i.getchannel("A").getbbox()); bg = Image.new("RGBA", i.size, "white"); Image.alpha_composite(bg, i).convert("RGB").quantize(256).save(IMG / name, optimize=True)
L = s.SPLINT_LOOK
save(s.step(N, L, (28, 14))[0], "hero.png")
save(s.step(N, L, (50, 20), s.SPLINT_APART, hide=("Your earcup", "Your old folding"))[0], "apart.png")
save(s.step(N, L, (165, 12), hide=("Your earcup",))[0], "back.png")
def plate(file, out):
    """The parts as they lie on the bed, seen from above and one side."""
    import bpy, numpy as np
    q = trimesh.load(ROOT / f"models/{N}/export/{file}"); sc = trimesh.Scene()
    for k, n in enumerate(q.graph.nodes_geometry):
        T, g = q.graph[n]; m = q.geometry[g].copy(); m.apply_transform(T); m.apply_scale(.001); sc.add_geometry(m, node_name=f"P{k}")
    r = importlib.util.spec_from_file_location("r", ROOT / "tools/render-step.py"); rr = importlib.util.module_from_spec(r); r.loader.exec_module(rr)
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t) / "p.glb"; sc.export(p); o = pathlib.Path(t) / "o.png"
        rr.render(str(p), o, {"P": "#e07b2a"}, (20, 42), size=(1400, 620)); save(Image.open(o).convert("RGBA").copy(), out)
plate(f"{N}-fit-gauge.3mf", "plate-gauge.png"); plate(f"{N}.3mf", "plate-splint.png")


def section(angle, out):
    """A slice through the arch, seen end on. angle is measured from the top of the arch."""
    import numpy as np
    a = np.radians(angle); along = np.array([np.sin(a), 0, np.cos(a)]); normal = np.array([np.cos(a), 0, -np.sin(a)])
    q = trimesh.load(ROOT / f"models/{N}/export/{N}.step"); k = 26; o = []
    X = lambda y: 480 + y * k
    Y = lambda r: 60 + (40 - r) * k
    for n in q.graph.nodes_geometry:
        if not n.startswith(("Neck", "Arch", "Your old arch")): continue
        T, g = q.graph[n]; m = q.geometry[g].copy(); m.apply_transform(T); m.apply_scale(1000); c = m.section(plane_origin=[0, 0, 0], plane_normal=normal)
        if c is None: continue
        d = "".join("M" + "L".join(f"{X(p[1]):.1f} {Y(p @ along):.1f}" for p in e) + "Z" for e in c.discrete if (e @ along).mean() > 0)
        if d: o.append(f'<path d="{d}" fill="{next(v for kk, v in L.items() if n.startswith(kk))}" fill-rule="evenodd" stroke="#1d2126" stroke-width="1.2"/>')
    t = lambda x, y, a, b, px, py, end="start": (f'<path d="M{x + (-8 if end == "start" else 8)} {y - 5}L{px} {py}" stroke="#c9482a" stroke-width="1.6"/><circle cx="{px}" cy="{py}" r="4" fill="#c9482a"/>'
        f'<text x="{x}" y="{y}" text-anchor="{end}" font-weight="600">{a}</text><text x="{x}" y="{y + 19}" text-anchor="{end}" fill="#59626c" font-size="14">{b}</text>')
    o += [t(200, 120, "Front half", "4.7 mm plate", X(-7), Y(33), "end"), t(200, 330, "Ledge", "holds the thin front edge", X(-4.5), Y(28.6), "end"), t(660, 210, "Strap", "1.1 mm plate", X(4.9), Y(33.5)), t(660, 290, "Ridge", "1.3 mm, in the 2 mm track", X(3.3), Y(31.35)),
          t(660, 385, "Wire track", "stays uncovered", X(3.2), Y(28.4)), t(200, 230, "Old arch", "a wedge, thicker at the back", X(0), Y(29.5), "end")]
    (IMG / out).write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 440" font-family="Inter, Helvetica, Arial, sans-serif" font-size="17" fill="#1d2126">{"".join(o)}<text x="{X(-9)}" y="432" font-size="14" fill="#59626c" text-anchor="middle">outside</text><text x="{X(6)}" y="432" font-size="14" fill="#59626c">head side</text></svg>')
section(40, "section.svg")
