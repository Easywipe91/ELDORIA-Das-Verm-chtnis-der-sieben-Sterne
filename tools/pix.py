"""Kleine Pixel-Art-Bibliothek: ASCII-Sprites, schattierte Formen, Outlines."""
import numpy as np
from PIL import Image
OUT=(24,18,38,255)
def hexc(h): return tuple(int(h[i:i+2],16) for i in (0,2,4))+(255,)
def ramp(*hs): return [hexc(h) for h in hs]   # dunkel -> hell
def new(w,h): return np.zeros((h,w,4),np.uint8)
def asc(rows,pal,w=None):
    w=w or max(map(len,rows)); a=new(w,len(rows))
    for y,r in enumerate(rows):
        assert len(r)<=w,(r,len(r))
        for x,c in enumerate(r):
            if c!='.' and c!=' ': a[y,x]=pal[c]
    return a
def paste(dst,src,x,y):
    H,W=dst.shape[:2];h,w=src.shape[:2]
    x0,y0=max(0,x),max(0,y);x1,y1=min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0: return dst
    s=src[y0-y:y1-y,x0-x:x1-x];m=s[...,3]>0;dst[y0:y1,x0:x1][m]=s[m];return dst
def outline(a,c=None):
    """Kontur in dunkler Eigenfarbe; mit c in fester Farbe."""
    m=a[...,3]>0;p=np.pad(m,1);n=(p[:-2,1:-1]|p[2:,1:-1]|p[1:-1,:-2]|p[1:-1,2:])&~m;o=a.copy();H,W=m.shape
    for y,x in zip(*np.where(n)):
        if c is not None: o[y,x]=c;continue
        q=[a[j,i,:3].astype(int) for i,j in((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if 0<=i<W and 0<=j<H and m[j,i]]
        o[y,x]=(*(np.min(q,0)*.3+np.array([10,6,20])).astype(int),255)
    return o
def blob(a,cx,cy,rx,ry,r,noise=0,rng=None,flat=1.0,bias=0.0):
    H,W=a.shape[:2];yy,xx=np.mgrid[0:H,0:W]
    dx=(xx+.5-cx)/rx;dy=(yy+.5-cy)/ry;d=dx*dx+dy*dy;m=d<=1
    z=np.sqrt(np.clip(1-d,0,1));l=(-dx*.5-dy*.65+z*.6)*.5*flat+.45+bias
    if noise: l=l+(rng.random((H,W))-.5)*noise
    l=l+(((xx+yy)%2)-.5)*.07
    i=np.clip((l*len(r)).astype(int),0,len(r)-1);a[m]=np.array(r,np.uint8)[i[m]];return a
def line(a,x0,y0,x1,y1,c,w=1):
    n=int(max(abs(x1-x0),abs(y1-y0))*2)+1
    for i in range(n+1):
        t=i/n;x=x0+(x1-x0)*t;y=y0+(y1-y0)*t
        for yy in range(int(round(y-w/2+.5)),int(round(y-w/2+.5))+w):
            for xx in range(int(round(x-w/2+.5)),int(round(x-w/2+.5))+w):
                if 0<=yy<a.shape[0] and 0<=xx<a.shape[1]: a[yy,xx]=c
    return a
def rect(a,x,y,w,h,c): a[max(0,y):max(0,y+h),max(0,x):max(0,x+w)]=c;return a
def flip(a): return a[:,::-1].copy()
def sheet(fr):
    h=max(f.shape[0] for f in fr);w=max(f.shape[1] for f in fr);s=new(w*len(fr),h)
    for i,f in enumerate(fr): paste(s,f,i*w+(w-f.shape[1])//2,h-f.shape[0])
    return s
def save(a,p): Image.fromarray(a).save(p)
def vnoise(h,w,s,rng):
    g=rng.random((h//s+3,w//s+3));yy,xx=np.mgrid[0:h,0:w]/s
    y0=yy.astype(int);x0=xx.astype(int);fy=yy-y0;fx=xx-x0;fy=fy*fy*(3-2*fy);fx=fx*fx*(3-2*fx)
    return (g[y0,x0]*(1-fx)+g[y0,x0+1]*fx)*(1-fy)+(g[y0+1,x0]*(1-fx)+g[y0+1,x0+1]*fx)*fy
