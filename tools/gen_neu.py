"""Bilder von 1.1.0: Tierwelt, Haustiere, Dinge der Zwischenwelten, Möbel."""
from pix import *
S="assets/sprites/";R=np.random.default_rng(11)
H=hexc;K=H("181024");W=H("fff8f0")
def eye(a,x,y,c="181024",h=2): rect(a,x,y,2 if h>2 else 1,h,H(c));a[y,x]=W if h>2 else H(c)
def fin(n,fr): save(sheet([outline(np.pad(f,((2,1),(1,1),(0,0)))) for f in fr]),S+n+".png")
def rot(a,k): return np.rot90(a,k).copy()
def poly(a,pts,c):
    from PIL import ImageDraw
    im=Image.new("L",(a.shape[1],a.shape[0]));ImageDraw.Draw(im).polygon(pts,fill=255);a[np.array(im)>0]=c
def shade(a,m,r): # Verlauf links oben hell
    ys,xs=np.where(m)
    if len(ys)==0: return
    v=(xs-xs.min())/(np.ptp(xs)+1)*.45+(ys-ys.min())/(np.ptp(ys)+1)*.75
    a[ys,xs]=np.array(r,np.uint8)[::-1][np.clip((v*len(r)).astype(int),0,len(r)-1)]
def body(a,pts,r):
    from PIL import ImageDraw
    im=Image.new("L",(a.shape[1],a.shape[0]));ImageDraw.Draw(im).polygon(pts,fill=255);shade(a,np.array(im)>0,r)
# ---------- Igel ----------
IG=ramp("3c2820","6c4830","9c7048","d0a878");FA=ramp("b08058","e0b888","fce4bc")
def igel(f):
    a=new(24,17)
    if f==2:
        blob(a,12,9,7.5,7,IG)
        for i in range(16): t=i*np.pi/8;line(a,12+np.cos(t)*6,9+np.sin(t)*5.5,12+np.cos(t)*9.6,9+np.sin(t)*8.2,IG[3] if i%2 else IG[2])
        for x,y in((9,7),(13,6),(15,10),(10,11),(12,8)): line(a,x,y,x-1,y-3,IG[3])
        return a
    if f==3:
        blob(a,11,11,8,5,FA);blob(a,11,14,8,3,IG)
        for x in(6,9,13,16): rect(a,x,4+(x%2),2,4,IG[0])
        for x in(17,19): line(a,x,8,x+1,10,K)
        a[11,19]=K;return a
    blob(a,16,11,5.5,4,FA);a[11,21]=K;a[12,21]=K;rect(a,18,9,1,2,K);a[9,18]=K
    blob(a,9,9,8,6.5,IG)
    for i,(x,y) in enumerate([(2,8),(4,5),(7,3),(10,2),(13,3),(3,11),(6,8),(9,6),(12,6),(7,11),(11,9)]): line(a,x+1,y+1,x-1,y-2,IG[3] if i%2 else IG[2])
    for x in((5,13) if f==0 else(7,15)): rect(a,x,15,3,2,IG[0])
    return a
fin("igel",[igel(i) for i in range(4)])
# ---------- Magmaschildkröte ----------
MS=ramp("2c1c24","4c343c","745058","a87c78");GL=ramp("a82010","f06018","ffb838","fff0a0")
def kroet(f):
    a=new(30,20)
    if f!=2:
        up=f==3
        blob(a,25,10 if not up else 12,4.5,4,MS);rect(a,26,8 if not up else 12,2,2,GL[2]);
        for x in((5,20) if f==0 else(8,17)): rect(a,x,16 if not up else 1,5,4 if not up else 5,MS[1]);rect(a,x,16 if not up else 1,5,1,MS[2])
    blob(a,14,11 if f!=3 else 12,12 if f!=2 else 10,8.5 if f!=2 else 9,MS)
    if f==3: blob(a,14,9,10,5,ramp("906050","c89078","f0c8a0"));line(a,14,5,14,13,MS[1]);return a
    for x0,y0,x1,y1 in((6,8,11,5),(11,5,17,6),(17,6,22,9),(11,5,10,12),(17,6,18,13),(6,8,10,12),(10,12,18,13),(18,13,22,9),(10,12,8,17),(18,13,20,17)): line(a,x0,y0,x1,y1,GL[1]);
    for x,y in((11,5),(17,6),(10,12),(18,13)): rect(a,x,y,2,2,GL[2])
    if f==2: rect(a,13,9,3,2,GL[3])
    return a
