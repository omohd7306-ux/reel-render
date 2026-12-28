# Tiny real-3D engine: moderngl (OpenGL 4.5, Mesa llvmpipe via EGL), HDR + shadows + fog + bloom + grade.
import math, os, numpy as np, moderngl
from PIL import Image, ImageDraw, ImageFont

OSC = int(os.environ.get('OUT_SCALE', '1'))
OUT_W, OUT_H = 1920 * OSC, 1080 * OSC
BAR = 131 * OSC
PIC_H = OUT_H - 2 * BAR          # 818 picture band (2.35:1)
RS = float(os.environ.get('RS', '0.6667'))   # scene render scale (0.6667 -> 1280x545)
SW, SH = int(OUT_W * RS) // 2 * 2, int(PIC_H * RS) // 2 * 2
FD = os.environ.get('FONT_DIR', '/workspace/work/fonts/')

ctx = moderngl.create_standalone_context(backend='egl')
ctx.enable(moderngl.DEPTH_TEST | moderngl.PROGRAM_POINT_SIZE)

# ---------------- math ----------------
def norm(v): v = np.asarray(v, np.float64); n = np.linalg.norm(v); return v / n if n > 1e-12 else v
def T(x=0, y=0, z=0):
    m = np.eye(4); m[:3, 3] = (x, y, z); return m
def S(x, y=None, z=None):
    if y is None: y = z = x
    return np.diag([x, y, z, 1.0])
def RX(a):
    c, s = math.cos(a), math.sin(a); m = np.eye(4); m[1, 1] = c; m[1, 2] = -s; m[2, 1] = s; m[2, 2] = c; return m
def RY(a):
    c, s = math.cos(a), math.sin(a); m = np.eye(4); m[0, 0] = c; m[0, 2] = s; m[2, 0] = -s; m[2, 2] = c; return m
def RZ(a):
    c, s = math.cos(a), math.sin(a); m = np.eye(4); m[0, 0] = c; m[0, 1] = -s; m[1, 0] = s; m[1, 1] = c; return m
def M(*ms):
    r = np.eye(4)
    for m in ms: r = r @ m
    return r
def look_at(eye, tgt, up=(0, 1, 0), roll=0.0):
    eye = np.asarray(eye, float); f = norm(np.asarray(tgt, float) - eye)
    if abs(np.dot(f, norm(up))) > 0.999: up = (0, 0, 1)
    r = norm(np.cross(f, up)); u = np.cross(r, f)
    if roll:
        c, s = math.cos(roll), math.sin(roll); r, u = r * c + u * s, -r * s + u * c
    m = np.eye(4); m[0, :3] = r; m[1, :3] = u; m[2, :3] = -f
    m[:3, 3] = -m[:3, :3] @ eye
    return m, r, u, f
def persp(fov, asp, n, f):
    t = 1 / math.tan(math.radians(fov) / 2); m = np.zeros((4, 4))
    m[0, 0] = t / asp; m[1, 1] = t; m[2, 2] = (f + n) / (n - f); m[2, 3] = 2 * f * n / (n - f); m[3, 2] = -1; return m
def ortho(l, r, b, t, n, f):
    m = np.eye(4); m[0, 0] = 2 / (r - l); m[1, 1] = 2 / (t - b); m[2, 2] = -2 / (f - n)
    m[0, 3] = -(r + l) / (r - l); m[1, 3] = -(t + b) / (t - b); m[2, 3] = -(f + n) / (f - n); return m
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)
def eio(x): x = clamp(x); return x * x * x * (x * (6 * x - 15) + 10)
def eout(x): x = clamp(x); return 1 - (1 - x) ** 3
def eback(x):
    x = clamp(x); c = 1.7; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def lerp(a, b, x): return a + (b - a) * x
def lerpv(a, b, x): return np.asarray(a, float) + (np.asarray(b, float) - np.asarray(a, float)) * x
def mat4f(m): return np.ascontiguousarray(np.asarray(m, np.float32).T).tobytes()   # column-major

