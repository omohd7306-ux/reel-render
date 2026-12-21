# hlib.py - horror Blender helper library (Blender 4.5, Cycles CPU on GitHub runners)
# Use: import sys,os; sys.path.insert(0, os.path.dirname(__file__)); from hlib import *
# Every animated value must be a function of frame f only.
import bpy, bmesh, math, os, sys, time, urllib.request, random
from mathutils import Vector

PH = '/tmp/ph'  # Poly Haven download cache (CC0 assets, free)
UA = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) reel-render/1.0'}
def _get(url, timeout=30):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout).read()

def args():
    a = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else ['0', '1', '/tmp/out']
    return int(a[0]), int(a[1]), a[2]

def setup(res=(720, 1280), fps=24, samples=None):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    sc.render.engine = 'CYCLES'
    sc.cycles.device = 'CPU'
    sc.cycles.samples = int(samples or os.environ.get('SAMPLES', '24'))
    sc.cycles.use_adaptive_sampling = True
    sc.cycles.adaptive_threshold = 0.05
    sc.cycles.use_denoising = True
    sc.cycles.denoiser = 'OPENIMAGEDENOISE'
    sc.cycles.max_bounces = 4; sc.cycles.diffuse_bounces = 2; sc.cycles.glossy_bounces = 2
    sc.cycles.transmission_bounces = 2; sc.cycles.volume_bounces = 0
    sc.cycles.volume_step_rate = 4.0; sc.cycles.volume_max_steps = 48
    sc.cycles.blur_glossy = 1.0; sc.cycles.caustics_reflective = False; sc.cycles.caustics_refractive = False
    sc.render.use_persistent_data = True
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.fps = fps
    sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 92
    try:
        sc.view_settings.view_transform = 'AgX'
        sc.view_settings.look = 'AgX - Punchy'
    except Exception:
        sc.view_settings.view_transform = 'Filmic'
    sc.view_settings.exposure = 0.0
    return sc

def dl(url):
    os.makedirs(PH, exist_ok=True)
    p = os.path.join(PH, url.split('/')[-1])
    if not os.path.exists(p):
        for i in range(3):
            try:
                open(p, 'wb').write(_get(url, 60)); break
            except Exception as e:
                print('dl retry', url, e); time.sleep(2)
    return p

def hdri(name='courtyard_night', strength=0.6, rot=0.0, tint=(0.75, 0.85, 1.0)):
    """Real night sky/environment from Poly Haven (e.g. courtyard_night, cobblestone_street_night, moonless_golf, dikhololo_night)."""
    sc = bpy.context.scene
    w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True
    nt = w.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputWorld')
    bg = nt.nodes.new('ShaderNodeBackground'); bg.inputs['Strength'].default_value = strength
    env = nt.nodes.new('ShaderNodeTexEnvironment')
    try:
        env.image = bpy.data.images.load(dl(f'https://dl.polyhaven.org/file/ph-assets/HDRIs/hdr/1k/{name}_1k.hdr'))
    except Exception as e:
        print('hdri fail', e)
    mp = nt.nodes.new('ShaderNodeMapping'); tc = nt.nodes.new('ShaderNodeTexCoord')
    mp.inputs['Rotation'].default_value[2] = rot
    mix = nt.nodes.new('ShaderNodeMixRGB'); mix.blend_type = 'MULTIPLY'; mix.inputs['Fac'].default_value = 1.0
    mix.inputs['Color2'].default_value = (*tint, 1)
    nt.links.new(tc.outputs['Generated'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], env.inputs['Vector'])
    nt.links.new(env.outputs['Color'], mix.inputs['Color1']); nt.links.new(mix.outputs['Color'], bg.inputs['Color'])
    nt.links.new(bg.outputs['Background'], out.inputs['Surface'])
    return w