fin("glutkroete",[kroet(i) for i in range(4)])
# ---------- Hirschkäfer ----------
KA=ramp("2c1420","5c2030","943840","d06858","ffb090")
def kaefer(f):
    a=new(30,18)
    if f==3:
        blob(a,12,11,9,6,ramp("6c4830","a87850","d8b080"));blob(a,21,11,3.6,3.4,KA)
        for i,x in enumerate((6,10,14)): line(a,x,8,x-2+i,2,KA[1]);line(a,x-2+i,2,x+1,1,KA[1])
        line(a,24,12,28,15,KA[2],2);return a
    o=1 if f==1 else 0
    for i,x in enumerate((7,12,17)): line(a,x,13,x-2+((i+o)%2)*3,17,KA[0],2)
    blob(a,10,9,9,6.5,KA);line(a,2,7,17,5,KA[0]);line(a,4,6,9,4,KA[4])
    blob(a,20,10 if f!=2 else 11,4.4,4.4,KA);rect(a,22,9 if f!=2 else 10,2,2,H("fff0a0"))
    y=6 if f!=2 else 11
    line(a,22,8 if f!=2 else 12,26,y-2,KA[1],2);line(a,26,y-2,29,y-1,KA[1],2);line(a,26,y-3,27,y-5,KA[1],1);line(a,23,12,28,y+4,KA[2],2);line(a,28,y+4,29,y+2,KA[2],1);return a
fin("kaefer",[kaefer(i) for i in range(4)])
# ---------- Wespe und Nest ----------
WE=ramp("a86810","e8b020","ffe060","fff8c0")
def wespe(f):
    a=new(20,18);wy=2 if f==0 else 8 if f==1 else 4
    blob(a,8,wy+2,3.4,3.6 if f!=1 else 2,ramp("90b8d8","d8f0ff","ffffff"));blob(a,12,wy+2.5,2.6,3.2 if f!=1 else 2,ramp("90b8d8","d8f0ff","ffffff"))
    blob(a,7,12,5.5,3.6,WE)
    for x in(4,7,10): rect(a,x,9,1,7,K)
    blob(a,14,10.5,3.4,3.2,WE);rect(a,15,9,2,2,K);a[9,15]=H("ff5040");line(a,15,8,18,6,K);
    if f==2: line(a,3,13,0,17,K,2)
    else: line(a,2,12,0,13,K)
    return a
fin("wespe",[wespe(i) for i in range(3)])
def nest(f):
    a=new(28,32);r=ramp("6c4c28","a07c44","ccaa68","ecd8a0")
    for i,(w,y) in enumerate(((5,4),(8,9),(10,15),(10,21),(7,26))): blob(a,14,y+2,w,4.5,r)
    for y in(8,13,19,25): line(a,5,y,23,y+(1 if f else 0),r[0])
    blob(a,14,18,3.4,3,ramp("1c1020","302030"));
    if f: rect(a,12,17,2,2,WE[2])
    return a