# ---------------- shaders ----------------
VS = '''#version 330
uniform mat4 Mm; uniform mat4 VP; uniform mat4 LVP; uniform mat3 Nm; uniform float time; uniform int mode;
in vec3 in_pos; in vec3 in_nrm; in vec2 in_uv;
out vec3 wp; out vec3 wn; out vec2 uv; out vec4 lp;
void main(){
  vec3 p = in_pos;
  vec3 n = in_nrm;
  if(mode==7){ // water waves
    vec4 w0 = Mm*vec4(p,1.0);
    float h = 0.18*sin(w0.x*0.35+time*1.3)+0.12*sin(w0.z*0.5-time*1.7)+0.05*sin((w0.x+w0.z)*1.3+time*2.3);
    p.y += h;
    float dx = 0.18*0.35*cos(w0.x*0.35+time*1.3)+0.05*1.3*cos((w0.x+w0.z)*1.3+time*2.3);
    float dz = -0.12*0.5*cos(w0.z*0.5-time*1.7)+0.05*1.3*cos((w0.x+w0.z)*1.3+time*2.3);
    n = normalize(vec3(-dx,1.0,-dz));
  }
  vec4 w = Mm*vec4(p,1.0); wp = w.xyz; wn = normalize(Nm*n); uv = in_uv; lp = LVP*w; gl_Position = VP*w;
}'''
FS = '''#version 330
uniform vec3 col; uniform float emis; uniform float alpha; uniform int mode; uniform int texMode;
uniform sampler2D tex; uniform sampler2DShadow shad; uniform int useShadow;
uniform vec3 camPos; uniform vec3 sunDir; uniform vec3 sunCol; uniform vec3 skyCol; uniform vec3 gndCol;
uniform vec3 fogCol; uniform float fogD; uniform float fogH;
uniform int nL; uniform vec3 Lp[8]; uniform vec3 Lc[8]; uniform float Lr[8]; uniform vec3 Ld[8]; uniform float Lcs[8];
uniform float spec; uniform vec3 rimCol; uniform vec3 emisCol; uniform float time;
in vec3 wp; in vec3 wn; in vec2 uv; in vec4 lp;
out vec4 fc;
float shadowF(){
  if(useShadow==0) return 1.0;
  vec3 c = lp.xyz/lp.w*0.5+0.5;
  if(c.x<0.0||c.x>1.0||c.y<0.0||c.y>1.0||c.z>1.0) return 1.0;
  float s=0.0; vec2 ts = vec2(1.0/1536.0);
  for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++) s += texture(shad, vec3(c.xy+vec2(i,j)*ts, c.z-0.0015));
  return s/9.0;
}
vec3 applyFog(vec3 c, float d){
  float f = 1.0-exp(-d*fogD);
  float hf = fogH>0.0 ? clamp(exp(-max(wp.y,0.0)*fogH),0.0,1.0) : 1.0;
  return mix(c, fogCol, clamp(f*hf,0.0,1.0));
}
void main(){
  vec3 V = camPos-wp; float dist = length(V); V/=dist;
  vec3 N = normalize(wn);
  vec4 tx = vec4(1.0);
  if(texMode>0) tx = texture(tex, uv);
  float a = alpha;
  vec3 alb = col;
  if(texMode==1){ alb *= tx.rgb; a *= tx.a; }
  if(texMode==2){ a *= tx.r; if(a<0.02) discard; }
  if(mode==5){ // sky dome gradient
    float y = normalize(wp-camPos).y;
    vec3 c = mix(gndCol*0.25, skyCol, smoothstep(-0.15,0.6,y));
    fc = vec4(c,1.0); return;
  }
  if(mode==1){ // unlit / emissive
    vec3 c = alb*(1.0+emis);
    if(texMode==3) c += tx.rgb*emisCol;
    fc = vec4(applyFog(c,dist*0.6), a); return;
  }
  if(mode==2){ // additive glow: fresnel/beam; uv.y = axial 0..1
    float fr = abs(dot(normalize(wn),V));
    float ax = pow(clamp(1.0-uv.y,0.0,1.0),1.6);
    float g = (texMode==9) ? pow(1.0-fr,2.5) : fr*fr*ax;
    float ff = exp(-dist*fogD*0.35);
    fc = vec4(alb*g*a*ff, 1.0); return;
  }
  // lit
  float sh = shadowF();
  float ndl = max(dot(N,-sunDir),0.0);
  vec3 hemi = mix(gndCol, skyCol, N.y*0.5+0.5);
  vec3 lit = alb*(hemi + sunCol*ndl*sh);
  vec3 H = normalize(-sunDir+V);
  lit += sunCol*sh*spec*pow(max(dot(N,H),0.0),48.0);
  for(int i=0;i<nL;i++){
    vec3 L = Lp[i]-wp; float d = length(L); L/=d;
    float att = clamp(1.0-d/Lr[i],0.0,1.0); att*=att;
    if(Lcs[i]>-1.5){ float cs = dot(-L, Ld[i]); att *= smoothstep(Lcs[i], Lcs[i]+0.06, cs); }
    float nd = max(dot(N,L),0.0);
    vec3 H2 = normalize(L+V);
    lit += Lc[i]*att*(alb*nd + spec*pow(max(dot(N,H2),0.0),40.0));
  }
  lit += rimCol*pow(1.0-max(dot(N,V),0.0),3.0);
  lit += alb*emis;
  if(texMode==3) lit += tx.rgb*emisCol;
  fc = vec4(applyFog(lit,dist), a);
}'''
SVS = '''#version 330
uniform mat4 Mm; uniform mat4 LVP; in vec3 in_pos; void main(){ gl_Position = LVP*Mm*vec4(in_pos,1.0); }'''
SFS = '''#version 330
void main(){}'''
QVS = '''#version 330
in vec2 in_p; out vec2 v; void main(){ v = in_p*0.5+0.5; gl_Position = vec4(in_p,0.0,1.0); }'''
DOWN = '''#version 330
uniform sampler2D src; uniform float thr; in vec2 v; out vec4 fc;
void main(){ vec2 ts = 1.0/vec2(textureSize(src,0)); vec3 c = vec3(0.0);
 for(int i=-1;i<=1;i++) for(int j=-1;j<=1;j++) c += texture(src, v+vec2(i,j)*ts*1.5).rgb;
 c/=9.0; float l = max(max(c.r,c.g),c.b); fc = vec4(c*max(l-thr,0.0)/max(l,1e-4),1.0); }'''
