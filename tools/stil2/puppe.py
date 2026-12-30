import numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt,gaussian_filter as gf
from scipy.interpolate import splprep,splev
S=16;W,H=36,42                       # Leinwand in Spielpixeln, Boden bei y=0
hx=lambda h:np.array([int(h[i:i+2],16) for i in(0,2,4)],float)
def weich(p,n=140):
    p=np.array(p,float);t,u=splprep([np.append(p[:,0],p[0,0]),np.append(p[:,1],p[0,1])],s=0,per=True,k=3);return np.array(splev(np.linspace(0,1,n),t)).T
def maske(pts,glatt=True):
    q=weich(pts) if glatt else np.array(pts,float);im=Image.new("L",(W*S,H*S));ImageDraw.Draw(im).polygon([((x+W/2)*S,(H-2-y)*S) for x,y in q],fill=255);return np.array(im)>0
def strang(pts,ws):                    # Strich mit wechselnder Breite
    im=Image.new("L",(W*S,H*S));d=ImageDraw.Draw(im);pts=np.array(pts,float);n=60;t=np.linspace(0,len(pts)-1,n)
    xs=np.interp(t,range(len(pts)),pts[:,0]);ys=np.interp(t,range(len(pts)),pts[:,1]);r=np.interp(t,range(len(pts)),ws)/2
    for x,y,q in zip(xs,ys,r): X,Y=(x+W/2)*S,(H-2-y)*S;d.ellipse([X-q*S,Y-q*S,X+q*S,Y+q*S],fill=255)
    return np.array(im)>0
class Puppe:
    def __init__(s): s.l=[]
    def add(s,m,farben,rund=2.2,flach=0.,schatten=.55,ton=0.,kontur=True): s.l.append(dict(m=m,f=[hx(c) if isinstance(c,str) else c for c in farben],r=rund,fl=flach,s=schatten,t=ton,k=kontur));return s
    def licht(s):
        """Je Ebene ein Helligkeitswert 0..1 aus gewölbter Form und Schlagschatten der Ebenen darüber. Rechnet nur im Rahmen der Ebene."""
        n=len(s.l);out=[None]*n;ob=np.zeros((H*S,W*S),np.float32)
        for i in range(n-1,-1,-1):
            e=s.l[i];ys=np.where(e["m"].any(1))[0];xs=np.where(e["m"].any(0))[0]
            if len(ys)==0: out[i]=(slice(0,0),slice(0,0),None);continue
            y0,y1,x0,x1=[int(q) for q in(max(0,ys[0]-S)//S*S,min(H*S,(ys[-1]//S+2)*S),max(0,xs[0]-S)//S*S,min(W*S,(xs[-1]//S+2)*S))];b=(slice(y0,y1),slice(x0,x1));m=np.pad(e["m"][b],1)
            d=np.minimum(edt(m)[1:-1,1:-1]/S,e["r"])/e["r"];z=gf(np.sqrt(np.clip(1-(1-d)**2,0,1))*e["r"],S*.22)*S;gy,gx=np.gradient(z)
            q=np.sqrt(gx*gx+gy*gy+1);v=(gx*.5+gy*.62+.6)/q;v=.5+(v-.6)*.62*(1-e["fl"])+e["t"]
            Y=slice(max(0,y0-2*S),y1);X=slice(max(0,x0-S),x1);o=ob[Y,X];o=gf(np.roll(np.roll(o,int(.9*S),0),int(.35*S),1),S*.35)[y0-Y.start:,x0-X.start:]
            out[i]=(*b,np.clip(v-o*.42,0,1))
            if e["s"]>0: ob[b]=np.maximum(ob[b],e["m"][b]*e["s"])
        return out
def raster(p,D,toene=None,kontur="selbst",dither=False,rand=False):
    """In D Bildpunkte je Spielpixel zerlegen. kontur: selbst = dunkle Eigenfarbe, hell = nur unten/rechts dunkel, keine"""
    L=p.licht();k=S//D;h,w=H*D,W*D;out=np.zeros((h,w,3));al=np.zeros((h,w),bool);ids=-np.ones((h,w),int)
    B=lambda a:a.reshape(h,k,w,k).mean((1,3))
    B=lambda a:a.reshape(a.shape[0]//k,k,a.shape[1]//k,k).mean((1,3))
    for i,(e,(by,bx,v)) in enumerate(zip(p.l,L)):
        if v is None: continue
        mm=e["m"][by,bx];c=B(mm.astype(float));m=c>=.5;vv=B(np.where(mm,v,0))/np.maximum(c,.01);sy=slice(by.start//k,by.stop//k);sx=slice(bx.start//k,bx.stop//k);f=np.array(e["f"]);n=len(f)
        t=vv*n
        if dither: yy,xx=np.mgrid[0:m.shape[0],0:m.shape[1]];t=t+(((xx+yy)%2)-.5)*.35
        idx=np.clip(t.astype(int),0,n-1);col=f[idx]
        if e["k"] and kontur=="selbst" and i:      # feine Linie, wo eine Ebene über einer anderen liegt
            q=np.pad(m,1);inn=m&~(q[:-2,1:-1]&q[2:,1:-1]&q[1:-1,:-2]&q[1:-1,2:]);unten=m&~q[2:,1:-1]|m&~q[1:-1,2:];col[unten&inn]=f[0]*.72
        out[sy,sx][m]=col[m];al[sy,sx]|=m
    if rand:      # Gegenlicht an der linken oberen Kante
        q=np.pad(al,1);r=al&~(q[:-2,1:-1]&q[1:-1,:-2]);out[r]=out[r]*.55+np.array([255,236,200])*.45
    if kontur!="keine":
        q=np.pad(al,1);n4=(q[:-2,1:-1]|q[2:,1:-1]|q[1:-1,:-2]|q[1:-1,2:])&~al;o=out.copy()
        for y,x in zip(*np.where(n4)):
            nb=[out[j,i_] for i_,j in((x+1,y),(x-1,y),(x,y+1),(x,y-1)) if 0<=i_<w and 0<=j<h and al[j,i_]];o[y,x]=np.min(nb,0)*(.34 if kontur=="selbst" else .5)+np.array([10,6,20])
        out=o;al=al|n4
    return np.dstack([out,al*255.]).astype(np.uint8)