fin("nest",[nest(0),nest(1)])
# ---------- Sporling ----------
SP=ramp("7c2c58","b84878","e87898","ffc0c8");ST=ramp("b09c84","dccab0","fff4e0")
def spor(f):
    a=new(26,24);h={0:0,1:-2,2:3}[f];blob(a,13,18,5,5.5,ST)
    if f: rect(a,10,17,2,3,K);rect(a,15,17,2,3,K);a[17,10]=W;a[17,15]=W
    if f==2: blob(a,13,21,2,1.6,ramp("50182c","802838"))
    yy=11-h;blob(a,13,yy,11.5-(1 if f==2 else 0),6.5+h*.5,SP);rect(a,2,int(yy+3),22,3,(0,0,0,0)) if 0 else None
    for x,y,s in((7,-2,1.8),(14,-4,2.2),(19,0,1.7),(11,2,1.4)): blob(a,x,yy+y,s,s*.8,ramp("f0d8b0","fff8d8"))
    return a
fin("sporling",[spor(i) for i in range(3)])
# ---------- Kröte ----------
KR=ramp("24482c","447038","70a048","acd068","e4f09c")
def toad(f):
    a=new(26,20)
    if f==1:
        blob(a,12,10,9,6,KR);line(a,5,12,1,18,KR[1],3);line(a,16,14,20,17,KR[1],2);ey=3
    else:
        blob(a,12,13,10.5,6.5,KR);blob(a,5,15,4.5,4,KR);rect(a,3,18,6,2,KR[1]);rect(a,16,18,5,2,KR[1]);ey=5
    blob(a,18,ey+2,3,3,KR);blob(a,18,ey+1.5,2,2,ramp("e8b020","fff080"));rect(a,18,ey+1,2,2,K)
    for x,y in((8,10),(12,8),(6,13),(11,12)): blob(a,x,y,1.4,1.2,ramp("2c5830","588838"))
    if f==2: rect(a,16,13,7,4,H("60142c"));rect(a,17,14,5,2,H("f07890"))
    else: line(a,15,14,22,13,KR[0])
    return a
fin("kroete",[toad(i) for i in range(3)])
# ---------- Keiler ----------
KE=ramp("2c1c1c","4c342c","745040","a07858","ccA880".lower())
def keil(f):
    a=new(34,22)
    for x in((6,11,20,25) if f==0 else (8,9,22,23) if f==1 else(5,10,21,26)): rect(a,x,16,3,6,KE[0]);rect(a,x,21,3,1,K)
    blob(a,14,11,12,7.5,KE)
    for i in range(12): line(a,3+i*1.9,6-(i>2)*2+(i>8)*2,2+i*1.9,2-(i>2)*1+(i>8)*2,KE[1 if i%2 else 0])
    y=12 if f!=2 else 15
    blob(a,26,y,6,5.5,KE);blob(a,31,y+2,2.6,2.6,ramp("8c5050","c87870","f0a898"));a[y+2,32]=K;rect(a,26,y-2,2,2,H("ff5040"))
    line(a,28,y+4,31,y,W,2);line(a,22,y-5,24,y-8,KE[1],2);line(a,2,9,0,6,KE[1]);return a
fin("keiler",[keil(i) for i in range(3)])
# ---------- Schneekobold ----------
SK=ramp("5c7ca8","8cb0d8","c8e0f4","ffffff")
def kob(f):
    a=new(24,26);blob(a,11,17,7.5,7,SK)
    for x in((6,13) if f!=1 else(8,11)): rect(a,x,23,4,3,SK[0])
    blob(a,11,9,6.5,6,SK);blob(a,12,10,4.2,3.6,ramp("385878","5080a0"));rect(a,11,9,2,2,H("a0ffff"));rect(a,15,9,1,2,H("a0ffff"));rect(a,11,12,4,1,W)
    line(a,6,5,3,0,SK[1],2);line(a,15,4,18,0,SK[1],2)
    if f==2: line(a,16,14,21,7,SK[2],3);blob(a,21,4.5,3.3,3.3,ramp("a8c8e8","e8f4ff","ffffff"))
    else: line(a,17,15,19,20,SK[2],3)
    line(a,5,15,3,20,SK[1],3);return a