BLUR = '''#version 330
uniform sampler2D src; uniform vec2 dir; in vec2 v; out vec4 fc;
void main(){ vec2 ts = dir/vec2(textureSize(src,0)); vec3 c = texture(src,v).rgb*0.227;
 c += (texture(src,v+ts*1.385).rgb+texture(src,v-ts*1.385).rgb)*0.316;
 c += (texture(src,v+ts*3.23).rgb+texture(src,v-ts*3.23).rgb)*0.070;
 fc = vec4(c,1.0); }'''
POST = '''#version 330
uniform sampler2D scene; uniform sampler2D bloom; uniform float bloomK; uniform float expo; uniform float frame;
uniform float fade; uniform vec3 tintS; uniform vec3 tintH; uniform float sat; uniform float grain; uniform float bar; uniform float vig;
uniform float flash; uniform vec3 flashCol; uniform float ca; uniform float gsz;
in vec2 v; out vec4 fc;
float hash(vec2 p){ return fract(sin(dot(p,vec2(12.9898,78.233))+frame*0.618)*43758.5453); }
vec3 aces(vec3 x){ return clamp((x*(2.51*x+0.03))/(x*(2.43*x+0.59)+0.14),0.0,1.0); }
void main(){
  float y = v.y; if(y<bar || y>1.0-bar){ fc=vec4(0,0,0,1); return; }
  vec2 p = vec2(v.x, (y-bar)/(1.0-2.0*bar));
  vec2 dc = p-0.5; float r2 = dot(dc,dc);
  vec3 c;
  c.r = texture(scene, p - dc*ca*r2).r; c.g = texture(scene, p).g; c.b = texture(scene, p + dc*ca*r2).b;
  c += texture(bloom, p).rgb*bloomK;
  c *= expo;
  c = aces(c);
  float l = dot(c, vec3(0.299,0.587,0.114));
  c = mix(vec3(l), c, sat);
  c += tintS*(1.0-smoothstep(0.0,0.45,l))*0.6 + tintH*smoothstep(0.45,1.0,l)*0.5;
  c = (c-0.5)*1.06+0.5;
  c *= 1.0 - vig*smoothstep(0.15, 0.75, r2*1.9);
  c = mix(c, flashCol, flash);
  c += (hash(floor(gl_FragCoord.xy/gsz))-0.5)*grain;
  c *= fade;
  fc = vec4(clamp(c,0.0,1.0),1.0);
}'''
prog = ctx.program(vertex_shader=VS, fragment_shader=FS)
sprog = ctx.program(vertex_shader=SVS, fragment_shader=SFS)
qd = ctx.program(vertex_shader=QVS, fragment_shader=DOWN)
qb = ctx.program(vertex_shader=QVS, fragment_shader=BLUR)
qp = ctx.program(vertex_shader=QVS, fragment_shader=POST)
quad_vbo = ctx.buffer(np.array([-1, -1, 3, -1, -1, 3], np.float32).tobytes())
q_vaos = {id(p): ctx.vertex_array(p, [(quad_vbo, '2f', 'in_p')]) for p in (qd, qb, qp)}
def U(p, k, v):
    if k in p: p[k].value = v

