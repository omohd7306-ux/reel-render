import bpy,math,random,sys,os,time
import numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));sys.path.insert(0,os.getcwd())
from shots import *
from mathutils import Matrix,noise,Vector
D=os.getcwd()
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
R=random.Random(7)
def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return [x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in c]
MC={}
def mat(name,c1,c2=None,scale=3,stretch=(1,1,1),vcol=False,rand=.0,trans=0,emit=0):
    if name in MC:return MC[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links
    n.clear();o=n.new('ShaderNodeOutputMaterial');d=n.new('ShaderNodeBsdfDiffuse')
    c=n.new('ShaderNodeRGB');c.outputs[0].default_value=(*lin(c1),1);src=c.outputs[0]
    if c2:
        tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=stretch
        nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=scale;nz.inputs['Detail'].default_value=3
        r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.38;r.color_ramp.elements[1].position=.62
        r.color_ramp.elements[0].color=(*lin(c1),1);r.color_ramp.elements[1].color=(*lin(c2),1)
        l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],nz.inputs['Vector']);l.new(nz.outputs[0],r.inputs[0]);src=r.outputs[0]
    if vcol:
        a=n.new('ShaderNodeVertexColor');a.layer_name='c';src=a.outputs[0]
    if rand:
        oi=n.new('ShaderNodeObjectInfo');h=n.new('ShaderNodeHueSaturation');mr=n.new('ShaderNodeMapRange')
        mr.inputs[3].default_value=1-rand;mr.inputs[4].default_value=1+rand
        l.new(oi.outputs['Random'],mr.inputs[0]);l.new(mr.outputs[0],h.inputs['Value'])
        m2=n.new('ShaderNodeMapRange');m2.inputs[3].default_value=.5-rand*.09;m2.inputs[4].default_value=.5+rand*.07
        l.new(oi.outputs['Random'],m2.inputs[0]);l.new(m2.outputs[0],h.inputs['Hue']);l.new(src,h.inputs['Color']);src=h.outputs[0]
    l.new(src,d.inputs[0]);out=d.outputs[0];flip=None
    if vcol:
        g=n.new('ShaderNodeNewGeometry');mm=n.new('ShaderNodeMath');mm.operation='MULTIPLY_ADD';mm.inputs[1].default_value=-2;mm.inputs[2].default_value=1;l.new(g.outputs['Backfacing'],mm.inputs[0])
        vm=n.new('ShaderNodeVectorMath');vm.operation='SCALE';l.new(g.outputs['Normal'],vm.inputs[0]);l.new(mm.outputs[0],vm.inputs['Scale']);flip=vm.outputs[0];l.new(flip,d.inputs['Normal'])
    if trans:
        t=n.new('ShaderNodeBsdfTranslucent');l.new(src,t.inputs[0]);mx=n.new('ShaderNodeMixShader');mx.inputs[0].default_value=trans
        l.new(out,mx.inputs[1]);l.new(t.outputs[0],mx.inputs[2]);out=mx.outputs[0]
    l.new(out,o.inputs[0]);MC[name]=m;return m
def mesh(name,V,F,mats,mi=None,col=None,nrm=None,smooth=False):
    me=bpy.data.meshes.new(name);me.from_pydata([tuple(v) for v in V],[],F)
    for m in mats:me.materials.append(m)
    if mi is not None:me.polygons.foreach_set('material_index',mi)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(F))
    if col is not None:
        a=me.color_attributes.new('c','FLOAT_COLOR','POINT');a.data.foreach_set('color',np.asarray(col,dtype=np.float32).ravel())
    me.update()
    if nrm is not None:me.normals_split_custom_set_from_vertices([tuple(v) for v in nrm])
    return me
def put(me,loc=(0,0,0),rz=0,s=1,rx=0,ry=0):
    o=bpy.data.objects.new(me.name,me);o.location=loc;o.rotation_euler=(rx,ry,rz);o.scale=(s,s,s) if not hasattr(s,'__len__') else s
    sc.collection.objects.link(o);return o
