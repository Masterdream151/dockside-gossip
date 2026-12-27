import sys,random; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from r3 import *
import r3
def skin(col,blush='#ff7d6b',amt=.4):
    col=mix_hex(col,'#ffe2c4',.22); m=mat(col,.46,coat=.08,sss=.16); nt=m.node_tree
    if m.get('b'): return m
    m['b']=1; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); h_=next((n for n in nt.nodes if n.type=='HUE_SAT'),None); [setattr(n.inputs[1],'default_value',-.16) for n in nt.nodes if n.type=='MATH' and n.operation=='MULTIPLY_ADD' and n.inputs[1].default_value<0]; g=nt.nodes.new('ShaderNodeNewGeometry'); prev=hexc(col); last=None
    for p,rr,a in (((.47,-.6,-.2),.3,amt),((-.47,-.6,-.2),.3,amt),((0,-.88,-.2),.16,amt*.6)):
        d=nt.nodes.new('ShaderNodeVectorMath'); d.operation='DISTANCE'; d.inputs[1].default_value=p; nt.links.new(g.outputs['Position'],d.inputs[0])
        r=nt.nodes.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=0; r.inputs[2].default_value=rr; r.inputs[3].default_value=a; r.inputs[4].default_value=0; nt.links.new(d.outputs['Value'],r.inputs[0])
        x=nt.nodes.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[7].default_value=hexc(blush); nt.links.new(r.outputs[0],x.inputs[0])
        if last: nt.links.new(last,x.inputs[6])
        else: x.inputs[6].default_value=prev
        last=x.outputs[2]
    nt.links.new(last,h_.inputs['Color'] if h_ else b.inputs['Base Color']); return m