# ---------------- render targets ----------------
MSAA = int(os.environ.get('MSAA', '4'))
fb_ms = ctx.framebuffer(color_attachments=[ctx.renderbuffer((SW, SH), 4, samples=MSAA, dtype='f2')],
                        depth_attachment=ctx.depth_renderbuffer((SW, SH), samples=MSAA))
t_scene = ctx.texture((SW, SH), 4, dtype='f2'); t_scene.filter = (moderngl.LINEAR, moderngl.LINEAR); t_scene.repeat_x = t_scene.repeat_y = False
fb_scene = ctx.framebuffer(color_attachments=[t_scene])
BW, BH = SW // 4, SH // 4
t_b1 = ctx.texture((BW, BH), 4, dtype='f2'); t_b2 = ctx.texture((BW, BH), 4, dtype='f2')
for t in (t_b1, t_b2): t.filter = (moderngl.LINEAR, moderngl.LINEAR); t.repeat_x = t.repeat_y = False
fb_b1 = ctx.framebuffer(color_attachments=[t_b1]); fb_b2 = ctx.framebuffer(color_attachments=[t_b2])
t_out = ctx.renderbuffer((OUT_W, OUT_H), 3)
fb_out = ctx.framebuffer(color_attachments=[t_out])
SHAD = 1536
t_shadow = ctx.depth_texture((SHAD, SHAD)); t_shadow.compare_func = '<='; t_shadow.filter = (moderngl.LINEAR, moderngl.LINEAR)
t_shadow.repeat_x = t_shadow.repeat_y = False
fb_shadow = ctx.framebuffer(depth_attachment=t_shadow)
t_white = ctx.texture((1, 1), 4, bytes([255, 255, 255, 255]))

# ---------------- meshes ----------------
class Mesh:
    def __init__(self, data):
        data = np.ascontiguousarray(data, np.float32)
        self.n = len(data); self.vbo = ctx.buffer(data.tobytes())
        self.vao = ctx.vertex_array(prog, [(self.vbo, '3f 3f 2f', 'in_pos', 'in_nrm', 'in_uv')])
        self.svao = ctx.vertex_array(sprog, [(self.vbo, '3f 20x', 'in_pos')])
