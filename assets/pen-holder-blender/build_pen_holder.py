"""Replays the pen holder tutorial step by step. Blender 5.3, no window needed:

    blender -b --factory-startup -P build_pen_holder.py

Front = -Y. One leg is modelled at the front; the other two are Collection Instances turned 120 and 240 degrees.
"""
import math
import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'blender-tools'))
from steps import *

# 1 --------------------------------------------------------------- new file
new_file(['Body', 'Leg', 'Cutters'])

# 2 --------------------------------------------- body: six cylinders, one Convex Hull
into('Body')
CORNERS = [(0, 10.85), (-9.4, -5.43), (9.4, -5.43)]
SIDES = [(0, -6.33), (5.48, 3.17), (-5.48, 3.17)]
body = cylinder('Body', 20.4, 40.8, (*CORNERS[0], 49.7))
with Edit('Body') as e:
    for x, y in CORNERS[1:] + SIDES:
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=10.2 * MM, depth=40.8 * MM, location=mm((x, y, 49.7)))
    snap('pen-02a.png', ['Body'], view=(20, 35), width=800, height=800)
    bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.convex_hull()
    e.loop_cut(2, 33.6); e.loop_cut(2, 34.7)
    e.faces(lambda c, n, f: 33.6 < c.z < 34.7)
    bpy.ops.mesh.extrude_region_shrink_fatten(TRANSFORM_OT_shrink_fatten={'value': -1 * MM})       # Alt+E, Along Normals
select('Body'); bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)          # origin on the axis

# 3 --------------------------------------------- pen holes, soft edges, number
into('Cutters')
cylinder('CUT_Pen_Holes', 13, 40, (*CORNERS[0], 54))
with Edit('CUT_Pen_Holes'):
    for x, y in CORNERS[1:]:
        bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=6.5 * MM, depth=40 * MM, location=mm((x, y, 54)))
cut(body, 'CUT_Pen_Holes'); bevel(body, .6)
bpy.ops.object.text_add(location=mm((4.6, -16.13, 44.6)), rotation=rad((90, 0, 5.5)))
text = bpy.context.object; text.name = 'CUT_Number'; c = text.data
c.body, c.size, c.extrude, c.align_x, c.align_y, c.offset = '03', 14 * MM, .6 * MM, 'CENTER', 'CENTER', -.25 * MM
convert('CUT_Number')
with Edit('CUT_Number'):
    bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.01 * MM)
cut(body, 'CUT_Number')
snap('pen-03-body.jpg', ['Body'], view=(10, 32), width=1000, height=900)

# 4 --------------------------------------------- neck, bowl, ring, pen
into('Body')
neck = cylinder('Neck', 25.6, 10.4, (0, 0, 24.4)); bevel(neck, .3)
bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=11.9 * MM, location=mm((0, 0, 19.9))); named('Bowl')
ring = cylinder('Ring', 34, 3, (0, 0, 20.9), verts=96)
into('Cutters'); cylinder('CUT_Ring', 25.8, 8, (0, 0, 20.9), verts=96)
cut(ring, 'CUT_Ring'); bevel(ring, .4)
into('Body')
pen = cylinder('Pen', 10.5, 138.8, (*CORNERS[1], 103.6))
with Edit('Pen') as e:
    e.loop_cut(2, 160); e.loop_cut(2, 161)
    e.faces(lambda c, n, f: 160 < c.z < 161)
    bpy.ops.mesh.extrude_region_shrink_fatten(TRANSFORM_OT_shrink_fatten={'value': -.3 * MM})
    e.faces(lambda c, n, f: n.z > .9 and c.z > 170); bpy.ops.transform.resize(value=(.94, .94, 1))
bevel(pen, .8)
select('CUT_Pen_Holes', 'CUT_Number', 'Pen', 'Body'); bpy.ops.object.parent_set(type='OBJECT', keep_transform=True)
body.rotation_euler.z = math.radians(-54)
snap('pen-04-core.jpg', ['Body', 'Neck', 'Bowl', 'Ring'], view=(-30, 12), width=1000, height=900)

