"""Schwertschweif: hieb.png, Zellen 76x76 Spielpunkte in doppelter Auflösung. Zeile 0 Hieb, 1 Rückhand, 2 Drehung. Blick nach rechts."""
import numpy as np,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from zauber import rausch,C
from PIL import Image
from math import pi
P=["3858a0","6c98dc","a8d0fc","dcf0ff","ffffff"];ST=(.12,.30,.50,.70,.88);AL=(.45,.7,.88,1,1);N=152
Y,X=np.mgrid[0:N,0:N].astype(float);X=(X-N/2+.5)/2;Y=(Y-N/2+.5)/2;RO=np.hypot(X,Y);AN=np.arctan2(Y,X)
def farbe(v):
    a=np.zeros((N,N,4),np.uint8)
    for s,c,q in zip(ST,P,AL): m=v>s;a[m,:3]=C(c);a[m,3]=int(255*q)
    return a
def sichel(kopf,ende,dick,staerke,ri=1,riss=0.,R=30.,ph=0):
    """Bogen von ende (dünn) bis kopf (dick). riss: löst sich in Streifen auf"""
    L=abs(kopf-ende);d=(kopf-AN)*ri%(2*pi) if L>=2*pi-.3 else ((kopf-AN)*ri+pi)%(2*pi)-pi+0.
    if L>pi and L<2*pi-.3: d=((kopf-AN)*ri)%(2*pi)
    u=1-d/L;ok=(d>=-.02)&(u>0);u=np.clip(u,0,1)
    spitz=np.clip(d/.16,0,1)**.6;t=dick*u**1.25*(.35+.65*spitz)+.01;tief=(R-RO)/t      # 0 außen, 1 innen
    st=.62*rausch(RO*1.15+ph,AN*1.6+9)+.38*rausch(RO*2.3+40,AN*3+ph)
    v=np.where((tief>=0)&(tief<=1)&ok,(1-tief)**.55*(.55+.6*u)+.12,0)*(1-.55*tief*np.clip(st*1.8-.35,0,1))
    v*=np.where(tief<.22,1.25,1);v=np.where(riss>0,v*np.clip((st-riss*.62)*6+.4,0,1),v);return np.clip(v,0,1)*staerke*ok
def bild(z,i):
    if z<2:
        a0,a1=(-2.25,1.7) if z==0 else (1.7,-2.25);r=1 if z==0 else -1;K=((.42,0,9,1,0),(.80,.04,13,1.05,0),(1.,.26,14,1.05,.12),(1.,.52,11,.95,.5),(1.,.72,8,.8,.78))[i] if i<5 else None
        if not K: return np.zeros((N,N,4),np.uint8)
        k,e,d,s,ri=K;return farbe(sichel(a0+(a1-a0)*k,a0+(a1-a0)*e,d,s,r,ri,ph=i*7))
    g=((1.3,1.2,9,1,0),(2.9,2.7,13,1.05,0),(4.6,4.2,15,1.05,.05),(6.28,5.2,15,1.05,.12),(6.28,4.2,12,.95,.42),(6.28,2.8,9,.8,.7))[i];k=-pi+g[0]+.2
    return farbe(sichel(k,k-g[1],g[2],g[3],1,g[4],ph=i*7))
if __name__=="__main__":
    Z=np.concatenate([np.concatenate([bild(z,i) for i in range(6)],1) for z in range(3)],0)
    Image.fromarray(Z).save("assets/hd/sprites/hieb.png",optimize=True);Image.fromarray(Z[::2,::2]).save("assets/sprites/hieb.png");print(Z.shape)