def pbr(asset='rock_wall_08', scale=2.0, tint=(1, 1, 1), rough_mul=1.0, name=None):
    """Real CC0 Poly Haven texture: e.g. rock_wall_08, brick_wall_001, plastered_wall, cobblestone_floor_001, wood_planks, rusty_metal."""
    m = bpy.data.materials.new(name or asset); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (scale, scale, scale)
    nt.links.new(tc.outputs['UV'], mp.inputs['Vector'])
    import json
    try: files = json.loads(_get(f'https://api.polyhaven.com/files/{asset}'))
    except Exception as e: print('ph api fail', e); files = {}
    keys = {'diff': 'Diffuse', 'rough': 'Rough', 'nor_gl': 'nor_gl'}
    def tex(sfx, non_color):
        t = nt.nodes.new('ShaderNodeTexImage')
        try:
            t.image = bpy.data.images.load(dl(files[keys[sfx]]['1k']['jpg']['url']))
            if non_color: t.image.colorspace_settings.name = 'Non-Color'
        except Exception as e:
            print('tex fail', sfx, e); return None
        nt.links.new(mp.outputs['Vector'], t.inputs['Vector']); return t
    d = tex('diff', False)
    if d:
        mix = nt.nodes.new('ShaderNodeMixRGB'); mix.blend_type = 'MULTIPLY'; mix.inputs['Fac'].default_value = 1
        mix.inputs['Color2'].default_value = (*tint, 1)
        nt.links.new(d.outputs['Color'], mix.inputs['Color1']); nt.links.new(mix.outputs['Color'], b.inputs['Base Color'])
    r = tex('rough', True)
    if r:
        mt = nt.nodes.new('ShaderNodeMath'); mt.operation = 'MULTIPLY'; mt.inputs[1].default_value = rough_mul
        nt.links.new(r.outputs['Color'], mt.inputs[0]); nt.links.new(mt.outputs['Value'], b.inputs['Roughness'])
    n = tex('nor_gl', True)
    if n:
        nm = nt.nodes.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = 1.2
        nt.links.new(n.outputs['Color'], nm.inputs['Color']); nt.links.new(nm.outputs['Normal'], b.inputs['Normal'])
    return m

def flat(color=(0.02, 0.02, 0.02), rough=0.8, emit=None, strength=0.0, name='flat'):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color[:3], 1); b.inputs['Roughness'].default_value = rough
    if emit:
        b.inputs['Emission Color'].default_value = (*emit[:3], 1); b.inputs['Emission Strength'].default_value = strength
    return m

def _finish(o, mat, bevel=0.0, uv=True):
    if uv:
        bpy.context.view_layer.objects.active = o
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
        bpy.ops.uv.cube_project(cube_size=1.0); bpy.ops.object.mode_set(mode='OBJECT')
    if bevel > 0:
        md = o.modifiers.new('bev', 'BEVEL'); md.width = bevel; md.segments = 2
    if mat: o.data.materials.append(mat)
    for p in o.data.polygons: p.use_smooth = False
    return o

def box(loc, size, mat=None, bevel=0.02, name='box'):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o = bpy.context.object; o.name = name
    o.scale = size; bpy.ops.object.transform_apply(scale=True)
    return _finish(o, mat, bevel)

def pillar(loc, h=4.0, r=0.28, mat=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=r, depth=h, location=(loc[0], loc[1], h/2))
    o = _finish(bpy.context.object, mat, 0.0)
    box((loc[0], loc[1], 0.15), (r*2.6, r*2.6, 0.3), mat); box((loc[0], loc[1], h-0.12), (r*2.6, r*2.6, 0.24), mat)
    return o

def arch(center, span=2.4, thick=0.35, depth=0.5, mat=None, along_y=False):
    """Half-round arch. Default spans along X (a doorway in a wall facing the camera); along_y=True for a colonnade running away from camera."""
    bpy.ops.mesh.primitive_torus_add(major_radius=span/2, minor_radius=thick/2, major_segments=32, minor_segments=8,
                                     location=center, rotation=(math.pi/2, 0, math.pi/2 if along_y else 0))
    o = bpy.context.object
    bpy.context.view_layer.update()
    bm = bmesh.new(); bm.from_mesh(o.data)
    mw = o.matrix_world
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if (mw @ v.co).z < center[2] - 0.01], context='VERTS')
    bm.to_mesh(o.data); bm.free()
    o.scale = (1, 1, depth/thick)
    return _finish(o, mat, 0.0)