# 5 --------------------------------------------- leg plate from a strip
into('Leg')
leg = strip('Leg', [(7.2, -32, 60.2), (11, -36.6, 56.1), (11.2, -50, 44.2), (10.8, -51.4, 36), (8, -47.4, 6.8)])
assert all(f.normal.y < 0 for f in leg.data.polygons)        # normals point away from the body
snap('pen-05a.png', ['Leg'], wire=['Leg'], view=(40, 15), width=800, height=800)
solidify(leg, 5.2); convert('Leg')
snap('pen-05b.png', ['Leg'], wire=['Leg'], view=(40, 15), width=800, height=800)
OUTER = [(32, 60.2), (36.6, 56.1), (50, 44.2), (51.4, 36), (47.4, 6.8)]
with Edit('Leg', 'EDGE') as e:                               # the four long edges on each side of the outer face
    bpy.ops.mesh.select_mode(type='EDGE'); n = 0
    on = lambda v: any(abs(-v.co.y / MM - r) < .02 and abs(v.co.z / MM - z) < .02 for r, z in OUTER) and abs(v.co.x) > 5 * MM
    for ed in e.bm.edges:
        a, b = ed.verts; ed.select_set(on(a) and on(b) and a.co.x * b.co.x > 0); n += ed.select
    assert n == 8, n
    bmesh.update_edit_mesh(leg.data)
    bpy.ops.mesh.bevel(offset=1.65 * MM, segments=1, affect='EDGES')
bevel(leg, .35, 2, angle_limit=math.radians(10))
snap('pen-05c.png', ['Leg'], wire=['Leg'], view=(40, 15), width=800, height=800)

# 6 --------------------------------------------- insert over the knee and its pocket
insert = strip('Insert', [(4.3, -46.56, 47.25), (4.3, -50, 44.2), (4.3, -51.4, 36), (3.1, -50.59, 30.06)])
into('Cutters')
pocket = strip('CUT_Pocket', [(4.65, -46.3, 47.5), (4.65, -50, 44.2), (4.65, -51.4, 36), (3.5, -50.54, 29.7)])
for o in (insert, pocket):
    assert all(f.normal.y < 0 for f in o.data.polygons)
solidify(insert, 2.8, .5); bevel(insert, .7, 1)
solidify(pocket, 4.8, .667)
cut(leg, 'CUT_Pocket')

# 7 --------------------------------------------- panel, slot, lines, bracket grooves
cube('CUT_Panel', (9.2, 10.1, 1), (0, -40.09, 53), (41.6, 0, 0))
cube('slot', (5.4, .6, 1), (0, -45.36, 48.32), (41.6, 0, 0))
cube('line1', (.4, 8.1, .9), (.65, -32.83, 59.44), (41.6, 0, 0)); cube('line2', (.4, 8.1, .9), (-.65, -32.83, 59.44), (41.6, 0, 0))
select('slot', 'line1', 'line2', 'CUT_Panel'); bpy.ops.object.join()
frame = plane('CUT_Frame', (8.05, 9.65), (0, -49.16, 19.65), (97.8, 0, 0))
with Edit('CUT_Frame') as e:
    bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.bevel(offset=1.3 * MM, segments=4, affect='VERTICES')
    e.faces(lambda c, n, f: True); e.inset(.65); bpy.ops.mesh.delete(type='FACE')
    e.loop_cut(0, 1.6); e.loop_cut(0, -1.6)
    e.faces(lambda c, n, f: abs(c.x) < 1.6); bpy.ops.mesh.delete(type='FACE')
solidify(frame, 1, 0)
cut(leg, 'CUT_Panel'); cut(leg, 'CUT_Frame')
snap('pen-07-details.jpg', ['Leg', 'Insert'], ['CUT_Panel', 'CUT_Frame'], view=(30, 25), width=1000, height=1000)

# 8 --------------------------------------------- foot, heel, hinge boss: Boolean Union
foot = cube('ADD_Foot', (13, 5.5, 7.4), (0, -45.75, 3.7))
with Edit('ADD_Foot') as e:
    e.faces(lambda c, n, f: n.z < -.9); bpy.ops.transform.resize(value=(.72, .7, 1))
bevel(foot, .4)
heel = cube('ADD_Heel', (6.8, 6.1, 6.2), (0, -42, 5.3)); bevel(heel, .5)
boss = cylinder('ADD_Boss', 8.6, 7.4, (0, -36.4, 42.6), (0, 90, 0), 48)
with Edit('ADD_Boss'):
    bpy.ops.mesh.primitive_cube_add(size=1 * MM, location=mm((0, -45.5, 40)), scale=(7.4, 2, 10))
    bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.convex_hull()
