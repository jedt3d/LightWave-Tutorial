"""Shared helpers that replay tutorial steps with the operators behind Blender's own menus.

All lengths are millimetres and all angles are degrees, exactly as typed in the tutorials.
"""
import math
import os
import sys

import bmesh
import bpy
from mathutils import Matrix, Vector

MM = .001
pictures = os.environ.get('STEP_PICTURES')           # folder for step pictures, or nothing


class Objects:
    """bpy.data.objects, looked up again on every use because a new file replaces it."""

    def __getattr__(self, name):
        return getattr(bpy.data.objects, name)

    def __getitem__(self, name):
        return bpy.data.objects[name]

    def __iter__(self):
        return iter(bpy.data.objects)


D = Objects()


def rad(v):
    return tuple(math.radians(a) for a in v)


def mm(v):
    return tuple(a * MM for a in v)


def new_file(collections):
    """File > New > General, delete everything, Unit: Millimeters, add the collections."""
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.unit_settings.system, s.unit_settings.length_unit = 'METRIC', 'MILLIMETERS'
    for name in collections:
        c = bpy.data.collections.new(name); s.collection.children.link(c)
    return s


def into(name):
    """Click a collection in the Outliner, so new objects land in it."""
    lc = bpy.context.view_layer.layer_collection.children[name]
    bpy.context.view_layer.active_layer_collection = lc


def select(*names):
    for o in bpy.context.view_layer.objects:
        o.select_set(o.name in names)
    bpy.context.view_layer.objects.active = D[names[-1]]


def named(name):
    o = bpy.context.object; o.name = name; o.data.name = name
    return o


def cube(name, dims, loc, rot=(0, 0, 0)):
    """Add > Mesh > Cube, type Dimensions and Location, then Apply > Scale."""
    bpy.ops.mesh.primitive_cube_add(location=mm(loc), rotation=rad(rot))
    o = named(name); bpy.context.view_layer.update(); o.dimensions = mm(dims)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return o


def plane(name, dims, loc, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(location=mm(loc), rotation=rad(rot))
    o = named(name); bpy.context.view_layer.update(); o.dimensions = mm((*dims, 0))
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return o


def cylinder(name, dia, depth, loc, rot=(0, 0, 0), verts=64):
    """Add > Mesh > Cylinder with Vertices, Radius, Depth, Location, Rotation."""
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=dia / 2 * MM, depth=depth * MM, location=mm(loc), rotation=rad(rot))
    return named(name)


def disc(name, dia, loc, rot=(0, 0, 0), verts=32):
    bpy.ops.mesh.primitive_circle_add(vertices=verts, radius=dia / 2 * MM, fill_type='NGON', location=mm(loc), rotation=rad(rot))
    return named(name)


# ------------------------------------------------------------- modifiers
def modifier(o, kind, **v):
    m = o.modifiers.new(kind.title(), kind)
    for k, x in v.items():
        setattr(m, k, x)
    return m


def bevel(o, width, segments=3, **v):
    return modifier(o, 'BEVEL', width=width * MM, segments=segments, **v)


def solidify(o, thickness, offset=-1):
    return modifier(o, 'SOLIDIFY', thickness=thickness * MM, offset=offset, use_even_offset=True)


def cut(o, cutter, operation='DIFFERENCE'):
    return modifier(o, 'BOOLEAN', object=D[cutter], solver='MANIFOLD', operation=operation)


def mirror(o, axes, about=None):
    m = modifier(o, 'MIRROR', mirror_object=D[about] if about else None)
    m.use_axis = [a in axes for a in 'XYZ']
    return m


def smooth(*names, angle=30):
    """Object > Shade Auto Smooth."""
    select(*names)
    bpy.ops.object.shade_auto_smooth(angle=math.radians(angle))


def convert(name):
    """Object > Convert > Mesh: applies every modifier."""
    select(name); bpy.ops.object.convert(target='MESH')


def copy(name, new, loc, rot=(0, 0, 0), linked=True):
    """Alt+D or Shift+D, then type Location and Rotation."""
    select(name); bpy.ops.object.duplicate(linked=linked)
    o = bpy.context.object; o.name = new; o.location, o.rotation_euler = mm(loc), rad(rot)
    return o


