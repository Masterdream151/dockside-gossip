import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from r3 import *
import r3, random
E=math.radians(24); UP=(0,math.sin(E),math.cos(E))
def begin(rx=880,ry=1120,samples=32):
    start(14,24,(0,UP[1]*2.85,UP[2]*2.85),64,samples,None,0); S=r3.S; S.render.resolution_x=rx; S.render.resolution_y=ry; S.cycles.adaptive_threshold=.04
    for o in list(S.collection.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o)
    S.camera.location=Vector(S.camera.location)*1.0+Vector((0,-20,9)); S.camera.data.clip_end=120
    d=bpy.data.lights.new('s','SUN'); d.energy=3.3; d.angle=.14; d.color=hexc('#fff0d2')[:3]; o=bpy.data.objects.new('s',d); S.collection.objects.link(o); o.rotation_euler=Vector((.55,.95,-1.05)).to_track_quat('-Z','Y').to_euler()
    d=bpy.data.lights.new('f','SUN'); d.energy=.5; d.angle=1; d.color=hexc('#bfe6ff')[:3]; o=bpy.data.objects.new('f',d); S.collection.objects.link(o); o.rotation_euler=Vector((-1,.7,-.3)).to_track_quat('-Z','Y').to_euler()
def catch(): 
    bpy.ops.mesh.primitive_plane_add(size=1,location=(0,-2.4,.0)); o=bpy.context.object; o.scale=(10.4,4.9,1); o.is_shadow_catcher=True
P=dict(drift=dict(wall='#f0dfbd',wall2='#d9bd8a',roof='#35b3b0',roof2='#6fdcd2',trim='#fff6e2',pop='#ffc04a',seat='#2fa8a8',door='#1f8f92'),tile=dict(wall='#fffdf6',wall2='#efe3cc',roof='#e2602f',roof2='#ff9156',trim='#ffffff',pop='#ffb92e',seat='#2458d8',door='#2458d8'),neon=dict(wall='#8ff0cf',wall2='#4fd3a8',roof='#ff5c7c',roof2='#ff8fa6',trim='#ffffff',pop='#ffe03a',seat='#ff4f74',door='#ff3f68'))
def kelp(x,y,z,s=1):
    for k in range(5): a=-.8+k*.4+random.uniform(-.1,.1); h=s*random.uniform(.6,1.1); tube([(x,y,z),(x+a*.25*s,y-.05,z+h*.5),(x+a*.7*s,y-.12*s,z+h)],.1*s,mat('#2f8f5c',.4,coat=.6,col2='#6fc46a',grad=(z,z+1.2)),rad=[.6,1.2,.15])
def barn(x,y,z,r=.12): lathe([(r,-.05),(r*.95,r*.6),(r*.55,r),(r*.4,r*.8),(0,r*.6)],mat('#d9d2c0',.7),loc=(x,y,z),rot=(75,0,0),seg=16)
def jit(c,a=.08):
    v=[int(c[i:i+2],16) for i in(1,3,5)]; q=1+random.uniform(-a,a); return '#%02x%02x%02x'%tuple(max(0,min(255,int(x*q))) for x in v)
