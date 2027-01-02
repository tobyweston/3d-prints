#!/usr/bin/env python3
"""Renders a model's STEP export for its summary diagram, whole and pulled apart.

Used by tools/summary-diagrams.py. Needs: pip install bpy cascadio trimesh
"""
import math
import bpy, numpy as np, trimesh
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector


def material(hex_colour, rough=.55, glow=0):
    m = bpy.data.materials.new(hex_colour); m.use_nodes = True
    s = m.node_tree.nodes["Principled BSDF"]
    rgb = [int(hex_colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in rgb] + [1]
    s.inputs["Base Color"].default_value = c; s.inputs["Roughness"].default_value = rough
    if glow: s.inputs["Emission Color"].default_value = c; s.inputs["Emission Strength"].default_value = glow
    return m


def render(step, out, look, view, shift=None, size=(1000, 900), zoom=1.0, hide=(), marks=None, recolour=None, samples=48):
    """look: {name start: colour}. view: (turn, tilt) in degrees, 0 turn is straight on. shift: {name start: (x, y, z) mm}.
    marks: {label: (name start, (x, y, z) offset from the part's middle in mm)}. Returns the marks' places in the picture, 0 to 1."""
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
    scene = trimesh.load(step); pts, mids = [], {}
    pick = lambda d, n, e=None: next((v for k, v in sorted((d or {}).items(), key=lambda i: -len(i[0])) if n.startswith(k)), e)
    for node in scene.graph.nodes_geometry:
        if node.startswith(tuple(hide)) if hide else False: continue
        T, g = scene.graph[node]; m = scene.geometry[g].copy(); m.apply_transform(T); m.apply_scale(1000)
        m.apply_translation(pick(shift, node, (0, 0, 0)))
        mesh = bpy.data.meshes.new(node); mesh.from_pydata(m.vertices.tolist(), [], m.faces.tolist()); mesh.update()
        o = bpy.data.objects.new(node, mesh); sc.collection.objects.link(o)
        mesh.materials.append(material(pick(look, node, "#999999")))
        if recolour and node.startswith(recolour[0]):
            mesh.materials.append(material(recolour[1], .2, .25))
            for i in recolour[2](m): mesh.polygons[int(i)].material_index = 1
        b = o.modifiers.new("edge", "BEVEL"); b.width = .25; b.segments = 2; b.limit_method = "ANGLE"
        pts.append(m.vertices); mids[node] = m.bounds.mean(0)
    P = np.vstack(pts); mid = P.mean(0) * 0 + (P.min(0) + P.max(0)) / 2
    az, el = map(math.radians, view); d = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
    cam.data.type = "ORTHO"; cam.data.clip_end = 5000; cam.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    R = np.array(cam.rotation_euler.to_matrix()); q = (P - mid) @ R; lo, hi = q.min(0), q.max(0); w, h = hi[0] - lo[0], hi[1] - lo[1]
    c = mid + R @ np.array([(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, 0]); cam.location = Vector(c) + d * 1000
    asp = size[0] / size[1]; cam.data.ortho_scale = max(w, h * asp) * 1.06 / zoom if asp >= 1 else max(w / asp, h) * 1.06 / zoom
    for rot, power, angle in (((50, 0, -35), 3.2, 12), ((60, 0, 50), 1.4, 40)):
        l = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); l.data.energy = power; l.data.angle = math.radians(angle)
        l.rotation_euler = [math.radians(rot[0]), 0, math.radians(rot[2]) + az]; sc.collection.objects.link(l)
    sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; sc.world.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1); sc.world.node_tree.nodes["Background"].inputs[1].default_value = .75
    sc.render.engine = "CYCLES"; sc.cycles.samples = samples; sc.cycles.use_denoising = True; sc.render.film_transparent = True
    sc.view_settings.view_transform = "Standard"; sc.render.resolution_x, sc.render.resolution_y = size; sc.render.filepath = str(out)
    bpy.ops.render.render(write_still=True)
    spot = {}
    for label, (name, off) in (marks or {}).items():
        n = next(k for k in mids if k.startswith(name)); v = world_to_camera_view(sc, cam, Vector(mids[n] + np.array(off))); spot[label] = (v.x, 1 - v.y)
    return spot
