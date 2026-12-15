"""Blender 5.3: blender -b --factory-startup -P docs/blender/build_scene.py
Use -- --preview for a small proof or -- --model-only to skip the studio.
All coordinates are in Blender space. The camera looks along +Y (glTF -Z).
"""
from collections import defaultdict
from math import cos, sin, tau, radians, pi
from pathlib import Path
from random import Random
import sys

import bpy
import bmesh
from mathutils import Vector as V, Euler

OUT = Path(__file__).resolve().parents[1] / 'assets'
OUT.mkdir(exist_ok=True)
rng = Random(29)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
Z = V((0, 0, 1))


def surface(name, rgb, metal=0, rough=.25, glow=0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bs = mat.node_tree.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value = (*rgb, 1)
    bs.inputs['Metallic'].default_value = metal
    bs.inputs['Roughness'].default_value = rough
    if glow:
        bs.inputs['Emission Color'].default_value = (*rgb, 1)
        bs.inputs['Emission Strength'].default_value = glow
    return mat


sapphire = surface('Sapphire', (.004, .032, .077), .59, .18, .18)
brass = surface('Polished brass', (.94, .49, .114), .85, .21, .14)
steel = surface('Anodized blue', (.014, .135, .23), .75, .21, .18)
grid = surface('Graticule', (.013, .23, .40), .45, .32, .65)
wire = surface('Optical fiber', (.026, .51, .85), .36, .24, .85)
ice = surface('Ion', (.32, .85, 1), .12, .17, 4.0)
amber = surface('Solar', (1, .48, .084), .23, .21, 2.1)
spark = surface('Beacon', (1, .73, .29), .08, .18, 5.5)

# Batch by assembly and material to keep draw calls and file size low.
parts = defaultdict(lambda: ([], []))
halos = defaultdict(list)


def mesh(name, mat, verts, faces):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, [], faces)
    data.materials.append(mat)
    data.polygons.foreach_set('use_smooth', [True] * len(faces))
    data.update()
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    return obj


def ball(center, radius, mat, detail=1):
    if mat in (spark, ice) and radius > .018:
        # Compact glTF-space light positions for a single web sprite batch.
        halos[group, mat].extend((center.x, center.z, -center.y))
    verts, faces = parts[group, mat]
    if detail not in spheres:
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=detail, radius=1)
        bm.verts.index_update()
        spheres[detail] = ([v.co.copy() for v in bm.verts],
                           [tuple(v.index for v in f.verts) for f in bm.faces])
        bm.free()
    points, triangles = spheres[detail]
    start = len(verts)
    verts.extend(center + point * radius for point in points)
    faces.extend(tuple(start + i for i in tri) for tri in triangles)


def tube(path, radius, mat, sides=5, closed=False):
    verts, faces = parts[group, mat]
    start = len(verts)
    size = len(path)
    normal = None
    for i, p in enumerate(path):
        prev = path[i-1] if i or closed else p
        nxt = path[(i+1) % size] if closed or i+1 < size else p
        tangent = (nxt - prev).normalized()
        if normal is None:
            normal = tangent.orthogonal().normalized()
        bitangent = tangent.cross(normal).normalized()
        normal = bitangent.cross(tangent)
        for j in range(sides):
            angle = tau*j/sides
            verts.append(p + radius*(cos(angle)*normal + sin(angle)*bitangent))
            if i or closed:
                a = start + ((i-1) % size)*sides
                b = start + i*sides
                k = (j+1) % sides
                faces.append((a+j, a+k, b+k, b+j))


def circle(center, normal, radius, width, mat, steps=24):
    u = normal.orthogonal().normalized()
    v = normal.cross(u).normalized()
    tube([center + radius*(cos(t)*u + sin(t)*v)
          for t in (tau*i/steps for i in range(steps))], width, mat, 6, True)


spheres = {}
group = 'Atlas'
bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=64, radius=1.595)
core = bpy.context.object
core.name = 'Midnight'
core.data.materials.append(sapphire)
bpy.ops.object.shade_smooth()

# A fine dotted coordinate layer sits just above the polished surface.
tilt = Euler((.22, .36, -.18)).to_matrix()
for row in range(-14, 15):
    lat = row*pi/30
    count = round(124*cos(lat))
    for i in range(count):
        lng = tau*i/count
        p = tilt @ V((cos(lat)*cos(lng), cos(lat)*sin(lng), sin(lat)))
        # Tiny octahedra for points that remain visible at grazing angles.
        verts, faces = parts[group, grid]
        s = len(verts)
        r = .0075 if row % 5 else .011
        verts.extend(p*1.603 + axis*r for axis in
                     (V((1,0,0)), V((0,1,0)), V((-1,0,0)), V((0,-1,0)), Z, -Z))
        for j in range(4):
            k = (j+1) % 4
            faces.extend([(s+j, s+k, s+4), (s+k, s+j, s+5)])

