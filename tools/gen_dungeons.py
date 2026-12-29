"""Bilder der optionalen Dungeons: Eingänge, Rätselobjekte und fünf Endgegner."""
from pix import *
S="assets/sprites/"
IC=ramp("3c4c9c","6880d8","a0bcf8","e4f4ff","ffffff");VI=ramp("2c1c58","5038a0","8460d8","c0a0ff","f4e8ff");GD=ramp("6c4410","b07c20","e8b83c","fff0a0");RK=ramp("201820","40343c","64545c","8c7c80","b8a8a4");BO=ramp("5c5048","948470","c8b898","f0e8d0");CR=ramp("30081c","6c1430","a82848");NI=ramp("100818","22143c","3c2468","6440a0","a078e0");MO=ramp("4858a0","8098dc","bcd0f8","f0f8ff");RS=lambda n,s:(np.random.default_rng(s),n)
def shard(a,x,y,w,h,R): # facettierter Kristall
    for j in range(h):
        t=j/h;ww=w*(t/.3 if t<.3 else 1-(t-.3)*.35)/1.0
        for i in range(int(-ww),int(ww)+1): a[int(y-h+j)%a.shape[0],int(np.clip(x+i,0,a.shape[1]-1))]=R[3 if i<-ww*.3 else 2 if i<ww*.35 else 1]
    line(a,x-1,y-h+2,x-1,y-2,R[-1]);return a
# ---- Eingänge (40x40, Tür unten Mitte) ----
def mouth(a,x=20,y=39,w=9,h=17,c="080612"):
    for j in range(h):
        ww=w*np.sqrt(max(0,1-((h-1-j)/h*0+(1-j/h)**3)));rect(a,int(x-ww),y-h+j,int(ww*2),1,hexc(c))
def cave_ice():
    a=new(48,44);r=np.random.default_rng(2)
    for x,y,q in((10,34,9),(38,34,9),(16,22,10),(32,22,10),(24,15,10),(24,28,14)): blob(a,x,y,q,q*.95,ramp("4c5c80","7c90b4","acc0dc","e4f0fc"),.1,r)
    mouth(a,24,43,9,20)
    for x,y,w,h in((5,43,3,18),(12,43,2,11),(43,43,3,20),(36,43,2,10),(18,13,2,12),(30,12,2,10),(24,9,3,9)): shard(a,x,y,w,h,VI if x%2 else IC)
    for x in(17,21,27,30): line(a,x,24,x,28+x%3,IC[3],2)
    return outline(a)