def person(sk,shirt,iris='#5a3a22',brow='#3a2620',mouth='smile',jaw=1,lash=1,browz=.36,lips=None,eye=1,neck=True,lids=None):
    s=skin(sk); W=mat('#fdf8f4',.1,coat=1); D=mat('#24161a',.3); dk=shade_hex(sk,.72); LID=mat(shade_hex(mix_hex(sk,'#ffe2c4',.22),.92),.4,sss=.1); CR=mat(dk,.5)
    blob([((0,.02,.14),(.75,.77,.80)),((0,-.08,-.3),(.6*jaw,.6,.52)),((0,-.2,-.62),(.36*jaw,.34,.28)),((0,-.34,-.8),(.17*jaw,.17,.12)),
      ((.36,-.38,-.12),(.25,.25,.2)),((-.36,-.38,-.12),(.25,.25,.2)),((0,-.62,.3),(.42,.14,.16)),
      ((0,-.72,-.02),(.055,.12,.2)),((0,-.82,-.2),(.085,.115,.075)),((.085,-.735,-.225),(.052,.075,.048)),((-.085,-.735,-.225),(.052,.075,.048)),((0,-.67,-.47),(.17,.1,.1)),
      ((.75,.06,-.06),(.085,.13,.19)),((-.75,.06,-.06),(.085,.13,.19))],s,vox=.028,smooth=7)
    if neck: lathe([(.29,-1.5),(.24,-1.12),(.27,-.7)],s); [tube([(x*.05,-.2,-1.36),(x*.17,-.2,-1.05)],.035,s) for x in(-1,1)]
    if shirt: blob([((0,.08,-1.55),(.84,.44,.5)),((.7,.08,-1.64),(.38,.36,.44)),((-.7,.08,-1.64),(.38,.36,.44))],shirt,vox=.045)
    q=eye
    for x in(-1,1):
        if q<.1: break
        cx=x*.285; ball((cx,-.60,.0),(.182,.155,.165),W); ball((cx-x*.012,-.70,.0),(.112,.072,.125),mat(iris,.08,coat=1,col2=shade_hex(iris,.32),grad=(-.07,.12))); ball((cx-x*.012,-.748,.0),(.058,.036,.066),mat('#120b0e',.05,coat=1))
        ball((cx-x*.012+.042,-.785,.052),.027,mat('#ffffff',.2,emit=1.3)); ball((cx-x*.012-.04,-.778,-.05),.013,mat('#ffffff',.2,emit=.7))
        up=[(cx-x*.185,-.655,-.015),(cx-x*.1,-.748,.095),(cx+x*.02,-.768,.135),(cx+x*.12,-.722,.105),(cx+x*.2,-.62,.02)]
        tube([(a,b+.022,c+.032) for a,b,c in up],.044,LID,rad=[.5,1,1.1,1,.5]); tube([(a,b+.012,c+.075) for a,b,c in up[1:4]],.012,CR,rad=[.3,1,.3])
        tube(up+([(cx+x*(.235+.03*lash),-.60,.05+.03*lash)] if lash else []),.021,D,rad=[.4,1,1.2,1.2,1,.2] if lash else [.4,.8,.9,.8,.4])
        if lash: [tube([(cx+x*d,-.72+e,.10-.55*abs(d-.05)*.6),(cx+x*(d+.05),-.735+e,.155-.5*abs(d-.05)*.6)],.009,D,rad=[1,.2]) for d,e in((.09,.0),(.14,.03),(.18,.06))]
        tube([(cx-x*.16,-.66,-.075),(cx,-.735,-.14),(cx+x*.16,-.66,-.08)],.017,LID,rad=[.4,1,.4])
        B=[mat(brow,.6,coat=.1),mat(shade_hex(brow,1.35),.6,coat=.1)]
        for i in range(11):
            t=i/10; bx=x*(.12+.40*t); by=-.795+.17*t*t; bz=browz-.04+.10*math.sin(math.pi*(.18+t*.72)); tube([(bx,by,bz-.028*(1-t*.6)),(bx+x*.045,by-.012,bz+.012),(bx+x*.10,by+.02,bz+.022*(1-t))],.024,B[i%2],rad=[.7,1,.15])
    lc=lips or mix_hex(sk,'#d2525a',.45); U=mat(shade_hex(lc,.88),.28,coat=.8,sss=.1); LO=mat(lc,.22,coat=1,sss=.1); K=mat('#5c1f26',.5)
    if mouth in('smile','lips'):
        e=.03 if mouth=='smile' else .012; w=.2 if mouth=='smile' else .165; f=1 if mouth=='lips' else .72
        tube([(-w,-.70,-.44+e),(-w*.45,-.775,-.455),(0,-.79,-.468),(w*.45,-.775,-.455),(w,-.70,-.44+e)],.036*f,U,rad=[.25,1,.8,1,.25]); tube([(-w*.85,-.71,-.462+e*.6),(0,-.785,-.525),(w*.85,-.71,-.462+e*.6)],.05*f,LO,rad=[.25,1.1,.25]); tube([(-w*1.05,-.70,-.435+e),(-w*.45,-.80,-.478),(0,-.822,-.49),(w*.45,-.80,-.478),(w*1.05,-.70,-.435+e)],.010,K)
        for x in(-1,1): ball((x*w*1.1,-.69,-.43+e),(.02,.02,.02),CR)
    elif mouth=='grin':
        T=mat('#fffaf4',.15,coat=1); tube([(-.2,-.70,-.42),(-.1,-.78,-.475),(0,-.80,-.49),(.1,-.78,-.475),(.2,-.70,-.42)],.047,T,rad=[.35,1,1.1,1,.35])
        for i in range(-3,4): tube([(i*.05,-.852+abs(i)*.012,-.455+abs(i)*.004),(i*.05,-.852+abs(i)*.012,-.52+abs(i)*.01)],.0035,mat('#d9c9c0',.5))
        tube([(-.235,-.68,-.395),(-.1,-.785,-.432),(0,-.80,-.442),(.1,-.785,-.432),(.235,-.68,-.395)],.026,U,rad=[.3,1,.8,1,.3]); tube([(-.21,-.69,-.425),(0,-.79,-.548),(.21,-.69,-.425)],.034,LO,rad=[.25,1.1,.25])
def _rgb(h): return [int(h[i:i+2],16) for i in(1,3,5)]
def shade_hex(h,f): return '#%02x%02x%02x'%tuple(max(0,min(255,int(v*f))) for v in _rgb(h))
def mix_hex(a,b,t): return '#%02x%02x%02x'%tuple(int(p+(q-p)*t) for p,q in zip(_rgb(a),_rgb(b)))
_sr=random.Random(3)
def strand(p,r,m,rad=(.7,1.1,1,.12)):
    """a lock of hair: a body plus fine strands lying along it, some lighter, some darker"""
    o=tube(p,r*.93,m,rad=list(rad)); V=[shade(m,f) for f in(.72,.9,1.22,1.5)]; n=6
    for i in range(n):
        a=math.pi*(1.02+.96*i/(n-1)); d=r*.82; dx,dy=math.cos(a)*d,math.sin(a)*d*.9; j=_sr.uniform(-.25,.25)*r; k=len(p)-1
        tube([(x+dx*(rad[min(len(rad)-1,round(t*(len(rad)-1)/max(1,k)))]*.95)+j*t/max(1,k),y+dy*rad[min(len(rad)-1,round(t*(len(rad)-1)/max(1,k)))],z-_sr.uniform(0,.03)*(t==k)) for t,(x,y,z) in enumerate(p)],r*_sr.uniform(.17,.3),V[_sr.randrange(4)],rad=[.5,1,1,.1])
    return o