def tube(V,F,pts,rad,n=7,flare=None):
    b=len(V);k=len(pts);pts=[np.array(p,float) for p in pts]
    for i,p in enumerate(pts):
        d=pts[min(i+1,k-1)]-pts[max(i-1,0)];d/=np.linalg.norm(d)+1e-9
        a=np.cross(d,[.13,1,.07]);a/=np.linalg.norm(a);c=np.cross(d,a)
        for j in range(n):
            t=2*math.pi*j/n;r=rad[i]*(1+(.28*math.cos(t*3+1) if flare and i<flare else 0))
            V.append(p+r*(a*math.cos(t)+c*math.sin(t)))
    for i in range(k-1):
        for j in range(n):
            q=b+i*n+j;w=b+i*n+(j+1)%n;F.append((q,w,w+n,q+n))
def leafcol(r,pal):
    c=np.array(lin(r.choice(pal)))*r.uniform(.8,1.2);return (*c,1)
LP=['#4fa226','#3b8c22','#68bb30','#327a28','#86c93a']
def leaf(V,F,C,N,r,p,out,size,pal,cen,narrow=.45,down=0):
    d=np.array([r.gauss(0,1),r.gauss(0,1),r.gauss(0,1)-down]);d/=np.linalg.norm(d)
    s=np.cross(d,[r.gauss(0,1),r.gauss(0,1),r.gauss(0,1)]);s/=np.linalg.norm(s)
    k=np.cross(d,s)*size*.10
    b=len(V);V+= [p,p+d*size*.28+s*size*narrow*.8,p+d*size*.62+s*size*narrow*.72+k,p+d*size*1.05+k*2.2,p+d*size*.62-s*size*narrow*.72+k,p+d*size*.28-s*size*narrow*.8];F.append((b,b+1,b+2,b+3,b+4,b+5))
    c=leafcol(r,pal);C+=[c]*6;N+=[out]*6
def tree(seed,h=9,trunk=.32,clear=.45,npuff=13,nl=110,pr=1.35,ls=.42,pal=LP,spread=2.6):
    r=random.Random(seed);V=[];F=[];lean=np.array([r.uniform(-.4,.4),r.uniform(-.4,.4),0])
    P0=[np.array([0,0,-.2]),np.array([0,0,.35]),np.array([0,0,1.1])]+[np.array([0,0,h*t])+lean*t*t+np.array([r.uniform(-.08,.08),r.uniform(-.08,.08),0]) for t in(.3,.5,.7,.88)]
    tube(V,F,P0,[trunk*1.9,trunk*1.25,trunk,trunk*.85,trunk*.65,trunk*.42,trunk*.15],9,flare=2)
    tips=[]
    for i in range(npuff):
        t=clear+(1-clear)*(i+.5)/npuff*.95;a=i*2.4+r.uniform(-.4,.4);st=np.array([0,0,h*t*.88])+lean*t*t
        L=spread*(1.05-.55*abs(t-.62)/.4)*r.uniform(.75,1.15);e=st+np.array([math.cos(a)*L,math.sin(a)*L,r.uniform(.5,1.5)])
        m=(st+e)/2+np.array([0,0,-.15]);tube(V,F,[st,m,e],[trunk*.32,trunk*.2,trunk*.06],5);tips.append(e)
        if i%2==0:
            e2=m+np.array([math.cos(a+.9)*L*.5,math.sin(a+.9)*L*.5,.7]);tube(V,F,[m,e2],[trunk*.16,trunk*.04],4);tips.append(e2)
    tips.append(np.array([0,0,h*.95])+lean)
    nb=len(F);C=[(1,1,1,1)]*len(V);N=[(0,0,1)]*len(V);cen=np.array([0,0,h*.62])
    # trunk normals
    me0=bpy.data.meshes.new('x');me0.from_pydata([tuple(v) for v in V],[],F);me0.update();N=[tuple(v.normal) for v in me0.vertices]
    for tp in tips:
        for _ in range(nl):
            d=np.array([r.gauss(0,1),r.gauss(0,1),r.gauss(0,.75)]);d/=np.linalg.norm(d);p=tp+d*pr*r.uniform(.55,1.05)
            o=.6*d+.4*(p-cen)/np.linalg.norm(p-cen)+np.array([0,0,.25]);o/=np.linalg.norm(o);leaf(V,F,C,N,r,p,tuple(o),ls*r.uniform(.7,1.3),pal,cen)
    return mesh('tree%d'%seed,V,F,[mat('bark','#8a5a3a','#5d3a2a',2.2,(3,3,.35)),mat('leaf','#ffffff',vcol=True,rand=.22,trans=.3)],[0]*nb+[1]*(len(F)-nb),C,N,True)