def cave_tomb():
    a=new(48,44);R=ramp("5c3c1c","947040","c8a468","f0dca4")
    rect(a,4,8,40,36,R[1])
    for y in range(8,44,6):
        rect(a,4,y,40,1,R[0])
        for x in range(4+(y//6%2)*5,44,10): rect(a,x,y,1,6,R[0])
    for x in(4,37): rect(a,x,6,7,38,R[2]);rect(a,x,6,2,38,R[3]);rect(a,x+6,6,1,38,R[0]);rect(a,x-1,4,9,4,R[3])
    rect(a,2,2,44,6,R[2]);rect(a,2,2,44,1,R[3]);rect(a,2,7,44,1,R[0]);blob(a,24,5,4,3,GD);rect(a,12,18,24,3,R[3]);rect(a,14,21,20,23,hexc("080612"))
    for x in(17,24,31): blob(a,x,15,1.6,1.6,ramp("185060","60ccc0"))
    return outline(a)
def cave_mine():
    a=new(48,44);r=np.random.default_rng(5);W=ramp("3c2414","6c4424","9c6c38","c89c5c")
    for x,y,q in((9,33,10),(39,33,10),(15,20,10),(33,20,10),(24,14,11),(24,28,14)): blob(a,x,y,q,q*.95,RK,.12,r)
    mouth(a,24,43,10,22)
    for x in(12,33): rect(a,x,20,4,24,W[1]);rect(a,x,20,1,24,W[3]);rect(a,x+3,20,1,24,W[0])
    rect(a,9,17,30,5,W[2]);rect(a,9,17,30,1,W[3]);rect(a,9,21,30,1,W[0]);blob(a,24,19,3,3,ramp("b03820","f08040","ffe080"))
    for x in(19,28): line(a,x,34,x-(24-x)//3*-1,43,hexc("707c90"))
    return outline(a)
def cave_well():
    a=new(48,44);R=ramp("30386c","5464a0","8498cc","c4d4f4")
    blob(a,24,32,21,11,R);blob(a,24,29,20,10,R[1:]);blob(a,24,29,15,6.5,ramp("2850a0","4c90dc","98d4ff","f0fcff"));blob(a,24,29,5,2.4,ramp("d0e8ff","ffffff"))
    for x in(5,40): rect(a,x,7,4,26,R[2]);rect(a,x,7,1,26,R[3]);rect(a,x+3,7,1,26,R[0]);blob(a,x+2,6,3,3,MO)
    for t in np.linspace(0,np.pi,50): blob(a,24-np.cos(t)*18,8-np.sin(t)*5,1.3,1.3,R)
    blob(a,24,5,5,5,MO);blob(a,26,4,4,4,ramp("30386c","30386c"));return outline(a)
def cave_tower():
    a=new(52,86);R=ramp("38406c","6470a0","98a4d0","d4dcf4")
    for y in range(18,86):
        w=17+(y-18)*.07;rr=(y-18)//6
        for x in range(int(26-w),int(26+w)): q=(x-26+w)/(2*w);c=int(np.clip(3.3-abs(q-.3)*4.6,0,3));c=max(0,c-1) if (y-18)%6==5 or (x+rr%2*5)%10==0 else c;a[y,x]=R[c]
    for i in range(18): w=20-i*1.12;rect(a,int(26-w),18-i,int(2*w),1,VI[1 if i%4==0 else 2 if i%2 else 3])
    rect(a,5,18,42,4,R[3]);rect(a,5,21,42,1,R[0]);blob(a,26,2,2,2,GD);mouth(a,26,85,8,18)
    for x,y in((18,36),(34,44),(20,54)): rect(a,x-1,y-6,3,8,hexc("ffe890"));rect(a,x-1,y-6,3,1,GD[1])
    for i in range(5): t=-np.pi/2+i*4*np.pi/5;u=t+4*np.pi/5;line(a,26+np.cos(t)*5,63+np.sin(t)*5-3,26+np.cos(u)*5,63+np.sin(u)*5-3,GD[2])
    return outline(a)
for f in(cave_ice,cave_tomb,cave_mine,cave_well,cave_tower): save(f(),S+f.__name__+".png")
# ---- Rätselobjekte ----
def vault(o):
    a=new(24,24);R=ramp("2c2450","504488","8474c4","c4b8f0")
    if o: rect(a,3,5,18,5,R[0]);rect(a,3,4,18,2,GD[1]);rect(a,4,9,16,3,hexc("0c0818"))
    else: blob(a,12,10,9.4,6,R);rect(a,3,10,18,2,GD[1])
    rect(a,3,12,18,10,R[1]);rect(a,3,12,18,1,R[3])
    for x in(3,19): rect(a,x,8 if not o else 12,2,14 if not o else 10,GD[2]);rect(a,x,21,2,1,GD[0])
    if not o: blob(a,12,14,3.6,3.6,GD);rect(a,11,13,2,3,hexc("201028"));line(a,3,9,9,14,GD[1]);line(a,20,9,15,14,GD[1])
    return outline(a)
def lens():
    a=new(18,26);rect(a,4,19,10,6,RK[2]);rect(a,4,19,10,1,RK[4]);rect(a,7,14,4,6,GD[1]);blob(a,9,9,7,7,GD);blob(a,9,9,5,5,ramp("f8d860","fff8c0","ffffff"));return outline(a)
def prism(k):
    a=new(20,28);rect(a,4,22,12,5,RK[2]);rect(a,4,22,12,1,RK[4]);rect(a,8,18,4,5,GD[1])
    x0,x1=(3,16) if k==1 else (16,3)
    for i in range(14): x=x0+(x1-x0)*i/13;y=4+i;rect(a,int(x)-2,y,5,2,VI[2]);rect(a,int(x)-1,y,2,2,VI[4]);
    line(a,x0,3,x1,17,GD[2],1);return outline(a)
def goal(k):
    a=new(20,28);rect(a,4,22,12,5,RK[2]);rect(a,4,22,12,1,RK[4]);shard(a,10,23,5,19,ramp("38405c","586484","8894b0","c0c8dc","e8ecf4") if not k else ramp("a07010","f0c030","fff080","ffffff","ffffff"));return outline(a)
def moon(k):
    a=new(20,28);rect(a,4,22,12,5,RK[2]);rect(a,4,22,12,1,RK[4]);rect(a,8,16,4,7,MO[0]);blob(a,10,10,7.4,7.4,MO)
    if not k: blob(a,12,9,6,6.4,ramp("20284c","303c6c"))
    return outline(a)
def mwall(kind,up):
    a=new(16,26);R=MO if kind=="M" else ramp("241c4c","443080","6c50b8","a88cf0")
    if up: rect(a,0,4,16,22,R[1]);rect(a,0,4,16,7,R[2]);rect(a,0,4,16,1,R[3]);rect(a,0,11,16,1,R[0]);rect(a,0,25,16,1,R[0]);rect(a,15,11,1,15,R[0]);blob(a,8,18,3.6,3.6,R[2:])
    else: rect(a,1,11,14,14,R[0]);rect(a,2,12,12,12,R[1]);rect(a,3,13,10,10,R[0]);blob(a,8,18,3,3,R[1:3])
    if kind=="N": blob(a,9.4,17.2,2.8,2.8,[R[1]]*2 if up else [R[0]]*2)
    return a
def glass():
    a=new(20,28);rect(a,3,2,14,3,GD[2]);rect(a,3,23,14,4,GD[1]);rect(a,3,2,14,1,GD[3]);blob(a,10,9,5.4,5,ramp("7090b8","b0d0ec","f0fcff"));blob(a,10,18,5.4,5,ramp("7090b8","b0d0ec","f0fcff"));rect(a,9,12,2,4,hexc("f0fcff"));blob(a,10,20,3.8,2.6,GD[1:]);blob(a,10,9,3,2.4,GD[1:])
    for x in(3,15): rect(a,x,4,2,20,GD[1])
    return outline(a)
def spike(m):
    a=new(20,24)
    if m==0: blob(a,10,20,8,3,ramp("302420","4c3c34"));return a
    h=9 if m==1 else 19
    for x,q in((5,.6),(14,.7),(10,1)): 
        for j in range(int(h*q)): w=(j/(h*q))*3.6;rect(a,int(x-w),int(22-h*q+j),int(2*w)+1,1,RK[2]);a[int(22-h*q+j),int(x-w)]=RK[4]
    return outline(a)
save(sheet([vault(0),vault(1)]),S+"vault.png");save(lens(),S+"lens.png");save(sheet([prism(0),prism(1)]),S+"prism.png");save(sheet([goal(0),goal(1)]),S+"goal.png");save(sheet([moon(0),moon(1)]),S+"moonstone.png");save(sheet([mwall("M",1),mwall("M",0),mwall("N",1),mwall("N",0)]),S+"moonwall.png");save(glass(),S+"glass.png");save(sheet([spike(i) for i in range(3)]),S+"rockspike.png")
# ---- Vitra ----
def vitra(m):
    a=new(64,68);cx=32
    for x,h,w,y in((12,24,4,58),(52,26,4,58),(20,38,5,62),(44,40,5,62),(32,56,9,66)): shard(a,x,y,w,h,VI if x!=32 else IC)
    for x,y,h in((8,30,12),(56,32,12),(26,18,10),(39,16,10)): shard(a,x,y,2,h,IC)
    k=[5.5,6.5,8,4][m];blob(a,cx,36,k+3,k+3,ramp("501848","8c2870"));blob(a,cx,36,k,k,ramp("c02860","ff5890","ffb0d0","ffffff") if m!=3 else ramp("a07010","ffe060","ffffff"))
    for sx in(-1,1): line(a,cx+sx*8,24,cx+sx*3,27,hexc("301050"),2);blob(a,cx+sx*6,27,1.8,1.2,ramp("ffd0f0","ffffff"))
    if m==3: line(a,22,16,30,30,hexc("ffffff"));line(a,30,30,26,46,hexc("ffffff"));line(a,40,20,36,50,hexc("ffffff"))
    return outline(a)
save(sheet([vitra(i) for i in range(4)]),S+"vitra.png")
a=new(14,20);shard(a,7,19,4,17,VI);save(outline(a),S+"vshard.png")
# ---- Nefrun ----
def nefrun(m):
    a=new(68,74);cx=34;R=NI if m!=3 else ramp("3c3020","6c5838","a48c58","e0cc90","fff4d0")
    for y in range(28,72):
        w=9+(y-28)*.42+np.sin(y*.45+m)*1.5
        for x in range(int(cx-w),int(cx+w)):
            if y>58 and (x*5+y*3+m*5)%(76-y)<2: continue
            a[y,x]=R[int(np.clip(3.2-(x-cx+w)/(2*w)*3+((x+y*2)%8==0)*.7,0,4))]
    blob(a,cx,34,13,7,R[1:]);
    for i in range(5): rect(a,cx-7+i,38+i*5,14-2*i,2,GD[1+(i%2)])
    for sx in(-1,1):
        ay=(46,44,24,52)[m];line(a,cx+sx*11,34,cx+sx*20,ay,R[2],4)
        for k in(-1,0,1): line(a,cx+sx*20,ay,cx+sx*25,ay+k*3,BO[2])
    blob(a,cx,20,8,9.4,BO);
    for sx in(-1,1): blob(a,cx+sx*3.6,20,2.4,2.8,ramp("080410","080410"));rect(a,int(cx+sx*3.6),20,1,2,hexc("80ffe0" if m!=3 else "ffe080"))
    for x in range(-3,4,2): rect(a,cx+x,27,1,3,BO[0])
    for i in range(5): x=cx-8+i*4;line(a,x,12,x+(i-2),1+abs(i-2)*2,GD[2 if i%2 else 1],2)
    rect(a,cx-9,11,19,3,GD[1]);rect(a,cx-9,11,19,1,GD[3])
    gx=58;line(a,gx,20 if m!=2 else 6,gx,66 if m!=2 else 44,BO[1],2);gy=20 if m!=2 else 6
    for i in range(14): blob(a,gx-i*1.4,gy+(i/14)**2*9,1.2,2.4-i*.1,ramp("707c98","d0dcf0"))
    return outline(a)
save(sheet([nefrun(i) for i in range(4)]),S+"nefrun.png")
# ---- Grahl ----
def grahl(m): # 0 Hügel, 1 zu, 2 Maul offen, 3 betäubt
    a=new(72,72);r=np.random.default_rng(4);cx=36;W=ramp("341c20","5c3034","8c5048","bc8068","e4b494")
    if m==0:
        blob(a,cx,64,22,8,RK,.15,r)
        for x in(20,30,42,52): blob(a,x,60+x%3,4,3.4,RK[1:])
        return outline(a)
    top=16 if m!=3 else 26
    for i in range(7): y=64-i*(64-top-8)/6;blob(a,cx+np.sin(i*.8)*2,y,19-i*.5,8,W);line(a,cx-14,y+4,cx+14,y+4,W[0])
    if m==2: # Maul
        blob(a,cx,20,25,19,W);blob(a,cx,20,20,14.5,ramp("200810","500c1c","7c1428"));blob(a,cx,22,10,7,ramp("0c0408","0c0408"))
        for i in range(16): t=i*np.pi/8;x=cx+np.cos(t)*19;y=20+np.sin(t)*13.6;line(a,x,y,cx+np.cos(t)*13,20+np.sin(t)*9,BO[3],2)
    else:
        blob(a,cx,top+6,20,15,W)
        for i in range(8): x=cx-15+i*4.3;y=top+13+(1 if i%2 else -1);line(a,x,top+12,x+1,top+(17 if i%2 else 8),BO[3],2)
        line(a,cx-17,top+12,cx+17,top+12,hexc("200810"))
        for sx in(-1,1): blob(a,cx+sx*8,top,2.6,2,ramp("c08010","ffe860") if m!=3 else ramp("604040","a08080"))
    for x,y in((18,36),(54,40),(22,52),(50,56),(20,8 if m==2 else top)): shard(a,x,y+6,2,8,ramp("806010","d8a030","ffe070","fff8d0","ffffff"))
    blob(a,cx-14,67,8,4,RK,.1,r);blob(a,cx+14,67,8,4,RK,.1,r);return outline(a)
save(sheet([grahl(i) for i in range(4)]),S+"grahl.png")
# ---- Lunara ----
def lunara(m):
    a=new(56,72);cx=28;D=ramp("283478","4c64b8","88a4e8","d0e0ff","ffffff");H=ramp("a0b0d8","dce8fc","ffffff");SK=ramp("98a0c8","d4dcf4","fafcff")
    for y in range(30,70):
        w=5+(y-30)*.46+np.sin(y*.3+m*1.6)*1.2
        for x in range(int(cx-w),int(cx+w)): a[y,x]=D[int(np.clip(3.6-(x-cx+w)/(2*w)*3+((x*3+y)%13==0),0,4))]
    for i in range(20):
        for sx in(-1,1): blob(a,cx+sx*(6+i*.42+np.sin(i*.5+m)*1.6),13+i*1.8,3.2-i*.1,2.4,H)
    for sx in(-1,1):
        ay=(40,38,18,48)[m];line(a,cx+sx*6,32,cx+sx*15,ay,SK[1],3);blob(a,cx+sx*16,ay,2,2,SK)
    blob(a,cx,31,7,5.4,D[1:]);blob(a,cx,18,7,8,SK);blob(a,cx,11,8.4,5.4,H)
    for sx in(-1,1): blob(a,cx+sx*3,19,1.5,1.4 if m!=3 else .6,ramp("2040a0","60a0ff"))
    rect(a,cx-1,24,3,1,hexc("7068a8"))
    for t in np.linspace(.15*np.pi,.85*np.pi,30): blob(a,cx+np.cos(t)*5,3+np.sin(t)*4.4,1.1,1.1,ramp("e0b850","fff0a8","ffffff"))
    return outline(a)
save(sheet([lunara(i) for i in range(4)]),S+"lunara.png")
# ---- Astraios ----
def astraios(m):
    a=new(72,80);cx=36;R=ramp("1c1c4c","34388c","6068cc","a0acf8","f0f4ff")
    for y in range(30,78):
        w=11+(y-30)*.4+np.sin(y*.35+m)*1.2
        for x in range(int(cx-w),int(cx+w)): a[y,x]=R[int(np.clip(2.9-(x-cx+w)/(2*w)*2.8,0,4))]
    r=np.random.default_rng(8)
    for _ in range(26): x=int(r.integers(cx-20,cx+20));y=int(r.integers(38,74)); a[y,x]=GD[3] if a[y,x,3] else a[y,x]
    rect(a,cx-2,32,4,44,GD[1]);rect(a,cx-2,32,1,44,GD[3])
    for sx in(-1,1):
        blob(a,cx+sx*14,34,8,6,GD);ay=(48,46,22,56)[m];line(a,cx+sx*15,38,cx+sx*24,ay,R[2],5);blob(a,cx+sx*25,ay,3.6,3.6,ramp("b0a080","e8dcc0","ffffff"))
    blob(a,cx,20,10,11,GD);blob(a,cx,21,7,8,ramp("101030","181848"))
    for sx in(-1,1): blob(a,cx+sx*3,20,1.7,1.7 if m!=3 else .7,ramp("a0e0ff","ffffff"))
    for i in range(7): t=np.pi+i*np.pi/6;line(a,cx+np.cos(t)*10,16+np.sin(t)*9,cx+np.cos(t)*(16+(i%2)*3),16+np.sin(t)*(15+(i%2)*3)*.95,GD[2+(i%2)],2)
    return outline(a)
save(sheet([astraios(i) for i in range(4)]),S+"astraios.png")
# ---- 1.0.0: Sternaltar, Grabstelle, Spiegel ----
def altar(k):
    a=new(24,34);R=ramp("38406c","6470a0","98a4d0","d4dcf4");rect(a,3,27,18,6,R[1]);rect(a,3,27,18,1,R[3]);rect(a,6,17,12,10,R[2]);rect(a,6,17,3,10,R[3]);rect(a,16,17,2,10,R[0]);rect(a,4,14,16,3,R[2]);rect(a,4,14,16,1,R[3])
    c=ramp("404868","7078a0","a0a8c8") if k==0 else ramp("e0b030","fff080","ffffff")
    for i in range(5): t=-np.pi/2+i*2*np.pi/5;line(a,12,8,12+np.cos(t)*6,8+np.sin(t)*6,c[1],2)
    blob(a,12,8,3,3,c);return outline(a)
def dig(k):
    a=new(18,14);E=ramp("4c3420","785434","a07848");blob(a,9,8,7.6,4.6,E);
    if k==0: line(a,5,5,13,11,hexc("c83040"),2);line(a,13,5,5,11,hexc("c83040"),2)
    else: blob(a,9,8,5,2.8,ramp("201410","342218"))
    return a
def mirror():
    a=new(26,42);blob(a,13,18,11.4,17,GD);blob(a,13,18,9,14.4,ramp("283468","4c74b8","98c8f0","f0fcff"));line(a,8,26,17,8,hexc("ffffff"),1);line(a,11,28,19,12,hexc("d0ecff"),1);rect(a,6,36,14,5,GD[1]);rect(a,6,36,14,1,GD[3]);return outline(a)
save(sheet([altar(0),altar(1)]),S+"altar.png");save(sheet([dig(0),dig(1)]),S+"dig.png");save(mirror(),S+"mirror.png")
if __name__=="__main__":
    C=new(420,470);rect(C,0,0,420,470,(88,104,104,255));y=0
    for row in(("cave_ice","cave_tomb","cave_mine","cave_well","cave_tower"),("vault","lens","prism","goal","moonstone","moonwall","glass","rockspike","vshard"),("vitra",),("nefrun",),("grahl",),("lunara",),("astraios",)):
        x=2;H=0
        for n in row: im=np.array(Image.open(S+n+".png"));paste(C,im,x,y);x+=im.shape[1]+3;H=max(H,im.shape[0])
        y+=H
        if y>380: pass
    Image.fromarray(C).resize((1260,1410),0).save("/tmp/dung.png")
