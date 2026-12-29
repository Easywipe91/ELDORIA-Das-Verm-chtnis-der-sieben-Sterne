"""Backt den Untergrund jeder Karte (organische Wege, Ufer, Mauern) nach assets/maps."""
from pix import *
import json,sys
from scipy.ndimage import distance_transform_edt as edt, gaussian_filter as gf
M=json.load(open("data/maps.json"));T=16
GR={"village":ramp("3c7c44","4c944c","5ca854","74bc60"),"forest":ramp("28604c","347450","428858","5ca064"),"lake":ramp("2c7464","3c8c70","54a47c","78c48c"),"snow":ramp("a8c4dc","c8dcec","e0eef8","ffffff")}
PAS={"snow":ramp("6c80a0","8ca0bc","a8bcd0","c8d8e4"),"lake":ramp("a88c58","ccb078","e4cc94","f8e8bc")}
PA0=ramp("946840","b48854","cca468","e0c088")
DUNP={"forest":(ramp("181828","2a2c44","40465f","5c6680","7c889c","a4b0b8"),ramp("343850","444a62","525a72","626c82"),ramp("24483c","356848","508850")),
"chrono":(ramp("1c1828","342c44","5c4c50","8c7458","b89c68","e4cc90"),ramp("2c3c5c","3c5070","4c6484","5c7898"),ramp("3c6488","5488ac","84b4cc")),
"water":(ramp("10202c","183848","285868","3c7c84","60a4a0","a0d4c0"),ramp("1c404c","28545c","34686c","447c7c"),ramp("1c5848","2c7858","4ca070"))}
ICE=ramp("5c9cc4","84c0dc","a4d8ec","ccf0fc","ffffff")
PA=ramp("946840","b48854","cca468","e0c088");WA=ramp("1c4484","2860a4","3c80c0","68acdc","c8ecf8")
SW=ramp("181828","2a2c44","40465f","5c6680","7c889c","a4b0b8");FLR=ramp("343850","444a62","525a72","626c82");MOS=ramp("24483c","356848","508850")
def stone_face(a,x0,y0,rng,moss=.35):
    for y in range(16):
        for x in range(16):
            r=y//5;q=(x+x0+(r%2)*5)%10
            l=3+(y%5==0)*1-(y%5==4)*2-(q==9)*2+(q==0)*.6-(y>12)*1+(rng.random()>.9)*-1
            a[y0+y,x0+x]=SW[int(np.clip(l,0,5))]
    a[y0+15,x0:x0+16]=SW[0];a[y0,x0:x0+16]=SW[5];a[y0+1,x0:x0+16]=SW[4]
    if rng.random()<moss:
        cx=rng.integers(2,12)
        for i in range(rng.integers(4,9)): 
            h=rng.integers(2,9);x=min(15,cx+i);a[y0:y0+h,x0+x]=MOS[1];a[y0+h-1,x0+x]=MOS[2]