def cap(m): ball((0,.17,.25),(.87,.83,.79),m)
def bust(name,res=448,n=48): shot('bust-'+name)
def fill():   # soft light from the viewer so hats and fringes don't bury the face
    d=bpy.data.lights.new('f','AREA'); d.size=5; d.energy=230; d.color=hexc('#ffe6d2')[:3]; o=bpy.data.objects.new('f',d); r3.S.collection.objects.link(o); o.location=(.6,-7,-.6); o.rotation_euler=(Vector((0,0,0))-o.location).to_track_quat('-Z','Y').to_euler()
def go(): start(3.3,elev=5,look=(0,0,-.12),res=448,samples=48,catcher=None,key=1.2); fill()
def wavy(x0,y0,z0,x1,y1,z1,r,m,ph=0,amp=.09,n=9):
    P=[]
    for k in range(n):
        t=k/(n-1); P.append((x0+(x1-x0)*t+amp*math.sin(ph+t*11)*(.4+t),y0+(y1-y0)*t+amp*.7*math.cos(ph+t*11),z0+(z1-z0)*t))
    for i in range(4):
        a=math.pi*(1.1+.27*i); tube([(x+math.cos(a)*r*.85,y+math.sin(a)*r*.85,z) for x,y,z in P],r*.26,shade(m,(.7,1.25,.88,1.5)[i]),rad=[.6,1,1,.9,.15])
    return tube(P,r,m,rad=[.7,1.1,1.1,1,.9,.25])
def ines():
    go(); H=mat('#4a2018',.3,coat=.6,col2='#8a4a34',grad=(-1.1,1.1)); person('#d49165',mat('#fff3e0',.6),iris='#4a7a3a',brow='#3a1c1a',mouth='smile',lash=1.2); random.seed(5)
    cap(H); blob([((x*.62,.25,z),(.4,.45,.55)) for x in(-1,1) for z in(-.45,.1)]+[((0,.2,.35),(.92,.84,.78))],H)
    for x in(-1,1):
        for k in range(9): wavy(x*.12*(k%3),-.46+.09*k,1.0-.02*k,x*(1.02+.05*(k%3)),-.38+.12*k,-.75-.12*(k%2),.135,H,ph=k*1.7+x)
        for k in range(4): wavy(x*.05,-.5-.05*k,.98-.06*k,x*(.74-.12*k),-.62,.42+.06*k,.1,H,ph=k*2,amp=.04,n=6)
    F=mat('#ff5f6d',.3)
    for k in range(6): ball((.72+.15*math.cos(k*1.047),-.68,.66+.15*math.sin(k*1.047)),(.105,.05,.105),F)
    ball((.72,-.73,.66),.075,'#ffcf3f'); A=mat('#3fbf86',.5)
    extrude([(-.42,-.6),(.42,-.6),(.36,.18),(-.36,.18)],.06,A,loc=(0,-.45,-1.55),bev=.04,rot=(-14,0,0))
    for x in(-1,1): tube([(x*.33,-.42,-1.36),(x*.36,-.1,-1.14),(x*.38,.2,-1.18)],.055,A)
def pilar():
    go(); H=mat('#c9d2dc',.32,coat=.5,col2='#eef3f8',grad=(-1.2,.6)); person('#dc9c6c',mat('#1c5f78',.55),iris='#3a6d8c',brow='#97a0ab',mouth='smile',lash=1); cap(H)
    for x in(-1,1):
        for k in range(5): strand([(x*(.5+.06*k),-.42+.12*k,.55),(x*(.86+.03*k),-.38+.14*k,.15),(x*(.93+.03*k),-.32+.15*k,-.45),(x*(.8+.04*k),-.3+.15*k,-1.02)],.15,H)
    W=mat('#ffffff',.4); N=mat('#17455c',.35); G=mat('#ffc23a',.2,metal=.6)
    lathe([(.0,1.33),(.5,1.32),(.92,1.2),(1.0,1.02),(.86,.86),(.84,.62)],W,rot=(-9,0,0),loc=(0,.05,.02)); lathe([(.855,.86),(.875,.84),(.875,.6),(.85,.56)],N,rot=(-9,0,0),loc=(0,.05,.02)); lathe([(.885,.655),(.9,.63),(.885,.605)],G,rot=(-9,0,0),loc=(0,.05,.02))
    extrude([(-.72,.12),(-.4,-.18),(0,-.28),(.4,-.18),(.72,.12),(.4,.05),(0,0),(-.4,.05)],.05,N,loc=(0,-.72,.63),rot=(68,0,0),bev=.03,smooth=5)
    ball((0,-.86,.86),(.13,.05,.13),G); tube([(0,-.92,.95),(0,-.93,.78)],.018,N); tube([(-.07,-.92,.83),(0,-.94,.775),(.07,-.92,.83)],.016,N)
    for x in(-1,1): tube([(x*.6,-.15,-1.2),(x*.3,-.42,-1.42),(0,-.5,-1.8)],.09,W)
    ball((0,-.52,-1.62),(.12,.08,.1),'#ff5f57'); extrude([(0,.0),(.16,-.32),(-.16,-.32)],.05,'#ff5f57',loc=(0,-.5,-1.62),bev=.03)