# ------------------------------------------------------------- edit mode
class Edit:
    """Tab in, Tab out. `faces(test)` stands for clicking faces; test gets the world centre in mm and the normal."""

    def __init__(self, name, mode='FACE'):
        self.o, self.mode = D[name], mode

    def __enter__(self):
        select(self.o.name)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_mode(type=self.mode); bpy.ops.mesh.select_all(action='DESELECT')
        return self

    def __exit__(self, *_):
        bpy.ops.object.mode_set(mode='OBJECT')

    @property
    def bm(self):
        return bmesh.from_edit_mesh(self.o.data)

    def faces(self, test):
        n, m = 0, self.o.matrix_world
        bpy.ops.mesh.select_mode(type='FACE'); bpy.ops.mesh.select_all(action='DESELECT')
        for f in self.bm.faces:
            f.select = bool(test(m @ f.calc_center_median() / MM, (m.to_3x3() @ f.normal).normalized(), f)); n += f.select
        self.bm.select_flush_mode(); bmesh.update_edit_mesh(self.o.data)
        assert n, 'nothing selected'
        return n

    def inset(self, thickness, depth=0):
        bpy.ops.mesh.inset(thickness=thickness * MM, depth=depth * MM)

    def extrude(self, distance):
        """E, then type the distance: moves along the face normal."""
        n = self.o.matrix_world.to_3x3() @ next(f.normal for f in self.bm.faces if f.select)
        bpy.ops.mesh.extrude_region_move(TRANSFORM_OT_translate={'value': n.normalized() * distance * MM})

    def loop_cut(self, axis, at):
        """Ctrl+R across the whole mesh, then type the Global position in the sidebar."""
        co, no = Vector(), Vector(); co[axis] = at * MM; no[axis] = 1
        i = self.o.matrix_world.inverted(); bm = self.bm
        bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=i @ co, plane_no=i.to_3x3() @ no)
        bmesh.update_edit_mesh(self.o.data)


def strip(name, rows, flip=False):
    """Add > Mesh > Grid (X Subdivisions 1, Y Subdivisions rows-1), then type each vertex in the sidebar.

    rows: (half width X, Y, Z) from the far end to the near end. The other side comes from a Mirror modifier.
    """
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=1, y_subdivisions=len(rows) - 1, size=20 * MM, location=(0, 0, 0))
    o = named(name); vs = sorted(o.data.vertices, key=lambda v: (-v.co.y, v.co.x))
    for (x, y, z), a, b in zip(rows, vs[::2], vs[1::2]):
        a.co, b.co = mm((0, y, z)), mm((x, y, z))
    mirror(o, 'X')
    return o


# ------------------------------------------------------------- materials, stage
def material(name, value, *objects):
    """Material Properties > New, type Base Color value."""
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.diffuse_color = (value, value, value, 1)
    next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED').inputs['Base Color'].default_value = (value, value, value, 1)
    for o in objects:
        slots = D[o].data.materials                              # Convert can leave an empty slot: fill it
        if slots and slots[0] is None:
            slots[0] = m
        else:
            slots.append(m)
    return m


def ambient_occlusion(camera_loc, camera_rot, lens, exposure, size=(1200, 1500)):
    s = bpy.context.scene
    bpy.ops.mesh.primitive_plane_add(size=10); named('Floor'); material('Floor', .8, 'Floor')
    bpy.ops.object.camera_add(location=mm(camera_loc), rotation=rad(camera_rot))
    c = bpy.context.object; c.name = 'Camera'; c.data.lens = lens; s.camera = c
    w = bpy.data.worlds.new('White'); s.world = w
    next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND').inputs['Color'].default_value = (1, 1, 1, 1)
    s.render.engine = 'CYCLES'
    s.cycles.samples, s.cycles.use_denoising, s.cycles.max_bounces = 256, True, 0
    s.view_settings.view_transform, s.view_settings.exposure = 'Standard', exposure
    s.render.resolution_x, s.render.resolution_y = size


def hide(collection):
    """Turn off the eye and the camera of a collection in the Outliner."""
    lc = bpy.context.view_layer.layer_collection.children[collection]
    lc.hide_viewport = True; lc.collection.hide_render = True