fin("kobold",[kob(i) for i in range(3)])
# ---------- Walross ----------
WL=ramp("3c3444","645468","948090","c8b0b4","f0dcd4")
def wal(f):
    a=new(36,24)
    if f==3: blob(a,16,16,15,6.5,WL);blob(a,29,15,6,5.5,WL);hy=15;line(a,2,16,0,11,WL[1],3)
    else:
        blob(a,14,15,13,8,WL);blob(a,4,19,4.5,3,WL);line(a,2,19,0,15+f%2*2,WL[1],3);hy=9 if f!=2 else 6;blob(a,24,hy+3,6.5,7,WL);rect(a,12+f%2*3,21,7,3,WL[1])
    blob(a,28,hy+2,4.6,3.6,ramp("b09098","e0c8c8","fff0e8"));rect(a,30,hy-1,3,2,K);rect(a,26,hy-3,2,2,K);a[hy-3,26]=W
    for x in(26,30): rect(a,x,hy+4,2,6 if f!=3 else 4,H("fffce0"))
    for x in(25,28,31): a[hy+3,x]=K
    return a
fin("walross",[wal(i) for i in range(4)])
# ---------- Kugelfisch ----------
PU=ramp("a85c20","e89838","ffd070","fff4c8")
def puf(f):
    a=new(28,26)
    if f==2:
        blob(a,13,13,10,10,PU);blob(a,13,18,8,5,ramp("d8c8a0","fff8e0"))
        for i in range(14): t=i*2*np.pi/14;line(a,13+np.cos(t)*9,13+np.sin(t)*9,13+np.cos(t)*12.6,13+np.sin(t)*12.4,PU[0])
        ey=9
    else:
        blob(a,13,14,7.5,6,PU);blob(a,13,17,5.5,3,ramp("d8c8a0","fff8e0"));line(a,5,14,1,10+f*3,PU[1],3);line(a,5,14,1,18-f*3,PU[1],3);ey=11
        for x,y in((10,8),(14,8),(17,10),(9,20),(14,20)): line(a,x,y,x,y-2 if y<14 else y+2,PU[0])
    blob(a,18,ey+1,2.6,2.6,ramp("e8e8f0","ffffff"));rect(a,18,ey,2,2,K);rect(a,21,ey+5,2,1,K);blob(a,12,ey+4,2.2,1.6+f%2,ramp("c06818","f0a040"));return a
fin("puffer",[puf(i) for i in range(3)])
# ---------- Glutschnecke ----------
GS=ramp("5c1c18","983020","d85c28","ffa850")
def snail(f):
    a=new(30,22)
    if f!=3:
        body(a,[(1,21),(4,17),(22,17),(25,10),(29,10),(29,16),(26,21)],GS);line(a,26,10,25,5-f%2,GS[2]);line(a,28,10,29,5+f%2,GS[2]);a[4-f%2,25]=GL[3];a[5+f%2,29]=GL[3]
    r=ramp("302430","54404c","846470","c09c98");blob(a,12,11 if f!=3 else 12,9.5,9.5,r)
    for i in range(46): t=i*.32;q=9-i*.18;x,y=12+np.cos(t)*q*.85,(11 if f!=3 else 12)+np.sin(t)*q*.85;a[int(y),int(x)]=GL[1 if i%3 else 2]
    if f==2: blob(a,12,11,2.4,2.4,GL)
    return a
fin("glutschnecke",[snail(i) for i in range(4)])
# ---------- Aschekrähe ----------
CR=ramp("14101c","2c2438","4c405c","7c7090")
def crow(f):
    a=new(32,22);body(a,[(8,12),(20,9),(25,11),(20,16),(10,16)],CR);blob(a,24,9,4,3.6,CR);poly(a,[(27,8),(31,10),(27,11)],H("f0a030"));rect(a,24,8,2,2,H("ff6020"));poly(a,[(8,12),(0,10),(1,15),(9,15)],CR[1])
    if f==1: body(a,[(12,13),(20,12),(17,21),(10,20)],CR)
    else: body(a,[(12,11),(20,10),(14,0),(5,1)],CR);line(a,7,2,14,9,CR[3])
    if f==2: blob(a,17,18,3,3,GL)
    return a