def dez():
    go(); H=mat('#1f9fc0',.3,coat=.6,col2='#5fe0ea',grad=(.3,1.5)); person('#8f5a3a',mat('#ffc53a',.6),iris='#4a2c18',brow='#2a1712',mouth='grin',lash=0); cap(mat('#2a1a1a',.4)); random.seed(2)
    for k in range(26):
        a=random.uniform(-1.25,1.25); d=random.random(); strand([(math.sin(a)*.5,-.1-.45*math.cos(a)*(1-d),.75+.1*d),(math.sin(a)*.72,-.3*math.cos(a)+.1,1.12+.1*d),(math.sin(a)*.95+.18,-.25+.5*d,1.42+.1*random.random())],.15,H,(.9,1.2,.8,.1))
    R=mat('#ff5a4a',.25); K=mat('#33262e',.3); tube([(-.92,.02,.0),(-.95,.02,.6),(-.62,.05,1.08),(0,.05,1.25),(.62,.05,1.08),(.95,.02,.6),(.92,.02,0)],.065,K)
    for x in(-1,1): lathe([(0,.13),(.2,.13),(.27,.06),(.28,-.06),(.24,-.12),(0,-.12)],R,loc=(x*.93,-.02,-.06),rot=(0,x*90,0)); ball((x*1.07,-.02,-.06),(.04,.13,.13),mat('#fff0dc',.3))
    text('5',.4,mat('#ff5a4a',.5),(0,-.5,-1.5),(80,0,0),.02)
def tam():
    go(); B=mat('#f4f1ea',.5,coat=.2); person('#eaae88',mat('#3d8296',.6),iris='#3c7a96',brow='#e6e2d8',mouth='none',lash=0,browz=.33); random.seed(4)
    blob([((0,-.5,-.72),(.55,.32,.38)),((.38,-.4,-.5),(.3,.3,.36)),((-.38,-.4,-.5),(.3,.3,.36)),((0,-.5,-1.02),(.34,.26,.3)),((.62,-.18,-.3),(.18,.24,.34)),((-.62,-.18,-.3),(.18,.24,.34))],B)
    for x in(-1,1):
        for k in range(6): strand([(x*(.1+.11*k),-.74+.05*k,-.45),(x*(.12+.11*k),-.84+.07*k,-.75),(x*(.06+.07*k),-.76+.06*k,-1.15+.04*k)],.11,B)
        strand([(0,-.86,-.33),(x*.2,-.88,-.38),(x*.42,-.74,-.36),(x*.56,-.6,-.28)],.095,B,(1,1.25,1,.2))
        for k in range(3): strand([(x*.8,-.2+.2*k,.35),(x*.93,-.1+.2*k,.05),(x*.84,-.1+.2*k,-.25)],.13,B)
    tube([(-.13,-.86,-.53),(0,-.885,-.565),(.13,-.86,-.53)],.022,mat('#8a3a34',.4),rad=[.6,1,.6])
    Y=mat('#ffc32e',.35,coat=.8); lathe([(0,1.4),(.4,1.36),(.72,1.14),(.86,.7),(.88,.52),(1.22,.34),(1.42,.16),(1.4,.13),(1.18,.27),(.84,.44)],Y,rot=(-10,0,0),loc=(0,.03,.08)); lathe([(.885,.72),(.905,.66),(.9,.54),(.885,.5)],mat('#e08a1c',.4),rot=(-10,0,0),loc=(0,.03,.08))