def grass(seed,n=55,rad=.3,h=(.16,.42),pal=('#4fae1e','#3b9a1c','#6cc22c','#2f8a1e'),w=.013):
    r=random.Random(seed);V=[];F=[];C=[];N=[]
    for i in range(n):
        x,y,a=r.gauss(0,rad*.6),r.gauss(0,rad*.6),r.uniform(0,6.28);H=r.uniform(*h);dx,dy=math.cos(a),math.sin(a);b=len(V);k=H*r.uniform(.15,.5);q=r.uniform(0,6.28);lx,ly=math.cos(q)*k,math.sin(q)*k
        V+=[np.array([x-w*dx,y-w*dy,0]),np.array([x+w*dx,y+w*dy,0]),np.array([x+w*.7*dx+lx*.35,y+w*.7*dy+ly*.35,H*.6]),np.array([x-w*.7*dx+lx*.35,y-w*.7*dy+ly*.35,H*.6]),np.array([x+lx,y+ly,H])]
        F+=[(b,b+1,b+2,b+3),(b+3,b+2,b+4)];c=np.array(lin(r.choice(pal)))
        C+=[(*c*.45,1)]*2+[(*c,1)]*2+[(*np.minimum(c*1.35,1),1)];N+=[(0,0,1)]*5
    return mesh('grass%d'%seed,V,F,[mat('grass','#ffffff',vcol=True,rand=.18,trans=.25)],None,C,N,True)
def flower(seed,col,h=.35,n=7):
    r=random.Random(seed);V=[];F=[];C=[];N=[]
    for i in range(n):
        x,y=r.gauss(0,.22),r.gauss(0,.22);H=h*r.uniform(.7,1.2);g=(*lin('#3c8a22'),1);b=len(V)
        V+=[np.array([x-.006,y,0]),np.array([x+.006,y,0]),np.array([x+.004,y,H]),np.array([x-.004,y,H])];F.append((b,b+1,b+2,b+3));C+=[g]*4;N+=[(0,0,1)]*4
        for j in range(6):
            a=j*math.pi/3;d=np.array([math.cos(a),math.sin(a)*.8,.45]);s=np.array([-math.sin(a),math.cos(a),0]);p=np.array([x,y-.0,H]);b=len(V)
            V+=[p,p+d*.045+s*.022,p+d*.08,p+d*.045-s*.022];F.append((b,b+1,b+2,b+3));C+=[(*lin(col),1)]*4;N+=[(0,-.4,.9)]*4
    return mesh('fl%d'%seed,V,F,[mat('grass','#ffffff',vcol=True,rand=.18,trans=.25)],None,C,N,True)
