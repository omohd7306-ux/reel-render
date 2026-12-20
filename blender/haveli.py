# Reference scene built with hlib: old Hyderabad haveli courtyard at night, shadow figure in the doorway.
# Agents: copy this structure. Real textures + HDRI + volumetric fog + warm/cold light + backlit silhouette + slow push-in.
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hlib import *

start, end, out = args()
sc = setup((720, 1280), 24)
hdri('courtyard_night', strength=0.35, rot=1.2)

stone = pbr('cobblestone_floor_001', scale=6, tint=(0.8, 0.78, 0.75))
plaster = pbr('plastered_wall', scale=2, tint=(0.75, 0.68, 0.58))
brick = pbr('red_brick_03', scale=3, tint=(0.7, 0.6, 0.55))
wood = pbr('worn_planks', scale=1.5, tint=(0.5, 0.4, 0.3))
void = flat((0.0, 0.0, 0.0), 1.0, name='void')

# floor + back wall with a doorway (gap) and arch above it
box((0, 0, -0.05), (16, 24, 0.1), stone, 0.0, 'floor')
box((-3.6, 6, 2.6), (5.2, 0.6, 5.2), plaster, 0.03, 'wallL')
box((3.6, 6, 2.6), (5.2, 0.6, 5.2), plaster, 0.03, 'wallR')
box((0, 6, 4.4), (2.0, 0.6, 1.6), plaster, 0.03, 'lintel')
arch((0, 5.68, 3.0), span=1.9, thick=0.22, depth=0.25, mat=brick)
box((0, 6.6, 1.8), (2.4, 0.4, 3.6), void, 0.0, 'darkness')
box((-0.55, 5.72, 1.6), (0.9, 0.08, 3.1), wood, 0.01, 'doorL'); bpy.context.object.rotation_euler[2] = math.radians(-55)
box((0, 5.6, 0.08), (2.4, 0.9, 0.16), stone, 0.02, 'step')

# colonnades left and right with Mughal arches
for side in (-1, 1):
    for i, y in enumerate((-4, -1, 2)):
        pillar((side*3.2, y), h=3.6, r=0.24, mat=plaster)
        if i < 2: arch((side*3.2, y+1.5, 3.4), span=3.0, thick=0.3, depth=0.5, mat=plaster)
    box((side*3.2, -1, 3.95), (0.7, 9.0, 0.5), plaster, 0.02)
    box((side*5.0, 0, 2.2), (0.4, 14, 4.4), brick, 0.0)

# props: old charpai frame and a broken pot
box((-1.8, 1.5, 0.35), (1.0, 1.9, 0.08), wood, 0.01)
for dx in (-0.45, 0.45):
    for dy in (-0.9, 0.9): box((-1.8+dx, 1.5+dy, 0.17), (0.08, 0.08, 0.34), wood, 0.0)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.28, location=(2.1, 0.5, 0.25)); bpy.context.object.data.materials.append(brick)

# lights: cold moon, warm lantern, cold backlight behind the figure (silhouette pop), faint fill
moon(strength=0.9)
lant = lantern((-1.2, -1.2, 2.6), energy=180)
spot((0, 9, 3.2), (0, 5.6, 1.4), energy=900, color=(0.55, 0.7, 1.0), angle=40, name='backlight')
point((0, -6, 2.5), 15, (0.5, 0.6, 0.9), 1.5, 'fill')

parts, eyes = figure((0, 5.9, 0.16), h=1.85)
fog((16, 24, 6), (0, 0, 3), density=0.03, color=(0.6, 0.7, 0.85))
ground_mist(z=0.12, size=18, strength=0.15)

cam = camera((0.3, -9.5, 1.55), (0, 5.8, 1.6), lens=30, fstop=2.2)
post(0.8)

def update(f):
    cam_move(cam, f, start=0, end=72, p0=(0.3, -9.5, 1.55), p1=(0.1, -4.2, 1.6),
             t0=(0, 5.8, 1.6), t1=(0, 5.8, 1.7), shake=0.01, focus_pt=(0, 5.9, 1.6))
    flicker(f, lant, amt=0.4, seed=3)
    if eyes: eyes.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0 if f < 30 else min(25, (f-30)*3)

render(start, end, out, update)