def rufus():
    go(); K=mat('#3a2422',.3,coat=.6); person('#f0b58c',mat('#fffaf2',.6),iris='#5a3a1e',brow='#3a2422',mouth='none',lash=0,browz=.34,jaw=1.12)
    R=mat('#f0483e',.45); ball((0,.16,.47),(.86,.84,.68),R); tube([(-.82,-.18,.47),(-.5,-.62,.55),(0,-.78,.58),(.5,-.62,.55),(.82,-.18,.47)],.1,R)
    for p in((-.4,-.55,.85),(.05,-.62,.95),(.45,-.5,.88),(-.1,-.38,1.05),(.3,-.7,.68),(-.25,-.72,.7),(-.66,-.38,.68),(.68,-.35,.72)): ball(p,(.07,.07,.07),mat('#fff3e6',.5))
    ball((.95,.05,.42),.13,R); extrude([(0,0),(.42,.2),(.3,.02),(.46,-.16)],.08,R,loc=(1.0,.02,.42),bev=.04); 
    for x in(-1,1):
        for k in range(4): strand([(x*.02,-.9+.02*k,-.33-.03*k),(x*.24,-.93+.03*k,-.42-.03*k),(x*.46,-.78,-.42-.02*k),(x*(.68+.02*k),-.62,-.24+.02*k)],.1,K,(1,1.35,1,.1))
        for k in range(2): strand([(x*.8,-.2+.2*k,.3),(x*.86,-.18+.2*k,.05),(x*.8,-.2+.2*k,-.2)],.1,K)
    tube([(-.12,-.845,-.56),(0,-.86,-.59),(.12,-.845,-.56)],.03,mat('#c25a50',.3),rad=[.5,1,.5])
    for x in(-1,1): tube([(x*.55,-.2,-1.2),(x*.25,-.42,-1.33),(0,-.5,-1.55)],.08,mat('#ffffff',.5))
    for z in(-1.72,-1.95): ball((0,-.42,z),.045,'#f0483e')
def yuki():
    go(); H=mat('#241d33',.22,coat=1,col2='#4a3f6e',grad=(-.6,1.3)); person('#f6cba6',mat('#9a78e8',.6),iris='#5a3424',brow='#241d33',mouth='lips',lash=.7,lips='#d9626a',browz=.33); cap(H)
    blob([((0,.25,.3),(.9,.78,.78)),((.62,.2,-.35),(.36,.5,.55)),((-.62,.2,-.35),(.36,.5,.55)),((0,.5,-.35),(.75,.4,.55))],H)
    for x in(-1,1):
        for k in range(5): strand([(x*.2,-.35+.1*k,1.0),(x*(.78+.02*k),-.38+.13*k,.55),(x*(.93+.01*k),-.36+.14*k,-.1),(x*(.78+.02*k),-.4+.15*k,-.82)],.17,H,(.7,1.1,1.1,.45))
    for k in range(9): x=-.58+k*.145; strand([(x*.5,-.3,1.04),(x*.92,-.72+.18*abs(x),.78),(x,-.8+.24*abs(x),.44)],.115,H,(.7,1.15,.7))
    G=mat('#ffb93a',.2,metal=.8)
    for x in(-1,1): tube([(x*.3+.245*math.cos(a*math.pi/10),-.86,.01+.245*math.sin(a*math.pi/10)) for a in range(20)],.026,G,cyc=True); tube([(x*.54,-.84,.04),(x*.78,-.3,.06)],.02,G)
    tube([(-.06,-.87,.04),(0,-.88,.065),(.06,-.87,.04)],.024,G); blob([((0,-.02,-1.12),(.42,.38,.14))],mat('#b79bff',.6)) if False else None
    lathe([(.42,-1.3),(.4,-1.18),(.33,-1.1)],mat('#7f5fd0',.6))
def bram():
    go(); B=mat('#d9601f',.35,coat=.5,col2='#f59a45',grad=(-1.3,-.2)); person('#f3bf96',mat('#f26a4a',.6),iris='#3f8a5c',brow='#c2541c',mouth='none',lash=0,browz=.32,jaw=1.1)
    blob([((0,-.48,-.72),(.62,.32,.4)),((.45,-.35,-.48),(.28,.32,.4)),((-.45,-.35,-.48),(.28,.32,.4)),((0,-.46,-.98),(.42,.28,.26)),((.68,-.15,-.2),(.15,.24,.36)),((-.68,-.15,-.2),(.15,.24,.36))],B)
    for x in(-1,1):
        for k in range(6): strand([(x*(.08+.12*k),-.74+.06*k,-.46+.03*k),(x*(.11+.12*k),-.84+.08*k,-.78+.02*k),(x*(.07+.1*k),-.76+.07*k,-1.12+.05*k)],.12,B)
        strand([(0,-.86,-.34),(x*.2,-.88,-.38),(x*.4,-.75,-.38),(x*.52,-.62,-.34)],.09,B,(1,1.2,1,.2))
    tube([(-.13,-.86,-.53),(0,-.885,-.565),(.13,-.86,-.53)],.024,mat('#8a3a34',.4),rad=[.6,1,.6])
    N=mat('#14657a',.75,coat=0); lathe([(0,1.36),(.35,1.32),(.7,1.1),(.88,.72),(.9,.5)],N,rot=(-8,0,0),seg=96,wave=(26,.018)); lathe([(.88,.74),(.98,.72),(1.0,.55),(.98,.38),(.88,.36)],mat('#2f97a8',.75,coat=0),rot=(-8,0,0),seg=120,wave=(34,.02),loc=(0,0,.03))
    P=mat('#fff4e2',.8,coat=0); random.seed(1); blob([((random.gauss(0,.1),.2+random.gauss(0,.1),1.48+random.gauss(0,.1)),.14) for _ in range(16)],P,vox=.04,smooth=2)
    lathe([(.52,-1.36),(.5,-1.18),(.36,-1.08)],mat('#fff4e2',.7),seg=96,wave=(30,.02))