# ------------------------------------------------------------- pictures and checks
def snap(file, show, ghosts=(), view=(35, 22), wire=(), zoom=1.0, aim=None, width=1200, height=800):
    """Workbench picture of named objects; ghosts are drawn as see-through red cutters."""
    if not pictures:
        return
    if bpy.context.mode == 'EDIT_MESH':
        bpy.ops.object.mode_set(mode='OBJECT')
        snap(file, show, ghosts, view, wire, zoom, aim, width, height)
        return bpy.ops.object.mode_set(mode='EDIT')
    s = bpy.context.scene; keep = (s.render.engine, s.camera, s.render.resolution_x, s.render.resolution_y, s.render.filepath, s.view_settings.exposure, s.view_settings.view_transform)
    dg = bpy.context.evaluated_depsgraph_get(); tmp = bpy.data.collections.new('snap'); s.collection.children.link(tmp)
    old = {o: o.hide_render for o in D}; pts, mats = [], []
    for o in list(D):
        o.hide_render = True
    items = []
    for n in (*show, *ghosts):
        o = D[n]; c = o.instance_collection
        items += [(n, q, o.matrix_world @ q.matrix_world) for q in c.all_objects if q.type == 'MESH'] if c else [(n, o, o.matrix_world.copy())]
    for n, o, place in items:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); q = D.new('snap', me); tmp.objects.link(q); q.matrix_world = place
        g = n in ghosts; q.color = (1, .16, .08, .38) if g else (*o.color[:3], 1)
        if not g or len(ghosts) < 3:
            pts += [place @ v.co for v in me.vertices]
        if n in wire:
            w = q.copy(); tmp.objects.link(w); w.color = (.05, .12, .2, 1); d = max(o.dimensions)
            modifier(w, 'WIREFRAME', thickness=d * .006, use_boundary=True)
    az, el = rad(view); back = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
    rot = back.to_track_quat('Z', 'Y').to_matrix() if abs(el) < 1.55 else Matrix.Rotation(0 if el > 0 else math.pi, 3, 'X')
    loc = [rot.transposed() @ p for p in pts]
    lo, hi = [min(p[k] for p in loc) for k in range(3)], [max(p[k] for p in loc) for k in range(3)]
    cam = bpy.data.cameras.new('snap'); cam.type = 'ORTHO'; co = D.new('snapcam', cam); tmp.objects.link(co); s.camera = co
    cam.ortho_scale = max(hi[0] - lo[0], (hi[1] - lo[1]) * width / height) * 1.12 / zoom; cam.clip_start, cam.clip_end = .0001, 10
    mid = rot @ Vector([(a + b) / 2 for a, b in zip(lo, hi)]) if aim is None else Vector(mm(aim))
    co.matrix_world = Matrix.Translation(mid + rot.col[2] * 1) @ rot.to_4x4()
    s.render.engine = 'BLENDER_WORKBENCH'; h = s.display.shading
    h.light, h.color_type, h.show_cavity, h.cavity_type, h.show_shadows, h.show_object_outline = 'STUDIO', 'OBJECT', True, 'BOTH', False, True
    s.display.render_aa = '16'; s.render.film_transparent = False
    if s.world is None:
        s.world = bpy.data.worlds.new('World')
    wc = tuple(s.world.color); s.world.color = (.78, .8, .82)
    s.view_settings.exposure, s.view_settings.view_transform = 0, 'Standard'
    s.render.resolution_x, s.render.resolution_y, s.render.filepath = width, height, os.path.join(pictures, file)
    im = s.render.image_settings; im.file_format = 'JPEG' if file.endswith('.jpg') else 'PNG'; im.quality = 90
    bpy.ops.render.render(write_still=True)
    im.file_format = 'PNG'; s.world.color = wc
    for o in list(tmp.objects):
        D.remove(o)
    bpy.data.collections.remove(tmp)
    for o, v in old.items():
        o.hide_render = v
    s.render.engine, s.camera, s.render.resolution_x, s.render.resolution_y, s.render.filepath, s.view_settings.exposure, s.view_settings.view_transform = keep


def report(collection, skip=()):
    """Final size, open edges and point count of every visible object, modifiers included."""
    dg = bpy.context.evaluated_depsgraph_get(); ok = True
    for o in sorted(bpy.data.collections[collection].all_objects, key=lambda o: o.name):
        if o.type != 'MESH':
            continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bm = bmesh.new(); bm.from_mesh(me)
        v = [o.matrix_world @ x.co / MM for x in bm.verts]
        box = [(round(min(p[k] for p in v), 2) + 0., round(max(p[k] for p in v), 2) + 0.) for k in range(3)]
        bad = sum(len(e.link_faces) != 2 for e in bm.edges); flat = o.name.startswith('MARK'); ok &= flat or not bad
        print(f'{o.name:26} X{box[0]} Y{box[1]} Z{box[2]} points {len(v)} open {"-" if flat else bad} vol {bm.calc_volume() / MM ** 3:.0f}')
    print('ALL CLOSED' if ok else 'OPEN EDGES FOUND')


def finish(folder, name):
    bpy.context.preferences.filepaths.save_version = 0
    bpy.context.scene.render.filepath = f'//Renders/{name}_ao.png'
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(folder, name + '.blend'))