def flat_normals(d):
    p = d[:, :3].reshape(-1, 3, 3)
    n = np.cross(p[:, 1] - p[:, 0], p[:, 2] - p[:, 0]); n /= (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
    d = d.copy(); d[:, 3:6] = np.repeat(n, 3, 0); return d
def tris_from_grid(P, Nn, UV):
    # P: (a,b,3) grid -> triangles
    a, b = P.shape[:2]; out = []
    for arr in (P, Nn, UV):
        q00 = arr[:-1, :-1]; q10 = arr[1:, :-1]; q11 = arr[1:, 1:]; q01 = arr[:-1, 1:]
        t = np.stack([q00, q10, q11, q00, q11, q01], 2).reshape(-1, arr.shape[-1]); out.append(t)
    return np.concatenate(out, 1)
_mc = {}
def cached(key, fn):
    if key not in _mc: _mc[key] = Mesh(fn())
    return _mc[key]
def box_d(w=1, h=1, d=1, y0=False):
    x, y, z = w / 2, h / 2, d / 2
    F = [((0, 0, 1), [(-x, -y, z), (x, -y, z), (x, y, z), (-x, y, z)]), ((0, 0, -1), [(x, -y, -z), (-x, -y, -z), (-x, y, -z), (x, y, -z)]),
         ((1, 0, 0), [(x, -y, z), (x, -y, -z), (x, y, -z), (x, y, z)]), ((-1, 0, 0), [(-x, -y, -z), (-x, -y, z), (-x, y, z), (-x, y, -z)]),
         ((0, 1, 0), [(-x, y, z), (x, y, z), (x, y, -z), (-x, y, -z)]), ((0, -1, 0), [(-x, -y, -z), (x, -y, -z), (x, -y, z), (-x, -y, z)])]
    uvs = [(0, 0), (1, 0), (1, 1), (0, 1)]; out = []
    for n, q in F:
        for i in (0, 1, 2, 0, 2, 3):
            p = list(q[i]);
            if y0: p[1] += y
            out.append(p + list(n) + list(uvs[i]))
    return np.array(out, np.float32)
def box(): return cached('box', lambda: box_d())
def boxb(): return cached('boxb', lambda: box_d(y0=True))       # base at y=0
def cyl_d(seg=24, cap=True, r0=1.0, r1=1.0, flat=False):
    th = np.linspace(0, 2 * np.pi, seg + 1); out = []
    for i in range(seg):
        a, b = th[i], th[i + 1]
        P = [(r0 * math.cos(a), 0, r0 * math.sin(a)), (r0 * math.cos(b), 0, r0 * math.sin(b)), (r1 * math.cos(b), 1, r1 * math.sin(b)), (r1 * math.cos(a), 1, r1 * math.sin(a))]
        sl = (r0 - r1)
        Nn = [norm((math.cos(a), sl, math.sin(a))), norm((math.cos(b), sl, math.sin(b)))] ; Nn = [Nn[0], Nn[1], Nn[1], Nn[0]]
        U_ = [(i / seg, 0), ((i + 1) / seg, 0), ((i + 1) / seg, 1), (i / seg, 1)]
        for k in (0, 2, 1, 0, 3, 2): out.append(list(P[k]) + list(Nn[k]) + list(U_[k]))
        if cap:
            for (y, r, ny) in ((0, r0, -1), (1, r1, 1)):
                if r <= 0: continue
                tri = [(0, y, 0), (r * math.cos(a), y, r * math.sin(a)), (r * math.cos(b), y, r * math.sin(b))]
                if ny > 0: tri = [tri[0], tri[2], tri[1]]
                for p in tri: out.append(list(p) + [0, ny, 0] + [0.5 + p[0] * 0.5, 0.5 + p[2] * 0.5])
    d = np.array(out, np.float32)
    return flat_normals(d) if flat else d
def cyl(seg=24, flat=False): return cached(('cyl', seg, flat), lambda: cyl_d(seg, flat=flat))
def cone(seg=24, open_=False): return cached(('cone', seg, open_), lambda: cyl_d(seg, cap=not open_, r0=1.0, r1=0.0))
def beam(seg=28): # open cone apex at origin, opening along -y to radius 1 at y=-1, uv.y = axial
    def mk():
        th = np.linspace(0, 2 * np.pi, seg + 1); out = []
        for i in range(seg):
            a, b = th[i], th[i + 1]
            P = [(0, 0, 0), (math.cos(a), -1, math.sin(a)), (math.cos(b), -1, math.sin(b))]
            for k, p in enumerate(P):
                n = norm((p[0], 0.3, p[2])) if k else norm((math.cos((a + b) / 2), 0.3, math.sin((a + b) / 2)))
                out.append(list(p) + list(n) + [0, 0 if k == 0 else 1])
        return np.array(out, np.float32)
    return cached(('beam', seg), mk)
def sphere_d(a=32, b=16, flat=False):
    u = np.linspace(0, 1, a + 1); v = np.linspace(0, 1, b + 1)
    U_, V_ = np.meshgrid(u, v, indexing='ij')
    lon = (U_ - 0.5) * 2 * np.pi; lat = (V_ - 0.5) * np.pi
    P = np.stack([np.cos(lat) * np.sin(lon), np.sin(lat), np.cos(lat) * np.cos(lon)], -1)
    d = tris_from_grid(P, P, np.stack([U_, V_], -1)).astype(np.float32)
    # fix winding (outward CCW)
    d = d.reshape(-1, 3, 8)[:, [0, 2, 1]].reshape(-1, 8)
    return flat_normals(d) if flat else d
def sphere(a=32, b=16, flat=False): return cached(('sph', a, b, flat), lambda: sphere_d(a, b, flat))
def torus_d(R=1, r=0.25, a=32, b=12):
    u = np.linspace(0, 2 * np.pi, a + 1); v = np.linspace(0, 2 * np.pi, b + 1)
    U_, V_ = np.meshgrid(u, v, indexing='ij')
    P = np.stack([(R + r * np.cos(V_)) * np.cos(U_), r * np.sin(V_), (R + r * np.cos(V_)) * np.sin(U_)], -1)
    C = np.stack([R * np.cos(U_), 0 * U_, R * np.sin(U_)], -1); Nn = (P - C) / r
    d = tris_from_grid(P, Nn, np.stack([U_ / 6.283, V_ / 6.283], -1)).astype(np.float32)
    return d.reshape(-1, 3, 8)[:, [0, 2, 1]].reshape(-1, 8)
def torus(R=1, r=0.25): return cached(('tor', R, r), lambda: torus_d(R, r))
def plane_d(n=1):
    g = np.linspace(-0.5, 0.5, n + 1); X, Z = np.meshgrid(g, g, indexing='ij')
    P = np.stack([X, 0 * X, Z], -1); Nn = np.zeros_like(P); Nn[..., 1] = 1
    d = tris_from_grid(P, Nn, np.stack([X + 0.5, 0.5 - Z], -1)).astype(np.float32)
    return d.reshape(-1, 3, 8)[:, [0, 2, 1]].reshape(-1, 8)
def plane(n=1): return cached(('pl', n), lambda: plane_d(n))
def quad(): # XY quad facing +z, size 1, uv
    return cached('quad', lambda: np.array([[-.5, -.5, 0, 0, 0, 1, 0, 0], [.5, -.5, 0, 0, 0, 1, 1, 0], [.5, .5, 0, 0, 0, 1, 1, 1],
                                            [-.5, -.5, 0, 0, 0, 1, 0, 0], [.5, .5, 0, 0, 0, 1, 1, 1], [-.5, .5, 0, 0, 0, 1, 0, 1]], np.float32))
def lathe_d(prof, seg=32):
    # prof: list of (r, y)
    prof = np.array(prof, float); th = np.linspace(0, 2 * np.pi, seg + 1)
    R, TH = np.meshgrid(prof[:, 0], th, indexing='ij'); Y = np.repeat(prof[:, 1:2], seg + 1, 1)
    P = np.stack([R * np.cos(TH), Y, R * np.sin(TH)], -1)
    # normals from profile tangent
    dr = np.gradient(prof[:, 0]); dy = np.gradient(prof[:, 1])
    nr = dy; ny = -dr; ln = np.sqrt(nr ** 2 + ny ** 2) + 1e-9; nr /= ln; ny /= ln
    Nn = np.stack([nr[:, None] * np.cos(TH), np.repeat(ny[:, None], seg + 1, 1), nr[:, None] * np.sin(TH)], -1)
    UV = np.stack([TH / 6.283, np.repeat(np.linspace(0, 1, len(prof))[:, None], seg + 1, 1)], -1)
    return tris_from_grid(P, Nn, UV).astype(np.float32)
def tube_d(pts, r=0.02, seg=8):
    pts = np.asarray(pts, float); n = len(pts); out = []
    T_ = np.gradient(pts, axis=0); T_ /= (np.linalg.norm(T_, axis=1, keepdims=True) + 1e-12)
    ref = np.array([0, 1, 0.0]) if abs(T_[0][1]) < 0.9 else np.array([1, 0, 0.0])
    rings = []; nrms = []
    for i in range(n):
        ref = np.array([0, 1, 0.0]) if abs(T_[i][1]) < 0.9 else np.array([1, 0, 0.0])
        b1 = norm(np.cross(T_[i], ref)); b2 = np.cross(T_[i], b1)
        ring = []; nr = []
        for k in range(seg + 1):
            a = 2 * np.pi * k / seg; nn = b1 * math.cos(a) + b2 * math.sin(a); ring.append(pts[i] + nn * r); nr.append(nn)
        rings.append(ring); nrms.append(nr)
    P = np.array(rings); Nn = np.array(nrms)
    UV = np.stack(np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, seg + 1), indexing='ij')[::-1], -1)
    UV = np.stack([UV[..., 1], UV[..., 0]], -1)
    UV[..., 1] = np.linspace(0, 1, n)[:, None]  # uv.y = along
    return tris_from_grid(P, Nn, UV).astype(np.float32)