# Irregular, lifted triangulation. The large hubs carry a pair of metal collars.
bm = bmesh.new()
bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1)
bm.verts.index_update()
nodes = [(v.co + V([rng.uniform(-.081, .081) for _ in range(3)])).normalized()
         * rng.uniform(1.69, 1.81) for v in bm.verts]
edges = sorted(tuple(sorted(v.index for v in edge.verts)) for edge in bm.edges)
bm.free()
hubs = set()
for i in rng.sample(range(len(nodes)), len(nodes)):
    if all((nodes[i]-nodes[j]).length > .87 for j in hubs):
        hubs.add(i)
for i, j in edges:
    strong = (i in hubs or j in hubs) and rng.random() < .44
    if not strong and rng.random() < .23:
        continue
    a, b = nodes[i], nodes[j]
    tube([a, b], .007 if strong else .0053, wire if strong or rng.random() < .53 else grid)
    if strong and rng.random() < .43:
        ball(a.lerp(b, .57), .014, ice)
for i, p in enumerate(nodes):
    n = p.normalized()
    if i in hubs:
        ball(p, .064, brass, 2)
        ball(p+n*.031, .048, spark, 2)
        circle(p, n, .094, .009, brass)
        circle(p, n, .106, .0038, amber)
    else:
        ball(p, rng.uniform(.019, .037), ice if i % 4 else wire, 2)

# Higher arcing links bridge a few distant hubs.
for i in sorted(hubs):
    a = nodes[i]
    j = min((j for j in hubs if j != i), key=lambda j: abs((nodes[j]-a).length-1.64))
    if j < i:
        continue
    b = nodes[j]
    path = []
    for k in range(21):
        t = k/20
        path.append(a.lerp(b, t).normalized() *
                    ((1-t)*a.length + t*b.length + .27*sin(t*pi)))
    tube(path, .006, amber)
    ball(path[7], .028, spark, 2)


def orbit(label, radius, angle, pitch, trim, lit, light, satellites):
    global group
    group = label
    a = radians(angle)
    u = V((cos(a), 0, sin(a)))
    v = V((sin(a)*pitch, -(1-pitch*pitch)**.5, -cos(a)*pitch))

    def at(t, offset=0):
        return (u*cos(t) + v*sin(t))*(radius+offset)

    for offset, width, mat in [(0, .021, trim), (-.026, .008, lit), (.104, .004, trim)]:
        tube([at(i*tau/240, offset) for i in range(240)], width, mat, 8, True)
    for i in range(144):
        t = i*tau/144
        tube([at(t, .042), at(t, .093 if i % 6 == 0 else .066)], .005,
             lit if i % 6 == 0 else trim, 4)
    for deg, size in satellites:
        t = radians(deg)
        p = at(t)
        ball(p, size, trim, 3)
        axis = (at(t+.01)-at(t-.01)).normalized()
        circle(p, axis, size*1.01, .009, light)
        ball(at(t+.087), .033, light, 2)
        tube([at(t-.44+i*.02, .104) for i in range(19)], .009, lit, 6)


orbit('Ecliptic', 3.03, 24, .265, brass, amber, spark, [(19,.117), (157,.092), (222,.061), (315,.058)])
orbit('Meridian', 2.5, -36, -.46, steel, wire, ice, [(47,.085), (166,.089), (206,.052), (327,.069)])
for (assembly, mat), (verts, faces) in parts.items():
    obj = mesh(assembly + ' · ' + mat.name, mat, verts, faces)
    if (assembly, mat) in halos:
        obj['lights'] = halos[assembly, mat]

bpy.ops.export_scene.gltf(filepath=str(OUT / 'model.glb'), export_format='GLB',
                          export_texcoords=False, export_tangents=False,
                          export_animations=False, export_yup=True, export_extras=True)
print('GLB bytes:', (OUT / 'model.glb').stat().st_size)
if '--model-only' in sys.argv:
    sys.exit()

# The studio and high-cost optical layers stay out of the real-time asset.
scene.render.engine = 'CYCLES'
preview = '--preview' in sys.argv
scene.cycles.samples = 5 if preview else 32
scene.cycles.max_bounces = 6
scene.cycles.use_denoising = True
scene.cycles.sample_clamp_indirect = 3
scene.render.resolution_x = 1600
scene.render.resolution_y = 800
scene.render.resolution_percentage = 50 if preview else 100
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGB'
scene.view_settings.view_transform = 'AgX'
scene.view_settings.look = 'AgX - Medium High Contrast'
scene.world = bpy.data.worlds.new('Night')
scene.world.color = (.006, .014, .038)