BP=['#5fb02a','#7cc436','#4b9a26','#94cf3f']
def bamboo(seed,n,h,rad,leaves,tr=.035,ls=.34):
    r=random.Random(seed);V=[];F=[];T=[]
    for i in range(n):
        x,y=r.gauss(0,rad),r.gauss(0,rad);H=h*r.uniform(.7,1.1);lx,ly=r.gauss(0,.12)*H,r.gauss(0,.12)*H;k=max(3,int(H/.45));pts=[];rd=[]
        for j in range(k+1):
            t=j/k;p=np.array([x+lx*t*t,y+ly*t*t,H*t]);
            pts+=[p-np.array([0,0,.012]),p,p+np.array([0,0,.012])];q=tr*(1-.6*t);rd+=[q,q*1.35,q]
        tube(V,F,pts,rd,6)
        for _ in range(leaves):
            t=r.uniform(.3,1.02);T.append((np.array([x+lx*t*t,y+ly*t*t,H*t]),H))
    nb=len(F);me0=bpy.data.meshes.new('x');me0.from_pydata([tuple(v) for v in V],[],F);me0.update();N=[tuple(v.normal) for v in me0.vertices];C=[(1,1,1,1)]*len(V)
    for p,H in T:
        a=r.uniform(0,6.28);d=np.array([math.cos(a),math.sin(a),.25])*H*.14*r.uniform(.3,1);q=p+d
        for _ in range(4):leaf(V,F,C,N,r,q+np.array([r.gauss(0,.05),r.gauss(0,.05),0])*H*.4,(.25*math.cos(a),.25*math.sin(a),.93),ls*r.uniform(.7,1.2),BP,None,.13,.5)
    return mesh('bam%d'%seed,V,F,[mat('culm','#8fae3a','#6f9430',3),mat('leaf','#ffffff',vcol=True,rand=.22,trans=.3)],[0]*nb+[1]*(len(F)-nb),C,N,True)
def rock(seed,c1='#a39a8c',c2='#7d766c'):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1);o=bpy.context.object;me=o.data
    for v in me.vertices:v.co*=1+.45*noise.noise(v.co*1.1+Vector((seed*3.1,0,0)));v.co.z*=.6
    me.materials.append(mat('rock'+c1,c1,c2,2));bpy.data.objects.remove(o);return me
def box(l,w,h,m,loc,rz=0,rx=0,ry=0):
    V=[(x*l/2,y*w/2,z*h/2) for x in(-1,1) for y in(-1,1) for z in(-1,1)];F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    return put(mesh('box',V,F,[m]),loc,rz,1,rx,ry)
def ground(sx,sy,x0,y0,nx,ny,fn,m):
    V=[];F=[]
    for j in range(ny+1):
        for i in range(nx+1):
            x=x0+sx*i/nx;y=y0+sy*j/ny;V.append((x,y,fn(x,y)))
    for j in range(ny):
        for i in range(nx):a=j*(nx+1)+i;F.append((a,a+1,a+nx+2,a+nx+1))
    return put(mesh('gnd',V,F,[m],smooth=True))
def hills(y,amp,m,seed,x=420,dep=90):
    ground(2*x,dep,-x,y,120,14,lambda a,b:-1+amp*math.sin(math.pi*min(1,(b-y)/dep))*(.55+.8*abs(noise.noise(Vector((a*.012,seed,0))))+.25*noise.noise(Vector((a*.05,b*.05,seed)))),m)
def scatter(meshes,n,xr,yr,fn=None,s=(.8,1.2),rej=None,mind=0):
    P=[]
    t=0
    while len(P)<n and t<n*40:
        t+=1;x,y=R.uniform(*xr),R.uniform(*yr)
        if rej and rej(x,y):continue
        if mind and any((x-a)**2+(y-b)**2<mind*mind for a,b in P):continue
        P.append((x,y));put(R.choice(meshes),(x,y,fn(x,y) if fn else 0),R.uniform(0,6.28),R.uniform(*s))
    return P
