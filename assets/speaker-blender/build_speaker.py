"""Replays the speaker tutorial step by step. Blender 5.3, no window needed:

    blender -b --factory-startup -P build_speaker.py
"""
import math
import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'blender-tools'))
from steps import *

# 1 --------------------------------------------------------------- new file
new_file(['Speaker', 'Cutters'])

# 2 ------------------------------------------------ shell and base from cubes
into('Speaker')
shell = cube('P01_Shell', (80, 76, 84), (0, 0, 78))
with Edit('P01_Shell') as e:
    e.faces(lambda c, n, f: abs(n.y) > .9 or n.z < -.9)          # front, back, underside
    bpy.ops.mesh.delete(type='FACE')
solidify(shell, 2); bevel(shell, .4)

base = cube('P03_Base', (80, 78, 36), (0, -1, 18))
with Edit('P03_Base') as e:
    e.faces(lambda c, n, f: n.y > .9 or n.z > .9)                # top and back
    bpy.ops.mesh.delete(type='FACE')
    e.loop_cut(0, 0); e.loop_cut(1, 0)                           # colour split
solidify(base, 2); bevel(base, .4)
snap('speaker-02-shells.jpg', ['P01_Shell', 'P03_Base'], view=(35, 24))

# 3 --------------------------------------------------------------- holes
into('Cutters')
cylinder('CUT_Controls', 6.4, 10, (-20, -39, 17), (90, 0, 0))
cylinder('hole', 6.4, 10, (18, -39, 17), (90, 0, 0))
select('hole', 'CUT_Controls'); bpy.ops.object.join()
mirror(cylinder('CUT_Pads', 7.2, 2.4, (-32, -32, 0)), 'XY', 'P03_Base')
cut(base, 'CUT_Controls'); cut(base, 'CUT_Pads')
cylinder('CUT_Top', 1, 1.6, (2.2, 0, 120), verts=16)
with Edit('CUT_Top'):
    for x, y in ((-2.2, 0), (0, 2.2), (0, -2.2)):
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=.5 * MM, depth=1.6 * MM, location=mm((x, y, 120)))
cut(shell, 'CUT_Top')
snap('speaker-03-base-holes.jpg', ['P03_Base'], ['CUT_Controls', 'CUT_Pads'], view=(30, 28))

# 4 --------------------------------------------------------------- plates
into('Speaker')
grille = cube('P02_Grille', (80, 2, 84), (0, -39, 78)); bevel(grille, .4)
rear = cube('P04_Rear', (80, 2, 120), (0, 39, 60)); bevel(rear, .4)
into('Cutters')
mirror(cylinder('CUT_Fix_Front', 2.4, 6, (-33, -39, 43), (90, 0, 0), 32), 'XZ', 'P02_Grille')
mirror(cylinder('CUT_Fix_Rear', 2.4, 6, (-34, 39, 6), (90, 0, 0), 32), 'XZ', 'P04_Rear')
cylinder('CUT_Socket', 8.4, 6, (26, 39, 20), (90, 0, 0))
cut(grille, 'CUT_Fix_Front'); cut(rear, 'CUT_Fix_Rear'); cut(rear, 'CUT_Socket')

# 5 --------------------------------------------- 385 holes with Geometry Nodes
bpy.ops.mesh.primitive_cube_add(location=mm((0, -39, 78)), rotation=rad((90, 0, 0)))
named('CUT_Grille')
t = bpy.data.node_groups.new('Grille Holes', 'GeometryNodeTree')
t.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')


def node(kind, **v):
    n = t.nodes.new(kind)
    for k, x in v.items():
        setattr(n, k, x)
    return n


def link(a, b):
    t.links.new(a, b)


grid = node('GeometryNodeMeshGrid')
for k, x in (('Size X', .0672), ('Size Y', .0582), ('Vertices X', 25), ('Vertices Y', 25)):
    grid.inputs[k].default_value = x
pos, sep = node('GeometryNodeInputPosition'), node('ShaderNodeSeparateXYZ')
div, rnd, mod, mul = (node('ShaderNodeMath', operation=o) for o in ('DIVIDE', 'ROUND', 'FLOORED_MODULO', 'MULTIPLY'))
div.inputs[1].default_value, mod.inputs[1].default_value, mul.inputs[1].default_value = .002425, 2, .0014
comb, setp = node('ShaderNodeCombineXYZ'), node('GeometryNodeSetPosition')
pos2, length = node('GeometryNodeInputPosition'), node('ShaderNodeVectorMath', operation='LENGTH')
comp = node('FunctionNodeCompare', data_type='FLOAT', operation='GREATER_THAN'); comp.inputs[1].default_value = .0292
dele, inst = node('GeometryNodeDeleteGeometry', domain='POINT'), node('GeometryNodeInstanceOnPoints')
cyl = node('GeometryNodeMeshCylinder')
for k, x in (('Vertices', 24), ('Radius', .0008), ('Depth', .006)):
    cyl.inputs[k].default_value = x