def dia(x,y,z,s,m,rot=(0,0,0)): extrude([(0,s),(s,0),(0,-s),(-s,0)],.03,m,loc=(x,y,z),rot=rot,bev=.01)
def deck(k):
    random.seed(4); W,D=10.4,4.9
    for x in(-3.9,-1.3,1.3,3.9): lathe([(0,-1.15),(.42,-1.13),(.56,-.6),(.6,0),(.56,.6),(.42,1.13),(0,1.15)],mat('#c47a3c',.4,coat=.5,col2='#e8a964',grad=(-1.6,-.4)),loc=(x,-3.7,-1.05),rot=(0,90,0)); [tube([(x+q+.0,-3.7+.6*math.cos(a*.52),-1.05+.6*math.sin(a*.52)) for a in range(12)],.05,mat('#6f7f88',.3,metal=.7),cyc=True) for q in(-.6,.6)]
    if k in('drift','worn'):
        c='#ecca94' if k=='drift' else '#9c8a72'
        for i in range(14):
            x=-W/2+W/14*(i+.5); 
            if k=='worn' and i in(4,9): 
                box((x,-1.2,-.12),(W/14-.04,2.3,.2),mat(jit(c),.75,coat=0),.03); continue
            cut=random.uniform(-3.4,-1.4); w=k=='worn'
            for y0,y1 in((0,cut),(cut,-D)): box((x,(y0+y1)/2,-.12+(random.uniform(-.05,.05) if w else 0)),(W/14-.04,abs(y1-y0)-.03,.2),mat(jit(c,.09),.45 if not w else .8,coat=.35 if not w else 0),.035,(random.uniform(-1.5,1.5) if w else 0,random.uniform(-3,3) if w else 0,0))
        box((0,-D-.02,-.36),(W+.1,.22,.42),mat('#c99a5c' if k=='drift' else '#7d6c57',.5 if k=='drift' else .8),.05); box((0,-2.4,-.3),(W-.2,D-.2,.1),mat('#5a4030',.9),.02)
        if k=='drift':
            for i in range(9): x=-W/2+.05+i*(W-.1)/8; ball((x,-D-.16,-.24),.11,mat('#ffe3a6',.6)); 
            for i in range(8): x=-W/2+.05+i*(W-.1)/8; w=(W-.1)/8; tube([(x+w*t,-D-.2,-.24-.26*math.sin(math.pi*t)) for t in(0,.2,.4,.6,.8,1)],.06,mat('#f4d79a',.7,bump=.6,bscale=20))
        else:
            for x,y,s in((-4.3,-4.2,1),(-3.2,-4.5,.8),(2.0,-4.4,.8)): ball((x,y,-.05),(1.3*s,.8*s,.4*s),mat('#f0d59a',.9,coat=0,bump=.3,bscale=20))
            for a in((-4.6,-.8,0,1.1),(-1.7,-3.9,0,1),(.4,-4.7,0,.9),(4.6,-1,0,1)): kelp(*a)
            for x in(-2,-1.7,1.1,3.6,3.9): barn(x,-D-.13,-.4+random.uniform(-.08,.1),random.uniform(.1,.17))
    else:
        box((0,-2.45,-.16),(W,D,.24),mat('#f7ead2' if k=='tile' else '#ffffff',.5),.04); nx,ny=(14,6) if k=='tile' else (12,6)
        for i in range(nx):
            for j in range(ny):
                x=-W/2+W/nx*(i+.5); y=-D/ny*(j+.5)
                if k=='tile': box((x,y,-.03),(W/nx-.05,D/ny-.05,.07),mat(jit('#e87a44',.12),.3,coat=.7),.025)
                else: box((x,y,-.03),(W/nx-.01,D/ny-.01,.07),mat(['#ffffff','#37c9a0'][(i+j)%2],.12,coat=1),.01)
        if k=='tile':
            for i in range(1,nx,2):
                for j in range(1,ny,1):
                    if (i//2+j)%2: x=-W/2+W/nx*i; bpy.ops.mesh.primitive_cube_add(size=.3,location=(x,-D/ny*j,.0)); o=bpy.context.object; o.scale=(1,1,.18); o.rotation_euler=(0,0,.785); fin(o,mat('#2458d8',.15,coat=1),False)
            box((0,-D-.02,-.36),(W+.1,.2,.44),mat('#fffaf0',.4),.05); [dia(-W/2+.4+i*.8,-D-.15,-.36,.17,mat('#2458d8',.15,coat=1)) for i in range(13)]
        else: box((0,-D-.02,-.36),(W+.1,.2,.44),mat('#ff4f74',.2,coat=1),.05); tube([(-W/2+.1,-D-.16,-.3),(W/2-.1,-D-.16,-.3)],.05,mat('#fff06a',.3,emit=2.2))
def jars(x0,z,n,cols):
    for i in range(n): x=x0+i*.56; c=mat(cols[i%len(cols)],.25,coat=.8); lathe([(0,0),(.19,0),(.21,.08),(.21,.36),(.14,.46),(0,.46)],c,loc=(x,.55,z)); lathe([(0,.44),(.16,.44),(.17,.52),(0,.56)],mat('#ffc44a',.25,metal=.5),loc=(x,.55,z))
def kett(x,y,z,s):
    B=mat('#ffb63a',.2,metal=.6,coat=1); L=(x,y,z); lathe([(0,0),(.7,0),(.95,.35),(.9,.7),(.5,1.05),(0,1.1)],B,loc=L,sc=s); ball((x,y,z+1.18*s),.12*s,'#ff4f45'); tube([(-.62,0,.9),(-.5,0,1.5),(0,0,1.72),(.5,0,1.5),(.62,0,.9)],.08,mat('#7a3f1f',.4),loc=L,sc=s); tube([(.8,0,.4),(1.15,0,.75),(1.4,0,1.05)],.13,B,loc=L,sc=s,rad=[1.5,1,.8])
def house(k):
    random.seed(7); w=k=='worn'; q=P.get(k,dict(wall='#a89a86',wall2='#8b7d69',roof='#7d837a',roof2='#969c90',trim='#93856f',pop='#8d8272',seat='#8d8272',door='#77695a')); X0,X1,Z1=-4,4,4.95; hx0,hx1,hz0,hz1=-3.45,.4,1.25,3.65
    tex=dict(rough=.8 if w else .55,coat=0 if w else .15); M=mat(q['wall'],**tex)
    def panel(x0,x1,z0,z1):
        if k in('drift','worn'):
            z=z0
            while z<z1-.02:
                h=min(.41-(z%.41 if z%.41>1e-3 and z%.41<.40 else 0),z1-z); 
                if not(w and random.random()<.05): box(((x0+x1)/2,.06,z+h/2),(x1-x0,.16,h-.02),mat(jit(q['wall'],.06),**tex),.03,(6,0,random.uniform(-.8,.8) if w else 0))
                z+=h
        else: box(((x0+x1)/2,.08,(z0+z1)/2),(x1-x0,.2,z1-z0),mat(q['wall'],.7 if k=='tile' else .25,coat=0 if k=='tile' else .8,bump=.25 if k=='tile' else 0,bscale=5),.01)
    panel(X0,hx0,0,Z1); panel(hx0,hx1,0,hz0); panel(hx0,hx1,hz1,Z1); panel(hx1,X1,0,Z1); box((0,1.8,2.4),(8,2.6,4.6),mat('#3a2a22' if w else '#ffd58a',.9,coat=0,emit=0 if w else .28),.01) ; 
    for o in list(r3.S.collection.objects)[-1:]: o.scale=(1,1,1)
    for x in(X0,X1): box((x,.0,Z1/2),(.26,.34,Z1),mat(q['trim'],.4 if not w else .8),.06)
    box((0,-.0,.17),(7.96,.18,.34),mat(q['wall2'],.5 if not w else .8),.05)
    if k=='tile': box((0,-.05,.62),(7.8,.1,.42),mat('#2458d8',.15,coat=1),.02); [dia(-3.6+i*.48,-.12,.62,.15,mat('#ffffff',.2,coat=1)) for i in range(16)]
    if k=='neon':
        for i in range(32):
            for j in(0,1): box((-3.87+i*.25,-.04,.46+j*.25),(.25,.08,.25),mat(['#2a2230','#ffffff'][(i+j)%2],.15,coat=1),.005)
        tube([(-3.7,-.1,4.6),(3.7,-.1,4.6)],.06,mat('#ff4f86',.3,emit=2.4)); tube([(-3.7,-.1,4.42),(3.7,-.1,4.42)],.03,mat('#ffffff',.3,emit=1.4))
    if w:
        for z,a in((1.75,-10),(2.45,8),(3.1,-5)): box((-1.5,-.18,z),(4.5,.14,.36),mat(jit('#a87a4c',.08),.75,coat=0),.03,(0,a,0)); [ball((x,-.3,z-x0*math.tan(math.radians(a))),.05,mat('#555',.3,metal=.8) if False else mat('#5b5b60',.3,metal=.8)) for x,x0 in((-3.5,-2),(.5,2))]
        for pts in([(-3.4,3.6),(-2.3,3.6),(-3.0,2.8)],[(.38,1.3),(-.4,1.3),(.35,2.2)],[(-3.4,1.3),(-2.9,1.3),(-3.4,1.9)]): extrude(pts,.03,mat('#d6f1ef',.1,alpha=.8),loc=(0,.0,0),bev=.0)
        box((-2.4,-.3,1.15),(2.2,.5,.14),mat('#8a7962',.8),.03,(0,4,0)); kelp(3.6,-.1,0,1.2); kelp(-3.8,-.15,0,1); kelp(.6,-.1,0,.8); [barn(3.3+random.uniform(-.5,.6),-.08,random.uniform(.3,1),random.uniform(.09,.16)) for _ in range(7)]
    else:
        box((-1.52,.62,2.12),(3.7,.5,.1),mat('#b8702f',.4),.02); jars(-2.95,2.17,6,[q['roof'],q['pop'],q['seat'],'#ffffff']); kett(-.35,.1,1.27,.47)
        for i in range(4): lathe([(0,0),(.1,.02),(.17,.2),(.18,.27),(.15,.27),(0,.08)],mat('#ffffff',.12,coat=1),loc=(-3.0+i*.45,.15,1.3))
        box((-1.52,-.22,1.18),(4.3,.75,.17),mat(q['trim'],.25,coat=.8),.05); 
        for i in range(10):
            x=-3.3+i*.4-.02; m=mat([q['seat'] if k=='tile' else q['roof'],'#ffffff'][i%2],.5); box((x,-.36,3.95),(.4,.74,.07),m,.02,(30,0,0)); ball((x,-.67,3.74),(.2,.05,.17),m)
        for x in(-2.6,-.5): tube([(x,.1,3.7),(x,.1,3.4)],.02,'#4a3a30'); ball((x,.1,3.28),.11,mat('#fff2b0',.3,emit=3))
    arch=lambda a,h:[(-a,0),(a,0),(a,h-a)]+[(a*math.cos(t*math.pi/10),h-a+a*math.sin(t*math.pi/10)) for t in range(1,10)]+[(-a,h-a)]
    extrude(arch(.82,3.0),.2,mat(q['trim'],.4 if not w else .8),loc=(1.6,-.02,.02),bev=.05); extrude(arch(.64,2.8),.12,mat(q['door'],.3 if not w else .8,coat=.7 if not w else 0),loc=(1.6,-.14,.05),bev=.04)
    G=mat('#ffe9a0' if not w else '#4a443c',.15,emit=.9 if not w else 0,coat=1); ring=lambda x,z,rr:(tube([(x+rr*math.cos(a*.5236),-.22,z+rr*math.sin(a*.5236)) for a in range(12)],.07,mat('#ffc44a' if not w else '#7d6f5a',.25,metal=.4),cyc=True),ball((x,-.23,z),(rr,.05,rr),G))
    ring(1.6,2.1,.27); ball((2.05,-.26,1.35),.08,mat('#ffc44a',.2,metal=.7)); ring(3.1,2.5,.42); tube([(3.1,-.22,2.1),(3.1,-.22,2.9)],.03,q['trim']); tube([(2.7,-.22,2.5),(3.5,-.22,2.5)],.03,q['trim'])
    if not w: box((3.1,-.3,1.85),(1.1,.36,.26),mat(q['roof'],.4),.04); [ball((2.7+i*.2,-.34,2.05+.05*(i%2)),.12,mat('#4fb457',.5)) for i in range(5)]; [ball((2.75+i*.23,-.44,2.12+.04*(i%2)),.075,mat(['#ff6f91','#ffd23a'][i%2],.4)) for i in range(4)]
    # roof overhang throws a shadow on the wall without being drawn
    bpy.ops.mesh.primitive_cube_add(size=1,location=(0,.0,5.05)); o=bpy.context.object; o.scale=(9.2,1.3,.12); o.visible_camera=False
def sl(u,v): return (u*(4.65-1.45*v),-.65+2.15*v,5.0+1.33*v)
def slope(hold=False):
    me=bpy.data.meshes.new('r'); a=[sl(-1,0),sl(1,0),sl(1,1),sl(-1,1)]; me.from_pydata(a,[],[(0,1,2,3)]); o=link(me); return o
def roof(k):
    random.seed(9); w=k=='worn'; q=P.get(k); A=31.7
    fin(slope(),mat('#6a7068' if w else {'drift':'#1f8f90','tile':'#b8431d','neon':'#ffffff'}[k],.5))
    if k in('drift','worn'):
        for r in range(8):
            v=(7-r)/7.6; n=22-int(v*5)
            for i in range(n+1):
                if w and random.random()<.16: continue
                u=(i+(r%2)*.5)/n*2-1
                if abs(u)>.965: continue
                x,y,z=sl(u,v); c=jit('#8b9187' if w else ['#2fb2ae','#45c6bf','#249c9d'][random.randrange(3)],.1); box((x,y+.1,z+.1),(9.3/n*(1-.3*v),.52,.08),mat(c,.8 if w else .35,coat=0 if w else .6),.035,(A-6,0,random.uniform(-5,5) if w else 0))
    elif k=='tile':
        n=24
        for i in range(n):
            u=(i+.5)/n*2-1
            for r in range(6): a=sl(u,r/6); b=sl(u,(r+1.12)/6); b=(b[0],b[1],b[2]); d=.03*(5-r)*0; tube([(a[0],a[1],a[2]+.09),(b[0],b[1],b[2]+.03)],.17-.04*(r/6),mat(jit(['#e8622e','#f27a40','#d9531f'][random.randrange(3)],.06),.4,coat=.5),smooth=False)
    else:
        n=13
        for i in range(n):
            a,b=i/n*2-1,(i+1)/n*2-1; me=bpy.data.meshes.new('r'); me.from_pydata([sl(a,0),sl(b,0),sl(b,1),sl(a,1)],[],[(0,1,2,3)]); o=fin(link(me),mat(['#ff4f74','#ffffff'][i%2],.18,coat=1),False); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.1; s.offset=1; b_=o.modifiers.new('b','BEVEL'); b_.width=.03
    T=mat('#83756a' if w else q['trim'] if k!='neon' else '#ff4f74',.4 if not w else .8,coat=.5); box((0,-.7,4.93),(9.5,.24,.26),T,.06); a,b=sl(-1,1),sl(1,1); tube([(a[0],a[1],a[2]+.06),(b[0],b[1],b[2]+.06)],.13,T)
    for s in(-1,1): a,b=sl(s,0),sl(s,1); tube([(a[0],a[1],a[2]+.06),(b[0],b[1],b[2]+.06)],.1,T,smooth=False)
    if k=='neon': tube([(-4.6,-.86,4.98),(4.6,-.86,4.98)],.05,mat('#fff06a',.3,emit=2.2))
    # sign
    cx,cy,cz=-1.25,-.55,6.05; R=(0,12,0) if w else (0,0,0)
    if w:
        box((cx,cy,cz),(4.3,.18,1.15),mat('#9a8468',.8,coat=0),.05,R); 
        for t,dx in(('T',-1.75),('e',-1.2),('Lo',-.55),('se',.1),('K',.75),('ttle',1.5)): text(t,.52,mat('#5c4a38',.8),(cx+dx,cy-.12,cz-dx*math.tan(math.radians(12))),(90,12+random.uniform(-9,9),0),.02)
        for dx,dz in((-2,.35),(-1.9,.0),(1.95,.1),(1.8,-.3),(.3,.45)): barn(cx+dx,cy-.12,cz+dz-dx*.21,random.uniform(.12,.2))
        box((3.6,-.2,5.6),(1.5,.12,.34),mat('#a87a4c',.8),.03,(0,30,0)); kelp(-3,-.5,5.1,.8); kelp(3.0,-.5,5.1,.7); box((cx-1.7,cy+.1,5.4),(.14,.14,1),mat('#7a6a55',.8),.02)
    else:
        for x in(-1.7,1.7): box((cx+x,cy+.12,5.45),(.16,.16,1.2),T if k!='neon' else mat('#d9e4ea',.2,metal=.7),.03)
        B={'drift':mat('#f3d9a6',.55,bump=.15,bscale=3),'tile':mat('#ffffff',.25,coat=.8),'neon':mat('#3a1f52',.2,coat=1)}[k]; box((cx,cy,cz),(4.3,.2,1.2),B,.1 if k!='neon' else .1)
        if k=='drift': tube([(cx-2.05,cy-.12,cz-.5),(cx+2.05,cy-.12,cz-.5),(cx+2.05,cy-.12,cz+.5),(cx-2.05,cy-.12,cz+.5)],.075,mat('#ffdf9c',.7,bump=.7,bscale=20),cyc=True,smooth=False); [ball((cx+x*2.05,cy-.14,cz+z*.5),.12,mat('#ffdf9c',.7)) for x in(-1,1) for z in(-1,1)]
        if k=='tile':
            for i in range(17): [box((cx-2.0+i*.25,cy-.1,cz+z),(.2,.06,.16),mat(['#2458d8','#ffb92e'][i%2],.15,coat=1),.02) for z in(-.5,.5)]
        if k=='neon':
            tube([(cx-1.95,cy-.16,cz-.45),(cx+1.95,cy-.16,cz-.45),(cx+1.95,cy-.16,cz+.45),(cx-1.95,cy-.16,cz+.45)],.05,mat('#ff3f7a',.3,emit=3),cyc=True,smooth=False)
        text('The Loose Kettle',.53,{'drift':mat('#12797c',.35),'tile':mat('#2458d8',.2,coat=1),'neon':mat('#ffe95a',.3,emit=2)}[k],(cx,cy-.12,cz-.03),(90,0,0),.025)
def loft(k):
    w=k=='worn'; random.seed(3); q=P.get(k,dict(wall='#a89a86',wall2='#8b7d69',roof='#7d837a',roof2='#969c90',trim='#93856f',pop='#8d8272',seat='#8d8272')); x,y=2.55,.9
    o=slope(); o.is_holdout=True
    if k in('drift','worn'):
        for i in range(7): box((x,y,5.25+i*.32),(2.15,1.6,.31),mat(jit(q['wall'],.06),.6 if not w else .8,coat=.1),.03,(0,0,0))
    else: box((x,y,6.3),(2.15,1.6,2.3),mat(q['wall'],.65 if k=='tile' else .25,coat=0 if k=='tile' else .8,bump=.25 if k=='tile' else 0,bscale=5),.05)
    T=mat(q['trim'],.4 if not w else .8)
    for s in(-1,1): box((x+s*1.06,y-.78,6.3),(.2,.2,2.3),T,.04)
    if k=='tile': box((x,y-.82,5.75),(2.0,.06,.34),mat('#2458d8',.15,coat=1),.01); [dia(x-.8+i*.32,y-.87,5.75,.12,mat('#ffffff',.2,coat=1)) for i in range(6)]
    if k=='neon': tube([(x-.92,y-.86,5.6),(x+.92,y-.86,5.6),(x+.92,y-.86,7.2),(x-.92,y-.86,7.2)],.045,mat('#ff3f7a',.3,emit=2.6),cyc=True,smooth=False)
    lathe([(1.95,7.32),(1.9,7.42),(1.0,8.0),(.1,8.72),(0,8.74)],mat(q['roof'],.4 if not w else .8,coat=.6 if not w else 0),loc=(x,y,0),rot=(0,0,45),seg=4,smooth=0).data.polygons.foreach_set('use_smooth',[False]*16); lathe([(0,7.25),(1.95,7.25),(1.98,7.34),(0,7.36)],T,loc=(x,y,0),rot=(0,0,45),seg=4,smooth=0)
    if k in('drift','tile','worn'):
        for r in range(4):
            for i in range(9-2*r): xx=(i-(8-2*r)/2)*.3; box((x+xx,y-1.3+.31*r,7.5+.29*r),(.28,.36,.06),mat(jit(q['roof2'] if r%2 else q['roof'],.08),.4 if not w else .8,coat=.5 if not w else 0),.03,(41,0,0))
    ball((x,y-.80,6.42),(.55,.06,.55),mat('#33291f' if w else '#ffdf8f',.3,emit=0 if w else .8)); tube([(x+.6*math.cos(a*.5236),y-.86,6.42+.6*math.sin(a*.5236)) for a in range(12)],.1,T,cyc=True)
    if w:
        for z,a in((6.65,13),(6.2,-11)): box((x,y-.98,z),(1.75,.1,.3),mat('#a87a4c',.8,coat=0),.03,(0,a,0))
        box((x,y-1.08,6.35),(.42,.16,.38),mat('#ffb93a',.25,metal=.6),.06); tube([(x-.12,y-1.08,6.5),(x-.12,y-1.08,6.68),(x+.12,y-1.08,6.68),(x+.12,y-1.08,6.5)],.04,mat('#c9d2d8',.2,metal=.9)); tube([(x,y,8.6),(x+.05,y,9.1),(x+.5,y,9.35)],.05,mat('#7d8a90',.4,metal=.6))
    else:
        box((x+.12,y-.9,6.25),(.5,.1,.32),mat('#a4592c',.4),.03); ball((x-.0,y-.97,6.25),(.1,.03,.1),'#3b2420'); [box((x-.38+i*.11,y-.9,6.28),(.09,.08,.36),mat(['#ff5a4a','#2458d8','#ffc42e'][i],.5),.01) for i in range(3)]; box((x,y-.9,6.05),(1.0,.12,.06),mat('#b8702f',.4),.01); tube([(x,y-.9,5.85),(x,y-.9,7)],.025,T)
        A=mat('#e2eaf0',.15,metal=.8); tube([(x,y,8.6),(x,y,9.5)],.045,A); [tube([(x-r,y,z),(x+r,y,z)],.035,A) for z,r in((9.2,.42),(8.98,.28))]; ball((x,y,9.58),.12,mat('#ff3f3f',.2,emit=.8)); 
        lathe([(0,.06),(.34,.06),(.38,0),(.34,-.06)],mat('#ffffff',.3),loc=(x+1.5,-.3,5.55),rot=(80,0,0)); tube([(x+1.5+.36*math.cos(a*.5236),-.36,5.55+.36*math.sin(a*.5236)) for a in range(12)],.055,mat('#ffb93a',.2,metal=.6),cyc=True); tube([(x+1.5,-.42,5.8),(x+1.5,-.42,5.55),(x+1.66,-.42,5.48)],.03,'#3b2420',smooth=False)
def tables(k):
    random.seed(5); catch()
    if k=='worn':
        W=mat('#b39a78',.8,coat=0); D=mat('#7d6b54',.8,coat=0)
        def top(x,y,z,rot,q):   # a splintered round top made of planks
            from mathutils import Euler
            M=Euler([math.radians(a) for a in rot]).to_matrix()
            for i in range(-2,3):
                h=math.sqrt(max(.02,q*q-(i*.36*q)**2)); cut=.55 if i==1 else 1; v=M@Vector((i*.37*q,0,-(1-cut)*h*.5)); box((x+v.x,y+v.y,z+v.z),(.35*q,.12,2*h*cut),mat(jit('#b39a78',.12),.8,coat=0),.03,rot)
        top(-3.1,-2.75,.78,(-22,0,14),.92); tube([(-3.0,-2.6,.75),(-2.55,-1.9,.2)],.1,D,smooth=False); top(-.3,-3.3,.32,(-72,10,-12),.88); tube([(-.3,-3.3,.35),(-.15,-3.1,1.05)],.1,D,smooth=False)
        for x,y,a in((-4.1,-3.4,20),(-2.0,-3.6,-35),(-1.5,-2.2,60),(.6,-2.5,-20)): box((x,y,.1),(.85,.17,.1),D,.03,(0,0,a))
        for x,y in((-1.3,-3.9),(-1.0,-3.75),(.7,-3.8)): extrude([(0,0),(.25,.05),(.1,.25)],.03,mat('#d6f1ef',.1),loc=(x,y,.05),rot=(70,0,random.random()*180),bev=0)
        kelp(.9,-3.4,0,.6); return
    q=P[k]; wood=mat('#c98a48',.45,coat=.5)
    def stool(x,y):
        s=mat(q['seat'],.4,coat=.6)
        if k=='neon': lathe([(0,0),(.24,0),(.22,.05),(.05,.08),(.05,.5),(0,.5)],mat('#e6eef2',.12,metal=.8),loc=(x,y,0)); lathe([(0,.48),(.3,.48),(.34,.55),(.3,.64),(0,.66)],s,loc=(x,y,0)); lathe([(.32,.5),(.35,.54),(.32,.58)],mat('#e6eef2',.12,metal=.8),loc=(x,y,0))
        else:
            for a in range(4): t=a*1.571+.785; tube([(x+.26*math.cos(t),y+.26*math.sin(t),.05),(x+.16*math.cos(t),y+.16*math.sin(t),.5)],.045,wood if k=='drift' else mat('#e87a44',.4))
            lathe([(0,.48),(.3,.48),(.34,.55),(.28,.66),(0,.7)],s,loc=(x,y,0))
    for tx,ty,food in((-2.9,-2.45,0),(-.25,-3.25,1)):
        for a in(200,340,90): stool(tx+1.18*math.cos(math.radians(a)),ty+1.0*math.sin(math.radians(a)))
        leg=mat('#e6eef2',.12,metal=.8) if k=='neon' else wood if k=='drift' else mat('#3a4a66',.3,metal=.5); lathe([(0,0),(.42,0),(.4,.06),(.09,.14),(.09,.85),(0,.85)],leg,loc=(tx,ty,0)); top={'drift':mat('#f3d6a2',.4,coat=.5,bump=.1,bscale=3),'tile':mat('#ffffff',.2,coat=1),'neon':mat('#ffffff',.1,coat=1)}[k]
        lathe([(0,.84),(.86,.84),(.92,.89),(.9,.95),(0,.96)],top,loc=(tx,ty,0)); 
        if k=='neon': lathe([(.9,.85),(.945,.89),(.9,.94)],mat('#ff4f74',.2,coat=1),loc=(tx,ty,0))
        if k=='tile': [dia(tx+.68*math.cos(a*.449),ty+.68*math.sin(a*.449),.965,.1,mat('#2458d8',.15,coat=1),(-90,0,math.degrees(a*.449))) for a in range(14)]
        if food:
            lathe([(0,0),(.2,0),(.28,.3),(0,.3)],mat('#1fa9bd',.4),loc=(tx,ty,.96),seg=60,wave=(14,.05)); [ball((tx,ty,.96+z),r,mat('#ff86ac',.35,coat=.5)) for z,r in((.36,.27),(.53,.2),(.66,.12))]; ball((tx,ty,1.78),.08,mat('#e0122e',.1,coat=1)); lathe([(0,0),(.1,.02),(.17,.2),(.15,.2),(0,.06)],mat('#ffffff',.12,coat=1),loc=(tx+.52,ty-.2,.96))
        else:
            C=mat('#f0602f',.25,coat=1); L=(tx,ty,.96); lathe([(0,0),(.2,0),(.36,.2),(.3,.42),(.1,.52),(0,.52)],C,loc=L); ball((tx,ty,1.53),.06,'#ffd98f'); tube([(.3,0,.36),(.52,0,.36),(.5,0,.12),(.32,0,.12)],.04,C,loc=L); tube([(-.28,0,.18),(-.42,0,.32),(-.52,0,.42)],.05,C,loc=L,rad=[1.4,1,.8]); lathe([(0,0),(.1,.02),(.17,.2),(.15,.2),(0,.06)],mat('#ffffff',.12,coat=1),loc=(tx+.4,ty-.45,.96)); lathe([(0,0),(.1,.02),(.17,.2),(.15,.2),(0,.06)],mat('#ffffff',.12,coat=1),loc=(tx-.45,ty-.4,.96))
def garden(k):
    random.seed(6); catch(); X=3.85; Y=-2.9
    if k=='worn':
        W=mat('#8a7a62',.8,coat=0); box((X-.95,Y,1.3),(.18,.18,2.6),W,.03,(0,5,0)); box((X+1,Y,1.0),(.18,.18,2.0),W,.03,(0,-6,0)); box((X-.5,Y,2.7),(1.2,.16,.16),W,.03,(0,-35,0))
        lathe([(0,0),(.3,0),(.46,.6),(.52,.62),(.5,.74),(.4,.74),(.3,.2)],mat('#c4603a',.7,coat=0),loc=(X-.5,Y-.9,.3),rot=(0,70,20)); lathe([(0,0),(.3,0),(.46,.6),(.52,.62),(.5,.74),(.4,.74),(.3,.2)],mat('#c4603a',.7,coat=0),loc=(X+.6,Y-.8,.0),rot=(0,-10,0))
        for i in range(8): kelp(X-1.0+i*.29,Y-.2-.8*(i%2),0,random.uniform(1.2,1.9))
        R=mat('#e8cf94',.7,bump=.5,bscale=20); tube([(X-1.3,Y-1.4,.08),(X-.6,Y-1.6,.35),(X-.1,Y-1.2,.7),(X+.4,Y-1.5,.3),(X+.1,Y-1.8,.08),(X-.4,Y-1.4,.1),(X+.9,Y-1.5,.08)],.08,R); return
    post={'drift':'#f3d6a2','tile':'#ffffff','neon':'#ff4f74'}[k]; T=mat(post,.35,coat=.6); fl={'drift':'#ffffff','tile':'#ff5f9a','neon':'#ffe03a'}[k]
    A=[(X-1,Y,0),(X-1,Y,1.4),(X-1,Y,2.7),(X-.62,Y,3.45),(X,Y,3.75),(X+.62,Y,3.45),(X+1,Y,2.7),(X+1,Y,1.4),(X+1,Y,0)]; tube(A,.09,T); tube([(a,Y+.5,c) for a,b,c in A],.09,T)
    for a,b,c in cr(A,2)[2:-2:2]: tube([(a,Y,c),(a,Y+.5,c)],.05,T)
    L=[mat(c,.45,coat=.4) for c in('#2f9e44','#49b84f','#77cf4a')]; pts=cr(A,14)
    for p in pts:
        for _ in range(3):
            if p.z<.6: continue
            a=random.uniform(-.24,.24); ball((p.x+a,p.y-.12+random.uniform(-.1,.3),p.z+random.uniform(-.2,.2)),(.17,.06,.1),random.choice(L),(random.uniform(-40,40),random.uniform(-90,90),random.uniform(-40,40)),14)
    def flower(x,y,z,s=.11):
        for a in range(5): ball((x+s*math.cos(a*1.257),y,z+s*math.sin(a*1.257)),(s*.78,s*.4,s*.78),mat(fl,.4),seg=14)
        ball((x,y-.05,z),s*.5,mat('#ffb31a' if fl!='#ffe03a' else '#ff7a2a',.4),seg=14)
    for p in pts[12:-12:9]: flower(p.x+random.uniform(-.12,.12),p.y-.26,p.z+random.uniform(-.1,.1))
    bx={'drift':'#c98a48','tile':'#e2602f','neon':'#37c9a0'}[k]; box((X,Y-.75,.36),(2.6,1.0,.72),mat(bx,.4,coat=.4),.06); box((X,Y-.75,.72),(2.75,1.12,.14),mat('#ffffff' if k!='drift' else '#f3d6a2',.35),.04); 
    if k=='tile': [dia(X-1.05+i*.42,Y-1.27,.34,.14,mat('#ffffff',.2,coat=1)) for i in range(6)]
    if k=='neon': tube([(X-1.15,Y-1.28,.34),(X+1.15,Y-1.28,.34)],.045,mat('#ff3f7a',.3,emit=2.6))
    if k=='drift': [tube([(X-1.25,Y-1.26,z),(X+1.25,Y-1.26,z)],.02,'#8f5c2a') for z in(.2,.46)]
    for i in range(130): x=X+random.uniform(-1.15,1.15); y=Y-.75+random.uniform(-.42,.42); ball((x,y,.8+random.uniform(0,.55)*(1-abs(x-X)/2.2)),(.2,.08,.12),random.choice(L),(random.uniform(-60,60),random.uniform(-90,90),random.uniform(-60,60)),14)
    for i in range(9): flower(X-1.0+i*.25,Y-1.2+.1*(i%2),1.02+.2*(i%3)*.6,.1)
def backdrop():
    start(10,10,(0,0,0),64,40,None,0); S=r3.S; S.render.resolution_x=1600; S.render.resolution_y=1120; S.render.film_transparent=False
    for o in list(S.collection.objects):
        if o.type=='LIGHT': bpy.data.objects.remove(o)
    w=S.world.node_tree; ramp=next(n for n in w.nodes if n.type=='VALTORGB').color_ramp; ramp.elements[0].position=.5; ramp.elements[0].color=hexc('#fff2cc'); ramp.elements[1].position=.78; ramp.elements[1].color=hexc('#2f9ff0'); e=ramp.elements.new(.58); e.color=hexc('#a5e4fb'); next(n for n in w.nodes if n.type=='BACKGROUND').inputs[1].default_value=1.0
    c=S.camera; c.data.type='PERSP'; c.data.lens=40; c.location=(0,-20,3.2); c.rotation_euler=(math.radians(90.6),0,0); c.data.clip_end=900
    d=bpy.data.lights.new('s','SUN'); d.energy=3.2; d.angle=.06; d.color=hexc('#fff0d2')[:3]; o=bpy.data.objects.new('s',d); S.collection.objects.link(o); o.rotation_euler=Vector((.6,1,-.9)).to_track_quat('-Z','Y').to_euler()
    bpy.ops.mesh.primitive_plane_add(size=900,location=(0,300,0)); o=bpy.context.object; m=bpy.data.materials.new('sea'); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Roughness'].default_value=.12; b.inputs['Specular IOR Level'].default_value=.35
    g=nt.nodes.new('ShaderNodeNewGeometry'); s=nt.nodes.new('ShaderNodeSeparateXYZ'); mr=nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=-14; mr.inputs[2].default_value=70; cr_=nt.nodes.new('ShaderNodeValToRGB'); cr_.color_ramp.elements[0].color=hexc('#0a7fa0'); cr_.color_ramp.elements[1].color=hexc('#4fe0dc'); e=cr_.color_ramp.elements.new(.3); e.color=hexc('#12b0c4')
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=.9; n.inputs['Detail'].default_value=3; mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.55,1.6,1); bp=nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.45; bp.inputs['Distance'].default_value=.35; L=nt.links.new
    L(g.outputs['Position'],s.inputs[0]); L(s.outputs[1],mr.inputs[0]); L(mr.outputs[0],cr_.inputs[0]); L(cr_.outputs[0],b.inputs['Base Color']); L(g.outputs['Position'],mp.inputs[0]); L(mp.outputs[0],n.inputs['Vector']); L(n.outputs[0],bp.inputs['Height']); L(bp.outputs[0],b.inputs['Normal']); fin(o,m)
    random.seed(11); 
    def isle(x,y,s,trees=6):
        blob([((x+random.uniform(-6,6)*s,y+random.uniform(0,4),0),(random.uniform(4,6)*s,3*s,random.uniform(1.6,4)*s)) for _ in range(6)],mat('#3fae6a',.8,coat=0,col2='#9be08a',grad=(0,4*s),bump=.6,bscale=.6),vox=.4,smooth=4); ball((x,y-2*s,-.1),(11*s,4*s,.55*s),mat('#ffe7ae',.9,coat=0))
        for _ in range(trees): palm(x+random.uniform(-7,7)*s,y-2.4*s+random.uniform(0,1),.3,random.uniform(.55,.8)*s*1.4)
    def palm(x,y,z,s):
        l=random.uniform(-.8,.8); tube([(x,y,z),(x+.25*l*s,y,z+1.6*s),(x+l*s,y,z+3.3*s)],.17*s,mat('#a8713c',.7),rad=[1.3,1,.8]); t=(x+l*s,y,z+3.3*s)
        for i in range(9): a=i*.698+random.uniform(-.2,.2); r=1.9*s; ln=[(t[0]+r*q*math.cos(a),t[1]+r*q*math.sin(a),t[2]+s*(.75*math.sin(q*2.2)-1.15*q*q)) for q in(0,.3,.6,.85,1)]; tube(ln,.2*s,mat(random.choice(['#1f9a55','#35b35a','#5cc75a']),.45,coat=.4),rad=[.4,1.2,1.1,.6,.1],sc=(1,1,1))
        for i in range(3): ball((t[0]+.2*s*math.cos(i*2),t[1]-.15*s,t[2]-.12*s),.15*s,'#8a5228')
    isle(-19,38,1.0,7); isle(24,55,1.4,8); isle(3,95,1.6,3); isle(-48,70,1.7,5); isle(52,42,1.0,6)
    def boat(x,y,s,c):
        blob([((x,y,.35*s),(1.7*s,.5*s,.4*s)),((x+1.1*s,y,.5*s),(.9*s,.35*s,.3*s))],mat('#ffffff',.3),vox=.08); tube([(x,y,.4*s),(x,y,5*s)],.06*s,'#a8713c'); extrude([(.1,.9),(1.9,.9),(.1,4.8)],.04,mat('#ffffff',.6,emit=.1),loc=(x,y,0),bev=.02,sc=s,smooth=0); extrude([(-.1,.9),(-1.4,.9),(-.1,4.3)],.04,mat(c,.6),loc=(x,y,0),bev=.02,sc=s)
    shot('backdrop')