cylinder('CUT_Bolts', 3.2, 20, (0, -36.4, 42.6), (0, 90, 0), 32); cylinder('low', 3.2, 20, (0, -32.4, 27.2), (0, 90, 0), 32)
select('low', 'CUT_Bolts'); bpy.ops.object.join()
cube('CUT_Gap', (4.4, 20, 12), (0, -34.3, 42))
cut(boss, 'CUT_Gap'); cut(boss, 'CUT_Bolts')
for n in ('ADD_Foot', 'ADD_Heel', 'ADD_Boss'):
    cut(leg, n, 'UNION')
snap('pen-08-leg.jpg', ['Leg', 'Insert'], view=(140, 12), width=1000, height=1000)

# 9 --------------------------------------------- link, bracket arm, bolts
into('Leg')
link = cylinder('Link', 6.6, 4.1, (0, -36.4, 42.6), (0, 90, 0), 48)
with Edit('Link'):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=2.5 * MM, depth=4.1 * MM, location=mm((0, -32.4, 27.2)), rotation=rad((0, 90, 0)))
    bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.convex_hull()
into('Cutters')
fork = cylinder('ADD_Fork', 8.6, 7.4, (0, -32.4, 27.2), (0, 90, 0), 48)
with Edit('ADD_Fork'):
    bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=2.6 * MM, depth=7.4 * MM, location=mm((0, -34.2, 34.2)), rotation=rad((0, 90, 0)))
    bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.convex_hull()
cube('CUT_Fork', (4.3, 15, 10), (0, -29.8, 27.2))
cut(link, 'ADD_Fork', 'UNION'); cut(link, 'CUT_Fork'); cut(link, 'CUT_Bolts')
into('Leg')
arm = strip('Arm', [(7, -14, 20.9), (4.8, -17, 20.9), (2.6, -20.5, 21.8), (1.95, -25, 24.8), (1.95, -31, 26.9)])
modifier(arm, 'SUBSURF', levels=3, render_levels=3); solidify(arm, 2.6, 0)
into('Cutters'); cylinder('ADD_Knuckle', 7, 3.9, (0, -32.4, 27.2), (0, 90, 0), 48)
cut(arm, 'ADD_Knuckle', 'UNION'); cut(arm, 'CUT_Bolts')
into('Leg')
bolt = cylinder('Bolt_Upper', 6.4, 4, (5.7, -36.4, 42.6), (0, 90, 0), 48)
with Edit('Bolt_Upper') as e:
    e.faces(lambda c, n, f: n.x < -.9); e.inset(1.7); e.extrude(3)
bevel(bolt, .4)
into('Cutters'); cylinder('CUT_Hex', 3.5, 4, (7.9, -36.4, 42.6), (0, 90, 0), 6); cut(bolt, 'CUT_Hex')
convert('Bolt_Upper'); mirror(bolt, 'X', 'Leg')
smooth('Bolt_Upper')
low = copy('Bolt_Upper', 'Bolt_Lower', (5.7, -32.4, 27.2), (0, 90, 0))
snap('pen-09-joint.jpg', ['Link', 'Arm', 'Bolt_Upper', 'Bolt_Lower'], view=(50, 15), width=1000, height=800)

smooth('Body', 'Neck', 'Bowl', 'Ring', 'Pen', 'Link', 'Arm'); smooth('Leg', 'Insert', angle=20)

# 10 -------------------------------------------- materials, two more legs
material('PH_Paint', .7, 'Body', 'Neck', 'Bowl', 'Leg'); material('PH_Bracket', .33, 'Ring', 'Link', 'Arm')
material('PH_Insert', .2, 'Insert'); material('PH_Bolt', .1, 'Bolt_Upper'); material('PH_Pen', .12, 'Pen')
bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection
for n, a in (('Leg_2', 120), ('Leg_3', 240)):
    bpy.ops.object.collection_instance_add(collection='Leg', location=(0, 0, 0), rotation=rad((0, 0, a)))
    bpy.context.object.name = n
snap('pen-10-legs.jpg', ['Body', 'Neck', 'Bowl', 'Ring', 'Leg', 'Insert', 'Link', 'Arm', 'Bolt_Upper', 'Bolt_Lower', 'Leg_2', 'Leg_3'], view=(-30, 28), width=1200, height=900)

# 11 -------------------------------------------- camera and ambient occlusion
ambient_occlusion((-275.8, -473.7, 363.6), (62.15, 0, -30), 102, .1)
hide('Cutters')
report('Body'); report('Leg')
finish(HERE, 'pen_holder')