def zadie():
    go(); H=mat('#2a1719',.45,coat=.4,col2='#5a3230',grad=(-.2,1.7)); person('#8a5638',mat('#ff6450',.5),iris='#3a2014',brow='#21120f',mouth='lips',lips='#e0485a',lash=1.5,browz=.38); cap(H); random.seed(8)
    for x in(-1,1):
        pts=[]
        for i in range(70):
            z=1-2*(i+.5)/70; a=i*2.39996; q=math.sqrt(1-z*z); pts.append(((x*.78+q*math.cos(a)*.36,.15+q*math.sin(a)*.36,.98+z*.36),.12))
        blob(pts+[((x*.78,.15,.98),.36)],H,vox=.03,smooth=2); tube([(x*.62+.17*math.cos(k*.63),.1+.17*math.sin(k*.63),.86+.12*math.cos(k*.63)*-x) for k in range(10)],.05,mat('#ffc63a',.3),cyc=True)
    for k in range(7): x=-.6+.2*k; strand([(x*.5,-.42,.84),(x*.8,-.4,.92),(x*1.0,-.1,1.0)],.13,H,(.5,1.1,.7))
    G=mat('#ffc42e',.15,metal=.9)
    for x in(-1,1): tube([(x*.92+.2*math.cos(k*.63),-.12,-.46+.2*math.sin(k*.63)) for k in range(10)],.036,G,cyc=True)
    tube([(.3*math.cos(k*.63),.02+.3*math.sin(k*.63)*.95,-1.12-.06*math.sin(k*.63)*-1) for k in range(10)],.045,mat('#fff',.2) if False else G,cyc=True)
def finch():
    go(); H=mat('#8f6a45',.4,coat=.4); person('#f2c6a2',mat('#2aa06a',.6),iris='#4d7a4a',brow='#7a5836',mouth='line',lash=0,jaw=.9,browz=.34); ball((0,.2,.15),(.87,.78,.6),H)
    N=mat('#1f8f5c',.45); D=mat('#125a3a',.35); lathe([(0,1.26),(.5,1.24),(.86,1.1),(.92,.92),(.86,.8),(.85,.6)],N,rot=(-9,0,0),loc=(0,.05,.02)); lathe([(.86,.78),(.88,.75),(.88,.6),(.85,.56)],D,rot=(-9,0,0),loc=(0,.05,.02))
    extrude([(-.7,.12),(-.4,-.2),(0,-.3),(.4,-.2),(.7,.12),(.4,.05),(0,0),(-.4,.05)],.05,D,loc=(0,-.7,.62),rot=(66,0,0),bev=.03,smooth=5)
    extrude([(-.2,-.13),(.2,-.13),(.2,.13),(-.2,.13)],.04,'#ffffff',loc=(0,-.85,.94),rot=(-8,0,0),bev=.02); tube([(-.19,-.9,1.05),(0,-.91,.93),(.19,-.9,1.05)],.016,'#2f8a60',smooth=False)
    for x in(-1,1): strand([(0,-.87,-.34),(x*.16,-.89,-.38),(x*.32,-.8,-.37),(x*.46,-.7,-.27)],.06,H,(1,1.3,1,.1))
    tube([(-.1,-.79,-.53),(0,-.81,-.545),(.1,-.79,-.53)],.022,mat('#a5514a',.4),rad=[.6,1,.6])
    for x in(-1,1): extrude([(0,0),(x*.36,.17),(x*.36,-.17)],.1,'#ff5a4a',loc=(0,-.42,-1.24),bev=.05); tube([(x*.1,-.3,-1.12),(x*.42,-.25,-1.24),(x*.5,-.3,-1.4)],.06,mat('#fff',.5) if False else mat('#ffffff',.5))
    ball((0,-.47,-1.24),.08,'#ffc42e')
