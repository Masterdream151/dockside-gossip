import numpy as np, cv2
from PIL import Image
def finish(im,sat=1.16,amt=.7,line=.55):
    """painted finish: soften flat areas into brushy patches, keep edges, deepen the silhouette, split-tone light and shade"""
    a=np.asarray(im.convert('RGBA')); rgb=a[...,:3].copy(); al=a[...,3].astype(np.float32)/255; h,w=al.shape
    m=(al>.5).astype(np.uint8); rgb=cv2.inpaint(rgb,(1-m)*255,3,cv2.INPAINT_TELEA) if 0 else rgb
    k=max(5,w//50)|1; f=cv2.bilateralFilter(rgb,k,34,k*.7); f=cv2.bilateralFilter(f,k,24,k*.7); c=(f*amt+rgb*(1-amt)).astype(np.float32)/255
    lum=(c*[.3,.59,.11]).sum(-1,keepdims=True); c=lum+(c-lum)*sat
    blur=cv2.GaussianBlur(c,(0,0),w/28); c=c+(c-blur)*.28                       # local contrast
    lum=np.clip((c*[.3,.59,.11]).sum(-1,keepdims=True),0,1); s=lum*lum*(3-2*lum); c=c*(1-.45)+c*(s/np.maximum(lum,.02))*.45
    c+= (1-lum)**2*np.array([.012,-.012,.03])+lum**2*np.array([.035,.018,-.03])
    solid=np.clip((al-.75)/.25,0,1); r=max(1.2,w/150); inner=cv2.GaussianBlur(solid,(0,0),r); e=np.clip((1-inner)*2.0,0,1)[...,None]*line; c=c*(1-e*(1-np.clip(c*c*.9+.05,0,1)*.6)*.75)
    return Image.fromarray(np.concatenate([(np.clip(c,0,1)*255).astype(np.uint8),a[...,3:]],-1))
