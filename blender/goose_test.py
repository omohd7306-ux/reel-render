# Old Hyderabad Haveli hook scene for reel-render
# Headless rendering with fast Cycles CPU + OpenImageDenoise
import bpy
import sys
import math
import os
import time

argv = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
if len(argv) < 3:
    print("Usage: blender -b scene.blend -P goose_test.py -- <start_frame> <end_frame> <out_dir>")
    sys.exit(1)

start, end, out = int(argv[0]), int(argv[1]), argv[2]
os.makedirs(out, exist_ok=True)

# Clean scene
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# Fast CPU path: Cycles with few samples + AI denoise
sc.render.engine = 'CYCLES'
sc.cycles.device = 'CPU'
sc.cycles.samples = int(os.environ.get('SAMPLES', '16'))
sc.cycles.use_adaptive_sampling = True
sc.cycles.use_denoising = True
sc.cycles.denoiser = 'OPENIMAGEDENOISE'
sc.cycles.max_bounces = 4
sc.render.use_persistent_data = True
sc.render.threads_mode = 'AUTO'
sc.render.resolution_x, sc.render.resolution_y = 720, 1280
sc.render.fps = 24
sc.render.image_settings.file_format = 'JPEG'

# World setup: deep nocturnal dark blue-black sky
w = bpy.data.worlds.new("HaveliNight")
sc.world = w
w.color = (0.003, 0.006, 0.018)

# Material helpers
def make_principled_mat(name, base_color, roughness=0.8, metallic=0.0):
    mat = bpy.data.materials.new(name=name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        if "Base Color" in bsdf.inputs:
            bsdf.inputs["Base Color"].default_value = tuple(base_color)[:4] + (1.0,)*(4-len(base_color))
        if "Roughness" in bsdf.inputs:
            bsdf.inputs["Roughness"].default_value = roughness
        if "Metallic" in bsdf.inputs:
            bsdf.inputs["Metallic"].default_value = metallic
    return mat

mat_stone = make_principled_mat("AgedStone", (0.05, 0.045, 0.042), roughness=0.85)
mat_floor = make_principled_mat("CourtyardPaving", (0.035, 0.032, 0.03), roughness=0.9)
mat_door_wood = make_principled_mat("DarkHaveliWood", (0.02, 0.015, 0.012), roughness=0.7)
mat_silhouette = make_principled_mat("SilhouetteBlack", (0.002, 0.002, 0.002), roughness=1.0)
mat_metal = make_principled_mat("RustedIron", (0.02, 0.02, 0.02), roughness=0.5, metallic=0.8)

# Warm glowing lantern glass material
mat_lantern_glass = bpy.data.materials.new(name="LanternGlass")
mat_lantern_glass.use_nodes = True
bsdf_glass = mat_lantern_glass.node_tree.nodes.get("Principled BSDF")
if bsdf_glass:
    if "Base Color" in bsdf_glass.inputs:
        bsdf_glass.inputs["Base Color"].default_value = (1.0, 0.65, 0.25, 1.0)
    if "Emission Color" in bsdf_glass.inputs:
        bsdf_glass.inputs["Emission Color"].default_value = (1.0, 0.6, 0.2, 1.0)
    elif "Emission" in bsdf_glass.inputs:
        bsdf_glass.inputs["Emission"].default_value = (1.0, 0.6, 0.2, 1.0)
    if "Emission Strength" in bsdf_glass.inputs:
        bsdf_glass.inputs["Emission Strength"].default_value = 8.0

# Thin ground fog material: fast semi-transparent cold emissive plane
mat_fog = bpy.data.materials.new(name="GroundMist")
mat_fog.use_nodes = True
nodes = mat_fog.node_tree.nodes
nodes.clear()
node_out = nodes.new(type='ShaderNodeOutputMaterial')
node_emit = nodes.new(type='ShaderNodeEmission')
node_emit.inputs['Color'].default_value = (0.16, 0.26, 0.42, 1.0)
node_emit.inputs['Strength'].default_value = 0.045
node_trans = nodes.new(type='ShaderNodeBsdfTransparent')
node_mix = nodes.new(type='ShaderNodeMixShader')
node_mix.inputs['Fac'].default_value = 0.88
mat_fog.node_tree.links.new(node_trans.outputs['BSDF'], node_mix.inputs[1])
mat_fog.node_tree.links.new(node_emit.outputs['Emission'], node_mix.inputs[2])
mat_fog.node_tree.links.new(node_mix.outputs['Shader'], node_out.inputs['Surface'])

def assign_mat(obj, mat):
    if obj.data.materials:
        obj.data.materials[0] = mat
    else:
        obj.data.materials.append(mat)

# 1. Courtyard Floor
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
assign_mat(bpy.context.object, mat_floor)

# 2. Colonnade Pillars & Arches (left and right sides of courtyard)
pillar_y_coords = [-3.0, -0.5, 2.0, 4.5]
for x_side in [-2.4, 2.4]:
    for py in pillar_y_coords:
        # Pillar shaft
        bpy.ops.mesh.primitive_cylinder_add(radius=0.18, depth=3.2, location=(x_side, py, 1.6))
        assign_mat(bpy.context.object, mat_stone)
        # Pillar capital
        bpy.ops.mesh.primitive_cube_add(size=1.0, location=(x_side, py, 3.25))
        cap = bpy.context.object
        cap.scale = (0.48, 0.48, 0.15)
        assign_mat(cap, mat_stone)

    # Longitudinal arch beam over the colonnade
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(x_side, 0.75, 3.4))
    beam = bpy.context.object
    beam.scale = (0.42, 8.5, 0.25)
    assign_mat(beam, mat_stone)