real, out = node('GeometryNodeRealizeInstances'), node('NodeGroupOutput')
link(pos.outputs[0], sep.inputs[0]); link(sep.outputs['Y'], div.inputs[0]); link(div.outputs[0], rnd.inputs[0])
link(rnd.outputs[0], mod.inputs[0]); link(mod.outputs[0], mul.inputs[0]); link(mul.outputs[0], comb.inputs['X'])
link(grid.outputs['Mesh'], setp.inputs['Geometry']); link(comb.outputs[0], setp.inputs['Offset'])
link(pos2.outputs[0], length.inputs[0]); link(length.outputs['Value'], comp.inputs[0])
link(setp.outputs[0], dele.inputs['Geometry']); link(comp.outputs[0], dele.inputs['Selection'])
link(dele.outputs[0], inst.inputs['Points']); link(cyl.outputs['Mesh'], inst.inputs['Instance'])
link(inst.outputs[0], real.inputs[0]); link(real.outputs[0], out.inputs[0])
for n, xy in {grid: (0, 300), pos: (-900, 0), sep: (-720, 0), div: (-540, 0), rnd: (-360, 0), mod: (-180, 0), mul: (0, 0), comb: (180, 0),
              setp: (380, 300), pos2: (380, 20), length: (560, 20), comp: (740, 60), dele: (940, 300), cyl: (940, 40), inst: (1140, 300),
              real: (1340, 300), out: (1540, 300)}.items():
    n.location = xy
modifier(D['CUT_Grille'], 'NODES').node_group = t
snap('speaker-04-grille-cutter.jpg', ['P02_Grille'], ['CUT_Grille', 'CUT_Fix_Front'], view=(25, 12))
cut(grille, 'CUT_Grille')
pts = len(D['CUT_Grille'].evaluated_get(bpy.context.evaluated_depsgraph_get()).data.vertices)
print('CUT_Grille points', pts, 'holes', pts / 48); assert pts == 385 * 48
snap('speaker-05-grille.jpg', ['P02_Grille'], view=(25, 12))

# 6 --------------------------------------------------------------- knurled knob
into('Speaker')
cylinder('P05_Knob', 21.1, 10.6, (-20, -46, 17), (90, 0, 0), 60)
with Edit('P05_Knob') as e:
    for i in range(1, 10):
        e.loop_cut(1, -51.3 + 1.06 * i)                          # Ctrl+R with 9 cuts
    e.faces(lambda c, n, f: abs(n.y) < .5)
    snap('speaker-06a.png', ['P05_Knob'], wire=['P05_Knob'], view=(-35, 15), width=800, height=800)
    bpy.ops.mesh.poke()
    bpy.ops.mesh.tris_convert_to_quads(face_threshold=math.radians(40), shape_threshold=math.radians(40))
    snap('speaker-06b.png', ['P05_Knob'], wire=['P05_Knob'], view=(-35, 15), width=800, height=800)
    bpy.ops.mesh.poke(offset=.46 * MM)
    e.faces(lambda c, n, f: abs(n.y) > .9 and len(f.verts) == 60)
    e.inset(.6, .7)
knob = D['P05_Knob']
into('Cutters'); cylinder('CUT_Knob_Bore', 6.2, 16, (-20, -40, 17), (90, 0, 0)); cut(knob, 'CUT_Knob_Bore')
snap('speaker-06c.png', ['P05_Knob'], view=(-35, 15), width=800, height=800)

# 7 ------------------------------------------------ small round parts
into('Speaker')
button = cylinder('P06_Button', 14, 7, (18, -45.5, 17), (90, 0, 0)); bevel(button, .6)
collar = cylinder('P07_Collar', 20, 2, (18, -41, 17), (90, 0, 0)); bevel(collar, .3); cut(collar, 'CUT_Controls')
into('Cutters'); cylinder('CUT_Button_Bore', 6.2, 10, (18, -42, 17), (90, 0, 0)); cut(button, 'CUT_Button_Bore')
into('Speaker')
plug = cylinder('P09_Connector', 8, 6, (26, 43, 20), (90, 0, 0))
with Edit('P09_Connector') as e:
    e.faces(lambda c, n, f: n.y > .9); e.inset(2.2); e.extrude(-4.5)
bevel(plug, .3)
driver = cylinder('P08_Driver', 52, 3, (0, -36.5, 78), (90, 0, 0), 96)
with Edit('P08_Driver') as e:
    e.faces(lambda c, n, f: n.y > .9); e.inset(2.4); e.extrude(19)
    e.faces(lambda c, n, f: n.y < -.9)
    for a in ((3, 0), (.5, -1.4), (4, 0), (11.2, -3.6), (2.5, 1.2), (2.5, .5)):
        e.inset(*a)
bevel(driver, .3)
snap('speaker-07-round.jpg', ['P08_Driver', 'P06_Button', 'P07_Collar', 'P05_Knob', 'P03_Base'], view=(35, 20))
pad = cylinder('P11_Pads', 7, 1.2, (-32, -32, .6)); bevel(pad, .2); mirror(pad, 'XY', 'P03_Base')