def flat(sc,rx=1,ry=1,res=256,look=(0,0,0),elev=4):
    start(sc,elev,look,res,48,None,1); r3.S.render.resolution_x=int(res*rx); r3.S.render.resolution_y=int(res*ry)
def net():
    flat(2.0,res=224); R=mat('#f6dfae',.7,coat=.1,bump=.8,bscale=26); f=lambda x,z:-.22*max(0,1-(x*x+z*z)*.45)
    for k in (-1,0,1):
        o=k*1.0
        for s in(1,-1): tube([(x,f(x,s*x+o)-.03*(1 if s>0 else 0),s*x+o) for x in [i*.2-1.4 for i in range(15)]],.045,R)
    for i in range(-3,4):
        for j in range(-3,4):
            if (i+j)%2==0: x,z=i*.5,j*.5; ball((x,f(x,z)-.03,z),.09,R,seg=20)
    G=mat('#2f9f63',.35,coat=.8,col2='#7fd86a',grad=(-1,.2))
    for x,h,l in((-.95,.5,.08),(-.78,.66,-.08)):
        if h>0: tube([(x,-.3,-1.05),(x+l,-.36,-1.05+h*.5),(x-l,-.34,-1.05+h)],.09,G,rad=[.8,1.2,.15])
def cloud():
    flat(9,1,.5,480,(0,0,.5)); random.seed(4); blob([((x,0,z),(r,1.1,r*.72)) for x,z,r in((-2.8,0,1.1),(-1.5,.5,1.5),(.1,.95,1.7),(1.6,.5,1.4),(2.8,0,1.1),(0,-.05,2.2),(-1.6,-.1,1.6),(1.6,-.1,1.6))],mat('#ffffff',.9,coat=0,emit=.3),vox=.09,smooth=4)
