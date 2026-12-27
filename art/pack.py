import os; HERE=os.path.dirname(os.path.abspath(__file__))
import json,base64,io,os,sys
sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from finish import finish
import numpy as np
from PIL import Image, ImageFilter
O=HERE+'/renders/'
def grade(im,sat=1.28,con=1.07,lift=1.03):
    a=np.asarray(im.convert('RGBA')).astype(np.float32)/255; c=a[...,:3]; g=(c*[.3,.59,.11]).sum(-1,keepdims=True); c=g+(c-g)*sat; c=(c*lift-.5)*con+.5; a=np.concatenate([np.clip(c,0,1),a[...,3:]],-1); return Image.fromarray((a*255+.5).astype(np.uint8))
def enc(im,q=84): b=io.BytesIO(); im.save(b,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+base64.b64encode(b.getvalue()).decode()
A={}
def load(n): return Image.open(O+n+'.png').convert('RGBA')
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
for f in sorted(os.listdir(O)):
    n=f[:-4]
    if n[0:2] in('t_','z-') or n in('backdrop','cloud','boat-a','boat-b','frond','logo') or n.startswith('bust'): continue
    im=load(n)
    if not n.startswith('ui-') and n!='net':   # ground shadow: warmer, lighter, and gone before the picture edge
        a=np.asarray(im).astype(np.float32); H,W=a.shape[:2]; yy,xx=np.mgrid[:H,:W]; ed=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy))/(W*.14); dark=np.clip(1-a[...,:3].max(-1)/40,0,1); f=np.clip(ed,0,1); f=f*f*(3-2*f)*.8; a[...,3]*=1-dark*(1-f); a[...,0]+=dark*70; a[...,1]+=dark*32; a[...,2]+=dark*22; im=Image.fromarray(np.clip(a,0,255).astype(np.uint8))
    if n=='net': im.putalpha(im.getchannel('A').point(lambda v:int(v*.88)))
    A[n]=enc(finish(im).resize((104 if n.startswith('ui-') else 184,)*2,Image.LANCZOS),84)
for f in sorted(os.listdir(O)):
    n=f[:-4]
    if n.startswith('bust-'):
        im=finish(load(n),1.1); A[n]=enc(im,86); A['mini'+n[4:]]=enc(im.resize((150,150),Image.LANCZOS),84)
A['cloud']=enc(load('cloud'),80); A['frond']=enc(grade(load('frond'),1.15),80); A['boat-a']=enc(load('boat-a').resize((120,150),Image.LANCZOS)); A['boat-b']=enc(load('boat-b').resize((120,150),Image.LANCZOS))
l=grade(load('logo'),1.2); l=l.crop(l.getbbox()); A['logo']=enc(l.resize((300,int(300*l.height/l.width)),Image.LANCZOS),88); A['@logo']=[300,int(300*l.height/l.width)]
A['backdrop']=enc(finish(load('backdrop'),1.08,.7,0).convert('RGB'),80)
G={}
for z in('deck','bar','sign','loft','tables','garden'):
    ims={k:load(f'z-{z}-{k}') for k in('drift','tile','neon','worn')}; bb=[i.getchannel('A').point(lambda v:255 if v>14 else 0).getbbox() for i in ims.values()]; x0,y0,x1,y1=min(b[0] for b in bb)//2*2,min(b[1] for b in bb)//2*2,max(b[2] for b in bb),max(b[3] for b in bb); x1+=x1%2; y1+=y1%2
    G[z]=[x0/2,y0/2,(x1-x0)/2,(y1-y0)/2]
    for k,i in ims.items():
        if z=='deck':   # soft contact shadow where the house stands
            sh=Image.new('L',i.size,0); sh.paste(150,(140,776,764,806)); sh=sh.filter(ImageFilter.GaussianBlur(9)); d=Image.new('RGBA',i.size,(50,28,30,255)); m=np.minimum(np.asarray(sh),np.asarray(i)[...,3]); d.putalpha(Image.fromarray(m)); i=Image.alpha_composite(i,d)
        A[f'{z}-{k}']=enc(finish(i.crop((x0,y0,x1,y1)),1.12,.55,.4),82)
A['@zones']=G; json.dump(A,open(HERE+'/assets.json','w')); print({k:len(v) for k,v in A.items() if len(v)>60000}, 'total MB',sum(len(v) for v in A.values() if isinstance(v,str))/1e6, G)