# ---------------- textures ----------------
_tc = {}
def tex_from_img(img, key=None, mip=True, repeat=False):
    if key is not None and key in _tc: return _tc[key]
    img = img.convert('RGBA'); t = ctx.texture(img.size, 4, img.transpose(Image.FLIP_TOP_BOTTOM).tobytes())
    if mip: t.build_mipmaps(); t.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR); t.anisotropy = 8
    t.repeat_x = t.repeat_y = repeat
    if key is not None:
        if len(_tc) > 400:
            for k in list(_tc)[:100]:
                if isinstance(k, tuple) and k and k[0] == 'txt': _tc.pop(k).release()
        _tc[key] = t
    return t
_fc = {}
def font(name, size):
    k = (name, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(FD + name, size)
    return _fc[k]
def text_tex(s, fname='Anton-Regular.ttf', size=160, pad=24):
    key = ('txt', s, fname, size)
    if key in _tc: return _tc[key], _tc[key + ('asp',)]
    f = font(fname, size); lines = s.split('\n')
    bbs = [f.getbbox(l) for l in lines]; lh = int(size * 1.08)
    w = max(b[2] - b[0] for b in bbs) + 2 * pad; h = lh * len(lines) + 2 * pad
    img = Image.new('L', (w, h), 0); dr = ImageDraw.Draw(img)
    for i, l in enumerate(lines):
        lw = dr.textlength(l, font=f)
        dr.text(((w - lw) / 2, pad + i * lh + lh / 2), l, font=f, fill=255, anchor='lm')
    t = tex_from_img(Image.merge('RGBA', (img, img, img, img)), key)
    _tc[key + ('asp',)] = w / h
    return t, w / h

# ---------------- scene ----------------
class Scene:
    def __init__(self):
        self.items = []; self.add_items = []; self.lights = []; self.ov_items = []; self.ov_mode = False
        self.eye = (0, 2, 8); self.tgt = (0, 1, 0); self.fov = 40; self.roll = 0.0; self.near = 0.1; self.far = 400
        self.sky = (0.05, 0.07, 0.11); self.gnd = (0.02, 0.02, 0.025); self.sun_dir = norm((-0.4, -1, -0.3)); self.sun = (0.0, 0.0, 0.0)
        self.fog = (0.03, 0.04, 0.06); self.fogd = 0.02; self.fogh = 0.0; self.clear = None
        self.shadow = False; self.shadow_c = (0, 0, 0); self.shadow_r = 30
        self.expo = 1.0; self.bloom = 0.8; self.bthr = 0.9; self.tintS = (0.0, 0.03, 0.05); self.tintH = (0.06, 0.03, 0.0); self.sat = 1.0
        self.grain = 0.06; self.vig = 0.55; self.fade = 1.0; self.flash = 0.0; self.flash_col = (1, 1, 1); self.ca = 0.012; self.time = 0.0
    def add(self, mesh, Mx, col=(0.8, 0.8, 0.8), mode=0, emis=0.0, alpha=1.0, tex=None, texMode=0, spec=0.15, rim=(0, 0, 0), emisCol=(0, 0, 0),
            cast=True, count=None, blend=None):
        it = dict(mesh=mesh, M=Mx, col=col, mode=mode, emis=emis, alpha=alpha, tex=tex, texMode=texMode, spec=spec, rim=rim, emisCol=emisCol, cast=cast, count=count)
        if self.ov_mode: self.ov_items.append(it); return it
        if mode == 2 or blend == 'add': self.add_items.append(it)
        elif alpha < 0.999 and texMode != 2: it['blend'] = 'alpha'; self.add_items.append(it)
        else: self.items.append(it)
        return it
    def light(self, p, c, r=10, d=None, cos=-2.0):
        if len(self.lights) < 8: self.lights.append((p, c, r, (0, -1, 0) if d is None else norm(d), cos))

def _set_item(it, VPb, LVPb):
    Mx = it['M']; prog['Mm'].write(mat4f(Mx))
    try: nm = np.linalg.inv(Mx[:3, :3]).T
    except np.linalg.LinAlgError: nm = np.eye(3)
    prog['Nm'].write(np.ascontiguousarray(np.asarray(nm, np.float32).T).tobytes())
    prog['col'].value = tuple(float(c) for c in it['col']); prog['emis'].value = float(it['emis']); prog['alpha'].value = float(it['alpha'])
    prog['mode'].value = it['mode']; prog['texMode'].value = it['texMode']; U(prog, 'spec', float(it['spec']))
    U(prog, 'rimCol', tuple(it['rim'])); U(prog, 'emisCol', tuple(it['emisCol']))
    (it['tex'] or t_white).use(0)

def render(sc, frame_no=0):
    asp = SW / SH
    V, r, u, f = look_at(sc.eye, sc.tgt, roll=sc.roll)
    P = persp(sc.fov, asp, sc.near, sc.far); VP = P @ V
    # shadow pass
    LVP = np.eye(4)
    if sc.shadow:
        c = np.asarray(sc.shadow_c, float); R = sc.shadow_r
        lv, *_ = look_at(c - np.asarray(sc.sun_dir) * R * 2, c, up=(0, 0, 1) if abs(sc.sun_dir[1]) > 0.95 else (0, 1, 0))
        LVP = ortho(-R, R, -R, R, 0.1, R * 4) @ lv
        fb_shadow.use(); fb_shadow.clear(depth=1.0); sprog['LVP'].write(mat4f(LVP))
        ctx.enable(moderngl.DEPTH_TEST | moderngl.CULL_FACE); ctx.cull_face = 'front'
        for it in sc.items:
            if it['cast'] and it['mode'] in (0, 7) and it['texMode'] != 2:
                sprog['Mm'].write(mat4f(it['M'])); it['mesh'].svao.render(moderngl.TRIANGLES, vertices=it['count'] or it['mesh'].n)
        ctx.disable(moderngl.CULL_FACE)
    fb_ms.use(); ctx.viewport = (0, 0, SW, SH)
    cl = sc.clear or sc.fog
    fb_ms.clear(cl[0], cl[1], cl[2], 1.0, depth=1.0)
    ctx.enable(moderngl.DEPTH_TEST)
    prog['VP'].write(mat4f(VP)); prog['LVP'].write(mat4f(LVP))
    prog['camPos'].value = tuple(map(float, sc.eye)); prog['sunDir'].value = tuple(map(float, norm(sc.sun_dir)))
    prog['sunCol'].value = tuple(sc.sun); prog['skyCol'].value = tuple(sc.sky); prog['gndCol'].value = tuple(sc.gnd)
    prog['fogCol'].value = tuple(sc.fog); prog['fogD'].value = float(sc.fogd); prog['fogH'].value = float(sc.fogh)
    U(prog, 'time', float(sc.time)); prog['useShadow'].value = 1 if sc.shadow else 0
    L = sc.lights + [((0, 0, 0), (0, 0, 0), 1, (0, -1, 0), -2.0)] * (8 - len(sc.lights))
    prog['nL'].value = len(sc.lights)
    prog['Lp'].write(np.array([l[0] for l in L], np.float32).tobytes()); prog['Lc'].write(np.array([l[1] for l in L], np.float32).tobytes())
    prog['Lr'].write(np.array([l[2] for l in L], np.float32).tobytes()); prog['Ld'].write(np.array([l[3] for l in L], np.float32).tobytes())
    prog['Lcs'].write(np.array([l[4] for l in L], np.float32).tobytes())
    prog['tex'].value = 0; prog['shad'].value = 1; t_shadow.use(1)
    ctx.enable_direct(0x809E)  # alpha to coverage
    for it in sc.items:
        _set_item(it, None, None); it['mesh'].vao.render(moderngl.TRIANGLES, vertices=it['count'] or it['mesh'].n)
    ctx.disable_direct(0x809E)
    # transparent / additive
    ctx.enable(moderngl.BLEND); ctx.depth_mask = False
    for it in sc.add_items:
        if it.get('blend') == 'alpha': ctx.blend_func = moderngl.SRC_ALPHA, moderngl.ONE_MINUS_SRC_ALPHA
        else: ctx.blend_func = moderngl.ONE, moderngl.ONE
        _set_item(it, None, None); it['mesh'].vao.render(moderngl.TRIANGLES, vertices=it['count'] or it['mesh'].n)
    ctx.depth_mask = True; ctx.disable(moderngl.BLEND)
    if sc.ov_items:
        fb_ms.color_mask = (False, False, False, False); fb_ms.use(); fb_ms.clear(depth=1.0); fb_ms.color_mask = (True, True, True, True); fb_ms.use()
        ctx.enable_direct(0x809E)
        for it in sc.ov_items:
            _set_item(it, None, None); it['mesh'].vao.render(moderngl.TRIANGLES, vertices=it['count'] or it['mesh'].n)
        ctx.disable_direct(0x809E)
    ctx.copy_framebuffer(fb_scene, fb_ms)
    # bloom
    ctx.disable(moderngl.DEPTH_TEST)
    fb_b1.use(); ctx.viewport = (0, 0, BW, BH); t_scene.use(0); qd['src'].value = 0; qd['thr'].value = float(sc.bthr); q_vaos[id(qd)].render()
    for _ in range(2):
        fb_b2.use(); t_b1.use(0); qb['src'].value = 0; qb['dir'].value = (1.0, 0.0); q_vaos[id(qb)].render()
        fb_b1.use(); t_b2.use(0); qb['dir'].value = (0.0, 1.0); q_vaos[id(qb)].render()
    fb_out.use(); ctx.viewport = (0, 0, OUT_W, OUT_H)
    t_scene.use(0); t_b1.use(1); qp['scene'].value = 0; qp['bloom'].value = 1
    for k, v in (('bloomK', sc.bloom), ('expo', sc.expo), ('frame', float(frame_no % 997)), ('fade', sc.fade), ('sat', sc.sat), ('grain', sc.grain),
                 ('bar', BAR / OUT_H), ('vig', sc.vig), ('flash', sc.flash), ('ca', sc.ca), ('gsz', 1.5 * OSC)):
        qp[k].value = float(v)
    qp['tintS'].value = tuple(sc.tintS); qp['tintH'].value = tuple(sc.tintH); qp['flashCol'].value = tuple(sc.flash_col)
    q_vaos[id(qp)].render()
    ctx.enable(moderngl.DEPTH_TEST)
    raw = fb_out.read(components=3, alignment=1)
    return np.frombuffer(raw, np.uint8).reshape(OUT_H, OUT_W, 3)[::-1]