# 3. Back Wall & Doorway at y = 5.5
# Left wall section
bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-2.1, 5.5, 2.0))
w_left = bpy.context.object
w_left.scale = (2.4, 0.4, 4.0)
assign_mat(w_left, mat_stone)

# Right wall section
bpy.ops.mesh.primitive_cube_add(size=1.0, location=(2.1, 5.5, 2.0))
w_right = bpy.context.object
w_right.scale = (2.4, 0.4, 4.0)
assign_mat(w_right, mat_stone)

# Door header / upper wall
bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 5.5, 3.4))
w_top = bpy.context.object
w_top.scale = (1.8, 0.42, 1.2)
assign_mat(w_top, mat_stone)

# Door jambs / arch frame
bpy.ops.mesh.primitive_cube_add(size=1.0, location=(-0.85, 5.48, 1.4))
jamb_l = bpy.context.object
jamb_l.scale = (0.15, 0.45, 2.8)
assign_mat(jamb_l, mat_door_wood)

bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.85, 5.48, 1.4))
jamb_r = bpy.context.object
jamb_r.scale = (0.15, 0.45, 2.8)
assign_mat(jamb_r, mat_door_wood)

# Dark corridor back wall behind the doorway (prevents daylight leakage)
bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 7.5, 2.0))
back_wall = bpy.context.object
back_wall.scale = (8.0, 0.2, 4.0)
assign_mat(back_wall, mat_silhouette)

# 4. Thin Ground Fog (stacked emissive/transparent planes)
for fog_z in [0.08, 0.22, 0.38]:
    bpy.ops.mesh.primitive_plane_add(size=14, location=(0.0, 1.0, fog_z))
    assign_mat(bpy.context.object, mat_fog)

# 5. Hanging Lantern (chain + lamp body + glass)
# Hanging chain
bpy.ops.mesh.primitive_cylinder_add(radius=0.015, depth=1.1, location=(-0.85, 1.5, 2.85))
assign_mat(bpy.context.object, mat_metal)

# Lantern frame cap
bpy.ops.mesh.primitive_cone_add(radius1=0.22, depth=0.15, location=(-0.85, 1.5, 2.38))
assign_mat(bpy.context.object, mat_metal)

# Lantern glass core
bpy.ops.mesh.primitive_cylinder_add(radius=0.15, depth=0.32, location=(-0.85, 1.5, 2.15))
assign_mat(bpy.context.object, mat_lantern_glass)

# Warm Point Light inside lantern
bpy.ops.object.light_add(type='POINT', location=(-0.85, 1.5, 2.15))
lantern_light = bpy.context.object
lantern_light.data.color = (1.0, 0.55, 0.15)
lantern_light.data.shadow_soft_size = 0.12

# 6. Cold Blue Moonlight (Sun Light from high angle)
bpy.ops.object.light_add(type='SUN', location=(4.0, -3.0, 8.0), rotation=(math.radians(55), math.radians(15), math.radians(-32)))
moon_light = bpy.context.object
moon_light.data.color = (0.22, 0.48, 1.0)
moon_light.data.energy = 2.4

# 7. Dark Silhouette Figure in the Doorway
# Body / Kurta
bpy.ops.mesh.primitive_cylinder_add(radius=0.3, depth=1.45, location=(0.0, 5.65, 0.72))
fig_body = bpy.context.object
assign_mat(fig_body, mat_silhouette)

# Shoulders / Shawl
bpy.ops.mesh.primitive_cube_add(size=1.0, location=(0.0, 5.65, 1.35))
fig_shoulders = bpy.context.object
fig_shoulders.scale = (0.72, 0.32, 0.3)
assign_mat(fig_shoulders, mat_silhouette)

# Head
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.17, location=(0.0, 5.65, 1.68))
fig_head = bpy.context.object
assign_mat(fig_head, mat_silhouette)

# 8. Camera with Slow Push-In toward doorway
bpy.ops.object.camera_add(location=(0.0, -5.5, 1.7), rotation=(math.radians(88), 0, 0))
cam = bpy.context.object
sc.camera = cam

# Frame rendering loop
for f in range(start, end):
    sc.frame_set(f)

    # Slow camera push-in toward doorway (frame-deterministic)
    cam.location.y = -5.5 + f * 0.016
    cam.location.z = 1.7 + 0.012 * math.sin(f * 0.06)

    # Hanging lantern flicker (frame-deterministic pseudo-flicker)
    flicker = 150.0 + 55.0 * math.sin(f * 0.43) + 30.0 * math.sin(f * 1.27) + 22.0 * math.cos(f * 2.81) + (((f * 73) % 29) - 14) * 1.4
    lantern_light.data.energy = max(25.0, flicker)

    sc.render.filepath = f"{out}/f{f:05d}.jpg"
    t = time.time()
    bpy.ops.render.render(write_still=True)
    print('frame', f, round(time.time() - t, 2), 's', flush=True)

print("blender chunk done", start, end)
