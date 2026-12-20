# Minimal spooky test scene, rendered headless with Eevee.
import bpy, sys, math
argv = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else []
start, end, out = int(argv[0]), int(argv[1]), argv[2]
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
import os, time
# Fast CPU path: Cycles with few samples + AI denoise (GitHub runners have no GPU)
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
sc.render.fps = 30
sc.render.image_settings.file_format = 'JPEG'
bpy.ops.mesh.primitive_plane_add(size=40)
bpy.ops.mesh.primitive_cube_add(size=4, location=(0, 6, 2))
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.6, location=(0, 2, 1.6))
ghost = bpy.context.object
bpy.ops.object.light_add(type='POINT', location=(0, 3, 4)); bpy.context.object.data.energy = 600; bpy.context.object.data.color = (0.5, 0.7, 1)
bpy.ops.object.camera_add(location=(0, -8, 2.2), rotation=(math.radians(84), 0, 0)); sc.camera = bpy.context.object
w = bpy.data.worlds.new("w"); sc.world = w; w.color = (0.01, 0.01, 0.03)
for f in range(start, end):
    sc.frame_set(f)
    ghost.location.z = 1.6 + 0.4 * math.sin(f / 8)
    sc.render.filepath = f"{out}/f{f:05d}.jpg"
    t=time.time(); bpy.ops.render.render(write_still=True); print('frame',f,round(time.time()-t,2),'s', flush=True)
print("blender chunk done", start, end)