def lolo():
    go(); P=mat('#ff6fa0',.32,coat=.7); H=mat('#f3f0f5',.35); person('#d99e74',mat('#25b3c4',.5),brow='#8a7f80',mouth='lips',lash=0,lips='#d81f45',browz=.42,eye=.01)
    blob([((0,.18,.3),(.93,.86,.82)),((.66,.1,-.3),(.24,.5,.5)),((-.66,.1,-.3),(.24,.5,.5)),((0,.35,-.4),(.8,.55,.6)),((0,-.1,-1.0),(.42,.36,.14))],P)
    tube([(-.82,-.35,-.2),(-.78,-.48,.3),(-.45,-.66,.7),(0,-.75,.82),(.45,-.66,.7),(.78,-.48,.3),(.82,-.35,-.2),(.6,-.4,-.72),(0,-.5,-1.0),(-.6,-.4,-.72)],.09,P,cyc=True)
    for a,b in((-.5,.95),(0,1.05),(.5,.95),(-.25,.86),(.27,.88),(-.76,.62),(.78,.62)): ball((a,-.72+.42*abs(a)+(b-.86)*1.1,b),(.075,.06,.075),mat('#ffffff',.4))
    for x in(-1,1): strand([(0,-.74,.7),(x*.3,-.77,.6),(x*.58,-.62,.38)],.1,H,(1,1.2,.3))
    K=mat('#1c1318',.32,coat=.25); G=mat('#ffc42e',.15,metal=.9)
    for x in(-1,1): extrude([(x*.05,.12),(x*.28,.2),(x*.62,.24),(x*.6,-.02),(x*.45,-.2),(x*.2,-.2),(x*.07,-.08)],.06,K,loc=(0,-.83,.02),bev=.035,smooth=5); tube([(x*.2,-.9,.1),(x*.3,-.905,.14)],.02,mat('#ffffff',.2,emit=.6)); tube([(x*.62,-.8,.16),(x*.8,-.3,.12)],.035,K); ball((x*.8,-.32,-.42),.085,G)
    tube([(-.08,-.86,.1),(.08,-.86,.1)],.035,K)
    for k in range(9): a=-1.1+k*.275; ball((math.sin(a)*.42,-.1-.4*math.cos(a),-1.2-.1*math.cos(a)),.075,mat('#fffaf0',.12,coat=1))
def animal_eyes(x0,y,z,r,iris):
    for x in(-1,1):
        ball((x*x0,y,z),(r,r*.7,r*1.1),mat(iris,.08,coat=1)); ball((x*x0+r*.35,y-r*.66,z+r*.45),r*.3,mat('#ffffff',.2,emit=1.2)); ball((x*x0-r*.25,y-r*.7,z-r*.35),r*.14,mat('#ffffff',.2,emit=.8))
def pudge():
    go(); F=mat('#9a5f36',.6,coat=.15,col2='#c08348',grad=(-1.2,1),bump=.25,bscale=14); L=mat('#f3d9b0',.6,coat=.1,bump=.2,bscale=14); K=mat('#2a1a1c',.15,coat=1)
    blob([((0,0,.05),(1.02,.86,.86)),((0,-.1,-.3),(.95,.8,.6)),((.8,.1,.72),(.23,.16,.24)),((-.8,.1,.72),(.23,.16,.24)),((0,.12,-1.62),(.95,.56,.7)),((.78,0,-1.6),(.3,.3,.5)),((-.78,0,-1.6),(.3,.3,.5))],F)
    for x in(-1,1): ball((x*.8,-.03,.73),(.13,.06,.14),mat('#e8a58a',.6))
    blob([((.24,-.78,-.33),(.32,.24,.27)),((-.24,-.78,-.33),(.32,.24,.27)),((0,-.72,-.52),(.32,.24,.2))],L); ball((0,-.4,-1.75),(.55,.3,.62),L)
    blob([((0,-1.0,-.08),(.17,.12,.11)),((0,-1.0,-.17),(.08,.09,.1))],K); tube([(0,-1.01,-.24),(0,-1.02,-.36)],.018,K)
    for x in(-1,1):
        tube([(0,-1.02,-.36),(x*.13,-1.0,-.45),(x*.3,-.95,-.38)],.02,K,rad=[1,1,.6])
        for k in range(3): tube([(x*.42,-.92,-.3-.08*k),(x*.8,-.95,-.24-.1*k),(x*1.12,-.8,-.2-.15*k)],.013,mat('#fff6ea',.4),rad=[1,1,.3])
    animal_eyes(.42,-.74,.14,.15,'#2a1613')
    for x in(-1,1): tube([(x*.28,-.8,.42),(x*.45,-.78,.47),(x*.6,-.68,.42)],.03,mat('#6a3c20',.6),rad=[.6,1,.5])
    R=mat('#ff5a4a',.4); lathe([(.72,-1.12),(.82,-1.05),(.83,-.95),(.74,-.88)],R,sc=(1,.85,1)); ball((0,-.76,-1.14),(.14,.1,.14),mat('#ffc42e',.18,metal=.8))