bpy.ops.object.camera_add(location=(0, -14, 0), rotation=(pi/2, 0, 0))
scene.camera = bpy.context.object
scene.camera.data.type = 'ORTHO'
scene.camera.data.ortho_scale = 10.35

# A transparent refracting shell over a slightly smaller metallic interior.
core.scale = (.948,)*3
glass = surface('Optical shell', (.45, .84, .98), 0, .06)
shader = glass.node_tree.nodes.get('Principled BSDF')
shader.inputs['Transmission Weight'].default_value = 1
shader.inputs['IOR'].default_value = 1.39
bpy.ops.mesh.primitive_uv_sphere_add(segments=192, ring_count=128, radius=1.594)
bpy.context.object.data.materials.append(glass)
bpy.ops.object.shade_smooth()


def softbox(name, position, power, color, width, height):
    bpy.ops.object.light_add(type='AREA', location=position)
    lamp = bpy.context.object
    lamp.name = name
    lamp.rotation_euler = (-V(position)).to_track_quat('-Z', 'Y').to_euler()
    lamp.data.shape = 'RECTANGLE'
    lamp.data.size = width
    lamp.data.size_y = height
    lamp.data.energy = power
    lamp.data.color = color


softbox('North', (-4, -2, 5), 385, (.66,.9,1), 5, .65)
softbox('Rim', (-2, 3, 2), 850, (.055,.66,1), 4, 3)
softbox('Sunset', (4, 1, -.9), 535, (1,.51,.155), 1.1, 4.4)
softbox('Bounce', (1, -.2, -5), 225, (.046,.39,1), 4, .7)

# Camera-only radial backdrop, plus a seeded field of distant pinpoints.
bpy.ops.mesh.primitive_plane_add(size=12, location=(0, 5, 0), rotation=(pi/2, 0, 0))
back = bpy.context.object
back.visible_shadow = back.visible_diffuse = back.visible_glossy = False
sky = bpy.data.materials.new('Twilight')
sky.use_nodes = True
back.data.materials.append(sky)
nt = sky.node_tree
coord = nt.nodes.new('ShaderNodeTexCoord')
dist = nt.nodes.new('ShaderNodeVectorMath')
dist.operation = 'DISTANCE'
dist.inputs[1].default_value = (-.47, .4, 0)
nt.links.new(coord.outputs['Object'], dist.inputs[0])
divide = nt.nodes.new('ShaderNodeMath')
divide.operation = 'MULTIPLY'
divide.inputs[1].default_value = .21
nt.links.new(dist.outputs['Value'], divide.inputs[0])
ramp = nt.nodes.new('ShaderNodeValToRGB')
ramp.color_ramp.elements[0].color = (.012,.29,.48,1)
ramp.color_ramp.elements[1].color = (.002,.004,.011,1)
ramp.color_ramp.elements.new(.38).color = (.007,.073,.144,1)
ramp.color_ramp.elements.new(.68).color = (.002,.012,.031,1)
nt.links.new(divide.outputs[0], ramp.inputs[0])
emit = nt.nodes.new('ShaderNodeEmission')
nt.links.new(ramp.outputs[0], emit.inputs[0])
nt.links.new(emit.outputs[0], nt.nodes.get('Material Output').inputs[0])

group = 'Distant'
stars = surface('Stardust', (.44,.72,.94), 0, .5, 1.8)
for _ in range(1000):
    ball(V((rng.uniform(-5.3, 5.3), 4, rng.uniform(-2.7, 2.7))),
         .0016 + .008*rng.random()**5, stars)
dust = mesh('Dust', stars, *parts[group, stars])
dust.visible_shadow = False

# Blender 5 uses a node-group output for the scene compositor.
tree = bpy.data.node_groups.new('Starlight', 'CompositorNodeTree')
scene.compositing_node_group = tree
tree.interface.new_socket(name='Image', in_out='OUTPUT', socket_type='NodeSocketColor')
layers = tree.nodes.new('CompositorNodeRLayers')
glare = tree.nodes.new('CompositorNodeGlare')
glare.inputs['Type'].default_value = 'Fog Glow'
glare.inputs['Quality'].default_value = 'High'
glare.inputs['Threshold'].default_value = 1.1
glare.inputs['Strength'].default_value = .98
glare.inputs['Size'].default_value = .48
tree.links.new(layers.outputs['Image'], glare.inputs['Image'])
tree.links.new(glare.outputs['Image'], tree.nodes.new('NodeGroupOutput').inputs[0])
scene.render.filepath = '/tmp/emblem-proof.png' if preview else str(OUT / 'hero-blender.png')
bpy.ops.render.render(write_still=True)