def fog(size=(30, 30, 6), center=(0, 0, 3), density=0.035, color=(0.55, 0.65, 0.8)):
    """Volumetric fog box. VERY SLOW on CPU (about 6x render time). Only for 1-2 hero shots; default to ground_mist()."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=center); o = bpy.context.object; o.scale = size; o.name = 'fog'
    m = bpy.data.materials.new('fog'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); v = nt.nodes.new('ShaderNodeVolumePrincipled')
    v.inputs['Density'].default_value = density; v.inputs['Color'].default_value = (*color, 1)
    v.inputs['Anisotropy'].default_value = 0.3
    nt.links.new(v.outputs['Volume'], out.inputs['Volume']); o.data.materials.append(m)
    o.visible_shadow = False
    return o

def ground_mist(z=0.15, size=30, strength=0.25, color=(0.5, 0.6, 0.75)):
    """Cheap low-lying mist sheets (emissive, transparent)."""
    objs = []
    for i, h in enumerate((z, z+0.25, z+0.5)):
        bpy.ops.mesh.primitive_plane_add(size=size, location=(0, 0, h)); o = bpy.context.object
        m = bpy.data.materials.new(f'mist{i}'); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
        out = nt.nodes.new('ShaderNodeOutputMaterial'); mix = nt.nodes.new('ShaderNodeMixShader')
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); em = nt.nodes.new('ShaderNodeEmission')
        em.inputs['Color'].default_value = (*color, 1); em.inputs['Strength'].default_value = strength
        noise = nt.nodes.new('ShaderNodeTexNoise'); noise.inputs['Scale'].default_value = 1.5 + i
        ramp = nt.nodes.new('ShaderNodeValToRGB'); ramp.color_ramp.elements[0].position = 0.45; ramp.color_ramp.elements[1].position = 0.9
        mt = nt.nodes.new('ShaderNodeMath'); mt.operation = 'MULTIPLY'; mt.inputs[1].default_value = 0.35
        nt.links.new(noise.outputs['Fac'], ramp.inputs['Fac']); nt.links.new(ramp.outputs['Color'], mt.inputs[0])
        nt.links.new(mt.outputs['Value'], mix.inputs['Fac']); nt.links.new(tr.outputs[0], mix.inputs[1])
        nt.links.new(em.outputs[0], mix.inputs[2]); nt.links.new(mix.outputs[0], out.inputs['Surface'])
        o.data.materials.append(m); o.visible_shadow = False; objs.append(o)
    return objs

def point(loc, energy=300, color=(1.0, 0.55, 0.2), radius=0.1, name='pt'):
    bpy.ops.object.light_add(type='POINT', location=loc); l = bpy.context.object; l.name = name
    l.data.energy = energy; l.data.color = color; l.data.shadow_soft_size = radius; return l

def spot(loc, target, energy=2000, color=(0.6, 0.75, 1.0), angle=35, name='spot'):
    bpy.ops.object.light_add(type='SPOT', location=loc); l = bpy.context.object; l.name = name
    l.data.energy = energy; l.data.color = color; l.data.spot_size = math.radians(angle); l.data.spot_blend = 0.6
    aim(l, target); return l

def moon(rot=(math.radians(55), 0, math.radians(-35)), strength=0.6, color=(0.55, 0.7, 1.0)):
    bpy.ops.object.light_add(type='SUN', rotation=rot); l = bpy.context.object
    l.data.energy = strength; l.data.color = color; l.data.angle = math.radians(1.5); return l

def lantern(loc, energy=250, chain=1.2):
    """Hanging brass lantern with warm glass + real light. Returns (light, glass_mat) for flicker()."""
    metal = flat((0.08, 0.06, 0.03), 0.45, name='brass')
    glass = flat((1, 0.6, 0.25), 0.2, emit=(1.0, 0.55, 0.18), strength=12, name='lglass')
    x, y, z = loc
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.16, depth=0.32, location=(x, y, z)); g = bpy.context.object; g.data.materials.append(glass)
    bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.24, depth=0.18, location=(x, y, z+0.25)); bpy.context.object.data.materials.append(metal)
    box((x, y, z-0.19), (0.34, 0.34, 0.05), metal, 0.0)
    bpy.ops.mesh.primitive_cylinder_add(vertices=6, radius=0.012, depth=chain, location=(x, y, z+0.34+chain/2)); bpy.context.object.data.materials.append(metal)
    l = point((x, y, z), energy, (1.0, 0.52, 0.18), 0.12, 'lantern')
    return l, glass, energy

def flicker(f, lant, amt=0.35, seed=1):
    l, glass, base = lant
    v = 1 - amt/2 + amt*(0.5*math.sin(f*1.7+seed) + 0.3*math.sin(f*4.3+seed*2) + 0.2*math.sin(f*9.1+seed*3)+0.5)/1.5
    if (f*7+seed) % 53 < 2: v *= 0.35   # occasional near-dropout = scare beat
    l.data.energy = base*v
    glass.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 12*v

def figure(loc, h=1.8, eyes=True, face_y=-1):
    """Shadow entity: tall dark silhouette, thin limbs, optional glowing eyes. face_y=-1 faces -Y (toward default camera)."""
    dark = flat((0.005, 0.005, 0.006), 0.9, name='shadow')
    x, y, z = loc; parts = []
    bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=0.22, depth=h*0.55, location=(x, y, z+h*0.5)); parts.append(bpy.context.object)
    bpy.context.object.scale = (1, 0.6, 1)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=8, radius=0.13, location=(x, y, z+h*0.86)); parts.append(bpy.context.object)
    bpy.context.object.scale = (1, 1, 1.25)
    for s in (-1, 1):
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.05, depth=h*0.45, location=(x+s*0.27, y, z+h*0.5), rotation=(0, s*0.08, 0)); parts.append(bpy.context.object)
        bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.07, depth=h*0.5, location=(x+s*0.1, y, z+h*0.25)); parts.append(bpy.context.object)
    for p in parts: p.data.materials.append(dark)
    eye_mat = None
    if eyes:
        eye_mat = flat((1, 1, 1), 0.3, emit=(0.85, 0.95, 1.0), strength=25, name='eyes')
        for s in (-1, 1):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=8, ring_count=6, radius=0.018, location=(x+s*0.045, y+face_y*0.12, z+h*0.87))
            bpy.context.object.data.materials.append(eye_mat)
    return parts, eye_mat

def aim(obj, target):
    d = Vector(target) - obj.location
    obj.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def camera(loc, target, lens=32, fstop=2.0, focus=None):
    bpy.ops.object.camera_add(location=loc); c = bpy.context.object
    c.data.lens = lens; c.data.sensor_width = 36
    c.data.dof.use_dof = True; c.data.dof.aperture_fstop = fstop
    c.data.dof.focus_distance = (Vector(focus or target) - Vector(loc)).length
    aim(c, target); bpy.context.scene.camera = c
    return c

def cam_move(c, f, start, end, p0, p1, t0, t1, shake=0.012, focus_pt=None):
    """Ease-in-out move from p0->p1 looking t0->t1 over frames start..end, plus handheld shake."""
    u = min(1, max(0, (f-start)/max(1, end-start))); u = u*u*(3-2*u)
    p = Vector(p0).lerp(Vector(p1), u); t = Vector(t0).lerp(Vector(t1), u)
    p += Vector((shake*math.sin(f*0.37), shake*0.6*math.sin(f*0.23+1), shake*0.8*math.sin(f*0.31+2)))
    c.location = p; aim(c, t)
    c.data.dof.focus_distance = (Vector(focus_pt or t) - p).length

def post(glow=0.7):
    """Compositor: soft glow on lights. Grain/vignette/captions are added later in ffmpeg."""
    sc = bpy.context.scene; sc.use_nodes = True; nt = sc.node_tree
    for n in list(nt.nodes): nt.nodes.remove(n)
    rl = nt.nodes.new('CompositorNodeRLayers'); comp = nt.nodes.new('CompositorNodeComposite')
    try:
        g = nt.nodes.new('CompositorNodeGlare')
        try: g.glare_type = 'FOG_GLOW'
        except Exception: pass
        for k, v in (('Threshold', 0.8), ('Strength', glow), ('Size', 0.6)):
            if k in g.inputs: g.inputs[k].default_value = v
        if hasattr(g, 'threshold'): g.threshold = 0.8
        if hasattr(g, 'size'): g.size = 8
        nt.links.new(rl.outputs['Image'], g.inputs['Image']); nt.links.new(g.outputs['Image'], comp.inputs['Image'])
    except Exception as e:
        print('glare skipped', e); nt.links.new(rl.outputs['Image'], comp.inputs['Image'])

def render(start, end, out, update, frame_map=None):
    sc = bpy.context.scene
    fl = [frame_map[i] for i in range(start, end) if i < len(frame_map)] if frame_map else range(start, end)
    for f in fl:
        sc.frame_set(f); update(f)
        sc.render.filepath = f"{out}/f{f:05d}.jpg"
        t = time.time(); bpy.ops.render.render(write_still=True)
        print('frame', f, round(time.time()-t, 2), 's', flush=True)
    print('chunk done', start, end)

def model(asset, loc=(0, 0, 0), rot_z=0.0, scale=1.0, res='1k'):
    """Import a real CC0 Poly Haven glTF model (e.g. Rockingchair_01, vintage_oil_lamp, ornate_mirror_01,
    WoodenTable_01, wooden_bookshelf_worn, vintage_suitcase, brass_diya_lantern, old_bed_frame). Returns a parent empty."""
    import json
    files = json.loads(_get(f'https://api.polyhaven.com/files/{asset}'))
    g = files['gltf'][res]['gltf']
    d = os.path.join(PH, 'm_' + asset); os.makedirs(d, exist_ok=True)
    gp = os.path.join(d, g['url'].split('/')[-1])
    if not os.path.exists(gp): open(gp, 'wb').write(_get(g['url'], 60))
    for rel, inf in g.get('include', {}).items():
        p = os.path.join(d, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
        if not os.path.exists(p): open(p, 'wb').write(_get(inf['url'], 60))
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=gp)
    new = [o for o in bpy.data.objects if o not in before]
    e = bpy.data.objects.new(asset, None); bpy.context.scene.collection.objects.link(e)
    for o in new:
        if o.parent is None: o.parent = e
    e.location = loc; e.rotation_euler[2] = rot_z; e.scale = (scale, scale, scale)
    return e