def bake(k,m):
    global SW,FLR,MOS,PA
    SW,FLR,MOS=DUNP[m.get("pal","chrono" if m["theme"]=="snow" else "forest")];PA=PAS.get(m["theme"],PA0)
    if m["theme"]=="snow": SW=DUNP["forest"][0];MOS=DUNP["chrono"][2]
    rng=np.random.default_rng(sum(map(ord,k)));t=m["tiles"];H,W=len(t),len(t[0]);g=np.array([list(r) for r in t]);h,w=H*T,W*T
    a=new(w,h);up=lambda c:np.kron(np.isin(g,list(c)),np.ones((T,T),bool));wat=None
    if m["theme"]!="temple":
        G=np.array(GR[m["theme"]],np.uint8);n=vnoise(h,w,38,rng)*.6+vnoise(h,w,13,rng)*.4
        i=np.clip((n*2.2+.45).astype(int),0,2)
        a[:]=G[i]
        for _ in range(h*w//70): # Halme
            x,y=rng.integers(1,w-2),rng.integers(2,h-1);j=i[y,x];c=G[min(3,j+1)] if rng.random()<.6 else G[max(0,j-1)]
            a[y,x]=c;a[y-1,x+rng.integers(-1,2)]=c
            if rng.random()<.4:a[y,x+1]=c
        wob=(vnoise(h,w,6,rng)-.5)*.75+(rng.random((h,w))-.5)*.12
        p=gf(up(":O").astype(float),4.2)+wob*.42;pm=p>.5
        pn=vnoise(h,w,9,rng)+(rng.random((h,w))-.5)*.35;P=np.array(PA,np.uint8);a[pm]=P[np.clip((pn*2+.9).astype(int),1,2)][pm]
        d=edt(pm);a[pm&(d<=1.2)]=PA[0];sh=pm&(d>1.2)&(d<2.4);a[sh]=PA[1]
        ys,xs=np.where(pm&(d>4))
        for _ in range(len(ys)//130):
            q=rng.integers(len(ys));x,y=xs[q],ys[q];r=rng.random()
            if r<.5: a[y,x:x+2]=PA[3];a[y+1 if y+1<h else y,x:x+2]=PA[0]
            else: a[y,x]=PA[0]
        # Blumen
        ys,xs=np.where(~pm&up(".")) 
        for _ in range(W*H//(7 if k=="hainfurt" else 60 if m["theme"]=="snow" else 12)):
            q=rng.integers(len(ys));x,y=xs[q],ys[q]
            if not(3<x<w-4 and 3<y<h-4): continue
            c=[hexc(v) for v in("f8f0f8","f8d850","f07890","90b0f8")][rng.integers(4)]
            for _ in range(rng.integers(1,4)):
                fx=int(np.clip(x+rng.integers(-6,7),2,w-3));fy=int(np.clip(y+rng.integers(-5,6),2,h-4));a[fy+1,fx]=G[0];a[fy+2,fx]=G[0]
                for dx,dy in((0,-1),(1,0),(-1,0),(0,1)): a[fy+dy,fx+dx]=c
                a[fy,fx]=hexc("fff4a0")
        # Wasser
        wm=gf(up("~").astype(float),3.5)+wob*.25>.5
        if wm.any():
            wat=new(w,h);d=edt(wm);o=edt(~wm);a[(~wm)&(o<=2.5)]=PA[0];a[(~wm)&(o>2.5)&(o<=4)]=PA[2]
            for f in(0,1):
                A=a if f==0 else wat;n=vnoise(h,w,7,np.random.default_rng(3+f))
                l=np.clip(1+(n>.62)*1-(d>12)*(n<.35),0,2).astype(int);A[wm]=np.array(WA,np.uint8)[l][wm]
                A[wm&(d<=2+f)]=WA[3];A[wm&(d<=1)]=WA[4]
                top=wm&~np.roll(wm,5,0);A[top]=WA[0];A[wm&~np.roll(wm,2,0)]=PA[0]
                for _ in range(int(wm.sum())//160):
                    ys,xs=np.where(wm&(d>5));
                    if len(ys)==0: break
                    q=rng.integers(len(ys));A[ys[q],xs[q]:xs[q]+rng.integers(2,6)]=WA[3]
                A[~wm]=A[~wm] if f==0 else 0
        im=gf(up("i").astype(float),3.0)+wob*.2>.5   # Eis
        if im.any():
            d=edt(im);n=vnoise(h,w,16,rng);I=np.array(ICE,np.uint8);yy,xx=np.mgrid[0:h,0:w]
            a[im]=I[np.clip(1+(n>.45)*1+(((xx+yy*2)%61)<4)*1,0,4)][im];a[im&(d<=2)]=ICE[3];a[im&(d<=1)]=ICE[4]
            ys,xs=np.where(im&(d>4))
            for _ in range(len(ys)//260):
                q=rng.integers(len(ys));x,y=xs[q],ys[q]
                for _ in range(rng.integers(5,14)): x=int(np.clip(x+rng.integers(-1,3),1,w-2));y=int(np.clip(y+rng.integers(-1,2),1,h-2)); a[y,x]=ICE[0] if im[y,x] else a[y,x]
        # Schatten unter Bäumen
        for y in range(H):
            for x in range(W):
                if g[y,x]=="T" or g[y,x] in "bBLF":
                    r=9 if g[y,x]=="T" else 6;yy,xx=np.mgrid[y*T:y*T+T,max(0,x*T-4):min(w,x*T+T+4)];mm=((xx-x*T-8)/(r+3))**2+((yy-y*T-12)/5.)**2<1;s=a[yy[mm],xx[mm]];s[:,:3]=(s[:,:3]*.68).astype(np.uint8);a[yy[mm],xx[mm]]=s
                if g[y,x]=="H":
                    if y+1<H and g[y+1,x]!="H": z=a[y*T+T:y*T+T+4,x*T:x*T+T,:3];z[:]=(z*.7).astype(np.uint8)
    else:
        F=np.array(FLR,np.uint8);n=vnoise(h,w,30,rng)
        for y in range(H):
            for x in range(W):
                X,Y=x*T,y*T;b=1+(rng.random()<.3);a[Y:Y+T,X:X+T]=FLR[b];a[Y,X:X+T]=FLR[3];a[Y:Y+T,X]=FLR[min(3,b+1)];a[Y+15,X:X+T]=FLR[0];a[Y:Y+T,X+15]=FLR[0]
                if rng.random()<.16: line(a,X+rng.integers(3,8),Y+2,X+rng.integers(4,12),Y+9,FLR[0])
        cx,cy=w//2,h//2 # Bodenmosaik
        yy,xx=np.mgrid[0:h,0:w];dd=np.hypot(xx-cx+.5,(yy-cy+.5));an=np.arctan2(yy-cy+.5,xx-cx+.5)
        R=46 if k[2:] in("boss","mini") else 27
        ring=(abs(dd-R)<1.6);a[ring]=SW[5];a[abs(dd-R-3)<1]=FLR[0];st=(dd<R*.8)&(dd<R*.34+R*.46*abs(((an*7/(2*np.pi))%1)-.5)*2);a[st]=hexc({"chrono":"b08c4c","water":"4ca8a0"}.get(m.get("pal"),"6a7ca4") if k!="t_boss" else "7c5470");a[st&(dd<R*.2)]=hexc({"chrono":"f0dc9c","water":"b0f0dc"}.get(m.get("pal"),"a8bcd8") if k!="t_boss" else "c08890")
        mo=(vnoise(h,w,24,rng)*.7+vnoise(h,w,5,rng)*.3+(rng.random((h,w))-.5)*.12)>.68;a[mo]=MOS[1];mo2=mo&(rng.random((h,w))<.2);a[mo2]=MOS[2]
        wm=up("~")
        if wm.any():
            wat=new(w,h);d=edt(wm)
            for f in(0,1):
                A=a if f==0 else wat;n=vnoise(h,w,6,np.random.default_rng(f));A[wm]=np.array(WA,np.uint8)[(n>.6)*1][wm];A[wm&(d<=1.5)]=WA[3]
                A[wm&~np.roll(wm,4,0)]=SW[2]
    if m["theme"]=="temple":
        im=up("i")
        if im.any():
            n=vnoise(h,w,14,rng);yy,xx=np.mgrid[0:h,0:w];a[im]=(np.array(ICE,np.uint8)*np.array([.72,.76,.82,1])).astype(np.uint8)[np.clip((n>.45)*1+0+(((xx+yy*2)%53)<4)*1,0,4)][im];d=edt(im);a[im&(d<=1)]=ICE[4]
            g2=(im)&((xx%16==0)|(yy%16==0));a[g2]=ICE[0]
    isw=np.isin(g,list("#"));
    face=lambda x,y:y+1<H and not isw[y+1,x]
    for y in range(H):
        for x in range(W):
            if not isw[y,x] : continue
            X,Y=x*T,y*T;pil=m["theme"]=="temple" and 0<x<W-1 and 0<y<H-1 and not isw[y,x-1] and not isw[y,x+1] and not isw[y-1,x]
            if pil:
                for px in range(1,15):
                    l=[2,3,4,5,4,4,3,3,3,2,2,2,1,1][px-1];a[Y-6:Y+16,X+px]=SW[l]
                a[Y-8:Y-3,X:X+16]=SW[4];a[Y-8,X:X+16]=SW[5];a[Y-3,X:X+16]=SW[1];a[Y+12:Y+16,X:X+16]=SW[3];a[Y+12,X:X+16]=SW[5];a[Y+15,X:X+16]=SW[0]
                for q in range(4): z=rng.integers(1,14);a[Y-3:Y+rng.integers(1,9),X+z]=MOS[rng.integers(3)]
                s=a[Y+16:Y+20,X:X+16,:3];s[:]=(s*.62).astype(np.uint8);continue
            if face(x,y): stone_face(a,X,Y,rng)
            else:
                a[Y:Y+T,X:X+T]=SW[1]
                if m["theme"]=="snow": a[Y:Y+T,X:X+T]=ICE[3]
                v=rng.random((T,T));z=a[Y:Y+T,X:X+T];z[v>.93]=SW[2];z[v<.04]=SW[0]
    # Kanten & Schatten
    for y in range(H):
        for x in range(W):
            X,Y=x*T,y*T
            if isw[y,x] and not face(x,y):
                if x+1<W and not isw[y,x+1]: a[Y:Y+T,X+13:X+16]=[SW[4],SW[3],SW[0]]
                if x>0 and not isw[y,x-1]: a[Y:Y+T,X:X+3]=[SW[0],SW[4],SW[3]]
                if y>0 and not isw[y-1,x]: a[Y:Y+4,X:X+T]=np.array([SW[0],SW[5],SW[4],SW[2]],np.uint8)[:,None]
            if not isw[y,x] and y>0 and isw[y-1,x] and g[y,x]!="O":
                s=a[Y:Y+5,X:X+T,:3];s[:]=(s*.6).astype(np.uint8)
            if not isw[y,x] and x>0 and isw[y,x-1] and m["theme"]=="temple":
                s=a[Y:Y+T,X:X+4,:3];s[:]=(s*.72).astype(np.uint8)
            if g[y,x]=="O": a[Y:Y+T,X:X+T]=hexc("0c0a16");a[Y+12:Y+16,X:X+T]=SW[2];a[Y+12,X:X+T]=SW[4]
    if m.get("warp"): # Portal
        X,Y=(int(v)*T for v in sorted(m["warp"])[0].split(","))
        for sx in(X-6,X+32): rect(a,sx,Y-12,6,28,SW[4]);rect(a,sx,Y-12,1,28,SW[5]);rect(a,sx+5,Y-12,1,28,SW[1]);rect(a,sx-1,Y-14,8,3,SW[5])
        rect(a,X-8,Y-19,48,6,SW[4]);rect(a,X-8,Y-19,48,1,SW[5]);rect(a,X-8,Y-14,48,1,SW[1]);rect(a,X,Y-13,32,14,hexc("0c0a16"));blob(a,X+16,Y-17,4,4,ramp("3858b8","68a8f0","c0f0ff"))
        for q in range(22): z=int(rng.integers(X-44,X+76));a[max(0,Y-30):max(0,Y-30)+rng.integers(6,26),max(0,min(w-1,z))]=MOS[rng.integers(3)]
    if m["theme"]=="temple": # Türrahmen
        for d in m["doors"]:
            if d in"ns":
                y=0 if d=="n" else h-16
                for sx in(9*T-4,11*T): rect(a,sx,y,4,16,SW[4]);rect(a,sx,y,1,16,SW[5]);rect(a,sx+3,y,1,16,SW[1])
                for q in range(6): r=(q if d=="n" else 15-q);a[y+r,9*T:11*T,:3]=(a[y+r,9*T:11*T,:3]*(.25+q*.12)).astype(np.uint8)
            else:
                x=0 if d=="w" else w-16
                for q in range(8): c=x+(q if d=="w" else 15-q);a[5*T:6*T,c,:3]=(a[5*T:6*T,c,:3]*(.25+q*.09)).astype(np.uint8)
    a[...,3]=255;save(a,f"assets/maps/{k}.png")
    if wat is not None: save(wat,f"assets/maps/{k}_w.png")
for k,m in M.items(): bake(k,m)
# Risse, Felsen
S="assets/sprites/"
def rock():
    a=new(18,18);R=np.random.default_rng(1);blob(a,9,11,8,7,ramp("484c60","687084","8c98a4","b8c4c8"),.1,R);line(a,9,5,7,10,SW[0]);line(a,7,10,11,13,SW[0]);line(a,7,10,4,12,SW[0]);return outline(a)
def crackw():
    a=new(16,16);stone_face(a,0,0,np.random.default_rng(3),0);line(a,8,1,6,6,SW[0]);line(a,6,6,10,10,SW[0]);line(a,10,10,8,15,SW[0]);line(a,6,6,2,8,SW[0]);line(a,10,10,14,9,SW[0]);b=new(18,18);paste(b,a,1,1);return b
save(sheet([rock(),crackw()]),S+"crack.png")
if len(sys.argv)>1:
    def comp(k):
        a=np.array(Image.open(f"assets/maps/{k}.png"));m=M[k];t=m["tiles"];h=len(t)
        im=lambda n:np.array(Image.open(S+n+".png"));P=[(y,x,c) for y,r in enumerate(t) for x,c in enumerate(r)]
        L=[]
        for y,x,c in P:
            if c=="T": tr=m.get("trees",["tree0","tree1"]);n=tr[(x*7+y*13)%len(tr)];s=im(n);L.append((y*16+15,s,x*16+8-s.shape[1]//2,y*16+15-s.shape[0]))
            if c in"bBLF,": s=im({"b":"bush","B":"barrel","L":"lamp","F":"fence",",":"grass"}[c]);s=s[:,:16] if c=="," else s;L.append((y*16+15,s,x*16+8-s.shape[1]//2,y*16+16-s.shape[0]))
        for e in m["ent"]:
            if e[0]=="house": s=im(e[1]);L.append((e[3]*16+47,s,e[2]*16-4,e[3]*16+49-s.shape[0]))
        for _,s,x,y in sorted(L,key=lambda q:q[0]): paste(a,s,x,y)
        Image.fromarray(a).resize((a.shape[1]*2,a.shape[0]*2),0).save(f"/tmp/{k}.png")
    for k in sys.argv[1:]: comp(k)