flat=lambda x,y:0
def brick(name,c1,c2,mort,scale=1,bw=.5,rh=.25,ms=.02,uv=True,rot=0):
    if name in MC:return MC[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;n.clear()
    o=n.new('ShaderNodeOutputMaterial');d=n.new('ShaderNodeBsdfDiffuse');b=n.new('ShaderNodeTexBrick');tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,rot)
    b.inputs['Color1'].default_value=(*lin(c1),1);b.inputs['Color2'].default_value=(*lin(c2),1);b.inputs['Mortar'].default_value=(*lin(mort),1)
    b.inputs['Scale'].default_value=scale;b.inputs['Mortar Size'].default_value=ms;b.inputs['Brick Width'].default_value=bw;b.inputs['Row Height'].default_value=rh
    l.new(tc.outputs['UV' if uv else 'Object'],mp.inputs[0]);l.new(mp.outputs[0],b.inputs['Vector'])
    nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.7;l.new(tc.outputs['Object'],nz.inputs['Vector']);mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=.3;mr.inputs[2].default_value=.7;mr.inputs[3].default_value=.72;mr.inputs[4].default_value=1.2;l.new(nz.outputs[0],mr.inputs[0])
    h=n.new('ShaderNodeHueSaturation');l.new(mr.outputs[0],h.inputs['Value']);l.new(b.outputs[0],h.inputs['Color']);l.new(h.outputs[0],d.inputs[0]);l.new(d.outputs[0],o.inputs[0]);MC[name]=m;return m
def quad(pts,m,uvs=None):
    me=mesh('q',pts,[(0,1,2,3)],[m])
    if uvs:
        u=me.uv_layers.new()
        for i,c in enumerate(uvs):u.data[i].uv=c
    return put(me)
def emit(name,c,s):
    if name in MC:return MC[name]
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;n.clear();o=n.new('ShaderNodeOutputMaterial');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*lin(c),1);e.inputs[1].default_value=s;m.node_tree.links.new(e.outputs[0],o.inputs[0]);MC[name]=m;return m
def lamp(x,y,z,e,c=(1,.62,.28),r=.12):
    l=bpy.data.lights.new('p','POINT');l.energy=e;l.color=c;l.shadow_soft_size=r;o=bpy.data.objects.new('p',l);o.location=(x,y,z);sc.collection.objects.link(o)
_UM={}
def ball(x,y,z,r,m,sz=1):
    k=('b',m.name)
    if k not in _UM:
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=1);o=bpy.context.object;me=o.data;me.materials.append(m)
        for p in me.polygons:p.use_smooth=True
        bpy.data.objects.remove(o);_UM[k]=me
    return put(_UM[k],(x,y,z),0,(r,r,r*sz))
def cyl(x,y,z,r,h,m,n=14,r2=None):
    q=round((r if r2 is None else r2)/r,3);k=('c',m.name,n,q)
    if k not in _UM:
        bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=1,radius2=q,depth=1);o=bpy.context.object;me=o.data;me.materials.append(m);bpy.data.objects.remove(o);_UM[k]=me
    return put(_UM[k],(x,y,z+h/2),0,(r,r,h))
