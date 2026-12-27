import os; HERE=os.path.dirname(os.path.abspath(__file__))
import bpy, math, os
from mathutils import Vector, Euler, Matrix
S=None
def hexc(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple((x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4) for x in c)+(1,)
def start(scale=2.5, elev=22, look=(0,0,0), res=256, samples=48, catcher=-1.0, key=1.0, azim=0):
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True); _m.clear()
    S=bpy.context.scene; S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=samples; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    c.max_bounces=8; c.transparent_max_bounces=12; c.transmission_bounces=8; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=4
    c.use_adaptive_sampling=True; c.adaptive_threshold=.03; c.film_transparent_glass=True
    S.render.film_transparent=True; S.render.resolution_x=S.render.resolution_y=res; S.render.threads_mode='AUTO'
    S.view_settings.view_transform='Standard'; S.view_settings.look='None'; S.render.image_settings.file_format='PNG'; S.render.image_settings.color_mode='RGBA'
    w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; nt=w.node_tree; bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground')
    out=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld')
    tc=nt.nodes.new('ShaderNodeTexCoord'); sx=nt.nodes.new('ShaderNodeSeparateXYZ'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-1
    cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color=hexc('#94688f'); cr.color_ramp.elements[1].color=hexc('#f4fbff'); 
    nt.links.new(tc.outputs['Generated'],sx.inputs[0]); nt.links.new(sx.outputs[2],mr.inputs[0]); nt.links.new(mr.outputs[0],cr.inputs[0]); nt.links.new(cr.outputs[0],bg.inputs[0]); nt.links.new(bg.outputs[0],out.inputs[0])
    bg.inputs[1].default_value=.5
    def area(loc,size,power,col):
        d=bpy.data.lights.new('a','AREA'); d.size=size; d.energy=power*key; d.color=hexc(col)[:3]; o=bpy.data.objects.new('a',d); S.collection.objects.link(o); o.location=Vector(loc)+Vector(look)
        o.rotation_euler=(Vector(look)-o.location).to_track_quat('-Z','Y').to_euler()
    area((-3.2,-4,5),2.2,360,'#ffe9c4'); area((4.5,-3,1.5),4,60,'#ffd9e6'); area((2.5,4,4),2.5,430,'#bfe4ff'); area((-4,3,1),2,90,'#ffe3b0')
    cd=bpy.data.cameras.new('c'); cd.type='ORTHO'; cd.ortho_scale=scale; cam=bpy.data.objects.new('c',cd); S.collection.objects.link(cam); S.camera=cam
    e=math.radians(elev); a=math.radians(azim); v=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))*12; cam.location=Vector(look)+v; cam.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler(); cd.clip_end=60
    if catcher is not None:
        bpy.ops.mesh.primitive_plane_add(size=30,location=(0,0,catcher)); bpy.context.object.is_shadow_catcher=True
_m={}
def mat(col,rough=.32,metal=0,coat=.5,sss=0,glass=0,emit=0,ior=1.4,col2=None,grad=None,alpha=1,bump=0,bscale=8,dots=None):
    k=(col,rough,metal,coat,sss,glass,emit,ior,col2,grad,alpha,bump,bscale,dots)
    if k in _m: return _m[k]
    m=bpy.data.materials.new('m'); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); I=b.inputs
    I['Base Color'].default_value=hexc(col); I['Roughness'].default_value=rough; I['Metallic'].default_value=metal; I['Coat Weight'].default_value=coat; I['Coat Roughness'].default_value=.12; I['IOR'].default_value=ior
    if sss: I['Subsurface Weight'].default_value=sss; I['Subsurface Radius'].default_value=(.35,.16,.1); I['Subsurface Scale'].default_value=.25
    if glass: I['Transmission Weight'].default_value=glass
    if emit: I['Emission Color'].default_value=hexc(col); I['Emission Strength'].default_value=emit
    if alpha<1: I['Alpha'].default_value=alpha
    if col2:   # vertical blend in world z between grad=(z0,z1)
        g=nt.nodes.new('ShaderNodeNewGeometry'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); r=nt.nodes.new('ShaderNodeMapRange'); r.inputs[1].default_value,r.inputs[2].default_value=grad or (-1,1)
        x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=hexc(col); x.inputs[7].default_value=hexc(col2)
        nt.links.new(g.outputs['Position'],s.inputs[0]); nt.links.new(s.outputs[2],r.inputs[0]); nt.links.new(r.outputs[0],x.inputs[0]); nt.links.new(x.outputs[2],I['Base Color'])
        if emit: nt.links.new(x.outputs[2],I['Emission Color'])
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=bscale; bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=.08
        tc=nt.nodes.new('ShaderNodeTexCoord'); nt.links.new(tc.outputs['Object'],n.inputs['Vector']); nt.links.new(n.outputs[0],bp.inputs['Height']); nt.links.new(bp.outputs[0],I['Normal'])
    if not emit and not glass and alpha==1: paint(m,b)
    _m[k]=m; return m