def boatf(c,name):
    flat(5.6,.8,1,300,(.1,0,2.2)); blob([((0,0,.2),(1.5,.5,.36)),((1.0,0,.36),(.9,.36,.3)),((-1,0,.25),(.7,.45,.3))],mat('#ffffff',.25,coat=1)); tube([(-1.5,-.35,.32),(0,-.52,.3),(1.6,-.25,.52)],.06,c); tube([(0,0,.3),(0,0,4.7)],.06,'#a8713c')
    for s,m in(((.12,.9),(1.75,.95),(1.1,2.4),(.12,4.5)),mat('#fffdf5',.6,emit=.12)),(((-.12,.9),(-1.3,.95),(-.8,2.2),(-.12,4.0)),mat(c,.6,emit=.1)): extrude(s,.03,m,bev=.03)
def frond():
    flat(4,1,1,420); random.seed(2)
    def lf(x0,z0,x1,z1,b,m,w):
        n=20; dx,dz=x1-x0,z1-z0; L=math.hypot(dx,dz); nx,nz=-dz/L,dx/L; tube([(x0+dx*t+nx*b*math.sin(math.pi*t*.9),0,z0+dz*t+nz*b*math.sin(math.pi*t*.9)) for t in(0,.25,.5,.75,1)],.04,'#4f9a3a',rad=[1.3,1,1,.8,.4])
        for i in range(1,n):
            t=i/n; px,pz=x0+dx*t+nx*b*math.sin(math.pi*t*.9),z0+dz*t+nz*b*math.sin(math.pi*t*.9); q=w*math.sin(math.pi*min(1,t*.85+.12))
            for s in(-1,1): ex,ez=px+dx/L*q*.75+nx*q*s,pz+dz/L*q*.75+nz*q*s; tube([(px,0,pz),((px+ex)/2,-.1,(pz+ez)/2+.05),(ex,.05,ez-.1*q)],.085,m,rad=[.6,1.2,.1])
    A=mat('#1c8f55',.4,coat=.5,col2='#4fc862',grad=(-1.6,2)); B=mat('#2fae5a',.4,coat=.5,col2='#9be064',grad=(-1.2,2)); lf(-2.1,2.0,-.6,-1.7,.35,A,.62); lf(-2.1,2.1,1.7,.9,.45,B,.66); lf(-2.1,2.1,.7,-.7,.4,A,.62)
def logo():
    flat(6.0,1,.62,640,(0,0,.1),2); B=mat('#0f6f8c',.25,coat=1); F=mat('#ffb81c',.2,coat=1,emit=.12,col2='#fff07a',grad=(-1.1,.7)); W=mat('#ffffff',.2,coat=1,emit=.1)
    def word(t,sz,m,x,z,d=0):
        o=text(t,sz,B,(x,.12,z-.05),(90,0,0),.12,.13*sz/1.6); text(t,sz,m,(x,-.1,z),(90,0,0),.1,.035)
    word('Gossip',2.0,F,0,-.42); word('Dockside',1.0,W,-.35,1.02)
Z=dict(deck=deck,bar=house,sign=roof,loft=loft,tables=tables,garden=garden)
if __name__=='__main__':
    for a in sys.argv[1:]:
        if a=='backdrop': backdrop(); continue
        if a=='boats': boatf('#ff5a4a','boat-a'); shot('boat-a'); boatf('#ffc42e','boat-b'); shot('boat-b'); continue
        if a in('net','cloud','frond','logo'): globals()[a](); shot(a); continue
        z,k=a.split('-'); begin(); 
        Z[z](k); shot('z-'+a)
