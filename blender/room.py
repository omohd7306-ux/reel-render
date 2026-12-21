# 8 s horror shot: abandoned room at night, rocking chair rocks by itself, lamp dies, eyes in the mirror.
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hlib import *
TEST_MAP = globals().get('TEST_MAP')
start, end, out = args()
sc = setup((720, 1280), 24, samples=20)
hdri('moonless_golf', strength=0.25)

plaster = pbr('plastered_wall', scale=2.5, tint=(0.55, 0.5, 0.45))
planks = pbr('worn_planks', scale=2.5, tint=(0.7, 0.6, 0.5))
wood = pbr('worn_planks', scale=4, tint=(0.35, 0.28, 0.22), name='frame')

# room 6 x 6 x 3 (camera side open)
box((0, 0, -0.05), (6, 6, 0.1), planks, 0.0, 'floor')
box((0, 0, 3.05), (6, 6, 0.1), plaster, 0.0, 'ceiling')
box((0, 3.05, 1.5), (6, 0.1, 3.0), plaster, 0.0, 'back')
box((3.05, 0, 1.5), (0.1, 6, 3.0), plaster, 0.0, 'right')
# left wall with a window gap y 0.2..1.6, z 1.0..2.3
box((-3.05, -1.4, 1.5), (0.1, 3.2, 3.0), plaster, 0.0)
box((-3.05, 2.3, 1.5), (0.1, 1.4, 3.0), plaster, 0.0)
box((-3.05, 0.9, 0.5), (0.1, 1.4, 1.0), plaster, 0.0)
box((-3.05, 0.9, 2.65), (0.1, 1.4, 0.7), plaster, 0.0)
for y in (0.45, 0.9, 1.35): box((-3.05, y, 1.65), (0.06, 0.05, 1.3), wood, 0.0)   # bars
box((-3.05, 0.9, 1.65), (0.06, 1.4, 0.05), wood, 0.0)
box((-2.98, 0.9, 1.0), (0.2, 1.5, 0.06), wood, 0.01)  # sill

chair = model('Rockingchair_01', (0.2, 1.1, 0), rot_z=math.radians(-20))
model('WoodenTable_01', (1.5, 0.5, 0), rot_z=math.radians(8))
model('vintage_oil_lamp', (1.0, 0.45, 0.55))
model('wooden_bookshelf_worn', (1.9, 2.7, 0))
model('ornate_mirror_01', (-0.9, 2.97, 0.95), scale=1.5)
model('vintage_suitcase', (-2.0, 2.3, 0), rot_z=math.radians(15))
model('brass_diya_lantern', (-0.8, 0.4, 0))

# lights
sun = moon(strength=7, color=(0.55, 0.7, 1.0)); aim(sun, (5.0, 1.6, -3.6)); sun.location = (-6, 0.9, 4)
flame_mat = flat((1, 0.6, 0.2), 0.3, emit=(1.0, 0.5, 0.15), strength=40, name='flame')
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.018, location=(1.0, 0.45, 0.92)); bpy.context.object.scale = (1, 1, 1.8)
bpy.context.object.data.materials.append(flame_mat)
lamp = point((1.0, 0.45, 0.97), 90, (1.0, 0.5, 0.17), 0.05, 'lamp')
diya = point((-0.8, 0.4, 0.2), 4, (1.0, 0.55, 0.2), 0.03, 'diya')
point((0, -2.5, 2.2), 30, (0.5, 0.6, 0.9), 1.0, 'fill')
spot((-1.5, 2.7, 2.6), (0.2, 1.1, 0.7), energy=120, color=(0.55, 0.7, 1.0), angle=30, name='rim')

# dust in the moonbeam
random.seed(4); dust_mat = flat((1, 1, 1), 0.5, emit=(0.7, 0.8, 1.0), strength=0.8, name='dust'); dust = []
for i in range(45):
    p = (random.uniform(-2.8, -0.8), random.uniform(0.2, 1.6), random.uniform(0.2, 1.9))
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=0.003, location=p)
    o = bpy.context.object; o.data.materials.append(dust_mat); o.visible_shadow = False; dust.append((o, p, random.random()*6.28))

# eyes in the mirror
eye_mat = flat((1, 1, 1), 0.3, emit=(0.8, 0.95, 1.0), strength=0, name='eyes')
for dx in (-0.045, 0.045):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.014, location=(-0.9+dx, 2.91, 1.05)); bpy.context.object.data.materials.append(eye_mat)

sc.view_settings.exposure = 1.2
cam = camera((0.5, -3.4, 1.35), (0.15, 1.2, 0.75), lens=28, fstop=2.4)
post(0.9)
ebsdf = eye_mat.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']
fbsdf = flame_mat.node_tree.nodes['Principled BSDF'].inputs['Emission Strength']

def update(f):
    cam_move(cam, f, 0, 191, (0.5, -3.4, 1.35), (0.3, -1.7, 1.2), (0.15, 1.2, 0.75), (-0.2, 1.6, 0.95), shake=0.006,
             focus_pt=(0.2, 1.1, 0.6))
    amp = math.radians(7) * (1 if f < 140 else max(0, 1 - (f-140)/14))
    chair.rotation_euler[0] = amp * math.sin(f * 2*math.pi/46)
    v = 0.85 + 0.15*math.sin(f*1.3) + 0.08*math.sin(f*5.1)
    if 120 <= f < 160: v *= 0.2 if (f*13) % 7 < 3 else 1.0
    if f >= 160: v = 0
    lamp.data.energy = 90*v; fbsdf.default_value = 40*v
    ebsdf.default_value = 0 if f < 168 else min(12, (f-168)*1.5)
    for o, p, ph in dust:
        o.location = (p[0] + 0.05*math.sin(f*0.03+ph), p[1] + 0.04*math.cos(f*0.025+ph), p[2] + 0.06*math.sin(f*0.02+ph*2))

render(start, end, out, update, TEST_MAP)