def paint(m,b,amt=.13,rim=.42):
    """hand-painted feel: uneven pigment, and colour that deepens where a form turns away"""
    nt=m.node_tree; I=b.inputs['Base Color']; N=nt.nodes.new; L=nt.links.new
    h=N('ShaderNodeHueSaturation')
    if I.is_linked: L(I.links[0].from_socket,h.inputs['Color'])
    else: h.inputs['Color'].default_value=I.default_value
    n=N('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=2.6; n.inputs['Detail'].default_value=5; g=N('ShaderNodeNewGeometry'); L(g.outputs['Position'],n.inputs['Vector'])
    a=N('ShaderNodeMapRange'); a.inputs[1].default_value=.3; a.inputs[2].default_value=.7; a.inputs[3].default_value=1-amt; a.inputs[4].default_value=1+amt*.7; L(n.outputs[0],a.inputs[0])
    f=N('ShaderNodeLayerWeight'); f.inputs[0].default_value=.5; p=N('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=2.4; L(f.outputs['Facing'],p.inputs[0]); q=N('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=-rim; q.inputs[2].default_value=1; L(p.outputs[0],q.inputs[0])
    v=N('ShaderNodeMath'); v.operation='MULTIPLY'; L(a.outputs[0],v.inputs[0]); L(q.outputs[0],v.inputs[1]); L(v.outputs[0],h.inputs['Value'])
    t=N('ShaderNodeMath'); t.operation='MULTIPLY_ADD'; t.inputs[1].default_value=.35; t.inputs[2].default_value=1.05; L(p.outputs[0],t.inputs[0]); L(t.outputs[0],h.inputs['Saturation']); L(h.outputs[0],I)
def shade(m,f):
    k=next((k for k,v in _m.items() if v==m),None)
    if not k or not isinstance(k[0],str) or not k[0].startswith('#'): return m
    c=lambda h:h and '#%02x%02x%02x'%tuple(max(0,min(255,int(int(h[i:i+2],16)*f+(12 if f>1 else 0)))) for i in(1,3,5))
    return mat(c(k[0]),k[1],k[2],k[3],k[4],k[5],k[6],k[7],c(k[8]),k[9],k[10],k[11],k[12])
def fglass(tint='#e9fbff',edge=.55):
    k=('fg',tint,edge)
    if k in _m: return _m[k]
    m=bpy.data.materials.new('g'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear(); N=nt.nodes.new; L=nt.links.new
    o=N('ShaderNodeOutputMaterial'); t=N('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(1,1,1,1); g=N('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.05; d=N('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value=hexc(tint)
    f=N('ShaderNodeLayerWeight'); f.inputs[0].default_value=.35; p=N('ShaderNodeMath'); p.operation='POWER'; p.inputs[1].default_value=2.2; q=N('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=edge; q.inputs[2].default_value=.05; fr=N('ShaderNodeFresnel'); fr.inputs[0].default_value=1.45
    a=N('ShaderNodeMixShader'); b=N('ShaderNodeMixShader'); L(f.outputs['Facing'],p.inputs[0]); L(p.outputs[0],q.inputs[0]); L(q.outputs[0],a.inputs[0]); L(t.outputs[0],a.inputs[1]); L(d.outputs[0],a.inputs[2]); L(fr.outputs[0],b.inputs[0]); L(a.outputs[0],b.inputs[1]); L(g.outputs[0],b.inputs[2]); L(b.outputs[0],o.inputs[0]); _m[k]=m; return m
def fin(o,m,smooth=True):
    if m is not None: o.data.materials.append(m if not isinstance(m,str) else mat(m))
    if smooth and o.type=='MESH':
        for p in o.data.polygons: p.use_smooth=True
    return o
def link(me,name='o'):
    o=bpy.data.objects.new(name,me); S.collection.objects.link(o); return o
def place(o,loc=(0,0,0),rot=(0,0,0),sc=1):
    o.location=loc; o.rotation_euler=[math.radians(a) for a in rot]; o.scale=(sc,)*3 if isinstance(sc,(int,float)) else sc; return o
def cr(pts,n=8,cyc=False):
    P=[Vector(p) for p in pts]; out=[]; L=len(P)
    for i in range(L if cyc else L-1):
        a,b,c,d=(P[(i-1)%L] if cyc or i else P[0]),P[i],P[(i+1)%L],(P[(i+2)%L] if cyc or i+2<L else P[-1])
        for k in range(n):
            t=k/n; out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    if not cyc: out.append(P[-1])
    return out
def lathe(prof,m,loc=(0,0,0),rot=(0,0,0),sc=1,seg=64,smooth=6,wave=None):
    pr=[(max(p.x,0),p.y) for p in cr([(a,b,0) for a,b in prof],smooth)] if smooth else prof
    V=[];F=[]
    for r,z in pr:
        for j in range(seg):
            a=2*math.pi*j/seg; q=r*(1+(wave[1]*math.cos(wave[0]*a) if wave else 0)); V.append((q*math.cos(a),q*math.sin(a),z))
    for i in range(len(pr)-1):
        for j in range(seg): F.append((i*seg+j,i*seg+(j+1)%seg,(i+1)*seg+(j+1)%seg,(i+1)*seg+j))
    me=bpy.data.meshes.new('l'); me.from_pydata(V,[],F); me.validate(); me.update()
    o=fin(link(me),m); w=o.modifiers.new('w','WELD'); w.merge_threshold=.0005
    return place(o,loc,rot,sc)
def ball(loc,sc,m,rot=(0,0,0),seg=40):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2); o=bpy.context.object; return place(fin(o,m),loc,rot,sc)
def box(loc,size,m,bev=.08,rot=(0,0,0),seg=4,taper=None):
    bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object
    for v in o.data.vertices:
        t=taper if taper and v.co.z>0 else 1; v.co=Vector((v.co.x*size[0]*t,v.co.y*size[1]*t,v.co.z*size[2]))
    fin(o,m); b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=seg; b.limit_method='NONE'
    try: b.harden_normals=False
    except: pass
    o.modifiers.new('n','WEIGHTED_NORMAL')
    return place(o,loc,rot)
def tube(pts,r,m,cyc=False,rad=None,loc=(0,0,0),rot=(0,0,0),sc=1,res=8,smooth=True,flat=None):
    c=bpy.data.curves.new('c','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=6; c.use_fill_caps=True
    n=8 if smooth else 1; P=cr(pts,n,cyc) if smooth else [Vector(p) for p in pts]
    s=c.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=cyc; s.use_smooth=True
    for i,p in enumerate(P):
        q=1
        if rad: t=i/(len(P)-1)*(len(rad)-1); k=min(int(t),len(rad)-2); q=rad[k]+(rad[k+1]-rad[k])*(t-k)
        s.points[i].co=(*p,1); s.points[i].radius=q
    o=link(c); c.materials.append(m if not isinstance(m,str) else mat(m)); place(o,loc,rot,sc)
    if not cyc and not rad:
        M=Matrix.LocRotScale(Vector(o.location),o.rotation_euler,o.scale)
        for e in (P[0],P[-1]): ball(M@e,r*(sc if isinstance(sc,(int,float)) else 1),m,seg=20)
    return o
def text(t,size,m,loc=(0,0,0),rot=(90,0,0),ext=.04,bev=.012):
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.size=size; c.extrude=ext; c.bevel_depth=bev; c.bevel_resolution=3; c.align_x='CENTER'; c.align_y='CENTER'; c.font=bpy.data.fonts.load(HERE+'/gs.ttf',check_existing=True)
    o=link(c); c.materials.append(m if not isinstance(m,str) else mat(m)); return place(o,loc,rot)
def extrude(pts,depth,m,loc=(0,0,0),rot=(0,0,0),bev=.05,smooth=0,cyc=True,sc=1,holes=()):
    """2D outline in the xz plane given real thickness and rounded edges"""
    c=bpy.data.curves.new('e','CURVE'); c.dimensions='2D'; c.fill_mode='BOTH'; c.extrude=depth/2; c.bevel_depth=bev; c.bevel_resolution=5
    for ring in (pts,*holes):
        P=cr([(a,b,0) for a,b in ring],smooth,True) if smooth else [Vector((a,b,0)) for a,b in ring]
        s=c.splines.new('POLY'); s.points.add(len(P)-1); s.use_cyclic_u=True
        for i,p in enumerate(P): s.points[i].co=(p.x,p.y,0,1)
    o=link(c); c.materials.append(m if not isinstance(m,str) else mat(m)); o.rotation_euler=(Euler([math.radians(a) for a in rot]).to_matrix()@Euler((math.pi/2,0,0)).to_matrix()).to_euler(); o.location=loc; o.scale=(sc,)*3; return o
def blob(parts,m,vox=.035,smooth=8):
    """smooth union: parts are (loc,scale[,rot])"""
    obs=[]
    for p in parts: obs.append(ball(p[0],p[1],None,p[2] if len(p)>2 else (0,0,0),32))
    for o in bpy.context.selected_objects: o.select_set(False)
    for o in obs: o.select_set(True)
    bpy.context.view_layer.objects.active=obs[0]; bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); bpy.ops.object.join(); o=bpy.context.object
    r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=vox; r.use_smooth_shade=True
    s=o.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=smooth
    return fin(o,m)
def shot(name):
    S.render.filepath=HERE+f'/renders/{name}.png'; bpy.ops.render.render(write_still=True)