fin("aschekraehe",[crow(i) for i in range(3)])
# ---------- Gewitterwolke ----------
CL=ramp("343c64","586494","8c9cc8","c8d4f0")
def wolk(f):
    a=new(32,24)
    for x,y,r in((9,12,6.5),(16,8,7.5),(23,11,6.5),(13,15,6),(20,15,6)): blob(a,x,y,r,r*.85,CL if f!=2 else ramp("585c50","a0a070","e0d880","ffffc0"))
    for x in(12,18): rect(a,x,10,3,3,K);a[10,x]=H("ffe860")
    line(a,11,8,15,10,K);line(a,22,8,18,10,K);rect(a,14,15,5,1,K)
    if f: line(a,16,20,13,22,H("ffe860"));line(a,13,22,17,23,H("ffe860"))
    return a
fin("gewitter",[wolk(i) for i in range(3)])
# ---------- Funke ----------
def funk(f):
    a=new(20,24);h=[0,2,-2][f]
    body(a,[(10,0+h),(16,9),(18,16),(13,23),(7,23),(2,16),(4,9),(7,10)],GL);body(a,[(10,8+h),(14,15),(12,21),(8,21),(6,15)],ramp("ffb838","ffe880","ffffff"))
    for x in(7,12): rect(a,x,14,2,3,H("601008"))
    rect(a,9,19,3,1,H("601008"));return a
fin("funke",[funk(i) for i in range(3)])
# ---------- Wüstenechse ----------
EC=ramp("1c5c58","2c8c7c","5cc49c","b4f0b8")
def echs(f):
    a=new(34,26);l=[(12,20,8,25),(15,20,19,25)] if f==0 else [(12,20,14,25),(15,20,12,25)] if f==1 else [(12,20,11,25),(15,20,17,25)]
    line(a,10,15,3,11,EC[1],3);line(a,3,11,0,14,EC[1],2)
    for q in l: line(a,*q,EC[1],2);rect(a,q[2],24,3,2,EC[0])
    body(a,[(8,15),(13,11),(19,12),(18,20),(11,21)],EC);line(a,18,13,22,8,EC[2],4);blob(a,25,6,5,3.8,EC);line(a,27,8,31,8,EC[0]);rect(a,25,4,2,2,H("fff080"));a[5,26]=K
    body(a,[(20,3),(22,0),(16,2),(13,6),(18,8)],ramp("a83820","f07038","ffb860"));line(a,18,15,22,17,EC[1],2)
    if f==2: blob(a,23,17,3,3,ramp("a07018","f0c840","fff8a0"))
    return a
fin("echse",[echs(i) for i in range(3)])
# ---------- Kaktusling ----------
CA=ramp("1c5434","34804c","60b060","a8dc7c")
def kakt(f):
    a=new(28,28);blob(a,14,17,7,10,CA);line(a,5,18,8,20,CA[1],4);line(a,5,18,5,13-f%2,CA[2],4);line(a,22,15,20,18,CA[1],4);line(a,23,15,23,9+f%2*2,CA[2],4)
    for x in(11,14,17): 
        for y in range(9,25,3): a[y+(x%2),x]=H("f0f8c0")
    blob(a,14,6,3.4,2.8,ramp("c02868","f868a0","ffc8dc"))
    if f: rect(a,11,14,2,3,K);rect(a,16,14,2,3,K);a[14,11]=W;a[14,16]=W;rect(a,12,19,5,3 if f==2 else 1,K)
    return a