# 8 --------------------------------------------------------------- screws
screw = cylinder('P10_Screws_Front', 4.4, 1.2, (-33, -40.6, 43), (90, 0, 0), 32)
with Edit('P10_Screws_Front') as e:
    e.faces(lambda c, n, f: n.y > .9); e.inset(1.1); e.extrude(2)
bevel(screw, .2, 2)
into('Cutters')
cube('CUT_Cross_1', (2.4, 1.2, .55), (-33, -41.2, 43)); cube('CUT_Cross_2', (.55, 1.2, 2.4), (-33, -41.2, 43))
cut(screw, 'CUT_Cross_1'); cut(screw, 'CUT_Cross_2')
snap('speaker-08-screw.jpg', ['P10_Screws_Front'], view=(40, 20), width=900, height=700)
convert('P10_Screws_Front')
back = copy('P10_Screws_Front', 'P10_Screws_Rear', (-34, 40.6, 6), (90, 0, 180))
mirror(screw, 'XZ', 'P02_Grille'); mirror(back, 'XZ', 'P04_Rear')

# 9 --------------------------------------------------------------- markings
into('Speaker')
OUTLINES = {   # typed point by point, going round the shape: (Y, Z)
    'MARK_One': [(-16.15, 10.2), (-16.15, 27.4), (-22.65, 23.1), (-21.95, 22.05), (-17.45, 25), (-17.45, 10.2)],
    'MARK_Mute': [(23.4, 28.9), (23.5, 8.5), (16, 13.4), (12.7, 14.2), (12.7, 22.7), (16, 22.5)],
}
for name, pts in OUTLINES.items():
    bpy.ops.mesh.primitive_circle_add(vertices=6, radius=5 * MM, fill_type='NGON', location=mm((40.05, 0, 0)), rotation=rad((0, 90, 0)))
    named(name); bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
    for v, (y, z) in zip(D[name].data.vertices, pts):
        v.co = mm((0, y, z))
with Edit('MARK_Mute') as e:
    e.faces(lambda c, n, f: True); e.inset(1.2); bpy.ops.mesh.delete(type='FACE')
plane('MARK_Strike', (21.4, 1.2), (40.06, 18, 18.5), (90, 0, 90))
disc('MARK_LED_1', 2, (-26.5, -40.05, 31), (90, 0, 0)); disc('MARK_LED_2', 2, (10, -40.05, 31), (90, 0, 0))
plane('MARK_Tick_1', (.6, 2.2), (18, -40.05, 31.5), (90, 0, 0)); plane('MARK_Tick_2', (.6, 1.4), (-8, -40.05, 7.5), (90, 0, 0))
disc('MARK_Dot', .9, (18, -40.05, 3.5), (90, 0, 0)); disc('MARK_Knob', 1, (-25.5, -52.05, 11.5), (90, 0, 0))
for o in D:                                                       # Mesh > Normals > Recalculate is not enough for flat shapes
    if o.name in ('MARK_One', 'MARK_Mute') and (o.data.polygons[0].normal.x < 0):
        o.data.flip_normals()

smooth('P05_Knob', angle=14)
smooth('P06_Button', 'P07_Collar', 'P08_Driver', 'P09_Connector', 'P10_Screws_Front', 'P10_Screws_Rear', 'P11_Pads')

# 10 -------------------------------------------------------------- clay, camera, ambient occlusion
material('SPK_Amber', .62, 'P01_Shell', 'P02_Grille'); material('SPK_Base_Yellow', .62, 'P03_Base'); material('SPK_Base_Pink', .5, 'P03_Base')
with Edit('P03_Base') as e:
    e.faces(lambda c, n, f: c.x > 0 and c.y < 0); base.active_material_index = 1; bpy.ops.object.material_slot_assign()
material('SPK_Rear', .62, 'P04_Rear'); material('SPK_Knob', .3, 'P05_Knob', 'P07_Collar', 'P09_Connector'); material('SPK_Button', .7, 'P06_Button')
material('SPK_Driver', .35, 'P08_Driver'); material('SPK_Screw', .4, 'P10_Screws_Front'); material('SPK_Pad', .25, 'P11_Pads')
material('SPK_Ink', .03, 'MARK_One', 'MARK_Mute', 'MARK_Strike', 'MARK_Tick_1', 'MARK_Tick_2', 'MARK_Dot', 'MARK_Knob')
material('SPK_LED', .15, 'MARK_LED_1', 'MARK_LED_2')
snap('speaker-09-markings.jpg', [o.name for o in bpy.data.collections['Speaker'].objects], view=(46, 20), width=1000, height=1000)
assert sum(o.name.startswith('MARK') for o in bpy.data.collections['Speaker'].objects) == 9
bpy.context.view_layer.active_layer_collection = bpy.context.view_layer.layer_collection
ambient_occlusion((1627, -1570, 867), (70.2, 0, 46.1), 365, .2)
hide('Cutters')
report('Speaker')
finish(HERE, 'speaker')