def marlo():
    start(3.2,elev=6,look=(.28,0,-.3),res=448,samples=48,catcher=None,key=.95); fill(); W=mat('#fbfbf7',.5,coat=.2,sss=.05,col2='#ffffff',grad=(-1.6,0)); O=mat('#ff9a2e',.3,coat=.7,col2='#ffc65c',grad=(-.5,.6)); Y=mat('#ffd36a',.28,coat=.8)
    blob([((-.12,0,.45),(.5,.46,.5)),((-.2,.02,.05),(.36,.34,.45)),((-.32,.05,-.35),(.38,.36,.45)),((-.38,.1,-1.15),(.78,.62,.72)),((-.85,.15,-1.4),(.45,.4,.35))],W)
    # beak and pouch, turned to the viewer's right
    tube([(.2,-.18,.42),(.62,-.3,.32),(1.1,-.42,.2),(1.55,-.52,.12),(1.68,-.55,.02)],.13,Y,rad=[1.35,1.15,.9,.75,.35]); blob([((.55,-.28,.1),(.4,.17,.24)),((.92,-.38,.0),(.4,.17,.26)),((1.2,-.45,.02),(.3,.12,.14))],O)
    ball((.12,-.43,.56),(.16,.1,.17),mat('#ffffff',.12,coat=1)); ball((.165,-.505,.555),(.095,.05,.11),mat('#5a3a1e',.1,coat=1)); ball((.18,-.545,.555),(.055,.03,.07),mat('#1a1012',.1,coat=1)); ball((.215,-.575,.61),.028,mat('#ffffff',.2,emit=1.3))
    tube([(-.03,-.45,.76),(.12,-.5,.82),(.28,-.42,.76)],.035,mat('#6d6a66',.5),rad=[.5,1,.5])
    N=mat('#17566b',.5); lathe([(0,1.02),(.3,1.0),(.52,.86),(.55,.68),(.5,.58)],N,loc=(-.14,.02,.12),rot=(-6,8,0)); lathe([(.5,.62),(.555,.6),(.555,.5),(.5,.48)],mat('#ffc42e',.3),loc=(-.14,.02,.14),rot=(-6,8,0)); extrude([(-.42,.1),(-.2,-.22),(.1,-.28),(.38,-.12),(.46,.14),(.0,.04)],.045,N,loc=(.02,-.42,.7),rot=(66,6,14),bev=.03,smooth=5)
    R=mat('#ff5a4a',.45); lathe([(.36,-.12),(.44,-.02),(.44,.08),(.36,.14)],R,loc=(-.27,.03,-.32),rot=(0,-8,0)); extrude([(0,0),(.2,-.36),(-.16,-.42)],.07,R,loc=(-.08,-.42,-.38),bev=.04); ball((-.06,-.44,-.36),.1,R)
    G=mat('#8fa3ad',.5,coat=.2); 
    for k in range(5): strand([(-.62+.03*k,-.42,-.72-.02*k),(-.62-.06*k,-.58,-1.05-.05*k),(-.78-.14*k,-.5,-1.42-.02*k+.05*k)],.17,mat(['#e9eef0','#dbe4e8','#c3d0d6','#a3b5bf','#7d929e'][k],.5),(.8,1.2,1,.15))
def radio():
    start(3.2,elev=12,look=(0,0,-.1),res=448,samples=48,catcher=None,key=.95); W=mat('#a4592c',.3,coat=.9,col2='#c97b42',grad=(-1,.8)); G=mat('#ffc42e',.18,metal=.85)
    box((0,0,-.2),(2.3,.9,1.5),W,.22,seg=8); box((0,-.4,-.2),(2.0,.16,1.22),mat('#f6e3bd',.45),.1); lathe([(0,.06),(.42,.06),(.48,0),(.48,-.05)],mat('#4a2c24',.6),loc=(-.45,-.5,-.2),rot=(90,0,0))
    for k in range(-3,4): tube([(-.45-math.sqrt(max(.01,.17-(k*.115)**2)),-.58,-.2+k*.115),(-.45+math.sqrt(max(.01,.17-(k*.115)**2)),-.58,-.2+k*.115)],.026,G)
    box((.5,-.48,.1),(.72,.08,.34),mat('#ffe08a',.2,emit=.9),.05); tube([(.6,-.55,-.02),(.6,-.55,.23)],.018,'#e8402f'); tube([(.18,-.55,-.13),(.84,-.55,-.13)],.02,G)
    for x,q in((.3,.13),(.72,.13)): lathe([(0,.12),(q*.8,.12),(q,.06),(q,0)],G,loc=(x,-.5,-.45),rot=(90,0,0),wave=(12,.05))
    tube([(.75,0,.5),(1.15,.05,1.3)],.03,mat('#d8dde2',.15,metal=1)); ball((1.15,.05,1.32),.07,'#ff5a4a'); tube([(-.6,0,.55),(-.45,0,.8),(.35,0,.8),(.5,0,.55)],.06,'#5a3020')
    for x in(-.8,.8): ball((x,0,-1.0),(.14,.2,.1),'#4a2c24')
if __name__=='__main__':
    for n in sys.argv[1:]: globals()[n](); bust(n)