fin("kaktusling",[kakt(i) for i in range(3)])
# ---------- Wolkenschaf ----------
WS=ramp("90a4d0","c8d8f4","f0f6ff","ffffff")
def wsch(f):
    a=new(32,26);r=1.18 if f==2 else 1
    for x,y,q in((9,13,6),(15,9,7),(21,12,6),(12,17,6),(19,17,6)): blob(a,x-1,y,q*r,q*.9*r,WS)
    blob(a,25,12,4.6,5,ramp("30304c","545478","8484a8"));rect(a,25,10,2,3,W);a[11,26]=K;line(a,21,8,18,5,H("e0b860"),2);line(a,26,7,29,4,H("e0b860"),2)
    if f==2: blob(a,29,15,2,2.4,ramp("201830","403050"))
    for x in((9,18) if f!=1 else(11,16)): rect(a,x,22,2,4,H("40405c"))
    return a
fin("wolkenschaf",[wsch(i) for i in range(3)])
# ---------- Irrlicht ----------
def irr(f):
    a=new(22,26);c=ramp("186878","38b8b0","90f8d0","ffffff") if f!=2 else ramp("a82868","f05890","ffb0c0","ffffff")
    body(a,[(11,0+f),(16,8),(18,15),(15,22),(7,22),(4,15),(6,9),(9,10)],c);blob(a,11,16,4.5,4.5,ramp("90f8d0","ffffff"));rect(a,8,15,2,3,K);rect(a,13,15,2,3,K)
    rect(a,10,19,2,2 if f==2 else 1,K);return a
fin("irrlicht",[irr(i) for i in range(3)])
# ---------- Nachtmahr (Schattenhirsch) ----------
NM=ramp("14102c","2c2454","4c3c88","8468c8")
def mahr(f):
    a=new(38,34);L=[(9,13,25,29)] if f==0 else [(12,10,28,26)] if f==1 else [(8,12,28,32)]
    for x in L[0]: line(a,x,22,x-(2 if f==1 else 0),33,NM[0],2)
    body(a,[(5,15),(14,13),(26,14),(29,20),(25,25),(9,25),(5,21)],NM);line(a,26,17,30,9,NM[1],5);body(a,[(28,6),(34,8),(37,12),(33,13),(28,11)],NM);rect(a,32,9,2,2,H("ff60b0"))
    for x0,y0,x1,y1 in((29,6,26,0),(27,3,23,2),(31,6,33,0),(32,3,36,2),(26,1,29,0)): line(a,x0,y0,x1,y1,H("c0a0ff"),1)
    for i in range(5): line(a,26-i*2,10+i*.8,22-i*2,7+i,NM[3])
    line(a,5,16,1,20,NM[3],2);return a
fin("nachtmahr",[mahr(i) for i in range(3)])
# ---------- Augenranke ----------
RA=ramp("301848","582c78","8c50b0","c890e0")
def aug(f):
    a=new(26,34)
    for x in(5,20): line(a,13,32,x,28,RA[1],3);line(a,x,28,x+(-2 if x<13 else 2),24,RA[2],2)
    line(a,13,32,11,25,RA[1],5);line(a,11,25,13,17,RA[2],4);blob(a,13,10,9.5,9,RA)
    if f==1: blob(a,13,10,6.5,6,ramp("c8b8d8","ffffff"));blob(a,14,10,3.4,3.6,ramp("a01850","f04890"));rect(a,14,8,2,4,K)
    elif f==0: rect(a,6,9,14,3,W);rect(a,12,9,3,3,H("f04890"));rect(a,13,9,1,3,K);rect(a,5,8,16,1,RA[0]);rect(a,5,12,16,1,RA[0])
    else: line(a,6,10,20,11,RA[0],2)
    for x in(6,10,16,20): line(a,x,3,x+(-1 if x<13 else 1),0,RA[3])
    return a
fin("augenranke",[aug(i) for i in range(3)])
# ---------- Splitterling ----------
def spl(f):
    a=new(20,22);c=ramp("381c5c","6c3ca8","b078e8","f0d8ff");body(a,[(10,1),(16,9),(12,21),(8,21),(4,9)],c);line(a,10,1,10,20,c[3]);line(a,4,9,16,9,c[0])
    blob(a,10,10,3.4 if f!=2 else 4.4,3.4 if f!=2 else 4.4,ramp("f04890","ffd0e0") if f!=2 else ramp("ff8040","fff0a0"));rect(a,9,9,2,2,K);return a