def imgplane(png,x,y,z,w,h,rz=0):
    im=bpy.data.images.load(D+'/'+png);m=bpy.data.materials.new(png);m.use_nodes=True;n=m.node_tree.nodes;t=n.new('ShaderNodeTexImage');t.image=im;p=n['Principled BSDF'];p.inputs['Roughness'].default_value=1;m.node_tree.links.new(t.outputs[0],p.inputs['Base Color'])
    me=mesh('img',[(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[(0,1,2,3)],[m]);uv=me.uv_layers.new()
    for i,c in enumerate([(0,0),(1,0),(1,1),(0,1)]):uv.data[i].uv=c
    return put(me,(x,y,z),rz)
def bw(name,c1,c2,mort,ax,bwid=.42,rh=.14,ms=.012):
    """brick on vertical walls. ax: 'yz' or 'xz' using object coordinates"""
    if name in MC:return MC[name]
    m=brick(name,c1,c2,mort,1,bwid,rh,ms,False);n=m.node_tree.nodes;l=m.node_tree.links;tc=[q for q in n if q.type=='TEX_COORD'][0];b=[q for q in n if q.type=='TEX_BRICK'][0]
    s=n.new('ShaderNodeSeparateXYZ');c=n.new('ShaderNodeCombineXYZ');l.new(tc.outputs['Object'],s.inputs[0]);l.new(s.outputs['Y' if ax=='yz' else 'X'],c.inputs[0]);l.new(s.outputs['Z'],c.inputs[1]);l.new(c.outputs[0],b.inputs['Vector']);return m
def setup(samples=12,scale=100):
    sc.render.engine='CYCLES';c=sc.cycles;c.samples=samples;c.use_adaptive_sampling=False;c.use_denoising=True;c.max_bounces=3;c.diffuse_bounces=2;c.transmission_bounces=2;c.transparent_max_bounces=2;c.caustics_reflective=False;c.caustics_refractive=False
    c.sample_clamp_indirect=3;sc.render.use_persistent_data=True;sc.render.film_transparent=True;sc.render.resolution_x=W;sc.render.resolution_y=H;sc.render.resolution_percentage=scale
    sc.view_settings.view_transform='Standard';sc.view_layers[0].use_pass_z=True
    cd=bpy.data.cameras.new('c');cd.sensor_fit='VERTICAL';cd.clip_end=3000;cd.clip_start=.05;o=bpy.data.objects.new('c',cd);sc.collection.objects.link(o);sc.camera=o
def aim(s,f):
    C,r,u,fw,foc,vf=cam(s,f);M=Matrix(((r[0],u[0],-fw[0],C[0]),(r[1],u[1],-fw[1],C[1]),(r[2],u[2],-fw[2],C[2]),(0,0,0,1)));sc.camera.matrix_world=M;sc.camera.data.angle=math.radians(vf)

def sun(energy=4.1,c=(1,.93,.78),amb=(.55,.66,1),ambs=.85,ang=.01):
    l=bpy.data.lights.new('s','SUN');l.energy=energy;l.color=c;l.angle=ang
    o=bpy.data.objects.new('s',l);o.rotation_euler=Vector(SUN).to_track_quat('Z','Y').to_euler();sc.collection.objects.link(o)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;b=w.node_tree.nodes['Background'];b.inputs[0].default_value=(*amb,1);b.inputs[1].default_value=ambs
def main(BUILD,VAR=None,samples=10):
    st,mode=sys.argv[1],sys.argv[2];only=sys.argv[3].split(',') if len(sys.argv)>3 else None
    t=time.time();BUILD[st]();setup(samples if mode=='full' else 8,100 if mode=='full' else 50);print('BUILD',time.time()-t,flush=True)
    for s in SH:
        if s.set!=st or (only and s.id not in only):continue
        ks=keys(s) if mode=='full' else [round(s.f0+(s.f1-s.f0)*q) for q in(0,.4,1)]
        if mode=='full' and s.id in os.environ.get('LASTK','').split(','):ks=ks[-2:]
        for var in(('','c') if getattr(s,'cut',None) and VAR else ('',)):
            if VAR:VAR(var)
            for f in ks:
                fn=f'{D}/keys/{s.id}{var}_{f:05d}.exr' if mode=='full' else f'{D}/prev/{s.id}{var}_{f:05d}.png'
                if mode=='full' and os.path.exists(fn):continue
                aim(s,f);i=sc.render.image_settings
                if mode=='full':
                    if hasattr(i,'media_type'):i.media_type='MULTI_LAYER_IMAGE'
                    i.file_format='OPEN_EXR_MULTILAYER';i.color_depth='16';i.exr_codec='ZIP'
                else:i.file_format='PNG'
                t=time.time();sc.render.filepath=fn+('.tmp.exr' if mode=='full' else '');bpy.ops.render.render(write_still=True)
                if mode=='full':os.rename(fn+'.tmp.exr',fn)
                print('DONE',s.id+var,f,round(time.time()-t,1),flush=True)