fin("splitterling",[spl(0),spl(1),spl(2)])
# ---------- Haustiere ----------
WO=ramp("b0a490","dcd4c4","f8f4ec","ffffff")
def schaf(f,gr=False):
    a=new(26,20);r=WO if not gr else ramp("7c5c40","a88058","d0a878","f0d8b0");hy=9 if f!=3 else 14
    for x in((7,16) if f!=1 else(9,14)): rect(a,x,15,2,5,H("403038"))
    if gr: body(a,[(4,9),(18,8),(19,16),(5,16)],r)
    else:
        for x,y,q in((8,10,5.5),(13,8,5.5),(16,11,5),(11,13,5.5),(6,12,4)): blob(a,x,y,q,q*.85,r)
    blob(a,20,hy,3.8,3.4,ramp("403038","605058","88747c") if not gr else r);rect(a,21,hy-1,1,1,W);line(a,17,hy-3,16,hy-1,H("605058"),2)
    if gr: line(a,19,hy-4,16,hy-8,H("e0d0b0"),1);line(a,22,hy+3,22,hy+5,W)
    return a
def ziege(f):
    """Ziege: 0 steht, 1 und 2 läuft, 3 grast. Nach hinten gebogene Hörner, Kinnbart, kurzer Schwanz."""
    a=new(26,20);r=ramp("a08868","d8c4a0","f4e8cc","fffaf0");b=ramp("5c3c28","8c6040","b48458");t=3 if f==3 else 0
    v={1:2,2:-2}.get(f,0)
    for x,d in((8,-v),(17,v)): line(a,x,13,x+d,18,H("8c7458"),2);rect(a,x+d-1,18,2,1,H("403038"))
    for x,d in((6,v),(15,-v)): line(a,x,13,x+d,18,r[1],2);rect(a,x+d-1,18,2,2,H("403038"))
    body(a,[(4,8),(7,7),(17,7),(19,9),(18,14),(6,14),(4,12)],r);blob(a,8,10,3.4,3,b);line(a,3,8,2,5,r[2],2)
    hx,hy=(21,5) if not t else (22,13)
    line(a,17,9,hx-1,hy+1,r[2],4)
    body(a,[(hx-2,hy-2),(hx+1,hy-2),(hx+4,hy+1),(hx+3,hy+3),(hx-1,hy+2)],r);a[min(19,hy),hx+1]=K
    line(a,hx-2,hy,hx-4,hy+1,b[1],2)                                                    # Ohr
    for x,y in((0,-3),(-1,-4),(-2,-5),(-3,-5),(-4,-4)): rect(a,hx+x,hy+y,1 if x<-2 else 2,1,H("d8c8a0") if x%2 else H("9c8864"))
    if hy+5<20: line(a,hx+2,hy+3,hx+1,hy+5,W)
    return a
fin("sheep",[schaf(i) for i in range(4)]);fin("goat",[ziege(i) for i in range(4)])
def huhn(f,ente=False):
    a=new(15,14);r=ramp("b08868","ecd8c0","ffffff") if not ente else ramp("60482c","9c7848","d0ac74");y=8 if f!=2 else 9
    blob(a,6,y,5,3.8,r);line(a,2,y-1,0,y-4,r[1],2);blob(a,11,y-4,2.4,2.4,r if not ente else ramp("185c3c","30a060"));rect(a,13,y-4,2,1,H("f0a030"));a[y-5,11]=K
    if not ente: rect(a,10,y-7,2,1,H("e03840"));rect(a,12,y-2,1,2,H("e03840"))
    for x in((5,8) if f!=1 else(4,7)): rect(a,x,11 if not ente else 12,1,3 if not ente else 1,H("e09030"))
    return a
fin("hen",[huhn(i) for i in range(3)]);fin("duck",[huhn(i,True) for i in range(3)])
KOPF=["o.....o","oo...oo","opo.opo","ooodooo","okoooko","owwpwwo",".owwwo."]      # Katzenkopf, zum Betrachter gedreht
def katze(f):
    """Getigerte Katze: 0 sitzt, 1 bis 4 läuft."""
    p={"o":H("e08838"),"O":H("f8b468"),"d":H("9c4c20"),"w":H("fff4e0"),"p":H("f08890"),"k":K}
    a=new(20,14)
    def bild(z,x,y):
        for r,q in enumerate(z):
            for c,ch in enumerate(q):
                if ch in p and 0<=y+r<14 and 0<=x+c<20: a[y+r,x+c]=p[ch]
    if f==0:
        bild(["......oowwwo","....OOodowwo","...dOoooowwo","...oOdoooowo","o.dooooooowo","oo.oooodowow",".ooooooowwww"],3,7);bild(KOPF,8,0);return a
    v=((2,-2),(0,0),(-2,2),(0,0))[f-1];auf=((0,0),(0,1),(0,0),(1,0))[f-1]
    for x,dx,u,c in((11,v[1],auf[1],"9c4c20"),(4,-v[1],auf[1],"9c4c20")): line(a,x,9,x+dx/2,12-u,H(c),2)      # hintere Beine
    for x,dx,u in((10,v[0],auf[0]),(3,-v[0],auf[0])): line(a,x,9,x+dx,12-u,H("e08838"),2);rect(a,x+dx-1,12-u,2,1,p["w"])
    bild(["OOdOOdOOdOOo","oodoodoodooo","oodoodoodoooo","oooooooooooo",".owwwwwwwoo"],2,5)
    for x,y in(((3,5),(2,4),(1,3),(1,2),(1,1),(2,0)) if f%2 else ((3,5),(2,5),(1,4),(0,3),(0,2),(1,1))): rect(a,x,y,2,1,p["d"] if y in(1,3) else p["o"])      # Schwanz steht hoch
    bild(KOPF,12,1);return a
fin("cat",[katze(i) for i in range(5)])
def frosch(f): return toad([0,1,0][f])[::2,::2]
fin("frog",[frosch(i) for i in range(3)])
def kamel(f):
    """Kamel: Hals hängt durch und steigt vorn auf, längliches Maul, dünne Beine mit Knie."""
    a=new(38,34);r=ramp("885c34","bc8850","e4b878","fce0a8");v={1:3,2:-3}.get(f,0)
    def bein(x,d,c): line(a,x,20,x+d*.5,26,c,3);line(a,x+d*.5,26,x+d,32,c,2);rect(a,int(x+d)-1,32,3,1,H("604024"))
    bein(11,-v,r[0]);bein(25,v,r[0])
    line(a,4,15,3,22,r[1],1);rect(a,2,22,2,2,H("604024"))
    body(a,[(4,16),(7,13),(10,6),(13,6),(15,12),(18,12),(21,6),(24,6),(27,13),(28,18),(25,22),(9,22),(5,20)],r)
    bein(8,v,r[1]);bein(23,-v,r[1])
    for x0,y0,x1,y1 in((27,16,30,17),(30,17,32,13),(32,13,32,6)): line(a,x0,y0,x1,y1,r[1],4)
    line(a,31,14,31,6,r[2],1);body(a,[(30,3),(34,2),(37,5),(37,7),(34,8),(30,7)],r);a[4,33]=K;a[6,36]=r[0];rect(a,30,1,2,2,r[1])
    rect(a,14,10,6,11,H("a83848"));rect(a,14,10,6,1,H("f0c848"));rect(a,14,20,6,1,H("f0c848"));rect(a,16,14,2,2,H("f0c848"));return a
fin("camel",[kamel(i) for i in range(3)])
