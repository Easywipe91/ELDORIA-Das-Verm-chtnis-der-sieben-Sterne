"""Erzeugt alle Sprites in assets/sprites. Alles eigenständig, keine Fremdgrafik."""
from pix import *
S="assets/sprites/"; rng=np.random.default_rng(7)
# ---------- Tiere / Schleim ----------
G=ramp("185048","208060","38b068","80dc70","d8f8a8")
def slime(w,h,z=0,G=G):
    a=new(20,18);blob(a,10,17-h/2-z,w/2,h/2,G,flat=1.1)
    y=int(17-h*.55-z)
    for x in(7,12): rect(a,x,y,1,3,hexc("102830"));a[y,x]=hexc("f8fff0")
    rect(a,9,y+3,2,1,hexc("186048"));rect(a,int(10-w*.28),int(17-h*.82-z),2,1,hexc("f8fff0"));return outline(a)
save(sheet([slime(14,11),slime(16,9),slime(11,14)]),S+"slime.png")
WO=dict(a=hexc("342c4c"),b=hexc("544c78"),c=hexc("7c74a4"),d=hexc("acA8cc".lower()),r=hexc("ff5058"),w=hexc("f4f0ff"),k=hexc("181024"))
W0=["....................b.b...","...................bb.bb..","...................bcbbb..",".b...............bbbbbrbb.",".bb.......bbb..bbcccbbbbbk",".bbb..bbbbcccbbbccccbbbwb.","..bbbbbcccccccccccccbbkk..","...bbbbbbbbccbbbbbbbbba...","....abbbbbbbbbbbbbbba.....",".....abbbbaaaabbbbba......",".....abbaa.....abba......."]
WL=[["....bba.........bba.......","....ba..........ba........","....bb..........bb........"],["...bba...........bba......","..bba.............bba.....","..bb...............bb....."],[".....bba.......bba........","......ba......bba.........","......bb......bb.........."]]
save(sheet([outline(np.pad(asc(W0+l,WO,26),((2,1),(1,1),(0,0)))) for l in WL]),S+"wolf.png")
BA=dict(a=hexc("301c48"),b=hexc("5c3884"),c=hexc("8c5cb8"),r=hexc("ffe060"),w=hexc("ffffff"))
B1=["b..............b","bb...b....b...bb","bcb..bb..bb..bcb","bccb.bbbbbb.bccb",".bccbbrbbrbbccb.","..bacbbbbbbcab..","...a.bwbbwb.a...","......bbbb......",".......bb......."]
B2=["................",".....b....b.....",".....bb..bb.....","....bbbbbbbb....","..bbbbrbbrbbbb..",".bcccbbbbbbcccb.","bcca.bwbbwb.accb","bca...bbbb...acb","ba.....bb.....ab"]
save(sheet([outline(np.pad(asc(b,BA,16),((1,1),(1,1),(0,0)))) for b in(B1,B2)]),S+"bat.png")
D=dict(a=hexc("a87848"),b=hexc("e8c890"),c=hexc("fff4dc"),k=hexc("302028"),r=hexc("d84850"))
DG=["..........bb..","..........abb.","..b......bbkbb","..bb.....bccbk","...bbbbbbrccc.","...bcbbbbrbb..","...bccbbbba...","...ab.....ba..","...ab.....ba.."]
DG2=DG[:7]+["..ab.....ba...",".ab.......ba.."]
save(sheet([outline(np.pad(asc(d,D,14),((1,1),(1,1),(0,0)))) for d in(DG,DG2)]),S+"dog.png")
# ---------- Moosritter ----------
ST=ramp("282c3c","40485c","606c80","8c9cac","c8d4d8");MO=ramp("20402c","2f6034","4c8c3c","84b84c")
def mini(step,arm):
    a=new(36,40)
    for sx,d in((12,step),(20,-step)): blob(a,sx+2,35-max(0,d),4,5,ST)
    blob(a,18,25,10,9,ST);blob(a,18,29,8,5,ST,bias=-.15)
    blob(a,8,21,5,5,ST);blob(a,28,21,5,5,ST)
    blob(a,18,12,8,9,ST);rect(a,12,12,12,3,hexc("141020"));rect(a,14,13,2,1,hexc("ffe060"));rect(a,20,13,2,1,hexc("ffe060"));rect(a,17,14,2,6,hexc("282c3c"))
    for x,y,r in((8,18,4),(28,18,3.5),(14,5,4),(20,4,3.5),(24,8,2.5),(14,28,2.5),(22,22,2)): blob(a,x,y,r,r*.7,MO,.25,rng)
    for x in(6,9,27,13,23): a[21:24,x]=MO[1]
    blob(a,6,29+arm,3,4,ST);blob(a,30,29-arm,3,4,ST);return outline(a)
save(sheet([mini(0,0),mini(2,-1),mini(-2,1)]),S+"mini.png")
sh=new(18,22);blob(sh,9,10,8,10,ST);blob(sh,9,10,3,3,ramp("8c6420","d8a838","fff0a0"));blob(sh,5,4,3,2,MO,.2,rng);blob(sh,13,16,3,2.5,MO,.2,rng);save(outline(sh),S+"mini_shield.png")
# ---------- Dorngar ----------
BK=ramp("241820","3c2830","5c4038","846048","b08c5c");LF=ramp("183824","285c30","44883c","78b448","b8dc68")
_dummy=0
def boss(mode,ph=0):
    a=new(80,72)
    for i,(x,y,ex,ey) in enumerate([(20,52,2,66),(28,58,16,70),(52,58,64,70),(60,52,78,66),(18,40,1,44-ph),(62,40,79,44+ph)]):
        n=14
        for k in range(n):
            t=k/n;blob(a,x+(ex-x)*t,y+(ey-y)*t-np.sin(t*3.1)*5,5*(1-t)+1.5,5*(1-t)+1.5,BK)
    blob(a,40,42,25,24,BK,.12,rng)
    for x in range(20,62,5):
        for y in range(26,64,1):
            if a[y,x+int(np.sin(y*.3+x)*1.5),3]: a[y,x+int(np.sin(y*.3+x)*1.5)]=BK[1]
    for sx in(-1,1):  # Geweih aus Ästen
        line(a,40+sx*14,24,40+sx*24,8-ph//2,BK[2],3);line(a,40+sx*19,16,40+sx*30,14,BK[3],2);line(a,40+sx*24,9,40+sx*21,2,BK[3],2)
    for x,y,r in((24,24,8),(34,18,9),(46,18,9),(56,24,8),(40,14,8),(18,32,5),(62,32,5)): blob(a,x,y+ph*.5,r,r*.72,LF,.3,rng)
    for x,y in((30,16),(48,13),(58,23),(22,23),(40,9)): blob(a,x,y,1.8,1.8,ramp("a02850","f06890","ffd0d8"))
    ey=40
    if mode==0: # zu
        blob(a,40,ey,13,9,BK,bias=-.1);line(a,29,ey+1,40,ey+4,BK[0],2);line(a,40,ey+4,51,ey+1,BK[0],2)
    else:
        blob(a,40,ey,14,11,ramp("241820","3c2830","5c4038"));blob(a,40,ey,11.5,8.5 if mode==1 else 9.5,ramp("c89838","f8e070","fffce0"))
        r=5 if mode==1 else 3;blob(a,40,ey,r,r+1.5,ramp("60103c","c02850","ff6870"));rect(a,39,ey-3,2,7,hexc("180818"));rect(a,36,ey-4,2,2,hexc("ffffff"))
    for x in range(27,54,4): # Zahnmaul
        rect(a,x,55,4,4,hexc("180c18"));rect(a,x+1,55,2,3 if x%8==3 else 2,hexc("e8dcb8"))
    return outline(a)
save(sheet([boss(0),boss(0,2),boss(1),boss(2)]),S+"dorngar.png")
# ---------- Natur ----------
def tree(r,w=36,h=46,tone=0):
    a=new(w,h);cx=w/2
    for y in range(h-16,h-1):
        k=3.5+max(0,(y-(h-6)))*.8
        for x in range(int(cx-k),int(cx+k)): a[y,x]=BK[min(4,max(0,int(3.6-(x-cx+k)/(2*k)*3.4+(rng.random()-.5))))]
    L=r;R=np.random.default_rng(tone+3)
    for x,y,q in((cx,h*.5,13),(cx-8,h*.44,9),(cx+8,h*.44,9),(cx-7,h*.28,9),(cx+7,h*.29,9),(cx,h*.2,9.5),(cx-1,h*.36,11)): blob(a,x,y,q,q*.84,L,.34,R,bias=.02)
    # Blattbüschel
    for _ in range(46):
        x=int(R.integers(5,w-6));y=int(R.integers(3,int(h*.68)))
        if a[y,x,3] and a[y+2,x+2,3] and a[y+2,x-2,3]:
            c=L[int(np.clip(3.4-y/(h*.7)*2.6-(x-cx)/w*2+R.random(),1,4))];a[y,x-1]=c;a[y,x]=c;a[y,x+1]=c;a[y+1,x]=c;a[y+2,x-1]=L[0];a[y+2,x+1]=L[0]
    return outline(a,(16,28,32,255))
T1=ramp("173a34","20583c","348048","5cac4c","a8d860");T2=ramp("143440","1c4c48","2c7058","48986c","88c87c")
save(tree(T1),S+"tree0.png");save(tree(T1,34,44,5),S+"tree1.png");save(tree(T2,36,48,9),S+"tree2.png")
def pine():
    a=new(32,46);rect(a,14,38,5,7,BK[2]);rect(a,14,38,1,7,BK[3]);R=np.random.default_rng(4)
    for y0,w in((40,14),(31,12),(22,9.5),(13,6.5)):
        for y in range(y0-13,y0+1):
            k=w*(y-(y0-14))/14
            for x in range(int(16-k),int(16+k)+1):
                l=3.2-(x-16+k)/(2*k+.1)*2.2-((y0-y)<2)*1.2+(R.random()-.5)*1.3;a[y,min(31,x)]=T2[int(np.clip(l,0,4))]
            if y==y0:
                for x in range(int(16-k),int(16+k),3): a[y,min(31,x)]=(0,0,0,0)
    return outline(a,(16,28,32,255))
save(pine(),S+"tree3.png")
def grass(cut):
    a=new(16,18);R=np.random.default_rng(2)
    if cut:
        for x in range(2,14,2): line(a,x,16,x,14-(x%3),LF[1]);
        return a
    for i in range(24):
        x=R.integers(2,14);h=R.integers(6,13);line(a,x,16,x+R.integers(-2,3),16-h,LF[1+int(R.integers(0,4)*(.6+h/30))%4])
    return outline(a,(20,52,40,255))
save(sheet([grass(0),grass(1)]),S+"grass.png")
def bush():
    a=new(18,16)
    for x,y,q in((6,10,5),(12,10,5),(9,6,5.5)): blob(a,x,y,q,q*.85,T1,.3,rng)
    for x,y in((5,8),(12,11),(10,4)): rect(a,x,y,2,2,hexc("e04858"));a[y,x]=hexc("ffb0a8")
    return outline(a)
save(bush(),S+"bush.png")
# ---------- Häuser ----------
def house(rf,door,sign=None):
    W,H=88,74;a=new(W,H);wd=ramp("442c24","6c4830","94683c");pl=ramp("b09870","d8c498","f0e4c0")
    rect(a,8,40,72,32,pl[1])
    for y in range(40,72):
        for x in range(8,80):
            v=rng.random();a[y,x]=pl[1] if v>.12 else pl[0]
            if y<45: a[y,x]=pl[0]
            if y>67: a[y,x]=ramp("585468","787488")[(x//6+y//3)%2]
    for x in(8,28,56,76): rect(a,x,40,4,28,wd[1]);rect(a,x,40,1,28,wd[2]);rect(a,x+3,40,1,28,wd[0])
    rect(a,8,54,72,2,wd[1]);rect(a,36,48,16,24,wd[0]);rect(a,38,50,12,22,door[1])
    for x in(41,45): rect(a,x,50,1,22,door[0])
    rect(a,38,50,12,1,door[2]);rect(a,47,61,2,2,hexc("f8d860"))
    for x in(15,63):
        rect(a,x-1,47,12,11,wd[0]);rect(a,x,48,10,9,hexc("f8d878"));rect(a,x,48,10,3,hexc("fff4b8"));rect(a,x+4,48,1,9,wd[1]);rect(a,x,52,10,1,wd[1]);rect(a,x-2,58,14,2,wd[2])
        for i in range(6): rect(a,x-1+i*2,56+(i%2),2,2,LF[2]);a[56,x-1+i*2]=hexc(("f06880","f8e070")[i%2])
    for y in range(2,42): # Dach mit Schindeln
        k=30+min(12,(y-2)*.6);x0=int(44-k-2);x1=int(44+k+2);row=(y-2)//5
        for x in range(max(1,x0),min(W-1,x1)):
            q=(x+(row%2)*4)%8;s=(y-2)%5
            l=2+(x<44-k*.6)*1-(x>44+k*.6)*1
            if s==4: l=0
            elif q==0: l-=1
            elif s==0: l+=1
            a[y,x]=rf[int(np.clip(l+(rng.random()>.93)*-1,0,4))]
    rect(a,14,2,60,3,rf[4]);rect(a,14,4,60,1,rf[1]);rect(a,2,41,84,2,wd[0])
    rect(a,60,0,9,14,ramp("585468","787488","a09cac")[1]);rect(a,60,0,3,14,hexc("a09cac"));rect(a,59,0,11,3,hexc("484458"))
    if sign:
        rect(a,33,38,22,9,wd[0]);rect(a,34,39,20,7,wd[2]);
        if sign=="s": line(a,39,44,48,40,hexc("e8f0f8"),1);rect(a,38,43,3,2,hexc("f8d860"))
        if sign=="p": blob(a,44,43,3,2.6,ramp("a02850","f06890"));rect(a,43,39,2,2,hexc("fff0d0"))
        if sign=="c": blob(a,44,42.5,3,3,ramp("b88020","f8d860","fff8c0"))
    return outline(a)
RED=ramp("5c1c28","8c3034","b84c40","d87450","f0a070");BLU=ramp("203050","30507c","4878a4","74a4c4","a8d0dc");GRN=ramp("24443c","346450","508c60","7cb070","b0d490");PUR=ramp("38244c","583870","7c5498","a47cb8","ccacd8");ORA=ramp("60341c","905024","bc7830","dca04c","f4cc80")
DB=ramp("5c3420","885030","b07848");DG_=ramp("284838","3c6c50","60946c");DU=ramp("28385c","3c5488","6080b4")
for n,r,d,s in(("house0",RED,DB,None),("house1",BLU,DU,"s"),("house2",PUR,DG_,"p"),("house3",ORA,DB,"c"),("house4",GRN,DU,None)): save(house(r,d,s),S+n+".png")
# ---------- Objekte ----------
WD=ramp("4c2c1c","7c4c28","ac7438","d8a858");GD=ramp("8c5c18","d09828","f8d858","fff8c0")
def chest(o,big=0):
    a=new(18,18)
    if o:
        rect(a,2,3,14,5,hexc("281820"));rect(a,2,1,14,3,WD[1]);rect(a,2,1,14,1,GD[1])
    else:
        rect(a,2,3,14,6,WD[2]);rect(a,3,2,12,1,WD[3]);rect(a,2,5,14,1,WD[1])
    rect(a,2,9,14,7,WD[1]);rect(a,2,12,14,1,WD[0]);rect(a,2,8,14,2,GD[1]);rect(a,2,8,14,1,GD[2])
    for x in(2,14): rect(a,x,9,2,7,GD[1]);rect(a,x,9,1,7,GD[2])
    if not o:
        for x in(2,14): rect(a,x,3,2,5,GD[1])
        rect(a,7,7,4,5,GD[2]);rect(a,8,9,2,2,hexc("402010"))
    return outline(a)
save(sheet([chest(0),chest(1)]),S+"chest.png")
a=new(18,20);rect(a,8,12,3,7,WD[1]);rect(a,1,3,16,10,WD[2]);rect(a,1,3,16,1,WD[3]);rect(a,1,12,16,1,WD[0])
for y in(6,8,10): rect(a,4,y,10-(y%3)*2,1,WD[0])
save(outline(a),S+"sign.png")
SN=ramp("303048","4c5070","747c9c","a8b4cc","e0ecf4")
def shrine(f):
    a=new(24,36);rect(a,2,28,20,6,SN[1]);rect(a,2,28,20,2,SN[3]);rect(a,5,24,14,4,SN[2]);rect(a,5,24,14,1,SN[4]);rect(a,8,16,8,8,SN[2]);rect(a,8,16,2,8,SN[3]);rect(a,14,16,2,8,SN[1])
    c=ramp("3858b8","68a8f0","c0f0ff","ffffff");cy=8-f
    for i in range(-7,8):
        w=max(0,int(3-abs(i)*.42));rect(a,12-w,cy+i if cy+i>=0 else 0,2*w or 1,1,c[1+(i<0)])
        w=max(0,int(3-abs(i)*.42));rect(a,12+i if i<0 else 11+i,cy-w,1,2*w+1 if w else 1,c[1+(i<2)])
    rect(a,11,cy-2,2,4,c[3]);return outline(a,(24,30,72,255))
save(sheet([shrine(0),shrine(1)]),S+"shrine.png")
def block():
    a=new(16,20);rect(a,0,0,16,20,SN[1]);rect(a,0,0,16,13,SN[2]);rect(a,0,0,16,1,SN[4]);rect(a,0,0,1,13,SN[3]);rect(a,3,3,10,7,SN[1]);rect(a,4,4,9,6,SN[3])
    for i in range(3): line(a,8,4,8,9,hexc("5878b8"));line(a,5,6,11,6,hexc("5878b8"))
    rect(a,0,13,16,1,SN[0]);rect(a,0,14,16,5,SN[1]);rect(a,1,15,6,3,ramp("60688c")[0]);rect(a,0,19,16,1,OUT);rect(a,0,0,1,20,SN[1]);rect(a,15,0,1,20,SN[0]);return a
save(block(),S+"block.png")
def plate(d):
    # gleiches Kreuz wie auf dem Block, goldener Rahmen: hier gehört er hin
    a=new(16,16);c=hexc("f0fcff") if d else hexc("78b8ff");rect(a,0,1,16,15,OUT);rect(a,1,2,14,13,GD[1]);rect(a,1,2,14,1,GD[3]);rect(a,1,14,14,1,GD[0]);rect(a,3,4,10,9,hexc("5890e0") if d else hexc("182850"))
    rect(a,7,5,2,7,c);rect(a,4,7,8,2,c);return a
save(sheet([plate(0),plate(2)]),S+"plate.png")
def crystal(sym,on):
    a=new(18,28);rect(a,3,21,12,5,SN[1]);rect(a,3,21,12,1,SN[3]);c={"moon":ramp("38509c","6890e0","c0dcff"),"sun":ramp("a05818","f0a030","fff0a0"),"star":ramp("70389c","b870e0","f4d0ff")}[sym]
    if not on: c=[tuple(int(v*.45+22) for v in q[:3])+(255,) for q in c]
    for y in range(2,21):
        w=6 if 7<y<15 else max(1,int((y-1)*.9) if y<=7 else int((21-y)*1.0));w=min(w,6)
        for x in range(9-w,9+w): a[y,x]=c[0 if x>10 else 1 if x>6 else 2]
    k=hexc("ffffff") if on else c[2];K=lambda r:[[a.__setitem__((8+y,5+x),k) for x,v in enumerate(q) if v=='#'] for y,q in enumerate(r)]
    K({"moon":["..##....",".##.....",".##.....",".##...#.","..####.."],"sun":["#..#..#.","..###...","#.###.#.","..###...","#..#..#."],"star":["...#....",".#####..","..###...",".##.##..",""]}[sym]);return outline(a)
save(np.concatenate([sheet([crystal(s,0),crystal(s,1)]) for s in("moon","sun","star")],0),S+"crystal.png")
def door(k):
    a=new(32,18);c=WD if k!="gate" else SN
    if k=="gate":
        for x in range(2,32,5): rect(a,x,0,3,17,SN[2]);rect(a,x,0,1,17,SN[4])
        rect(a,0,4,32,2,SN[1]);rect(a,0,12,32,2,SN[1]);return a
    rect(a,0,0,32,17,c[1])
    for x in range(0,32,5): rect(a,x,0,1,17,c[0]);rect(a,x+1,0,1,17,c[2])
    m=GD if k=="key" else ramp("5c1838","a02c54","e05c78","ffb0b8")
    for y in(2,12): rect(a,0,y,32,3,m[1]);rect(a,0,y,32,1,m[2])
    blob(a,16,8.5,5,5,m);rect(a,15,6,2,3,OUT);rect(a,14,9,4,2,OUT);return a
save(np.concatenate([door(k) for k in("key","gate","boss")],0),S+"door.png")
def sdoor(k): # schmale Tür in der Seitenwand, 16 breit, mit ganzem Schloss
    a=new(16,18);c=WD if k!="gate" else SN
    if k=="gate":
        rect(a,0,0,16,16,hexc("100c1c"))
        for x in(1,5,9,13): rect(a,x,0,2,16,SN[2]);rect(a,x,0,1,16,SN[4])
        for y in(3,11): rect(a,0,y,16,2,SN[1]);rect(a,0,y,16,1,SN[3])
        return a
    m=GD if k=="key" else ramp("5c1838","a02c54","e05c78","ffb0b8")
    rect(a,0,0,16,16,c[1])
    for x in range(0,16,4): rect(a,x,0,1,16,c[0]);rect(a,x+1,0,1,16,c[2])
    for y in(0,14): rect(a,0,y,16,2,m[1]);rect(a,0,y,16,1,m[2])
    rect(a,0,0,1,16,c[0]);rect(a,15,0,1,16,c[0]);blob(a,8,8,4.4,4.4,m);rect(a,7,5,2,3,OUT);rect(a,6,8,4,2,OUT);return a
save(np.concatenate([sdoor(k) for k in("key","gate","boss")],0),S+"door_side.png")
a=new(10,16);rect(a,4,8,2,7,WD[1]);rect(a,3,7,4,2,GD[1]);save(outline(a),S+"torch.png")
FL=ramp("c83818","f88028","ffd850","fffcd0")
def flame(i):
    a=new(10,12)
    for y in range(12):
        w=[0,1,1,2,2,3,4,4,4,3,2,1][y]*.9;c=5+np.sin(y*.8+i*2.1)*(12-y)*.12
        for x in range(int(c-w),int(c+w)+1):
            d=abs(x-c)/(w+.6);a[y,max(0,min(9,x))]=FL[int(np.clip(3.6-d*3-(8-y)*.18,0,3))]
    return a
save(sheet([flame(i) for i in range(4)]),S+"flame.png")
def fence():
    a=new(16,16)
    for x in(2,11): rect(a,x,3,3,12,WD[1]);rect(a,x,3,1,12,WD[2]);rect(a,x,2,3,1,WD[3])
    for y in(6,10): rect(a,0,y,16,2,WD[2]);rect(a,0,y,16,1,WD[3])
    return outline(a)
save(fence(),S+"fence.png")
a=new(16,18);blob(a,8,10,6,8,WD);[rect(a,3,y,11,1,SN[1]) for y in(5,14)];blob(a,8,4,5,2,ramp("7c4c28","ac7438"));save(outline(a),S+"barrel.png")
a=new(12,32);rect(a,5,10,2,21,SN[1]);rect(a,5,10,1,21,SN[2]);rect(a,3,29,6,2,SN[1]);rect(a,2,3,8,8,SN[0]);rect(a,3,4,6,6,hexc("ffe890"));rect(a,4,5,3,3,hexc("ffffff"));rect(a,3,1,6,2,SN[1]);save(outline(a),S+"lamp.png")
# ---------- Icons 16x16 ----------
IC={}
VI=ramp("28184c","4c3088","7c58c0","b498ec","ecdcff");NI=ramp("0c0814","1c1230","342050","583880","9068b8")
LV=ramp("5c1008","b02810","f06018","ffb030","fff0a0");RK=ramp("201820","3c3038","5c4c54","80707a","a89ca4");SD=ramp("6c4820","a07430","d0a450","f0d080","fff4c0");BN2=ramp("5c2c10","94501c","c88030","f0b858");CL=ramp("6c88b0","a0bcdc","d4e8f8","ffffff");TQ=ramp("185060","2c8c94","60ccc0","b8fce4")
flame0=lambda:flame(0)
def ic(n,f): a=new(16,16);f(a);IC[n]=outline(a)
def swd(bl,hi,gu,big=0):
    def f(a):
        line(a,5,10,13,2,bl,2);line(a,5,9,12,2,hi,1);line(a,3,7,8,12,gu,2);line(a,2,13,4,11,WD[1],2)
    return f
ic("sword",swd(WD[2],WD[3],WD[1]));ic("iron_sword",swd(hexc("a8b8cc"),hexc("f0f8ff"),GD[1]))
def shd(r,e):
    def f(a):
        for y in range(1,15):
            w=6 if y<8 else max(1,6-(y-7)*.85);rect(a,int(8-w),y,int(2*w),1,r[1]);rect(a,int(8-w),y,2,1,r[2]);rect(a,int(8+w)-1,y,1,1,r[0])
        rect(a,2,1,12,2,e);rect(a,7,3,2,10,e);rect(a,3,6,10,2,e)
    return f
ic("shield",shd(WD,hexc("c8b088")));ic("iron_shield",shd(ramp("505c74","8494ac","c8d8e8"),GD[1]))
def bow(a):
    for t in np.linspace(-1.35,1.35,40): blob(a,5+np.cos(t)*7,8+np.sin(t)*7,1.1,1.1,GD)
    line(a,6,1,6,14,hexc("d8f4ff"));line(a,3,8,13,8,hexc("88d8ff"));rect(a,12,7,2,3,hexc("ffffff"))
ic("lightbow",bow)
def bomb(a): blob(a,7,9.5,5.5,5.5,ramp("181828","303850","586890","b0c0e0"));rect(a,9,3,3,2,SN[3]);line(a,12,3,13,1,WD[3]);rect(a,13,0,2,2,FL[2])
ic("bomb",bomb)
def pot(r,s):
    def f(a): blob(a,8,10,s,s*.92,r);rect(a,6,2,4,4,hexc("c8e0f0"));rect(a,6,1,4,2,WD[2]);rect(a,int(8-s*.5),8,1,3,hexc("ffffff"))
    return f
ic("potion_s",pot(ramp("801c38","d83850","ff8890"),4.4));ic("potion_l",pot(ramp("901838","f04050","ffb0a0"),6));ic("mana_s",pot(ramp("203890","4078e0","98d0ff"),4.4))
ic("slime",lambda a:(blob(a,8,9,5,4.5,G),rect(a,6,7,1,2,OUT),rect(a,10,7,1,2,OUT)))
def iron(a):
    for i in range(6): rect(a,2+i//2,12-i,12-i,1,ramp("505c74","7888a0","a8b8cc","e0ecf8")[min(3,i//2+(i==5))])
ic("iron",iron)
HT=ramp("8c1838","d82c48","ff6870","ffd0d0")
def heart(part):
    def f(a):
        blob(a,5.2,6,4,4,HT);blob(a,10.8,6,4,4,HT)
        for y in range(7,14): w=7.4-(y-6)*1.0;rect(a,int(8-w),y,max(1,int(2*w)),1,HT[1] if y<11 else HT[0])
        rect(a,3,4,2,2,HT[3])
        if part: a[:,9:]=0
    return f
ic("heart_piece",heart(1));ic("heart",heart(0))
def star(c):
    def f(a):
        import math
        for y in range(16):
            for x in range(16):
                dx,dy=x-7.5,y-8;an=math.atan2(dy,dx)+math.pi/2;r=math.hypot(dx,dy);k=(an%(2*math.pi/5))/(2*math.pi/5);R=7.4*(1-1.15*min(k,1-k))
                if r<R: a[y,x]=c[2 if dx+dy<-2 else 1 if dx<2 else 0]
    return f
ic("star_shard",star(ramp("4878c8","88c8f8","f0fcff")));ic("seal_light",star(ramp("c08820","f8d858","fffce0")))
def key(c):
    def f(a): blob(a,5,8,4,4,c);a[7:10,4:6]=0;rect(a,8,7,7,2,c[1]);rect(a,8,7,7,1,c[2]);rect(a,11,9,1,2,c[1]);rect(a,13,9,2,3,c[1])
    return f
ic("key",key(ramp("707890","b0bcd0","f0f8ff")));ic("big_key",key(GD))
def scroll(a): rect(a,3,3,10,10,hexc("e8d8a8"));rect(a,2,2,12,2,WD[3]);rect(a,2,12,12,2,WD[2]);line(a,5,6,10,6,WD[1]);line(a,5,8,11,8,hexc("c04050"));line(a,5,10,8,10,WD[1])
ic("dmap",scroll);ic("spin_scroll",lambda a:(scroll(a),blob(a,8,8,3,3,ramp("3858b8","68a8f0","c0f0ff"))))
ic("compass",lambda a:(blob(a,8,8,6.5,6.5,GD),blob(a,8,8,4.5,4.5,ramp("d8e4e8","f8fcff"),bias=.2),line(a,8,8,11,5,hexc("d83040"),2),line(a,8,8,5,11,hexc("4060a0"),2)))
ic("amulet",lambda a:(line(a,3,1,8,8,GD[1]),line(a,13,1,8,8,GD[2]),blob(a,8,10,4.2,4.2,ramp("3858b8","68a8f0","e0f8ff"))))
ic("coin",lambda a:(blob(a,8,8,5,6,GD),rect(a,7,5,2,6,GD[0])))
ST_=ramp("505c74","8494ac","c8d8e8")
ic("steel_sword",swd(hexc("80b0d0"),hexc("ffffff"),hexc("5078b0")))
def coat(r,t):
    def f(a):
        rect(a,4,3,8,11,r[1]);rect(a,4,3,3,11,r[2]);rect(a,1,3,3,7,r[1]);rect(a,12,3,3,7,r[0]);rect(a,1,3,3,2,r[2]);rect(a,7,2,2,12,t);rect(a,4,10,8,1,t);rect(a,6,1,4,3,t)
    return f
ic("leather",coat(ramp("5c3418","946034","cc9c60"),hexc("402010")));ic("frostcoat",coat(ramp("285c88","4c98c4","a0dcf0"),hexc("f4fcff")))
def ring(c):
    def f(a): blob(a,8,10,5.5,5,GD);a[8:13,5:11]=0;blob(a,8,4,3.4,3.2,c)
    return f
ic("ring_str",ring(ramp("801828","e03848","ffb0a8")));ic("ring_def",ring(ramp("184880","3c88d8","b0e0ff")));ic("ring_spd",ring(ramp("18683c","38b868","b8f8c0")))
ic("fire",lambda a:paste(a,flame0(),3,2));ic("frost",lambda a:[line(a,8+np.cos(t)*7,8+np.sin(t)*7,8-np.cos(t)*7,8-np.sin(t)*7,hexc("a8e4ff"),2) for t in(0,1.05,2.1)])
ic("chrono",lambda a:(rect(a,3,1,10,2,GD[1]),rect(a,3,13,10,2,GD[1]),blob(a,8,5.5,4,3,ramp("60b0f0","c0f0ff")),blob(a,8,10.5,4,3,ramp("2868b0","60b0f0","c0f0ff"))))
ic("tide_boots",lambda a:(rect(a,3,2,4,9,hexc("2c8c98")),rect(a,3,9,8,4,hexc("2c8c98")),rect(a,3,2,1,9,hexc("90e0d8")),rect(a,3,13,10,1,hexc("c8ecf8")),blob(a,10,5,2,2,ramp("68acdc","e0f8ff"))))
ic("seal_time",star(ramp("28789c","60d0e8","f0ffff")));ic("seal_water",star(ramp("2848b0","5890f0","e0f0ff")))
FI=ramp("2c5c80","5898b8","a8dce4","f0ffff")
def fish(r):
    def f(a): blob(a,7,8,5.5,3.6,r);[line(a,11,8,14,8+k,r[1],2) for k in(-4,4)];rect(a,4,7,1,1,OUT)
    return f
ic("fish",fish(FI));ic("fish_fried",fish(ramp("6c3414","b06828","e8ac58")))
ic("soup",lambda a:(blob(a,8,9,6.5,5,ramp("5c3418","946034","cc9c60")),blob(a,8,7,5.4,2.4,ramp("a05818","e89838","ffd880"))))
ic("berries",lambda a:([blob(a,x,y,2.8,2.8,ramp("282878","5868d8","c8d8ff")) for x,y in((5,10),(11,10),(8,6))],line(a,8,3,11,1,LF[2],2)))
ic("pearl",lambda a:blob(a,8,8,5.5,5.5,ramp("a898c0","e0d4f0","ffffff")));ic("shell",lambda a:(blob(a,8,8,6.5,6,ramp("b86878","f0a8a0","ffe8d8")),[line(a,8,13,x,3,hexc("c87c80")) for x in(4,8,12)]))
ic("sled",lambda a:(rect(a,2,7,12,2,WD[2]),rect(a,2,7,12,1,WD[3]),line(a,1,12,14,12,hexc("d04048"),2),line(a,14,12,15,8,hexc("d04048"),1),rect(a,4,9,1,3,WD[1]),rect(a,11,9,1,3,WD[1])))
ic("note",lambda a:(rect(a,9,2,2,10,hexc("302848")),rect(a,9,2,5,3,hexc("302848")),blob(a,7.5,12,3.4,2.8,ramp("302848","6858a0"))))
ic("ice_crystal",lambda a:[blob(a,x,y,2.4,h,ramp("4888b8","a8e4f8","ffffff")) for x,y,h in((5,10,4),(11,10,4),(8,7.5,6.5))])
ic("hook",lambda a:([rect(a,2+i,13-i,2,2,ramp("505c74","a8b4c4")[i%2]) for i in range(0,8,1)],line(a,9,6,13,2,hexc("d8e0ec"),2),line(a,13,2,14,7,hexc("d8e0ec"),2),line(a,9,6,8,2,hexc("d8e0ec"),2)))
ic("hammer",lambda a:(line(a,3,14,9,7,WD[2],2),[line(a,6+i,2+i,12+i,8+i,ramp("505c74","8494ac","d0dce8")[2-min(2,abs(i-1))],2) for i in range(3)]))
ic("wind_cloak",lambda a:([rect(a,int(8-(2+y*.42)),2+y,int(2*(2+y*.42)),1,ramp("2c7868","50b098","b0f0d8")[1 if y%4 else 2]) for y in range(12)],rect(a,6,1,4,2,GD[2])))
ic("firerobe",coat(ramp("701c10","c0401c","f88c38"),hexc("ffd860")));ic("skyplate",coat(ramp("50587c","98a4c4","e8f0ff"),hexc("f0c850")))
ic("ring_life",ring(ramp("a83060","f870a0","ffd0e0")));ic("ring_luck",ring(ramp("a07818","f0c838","fffcb0")));ic("ring_mage",ring(ramp("4c28a0","9060f0","dcc0ff")))
ic("star_sword",swd(hexc("e0a0ff"),hexc("ffffff"),hexc("f8d040")));ic("gust",lambda a:[blob(a,8+np.cos(t)*(6.4-t*.75),8+np.sin(t)*(6.4-t*.75),1.5,1.5,ramp("68c8b0","ffffff")) for t in np.linspace(0,7,40)])
ic("seal_fire",star(ramp("a83010","f87030","ffe0a0")));ic("seal_earth",star(ramp("785018","c89840","fff0b0")));ic("seal_wind",star(ramp("289078","60d8b0","e8fff4")))
ic("storm_boots",lambda a:(rect(a,3,2,4,9,hexc("5058a8")),rect(a,3,9,8,4,hexc("5058a8")),rect(a,3,2,1,9,hexc("a8b0f8")),rect(a,3,13,10,1,hexc("f8e060")),line(a,9,3,13,1,hexc("ffffff"),2),line(a,9,6,14,5,hexc("ffffff"),2)))
ic("ember_ore",lambda a:(blob(a,8,9,6,5,RK),line(a,5,7,8,11,LV[3]),line(a,8,11,12,8,LV[4])));ic("spice",lambda a:(blob(a,8,10,5.5,4.5,ramp("8c5c28","c89048","f0c880")),blob(a,8,6,4,2.4,ramp("b83018","f07030")),line(a,4,8,12,8,hexc("5c3418"))))
ic("feather",lambda a:(line(a,3,14,12,3,hexc("f8d858"),3),line(a,4,13,12,3,hexc("fffce0"),1),line(a,7,11,11,9,hexc("d0a030"))));ic("scroll",lambda a:(rect(a,3,3,10,10,hexc("e8d8a8")),rect(a,2,2,12,2,hexc("b84838")),rect(a,2,12,12,2,hexc("b84838")),[line(a,5,y,10,y,WD[1]) for y in(6,8,10)]))
ic("curry",lambda a:(blob(a,8,9,6.5,5,ramp("5c3418","946034","cc9c60")),blob(a,8,7,5.4,2.4,ramp("a02810","e85028","ffa060"))));ic("cloudcake",lambda a:([blob(a,x,y,3.6,3,CL) for x,y in((5,8),(11,8),(8,6))],rect(a,3,10,10,3,ramp("a87038","e0b070")[1])))
ic("tools",lambda a:(line(a,3,13,12,4,hexc("a8b4c4"),2),line(a,3,4,12,13,WD[2],2),blob(a,12,4,2.4,2.4,ramp("707c90","c0ccd8")),rect(a,1,2,5,3,hexc("8494ac"))))
ic("shadow_cloak",lambda a:([rect(a,int(8-(2+y*.42)),2+y,int(2*(2+y*.42)),1,NI[3 if y%4 else 4]) for y in range(12)],rect(a,6,1,4,2,hexc("ff70c0"))))
ic("shadow",lambda a:(blob(a,8,8,6,6,NI),blob(a,8,8,3,3,ramp("b03090","ff90d8"))));ic("nova",lambda a:(star(ramp("f0a030","ffe870","ffffff"))(a),[line(a,8,8,8+np.cos(t)*8,8+np.sin(t)*8,hexc("fff8c0")) for t in(.4,1.97,3.54,5.1)]))
ic("mirror_shield",shd(ramp("6878b8","a8c8f0","ffffff"),hexc("e8b0f8")));ic("moon_blade",swd(hexc("a8b8ff"),hexc("ffffff"),hexc("6070c0")));ic("star_blade",swd(hexc("ffe060"),hexc("ffffff"),hexc("70a8f0")))
ic("moonflower",lambda a:(line(a,8,14,8,8,LF[2],1),[blob(a,8+np.cos(t)*3.4,6+np.sin(t)*3.4,2.2,2.2,ramp("7888e0","c8d4ff","ffffff")) for t in np.linspace(0,6.28,7)[:-1]],blob(a,8,6,1.6,1.6,GD)))
ic("lost_ring",ring(ramp("3878a8","80d0f0","e8ffff")));ic("letter",lambda a:(rect(a,2,4,12,9,hexc("f4ecd8")),line(a,2,4,8,9,hexc("b8a888")),line(a,8,9,13,4,hexc("b8a888")),blob(a,8,9,2,2,ramp("a82028","f05050"))))
ic("seal_shadow",star(ramp("4c2088","a060e0","f0d0ff")))
# --- 0.10.0: übrige Gegenstände
R_=ramp
def bw(c,st="d8d8e0",ar=None):
    def f(a):
        for t in np.linspace(-1.35,1.35,40): blob(a,5+np.cos(t)*7,8+np.sin(t)*7,1.1,1.1,c)
        line(a,6,1,6,14,hexc(st))
        if ar: line(a,3,8,13,8,hexc(ar));rect(a,12,7,2,3,hexc("ffffff"))
    return f
def arr(c,h):
    def f(a):
        for o in(0,4,8): line(a,2+o*.6,13-o*.2,9+o*.5,5-o*.2,WD[2],1);blob(a,10+o*.5,4-o*.2,1.7,1.7,c);rect(a,int(1+o*.6),int(13-o*.2),2,2,hexc(h))
    return f
def amu(c): return lambda a:(line(a,3,1,8,8,GD[1]),line(a,13,1,8,8,GD[2]),blob(a,8,10,4.2,4.2,c),rect(a,6,8,2,2,hexc("ffffff")))
def boot(c,hi,so): return lambda a:(rect(a,3,2,4,9,hexc(c)),rect(a,3,9,8,4,hexc(c)),rect(a,3,2,1,9,hexc(hi)),rect(a,3,13,10,1,hexc(so)))
def cloak(c,g): return lambda a:([rect(a,int(8-(2+y*.42)),2+y,int(2*(2+y*.42)),1,c[1 if y%4 else 2]) for y in range(12)],rect(a,6,1,4,2,hexc(g)))
def bag(c,s="e8d8a8"): return lambda a:(blob(a,8,10,5.6,4.6,c),blob(a,8,5,2.6,1.8,c),line(a,5,6,11,6,hexc(s)))
def gemi(c):
    def f(a):
        for y in range(3,14):
            w=(y+1 if y<6 else 13-y)*.95+.5
            for x in range(int(8-w),int(8+w)): a[y,x]=c[2 if x+y<11 else 1 if x<9 else 0]
    return f
def shardi(c): return lambda a:[blob(a,x,y,2.2,h,c) for x,y,h in((5,10,3.6),(11,11,3),(8,7,6))]
def rock(c,sp=None): return lambda a:(blob(a,8,9.5,6,5,c),[rect(a,x,y,2,2,hexc(sp)) for x,y in((5,8),(9,10),(10,6))] if sp else 0)
def bowl(c,b=("5c3418","946034","cc9c60")): return lambda a:(blob(a,8,9,6.5,5,R_(*b)),blob(a,8,7,5.4,2.4,c))
def orb(c): return lambda a:(blob(a,8,8,6,6,c),rect(a,5,5,2,2,hexc("ffffff")))
def keyi(c,g=None): return lambda a:(key(c)(a),blob(a,5,8,1.8,1.8,R_(*g)) if g else 0)
def page(seal): return lambda a:(rect(a,3,2,10,12,hexc("e8d8a8")),rect(a,3,2,1,12,hexc("c8b080")),[line(a,5,y,11,y,WD[1]) for y in(5,7,9)],blob(a,10,12,2,2,R_(*seal)))
def bread(a): heart(0)(a);m=a[...,3]>0;a[m]=np.clip(a[m].astype(float)*[.85,.6,.5,1]+[10,80,20,0],0,255)
def frag(a): key(GD)(a);a[:,9:]=0
HAUS=(RED,BLU,PUR,ORA,GRN)
RED=R_("801c38","d83850","ff8890");BLU=R_("203890","4078e0","98d0ff");GRN=R_("185030","38985c","98e0a0");PUR=R_("4c2088","a060e0","f0d0ff");YEL=R_("a07818","f0c838","fffcb0");GRY=R_("505c74","8494ac","d0dce8");BRN=R_("5c3418","946034","cc9c60");DRK=R_("1c1230","403060","806ca8");CYA=R_("28789c","60d0e8","f0ffff");ORA=R_("a83010","f87030","ffe0a0");WHT=R_("a898c0","e0d4f0","ffffff");SBL=R_("283070","5468c8","b0c8ff")
for k,f in {
"potion_m":pot(R_("882038","e84448","ffa098"),5.2),"elixir":pot(R_("a07818","f8d848","fffce0"),6),"life_elixir":pot(R_("a02870","f068b0","ffd8f0"),6),"revive":shardi(R_("b02868","ff80b8","fff0f8")),"heart_fruit":lambda a:(blob(a,8,9.5,5.4,5,RED),line(a,8,5,9,1,LF[1],1),blob(a,11,3,2.4,1.4,LF[1:])),
"mana_l":pot(BLU,6),"star_dust":bag(SBL,"ffe070"),"mana_flask":lambda a:(pot(R_("2848b0","5890f0","e0f0ff"),5.6)(a),line(a,3,4,13,4,GD[2],1),blob(a,8,10,2,2,GD)),
"bomb2":lambda a:(blob(a,8,9,6.6,6.4,R_("401018","802830","c85858","ffc0b0")),rect(a,8,1,3,3,SN[3]),rect(a,11,0,3,2,FL[2])),"bomb_remote":lambda a:(rect(a,3,6,10,8,hexc("505c74")),rect(a,3,6,10,2,hexc("8494ac")),blob(a,8,11,2.4,2.2,RED),line(a,12,6,14,1,hexc("c8d8e8"),1)),
"smoke":lambda a:(blob(a,6,10,4.6,4.2,R_("484858","787888","b0b0c0")),blob(a,11,7,3.6,3.2,R_("787888","b0b0c0","e8e8f0")),blob(a,8,4,2.4,2,R_("b0b0c0","ffffff"))),"knife":lambda a:(line(a,6,10,13,3,hexc("c8d8e8"),2),line(a,6,9,12,3,hexc("ffffff"),1),line(a,2,14,6,10,WD[1],2)),
"seed":lambda a:(blob(a,8,10,4,4.6,BRN),line(a,8,6,8,3,LF[1],1),blob(a,5.5,3,2.4,1.4,LF[1:]),blob(a,10.5,3,2.4,1.4,LF[1:])),"fire_powder":bag(ORA),"frost_powder":bag(CYA),"light_orb":orb(YEL),"star_torch":lambda a:(line(a,4,14,9,7,WD[2],2),blob(a,10,5,4,4,YEL),blob(a,10,5,2,2,R_("ffffff","ffffff"))),
"arrow":arr(GRY,"d84850"),"arrow_fire":arr(ORA,"f0c838"),"arrow_frost":arr(CYA,"ffffff"),"broken_blade":lambda a:(line(a,5,10,9,6,hexc("98a4c0"),2),line(a,5,9,8,6,hexc("e0e8f4"),1),line(a,3,7,8,12,WD[2],2),line(a,2,13,4,11,WD[1],2),rect(a,11,3,2,2,hexc("98a4c0")),rect(a,13,1,1,1,hexc("e0e8f4"))),"sun_blade":swd(hexc("ff9830"),hexc("fff8a0"),hexc("c83020")),
"bow":bw(BRN),"bow2":bw(GRY,ar="c8d8e8"),"star_bow":bw(SBL,"fff0a0","ffe070"),"crossbow":lambda a:(line(a,3,13,12,4,WD[2],2),line(a,5,2,14,11,PUR[1],2),line(a,5,2,3,6,PUR[2],1),line(a,14,11,10,13,PUR[2],1),blob(a,11,5,1.8,1.8,PUR)),
"steel_shield":shd(R_("3c5878","7098c0","d0e8fc"),hexc("f4f8ff")),"star_shield":shd(SBL,hexc("ffe070")),"lantern":lambda a:(rect(a,4,4,8,10,GD[0]),rect(a,5,6,6,6,hexc("ffd860")),rect(a,7,7,2,4,hexc("fffce0")),rect(a,3,13,10,2,GD[1]),line(a,5,3,8,1,GD[2]),line(a,11,3,8,1,GD[2])),"focus":lambda a:(line(a,3,14,9,8,WD[2],2),blob(a,11,5,3.8,3.8,CYA),blob(a,11,5,1.6,1.6,R_("ffffff","ffffff"))),
"rod":lambda a:(line(a,2,14,12,2,WD[2],1),line(a,12,2,13,10,hexc("e8e8f0"),1),rect(a,12,10,2,3,hexc("d84850"))),"gold_rod":lambda a:(line(a,2,14,12,2,GD[2],2),line(a,12,2,13,10,hexc("ffffff"),1),rect(a,12,10,2,3,hexc("58a8f0"))),
"ray":lambda a:(line(a,1,14,14,1,hexc("ffe070"),4),line(a,1,14,14,1,hexc("ffffff"),2)),"earth":lambda a:(blob(a,8,11,7,3.4,BRN),line(a,3,11,6,9,OUT,1),line(a,6,9,9,12,OUT,1),line(a,9,12,13,9,OUT,1),blob(a,5,5,2,2.4,RK),blob(a,11,4,2.4,2.6,RK)),
"clothes":coat(R_("1c3c74","2c68ac","5ca4dc"),hexc("d03444")),"ranger":coat(R_("1c4028","347848","78b868"),hexc("d8b060")),"star_armor":coat(SBL,hexc("ffe070")),"shadow_armor":coat(DRK,hexc("ff70c0")),"star_robe":coat(WHT,hexc("ffd860")),
"boots":boot("804c30","b87848","3c1c10"),"frost_boots":boot("5090c0","c0ecfc","ffffff"),"light_cloak":cloak(R_("c09028","f0d868","fffce0"),"ffffff"),
"ring_treasure":ring(R_("986018","f0a030","ffe8a0")),"ring_shadow":ring(DRK),"ring_time":ring(CYA),"amu_life":amu(RED),"amu_guard":amu(GRY),"amu_wise":amu(PUR),"amu_soul":amu(R_("60c0a0","b0ffe0","ffffff")),
"whet1":lambda a:(rect(a,2,9,12,4,hexc("8494ac")),rect(a,2,9,12,1,hexc("d0dce8")),line(a,4,7,12,2,hexc("ffffff"),1)),"whet2":lambda a:(rect(a,2,9,12,4,GD[1]),rect(a,2,9,12,1,GD[3]),line(a,4,7,12,2,hexc("ffffff"),1),line(a,7,8,14,4,hexc("ffe070"),1)),"hilt":lambda a:(line(a,4,13,9,8,WD[2],3),line(a,6,5,12,11,GD[1],2),blob(a,3,14,1.6,1.6,GD)),"long":lambda a:(line(a,2,14,14,2,hexc("a0d0ff"),3),line(a,2,14,14,2,hexc("ffffff"),1)),
"string":lambda a:[blob(a,8+np.cos(t)*4.6,8+np.sin(t)*4.6,1.2,1.2,R_("b8a888","f4ecd8")) for t in np.linspace(0,7,40)],"quiver":lambda a:(rect(a,5,5,6,10,BRN[1]),rect(a,5,5,2,10,BRN[2]),[line(a,x,6,x,1,WD[3],1) for x in(6,8,10)],[rect(a,x-1,0,2,2,hexc("d84850")) for x in(6,8,10)]),"bombbag":lambda a:(bag(BRN)(a),blob(a,8,10.5,2.6,2.6,R_("181828","303850","586890"))),"powder":bag(GRY,"f87030"),"rim":lambda a:[blob(a,8+np.cos(t)*5.6,8+np.sin(t)*5.8,1.6,1.6,GRY) for t in np.linspace(0,6.3,30)],
"steel":lambda a:[rect(a,2+i//2,12-i,12-i,1,hexc(("3c5878","7098c0","b0d0ec","ffffff")[min(3,i//2+(i==5))])) for i in range(6)],"star_ore":rock(DRK,"ffe070"),"magic_crystal":shardi(PUR),"elem_crystal":lambda a:(blob(a,4.5,10,2.2,4,ORA),blob(a,11.5,10,2.2,4,CYA),blob(a,8,7,2.2,6,YEL)),"ess_light":orb(R_("e0b030","fff4a0","ffffff")),"ess_shadow":orb(DRK),"ess_time":orb(CYA),
"flint":rock(R_("302c38","585468","9490a8")),"old_wood":lambda a:(line(a,2,12,13,5,WD[1],4),line(a,2,11,13,4,WD[2],2),blob(a,13,5,2,2.4,R_("cc9c60","f0d0a0"))),"tooth":lambda a:[rect(a,int(5+y*.3),3+y,max(1,int(6-y*.5)),1,hexc("f4ecd8" if y%4 else "d0c4a0")) for y in range(11)],"hide":lambda a:(blob(a,8,8,5.6,5.4,BRN),[blob(a,x,y,2.2,2.2,BRN) for x,y in((3,3),(13,3),(3,13),(13,13))]),"shadow_dust":bag(DRK,"ff70c0"),
"herb":lambda a:(line(a,8,14,8,5,LF[1],1),[blob(a,x,y,2.6,1.7,LF[1:]) for x,y in((5,10),(11,9),(5.5,6),(10.5,5),(8,3))]),"gem":gemi(R_("a01850","f04888","ffd0e8")),
"tea":bowl(R_("487028","88b848","d0f088"),("a8b0c8","dce4f4","ffffff")),"heart_bread":bread,"star_meal":lambda a:(blob(a,8,12,7,3.4,WHT),star(YEL)(a)),"frost_berries":lambda a:([blob(a,x,y,2.8,2.8,CYA) for x,y in((5,10),(11,10),(8,6))],line(a,8,3,11,1,LF[2],2)),
"vault_key":keyi(YEL,("801c38","ff8890")),"village_key":keyi(BRN),"key_frag":frag,"ruin_key":keyi(R_("785018","c89840","fff0b0"),("185060","60ccc0")),"old_seal":lambda a:(blob(a,8,8,6.4,6.4,BRN),blob(a,8,8,4,4,R_("701c10","c0401c","f88c38"))),"star_seal":lambda a:(blob(a,8,8,7.4,7.4,GD),star(CYA)(a)),
"crystal_shard":shardi(R_("188878","50e0c0","e0fff4")),"old_coin":lambda a:(blob(a,8,8,6,6,BRN),rect(a,6,6,4,4,OUT),rect(a,7,7,2,2,BRN[2])),"lost_page":page(("3858b8","c0f0ff")),"rare_flower":lambda a:(line(a,8,14,8,8,LF[2],1),[blob(a,8+np.cos(t)*3.6,6+np.sin(t)*3.6,2.4,2.4,R_("c04018","ff8838","ffe0a0")) for t in np.linspace(0,6.28,6)[:-1]],blob(a,8,6,1.6,1.6,GD)),
"fossil":lambda a:(blob(a,8,8,6.4,6,SD),[blob(a,8+np.cos(t)*(5-t*.6),8+np.sin(t)*(5-t*.6),.9,.9,BRN) for t in np.linspace(0,8,50)]),"artifact":lambda a:(rect(a,4,12,8,2,GD[1]),rect(a,5,3,6,9,GD[2]),rect(a,5,3,2,9,GD[3]),blob(a,8,7,2,2.4,CYA)),
"old_map":lambda a:(rect(a,2,3,12,10,hexc("dcc890")),rect(a,2,3,12,1,hexc("f4e8c0")),line(a,3,10,7,7,hexc("5080a8"),1),line(a,7,7,9,9,hexc("5080a8"),1),line(a,10,5,12,7,hexc("c02838"),1),line(a,12,5,10,7,hexc("c02838"),1),line(a,6,3,6,12,hexc("b8a068"),1)),
"broken_amulet":lambda a:(line(a,3,1,6,6,BRN[1]),line(a,13,3,10,7,BRN[1]),blob(a,8,10,4.4,4.4,GRN),line(a,8,6,9,10,OUT),line(a,9,10,7,14,OUT)),
"heirloom":lambda a:(rect(a,2,7,12,7,BRN[1]),rect(a,2,7,12,1,BRN[2]),rect(a,2,3,12,4,BRN[0]),blob(a,8,5,2,2.4,WHT),rect(a,4,9,8,3,GD[2]),rect(a,14,9,2,1,GD[1])),
"medallion":lambda a:(line(a,4,1,8,7,GD[2]),line(a,12,1,8,7,GD[1]),blob(a,8,10,4.6,4.6,GD),blob(a,8,10,2,2,RED)),
"reply":page(("203890","98d0ff")),"sealed_box":lambda a:(rect(a,2,5,12,9,DRK[1]),rect(a,2,5,12,1,DRK[2]),rect(a,7,4,2,11,GD[1]),rect(a,2,9,12,1,GD[1]),blob(a,8,9.5,2,2,R_("801c38","ff70a0"))),"star_fragment":star(CYA),
}.items(): ic(k,f)
RED,BLU,PUR,ORA,GRN=HAUS
ORDER=["sword","iron_sword","shield","iron_shield","lightbow","bomb","potion_s","potion_l","mana_s","slime","iron","heart_piece","star_shard","seal_light","key","big_key","dmap","compass","amulet","spin_scroll","coin","heart","steel_sword","leather","frostcoat","ring_str","ring_def","ring_spd","fire","frost","chrono","tide_boots","seal_time","seal_water","fish","fish_fried","soup","berries","pearl","shell","sled","note","ice_crystal","hook","hammer","wind_cloak","firerobe","skyplate","ring_life","ring_luck","ring_mage","star_sword","gust","seal_fire","seal_earth","seal_wind","storm_boots","ember_ore","spice","feather","scroll","curry","cloudcake","tools","shadow_cloak","shadow","nova","mirror_shield","moon_blade","star_blade","moonflower","lost_ring","letter","seal_shadow"]
ORDER+=[k for k in IC if k not in ORDER]
save(np.concatenate([IC[k] for k in ORDER],1),S+"icons.png")
import json;json.dump({k:i for i,k in enumerate(ORDER)},open("data/icons.json","w"))
# ---------- Effekte / Kampf ----------
def blade(c):  # zeigt nach rechts, Griff links
    a=new(22,7);rect(a,5,2,14,3,c[1]);rect(a,5,2,14,1,c[2]);rect(a,5,4,13,1,c[0]);rect(a,19,3,2,1,c[2]);rect(a,4,0,2,7,GD[1]);rect(a,1,2,3,3,WD[1]);return outline(a)
def blade2(c,g,L):
    a=new(26,7);rect(a,5,2,L-7,3,c[1]);rect(a,5,2,L-7,1,c[2]);rect(a,5,4,L-8,1,c[0]);rect(a,L-3,3,2,1,c[2]);rect(a,4,0,2,7,g[1]);a[0,4]=g[2];rect(a,1,2,3,3,WD[1]);return outline(a)
save(np.concatenate([blade2(WD[1:],WD,20),blade2(ramp("707480","a8b0bc","e8ecf0"),GD,22),blade2(ramp("3c78b0","84c4ec","f4feff"),ramp("384878","5878b8","a8c8f8"),24),blade2(ramp("a050d0","f0c0ff","ffffff"),ramp("a87010","ffd850","fffcd0"),25),blade2(ramp("6878c0","c0d0ff","ffffff"),ramp("404880","8c98e0","e0e8ff"),24),blade2(ramp("e0a020","fff080","ffffff"),ramp("5070d0","a0d0ff","ffffff"),26),blade2(ramp("5c6480","98a4c0","dce4f4"),ramp("5c3418","946034","cc9c60"),15),blade2(ramp("f07818","ffd048","fffce0"),ramp("a02818","f06030","ffc890"),26)],0),S+"blade.png")
def heartui(n):
    a=new(9,8);R=[".hh.hh.","hhhhhhh","hhhhhhh",".hhhhh.","..hhh..","...h..."]
    for y,r in enumerate(R):
        for x,c in enumerate(r):
            if c=='h': a[y+1,x+1]=(HT[1] if (x<4 and n>0) or n>1 else hexc("40304c"))
    if n: a[2,2]=HT[3]
    return outline(a)
save(sheet([heartui(i) for i in(0,1,2)]),S+"hearts.png")
def boom(i):
    a=new(48,48);R=np.random.default_rng(i);r=[10,18,22,21][i]
    for _ in range(14):
        t=R.random()*6.28;d=R.random()*r*.7;q=r*[.5,.42,.32,.2][i];blob(a,24+np.cos(t)*d,24+np.sin(t)*d,q,q,(FL if i<2 else ramp("484058","787088","b0a8b8")),.2,R)
    return a
save(sheet([boom(i) for i in range(4)]),S+"boom.png")
def poof(i):
    a=new(24,24)
    for k in range(6):
        t=k*1.05+i*.2;d=3+i*2.4;q=4.5-i*1.05
        if q>.4: blob(a,12+np.cos(t)*d,12+np.sin(t)*d,q,q,ramp("8878a8","c8bce0","ffffff"))
    return a
save(sheet([poof(i) for i in range(4)]),S+"poof.png")
def spark(i):
    a=new(16,16);r=[3,6,7][i]
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)): line(a,8+dx*(i*2),8+dy*(i*2),8+dx*r,8+dy*r,hexc("ffffff"),2 if i<2 else 1)
    for dx,dy in((1,1),(-1,1),(1,-1),(-1,-1)): line(a,8+dx*i,8+dy*i,8+dx*r*.6,8+dy*r*.6,hexc("ffe880"))
    return a
save(sheet([spark(i) for i in range(3)]),S+"spark.png")
def proj():
    f=[]
    a=new(16,16);line(a,2,8,13,8,WD[2],1);rect(a,12,7,3,3,SN[4]);rect(a,1,7,3,1,hexc("d84850"));rect(a,1,9,3,1,hexc("d84850"));f.append(outline(a))
    a=new(16,16);line(a,1,8,13,8,hexc("88d8ff"),3);line(a,3,8,15,8,hexc("ffffff"),1);f.append(a)
    a=new(16,16);blob(a,8,8,5,5,ramp("50208c","a050e0","f0b0ff","ffffff"));f.append(a)
    a=new(16,16);blob(a,8,8,4,4,ramp("4c2818","905028","d8a048"));rect(a,7,2,2,2,LF[3]);f.append(outline(a))
    return f
save(sheet(proj()),S+"proj.png")
def thorn(i):
    a=new(24,32);h=[0,16,28][i]
    if i==0:
        blob(a,12,27,9,4,ramp("3c2830","5c4038"));blob(a,12,27,5,2,ramp("180c18","241820"));return a
    for sx,k in((-5,.65),(5,.7),(0,1)):
        for y in range(int(h*k)):
            w=max(.6,3.6*(1-y/(h*k)));rect(a,int(12+sx-w),29-y,max(1,int(2*w)),1,BK[2]);a[29-y,int(12+sx-w)]=BK[4]
    return outline(a)
save(sheet([thorn(i) for i in range(3)]),S+"thorn.png")
# ---------- Kapitel 2 und 3: Gegner ----------
IC_=ramp("28507c","4888b8","84c4e4","c8f0fc","ffffff");BR=ramp("482c14","805420","b88430","e8c060","fff4b0");DS=ramp("1c4858","2c7888","4cb0b0","94e0cc")
save(sheet([slime(14,11,0,IC_),slime(16,9,0,IC_),slime(11,14,0,IC_)]),S+"iceslime.png")
WO.update(a=hexc("5c7c9c"),b=hexc("9cbcd4"),c=hexc("dceef8"),d=hexc("ffffff"),r=hexc("3060ff"))
save(sheet([outline(np.pad(asc(W0+l,WO,26),((2,1),(1,1),(0,0)))) for l in WL]),S+"snowwolf.png")
def gear(f):
    a=new(24,24)
    for i in range(8):
        t=i*np.pi/4+f*np.pi/12;blob(a,12+np.cos(t)*8.6,12+np.sin(t)*8.6,2.6,2.6,BR)
    blob(a,12,12,8.4,8.4,BR);blob(a,12,12,5,5,ramp("482c14","6c4418"));blob(a,12,12,2.6,2.6,BR)
    for i in range(4): t=i*np.pi/2+f*np.pi/12;line(a,12,12,12+np.cos(t)*6,12+np.sin(t)*6,BR[2],2)
    return outline(a)
save(sheet([gear(i) for i in range(3)]),S+"gear.png")
def golem(m):
    a=new(34,34);y=2 if m==2 else 0;s=[1,-1,0][m]
    for x,o in((11,max(0,s)),(23,max(0,-s))): blob(a,x,30-o,5,4,IC_)
    blob(a,17,19+y,10,9,IC_);blob(a,17,9+y,7,6.5,IC_);ay=8 if m==2 else 23
    blob(a,5,ay+s,4.5,6,IC_);blob(a,29,ay-s,4.5,6,IC_)
    rect(a,13,8+y,3,2,hexc("183058"));rect(a,19,8+y,3,2,hexc("183058"));rect(a,14,8+y,1,1,hexc("ff6060"));rect(a,20,8+y,1,1,hexc("ff6060"))
    line(a,12,17+y,17,22+y,IC_[1]);line(a,17,22+y,16,26+y,IC_[1]);line(a,22,14+y,20,18+y,IC_[4]);return outline(a)
save(sheet([golem(i) for i in range(3)]),S+"golem.png")
def warden(m):
    a=new(44,44)
    if m>=2:
        for i in range(12): t=i*np.pi/6+(m-2)*.26;blob(a,22+np.cos(t)*17,26+np.sin(t)*11,3,3,BR)
        blob(a,22,26,16,11,BR);blob(a,22,24,8,6,ramp("28586c","409cb0","b0f4f8"));return outline(a)
    for x in(15,29): blob(a,x,39,5,4,BR)
    blob(a,22,26,13,12,BR);blob(a,22,26,8.5,8,ramp("d8ccb0","f8f0dc","ffffff"))
    for i in range(12): t=i*np.pi/6;a[int(26+np.sin(t)*6.5),int(22+np.cos(t)*7)]=hexc("382010")
    line(a,22,26,22,21,hexc("382010"));line(a,22,26,26,27,hexc("c03030"))
    blob(a,22,9,8,7,BR);rect(a,15,8,14,4,hexc("201408"));c=hexc("ff6040") if m else hexc("60f0ff");rect(a,17,9,3,2,c);rect(a,24,9,3,2,c)
    ay=12 if m else 26
    for x in(5,39): blob(a,x,ay,4.5,6,BR);blob(a,x,ay+(-6 if m else 6),4,4,ramp("505c74","8494ac","d0dce8"))
    rect(a,20,0,4,3,BR[3]);return outline(a)
save(sheet([warden(i) for i in range(4)]),S+"warden.png")
CR=ramp("701c28","b03838","e86850","ffa888","ffe4d0")
def crab(m,k=1,R=CR):
    a=new(int(28*k),int(20*k));f=lambda *v:[q*k for q in v]
    for i in range(3):
        for sx in(-1,1): line(a,(14+sx*6)*k,(12+i)*k,(14+sx*(10+i%2+(m==1)))*k,(17-(i+m)%2)*k,R[1],max(1,int(k)))
    blob(a,14*k,11*k,8*k,5.6*k,R);u=-5 if m==2 else 0
    for sx in(-1,1): blob(a,(14+sx*10)*k,(8+u*.5)*k,3.2*k,3.6*k,R);blob(a,(14+sx*10.5)*k,(5.6+u*.5)*k,1.2*k,1.6*k,R[2:]);line(a,(14+sx*3)*k,6*k,(14+sx*3)*k,3*k,R[1],max(1,int(k)));blob(a,(14+sx*3)*k,2.6*k,1.5*k,1.5*k,ramp("181020","f8f8ff"))
    return outline(a)
save(sheet([crab(i) for i in range(3)]),S+"crab.png");save(sheet([crab(i,2.1,ramp("283c5c","40648c","6c9cb8","b0dce0","f0fcf4")) for i in range(3)]),S+"crabking.png")
def jelly(m):
    a=new(20,24);J=ramp("6c3c9c","a468d0","dca0f4","ffe4ff") if m<2 else ramp("a08020","e8d040","fff890","ffffff")
    for i in range(5):
        for y in range(9): a[12+y,int(4+i*3+np.sin(y*.8+i+m*2)*1.4)]=J[1 if y<5 else 0]
    blob(a,10,8,8,7,J);a[13:15,2:18][a[13:15,2:18,3]>0]=J[0]
    for x in(7,12): rect(a,x,8,1,3,hexc("281040"))
    return outline(a)
save(sheet([jelly(i) for i in range(3)]),S+"jelly.png")
def naga(m):
    a=new(22,26);blob(a,11,24,9,2.5,ramp("68acdc","c8ecf8"))
    for i in range(9): blob(a,11+np.sin(i*.6+m)*2,23-i*1.5,5-i*.12,3.4,DS)
    blob(a,11,8,6.5,5.6,DS)
    for sx in(-1,1): line(a,11+sx*5,6,11+sx*9,2,DS[2],2);rect(a,11+sx*3-(sx>0),6,2,2,hexc("ffe060"));rect(a,11+sx*3,6,1,2,hexc("201020"))
    if m==2: blob(a,11,11,2.6,2.2,ramp("601828","a03040"))
    line(a,9,16,13,16,DS[3]);line(a,9,20,13,20,DS[3]);return outline(a)
save(sheet([naga(i) for i in range(3)]),S+"naga.png")
# ---------- Aion ----------
def aion(m):
    a=new(76,78);cx=38
    for sx in(-1,1): # Flügel aus Zeigern und Zahnkränzen
        for i,(dx,dy) in enumerate(((33,12),(35,26),(30,42))): line(a,cx+sx*13,34,cx+sx*dx,dy,BR[1],5);line(a,cx+sx*13,33,cx+sx*dx,dy-1,BR[3],2);blob(a,cx+sx*dx,dy,3,3,BR)
    for y in range(44,76): # Robe
        w=9+(y-44)*.34;q=np.sin(y*.5)*1.2
        for x in range(int(cx-w+q),int(cx+w+q)): a[y,x]=ramp("1c2450","2c3c7c","4c64ac","8ca4dc")[int(np.clip(3-(x-cx+w)/(2*w)*3+(((x+y)%5)==0)*.7,0,3))]
        if y>70 and (y-70)*2>0: a[y,::3]=0
    for i in range(12): t=i*np.pi/6;blob(a,cx+np.cos(t)*17,32+np.sin(t)*17,3.2,3.2,BR)
    blob(a,cx,32,17,17,BR);blob(a,cx,32,13,13,ramp("b8ac90","ece4cc","ffffff") if m!=3 else ramp("482c14","805420","a07030"))
    for i in range(12):
        t=i*np.pi/6;r=11;blob(a,cx+np.cos(t)*r,32+np.sin(t)*r,1.2,1.2,ramp("40280c","805420"))
    if m==3: line(a,29,24,40,34,OUT,2);line(a,40,34,36,44,OUT,2);blob(a,cx,32,5,5,ramp("2858a8","60b0f0","e0ffff"))
    else:
        line(a,cx,32,cx+(-5 if m else 5),24,hexc("302010"),2);line(a,cx,32,cx,41,hexc("302010"),2);blob(a,cx,32,3.6,3.6,ramp("2858a8","60b0f0","e0ffff"))
    for sx in(-1,0,1): line(a,cx+sx*7,16,cx+sx*11,5+abs(sx)*3,BR[2],3);blob(a,cx+sx*11,5+abs(sx)*3,2.4,2.4,ramp("2858a8","60b0f0","e0ffff"))
    a=outline(a)
    if m==2:
        for x,y,h in((14,60,22),(22,68,30),(38,74,26),(54,68,30),(62,60,22),(30,24,18),(48,24,18)):
            for j in range(h):
                w=max(0,int(4*(1-j/h)+.5));q=a[y-j,x-w:x+w+1];q[:]=IC_[3];q[:max(1,w//2)]=IC_[4];q[-max(1,w//2):]=IC_[1]
    return a
save(sheet([aion(i) for i in range(4)]),S+"aion.png")
def neryx(m):
    a=new(60,68);NX=ramp("14304c","20586c","349088","70d0a8","d0fcd8")
    blob(a,30,63,24,5,ramp("3c80c0","68acdc","c8ecf8"))
    for i in range(20): blob(a,30+np.sin(i*.28+(m%2)*.4)*6,60-i*1.5,13-i*.22,7,NX)
    for i in range(6): y=58-i*5;x=30+np.sin((60-y)/1.5*.28+(m%2)*.4)*6;blob(a,x,y,6,2.2,ramp("a8a070","e0d8a0","fffcd8"))
    hx=30+np.sin(20*.28+(m%2)*.4)*6
    for sx in(-1,1): # Flossenkragen
        for j,(dx,dy) in enumerate(((24,4),(27,14),(24,25))): 
            for t in np.linspace(0,1,14): blob(a,hx+sx*(8+(dx-8)*t),24+(dy-24)*t,3.2*(1-t*.6),3.2*(1-t*.6),ramp("803050","c85070","f898a0"))
    blob(a,hx,23,14,12,NX);blob(a,hx,30,10,6,NX)
    for sx in(-1,1): blob(a,hx+sx*7,19,3.8,3.8,ramp("b88010","f8d840","fffcc0"));rect(a,int(hx+sx*7)-(sx<0),17,2,5,hexc("180c20"));line(a,hx+sx*3,14,hx+sx*11,16,NX[0],2)
    if m==2:
        blob(a,hx,32,7,6,ramp("401020","802038","b04050"))
        for x in range(-6,7,3): rect(a,int(hx+x),27,2,3,hexc("fffce8"))
    else: line(a,hx-7,32,hx+7,32,NX[0],1);[rect(a,int(hx+x),32,1,2,hexc("fffce8")) for x in(-5,-2,2,5)]
    for i in range(4): blob(a,hx,12-i*2.6,3.4-i*.6,3,NX)
    if m==3:
        z=a[...,3]>0;a[z,:3]=(a[z,:3]*.45+np.array([150,205,240])*.55).astype(np.uint8)
    return outline(a)
save(sheet([neryx(i) for i in range(4)]),S+"neryx.png")
# ---------- Objekte ----------
def iceb():
    a=new(18,22);rect(a,1,3,16,18,IC_[1]);rect(a,1,3,16,12,IC_[2]);rect(a,1,3,16,1,IC_[4]);rect(a,1,3,1,17,IC_[3]);line(a,4,12,10,5,IC_[4]);line(a,6,13,13,5,IC_[3]);line(a,4,19,8,16,IC_[2]);return outline(a)
save(iceb(),S+"iceblock.png")
a=new(18,20);rect(a,7,11,4,7,SN[1]);rect(a,4,17,10,2,SN[1]);rect(a,2,7,14,5,SN[2]);rect(a,2,7,14,1,SN[4]);rect(a,4,8,10,2,hexc("2c1c1c"));save(outline(a),S+"brazier.png")
def fs(f):
    a=new(18,14);
    for r in(3+f*2,): 
        for t in np.linspace(0,6.28,50): a[int(7+np.sin(t)*r*.6),int(9+np.cos(t)*(r+2))]=hexc("d8f4ff")
    blob(a,9+f,7,3.4,1.6,ramp("184070","285c94"));return a
save(sheet([fs(0),fs(1)]),S+"fishspot.png")
a=new(20,20)
for y in(5,10,15): blob(a,10,y,9,3,WD);blob(a,2.5,y,2,2.6,ramp("ac7438","e0b070"))
save(outline(a),S+"barrier.png")
def drift(): 
    a=new(20,18);[blob(a,x,y,r,r*.8,ramp("88a8cc","b8d4ec","e4f4ff","ffffff")) for x,y,r in((6,12,5.5),(14,12,5.5),(10,8,6))];return outline(a)
save(drift(),S+"drift.png")
def ices(i):
    if i==0: a=new(24,32);blob(a,12,27,9,4,ramp("4888b8","84c4e4"));return a
    a=new(24,32);h=[0,16,28][i]
    for sx,k in((-5,.65),(5,.7),(0,1)):
        for y in range(int(h*k)): w=max(.6,3.8*(1-y/(h*k)));rect(a,int(12+sx-w),29-y,max(1,int(2*w)),1,IC_[2]);a[29-y,int(12+sx-w)]=IC_[4]
    return outline(a)
save(sheet([ices(i) for i in range(3)]),S+"icespike.png")
def gey(i):
    a=new(24,32);W3=ramp("2860a4","3c80c0","68acdc","c8ecf8","ffffff");blob(a,12,27,9,4,W3[1:3])
    if i:
        h=[0,14,26][i]
        for y in range(h): w=3.5+np.sin(y*.9)*1+(y>h-5)*2;rect(a,int(12-w),28-y,int(2*w),1,W3[2]);a[28-y,int(12-w):int(12-w)+2]=W3[4]
        for x in(5,19,8,17): blob(a,x,28-h+(x%4),1.6,1.6,W3[3:])
    return a
save(sheet([gey(i) for i in range(3)]),S+"geyser.png")
a=new(16,16);a[:]=IC_[2];rect(a,0,0,16,1,IC_[4]);rect(a,0,15,16,1,IC_[1]);line(a,2,11,8,3,IC_[4]);line(a,9,13,13,7,IC_[3]);line(a,3,4,5,2,IC_[4]);save(a,S+"ice.png")
P0=sheet(proj());f=[P0]
a=new(16,16);blob(a,8,8,6,6,FL);blob(a,8,8,3,3,ramp("ffd850","fffcd0"));f.append(a)
a=new(16,16);line(a,1,8,14,8,IC_[2],5);line(a,3,8,15,8,IC_[4],2);f.append(a)
a=new(16,16);blob(a,8,8,6.5,6.5,ramp("184888","3088d0","80d8f8","ffffff"));line(a,8,8,8,4,hexc("ffffff"));line(a,8,8,11,9,hexc("ffffff"));f.append(outline(a))
a=new(16,16);blob(a,8,8,4,4,ramp("2060b0","50a0e0","c0f0ff","ffffff"));f.append(outline(a))
a=new(16,16);blob(a,8,8,4.2,4.2,ramp("88a8cc","c4dcf0","f0f8ff","ffffff"));f.append(outline(a));f=[outline(new(16,16)) if x is None else x for x in f]
save(np.concatenate(f,1),S+"proj.png")
# Schneebäume und -dächer
SNW=ramp("88a8cc","b8d4ec","e4f4ff","ffffff")
def rand(a,c,c2=None,bis=None): # klare Kontur, damit sich Schnee vom verschneiten Boden abhebt
    m=np.pad(a[...,3]>0,1);n=~(m[:-2,1:-1]&m[2:,1:-1]&m[1:-1,:-2]&m[1:-1,2:])&(a[...,3]>0)
    m2=np.pad((a[...,3]>0)&~n,1);n2=~(m2[:-2,1:-1]&m2[2:,1:-1]&m2[1:-1,:-2]&m2[1:-1,2:])&(a[...,3]>0)&~n
    if bis: n[bis:]=False;n2[bis:]=False
    if c2: hell=a[...,:3].astype(int).sum(-1)>560;a[n2&hell]=c2
    a[n]=c
def snowy(n,out,thr=.6):
    a=np.array(Image.open(S+n+".png"));H,W=a.shape[:2];R=np.random.default_rng(3)
    for x in range(W):
        ys=np.where(a[:,x,3]>0)[0]
        if len(ys)==0: continue
        run=0
        for y in range(H-14 if "tree" in n else 40):
            if a[y,x,3] and a[y,x,:3].sum()>90:
                l=a[y,x,:3].sum()/765
                if l>thr*.55 and R.random()<(.92 if y<H*.45 else .5) or (y>0 and not a[y-1,x,3]): a[y,x]=SNW[int(np.clip(l*5.2,0,3))]
    rand(a,hexc("2c4468"),hexc("9cbcdc"));save(a,S+out+".png")
snowy("tree3","snowtree0",.35);snowy("tree2","snowtree1",.5)
RSN=ramp("7898c4","a4c0e2","c8dcf2","eef6ff")
for i in range(5): 
    a=np.array(Image.open(S+f"house{i}.png"));R=np.random.default_rng(i)
    for y in range(1,42):
        for x in range(a.shape[1]):
            if a[y,x,3] and a[y,x,:3].sum()>60 and not(58<x<72 and y<15):
                e=26+4*np.sin(x*.35+i)+3*np.sin(x*.9)
                if y<e: a[y,x]=RSN[int(np.clip(3.2-(x/88)*1.7-(y%5==4)*1.0-(y>e-4)*.8+R.random()*.4,0,3))]
                elif y<e+1.5: a[y,x]=RSN[0]
    rand(a,hexc("2c3c68"),hexc("8cacd4"),44);save(a,S+f"snow{i}.png")
# ---------- Kapitel 4 bis 6: Gegner ----------
save(sheet([slime(14,11,0,LV),slime(16,9,0,LV),slime(11,14,0,LV)]),S+"emberslime.png")
save(sheet([slime(14,11,0,CL),slime(16,9,0,CL),slime(11,14,0,CL)]),S+"cloudslime.png")
BA.update(a=hexc("701810"),b=hexc("c04018"),c=hexc("f8a030"),r=hexc("ffff90"))
save(sheet([outline(np.pad(asc(b,BA,16),((1,1),(1,1),(0,0)))) for b in(B1,B2)]),S+"firebat.png")
def lavagolem(m):
    global IC_
    o=IC_;IC_=RK;a=golem(m);IC_=o
    y=2 if m==2 else 0
    for p in((12,17,17,22),(17,22,16,26),(22,14,20,18),(14,8,15,8),(20,8,21,8),(10,24,13,27),(23,23,25,20)): line(a,p[0],p[1]+y,p[2],p[3]+y,LV[3],1)
    return a
save(sheet([lavagolem(i) for i in range(3)]),S+"lavagolem.png")
def salam(m):
    global DS
    o=DS;DS=LV[:4];a=naga(m);DS=o;blob(a,11,24.5,9,2.2,ramp("f06018","ffb030"));return a
save(sheet([salam(i) for i in range(3)]),S+"salamander.png")
def scorp(m,k=1,R=None):
    R=R or BN2;W_,H_=int(30*k),int(28*k);a=new(W_,H_)
    for i in range(3):
        for sx in(-1,1): line(a,(14+sx*4)*k,(19+i*1.5)*k,(14+sx*(10+(i+m)%2))*k,(21+i*2)*k,R[0],max(1,int(k*1.2)))
    for i,(x,y,r) in enumerate(((9,18,4),(6,14,3.4),(5,10,3),(7,6 if m!=2 else 5,2.7),(11 if m!=2 else 16,4 if m!=2 else 7,2.4))): blob(a,x*k,y*k,r*k,r*k,R)
    tx,ty=((14,5) if m!=2 else (20,9));blob(a,tx*k,ty*k,2*k,2*k,ramp("901830","e03850","ffa0a0"))
    blob(a,15*k,19*k,7*k,5*k,R);blob(a,21*k,18*k,4*k,3.6*k,R)
    for dy in(-1,1): blob(a,26*k,(18+dy*4)*k,2.8*k,2.2*k,R)
    rect(a,int(22*k),int(16*k),max(1,int(k)),max(1,int(k*1.4)),hexc("ff5040"));return outline(a)
save(sheet([scorp(i) for i in range(3)]),S+"scorpion.png");save(sheet([scorp(i,2.0,ramp("30141c","682c38","a85050","e09078","ffd8b0")) for i in range(3)]),S+"scorpking.png")
def scarab(m):
    a=new(18,16)
    for i in range(3):
        for sx in(-1,1): line(a,9+sx*4,7+i*2.5,9+sx*(7+(i+m)%2),6+i*4,hexc("182c38"))
    blob(a,9,9,6,5.6,TQ);line(a,9,5,9,14,TQ[0]);blob(a,9,4,3.4,2.4,ramp("284050","486c7c"));rect(a,7,3,1,1,hexc("ffe060"));rect(a,10,3,1,1,hexc("ffe060"));return outline(a)
save(sheet([scarab(i) for i in range(3)]),S+"scarab.png")
def worm(m):
    a=new(26,34);h=[20,22,26][m]
    blob(a,13,31,11,3,SD[1:4])
    for i in range(h): blob(a,13+np.sin(i*.35+m)*2,31-i,7-i*.05,3.6,SD if (i//4)%2 else SD[1:])
    y=31-h;blob(a,13,y,7.6,5,SD);blob(a,13,y-1,5 if m<2 else 6,3 if m<2 else 4,ramp("501018","902030"))
    for t in np.linspace(0,6.28,9)[:-1]: rect(a,int(13+np.cos(t)*(4.6 if m<2 else 5.6)),int(y-1+np.sin(t)*(2.6 if m<2 else 3.6)),1,2,hexc("fffce8"))
    return outline(a)
save(sheet([worm(i) for i in range(3)]),S+"worm.png")
def harpy(m,k=1,A=None,B_=None):
    A=A or ramp("2c5c78","4c94b0","90d4dc","e0fffc");B_=B_ or ramp("8c5c40","c89068","f4c8a0");W_,H_=int(38*k),int(28*k);a=new(W_,H_);cx=19*k
    wy=[-1,1,0][m]
    for sx in(-1,1):
        for i in range(6):
            t=i/5;x=cx+sx*(5+i*2.6)*k;yy=(11-wy*i*1.5 if m<2 else 9+i*1.7)*k;blob(a,x,yy,3*k,(4.6-i*.35)*k,A)
            line(a,x,yy,x+sx*1.5*k,yy+(7-i*.6)*k,A[1+(i%2)],max(1,int(k)))
    blob(a,cx,15*k,4.6*k,6.5*k,A);blob(a,cx,7*k,4.4*k,4.2*k,B_);blob(a,cx-1,4.6*k,4.6*k,2.8*k,A)
    rect(a,int(cx+1*k),int(6*k),max(1,int(k)),max(1,int(1.6*k)),hexc("201028"));blob(a,cx+4*k,8*k,1.8*k,1.1*k,GD)
    for sx in(-1,1): line(a,cx+sx*2*k,20*k,cx+sx*2.5*k,25*k,GD[1],max(1,int(k)))
    return outline(a)
save(sheet([harpy(i) for i in range(3)]),S+"harpy.png");save(sheet([harpy(i,1.8,ramp("30285c","5c50a8","a89cf0","fff490"),ramp("8c7020","d8b840","fff490")) for i in range(3)]),S+"thunderbird.png")
def spirit(m):
    a=new(24,28);R=ramp("48507c","7c88bc","bcc8ec","ffffff") if m<2 else ramp("908020","f0e050","ffffa0","ffffff")
    for i in range(16): w=3+i*.42;blob(a,12+np.sin(i*.8+m*2)*2.4,26-i*1.2,w,2.2,R)
    blob(a,12,8,7.5,6,R);rect(a,8,6,2,3,hexc("203060"));rect(a,14,6,2,3,hexc("203060"))
    if m==2: line(a,3,4,7,12,hexc("ffffff"));line(a,20,3,17,11,hexc("ffffff"))
    return outline(a)
save(sheet([spirit(i) for i in range(3)]),S+"spirit.png")
def forger(m):
    a=new(50,50);R=RK
    for x in(17,33): blob(a,x,45,6,4.5,R)
    blob(a,25,31,15,13,R);blob(a,25,33,8,7,LV if m!=2 else LV[2:]);[line(a,x,27,x,40,R[1],1) for x in(20,25,30)]
    blob(a,25,12,8,7.5,R);rect(a,18,11,14,4,hexc("180c10"));c=LV[3] if m!=2 else hexc("ffffff");rect(a,20,12,3,2,c);rect(a,27,12,3,2,c)
    ay=12 if m==1 else 31;blob(a,6,ay,5,7,R);blob(a,44,31,5,7,R)
    hy=ay-9 if m==1 else 40;rect(a,5,min(ay,hy),3,abs(hy-ay)+4,WD[1]);rect(a,0,hy-4,13,8,ramp("404858","707c90","b0bccc")[1]);rect(a,0,hy-4,13,2,hexc("c0ccd8"))
    if m==2:
        for x,y in((14,4),(36,6),(25,1)): blob(a,x,y,2.6,2.6,ramp("70707c","a8a8b4"))
    return outline(a)
save(sheet([forger(0),forger(1),forger(2)]),S+"forger.png")
# ---------- Ignar ----------
def ignar(m):
    a=new(76,72);cx=38;u=m==2
    for i,(x,y,r) in enumerate(((24,22,8),(30,12,8),(38,7,9),(46,12,8),(52,22,8))): blob(a,x,y+(i%2)*(m==1)*2,r*.8,r*1.15,LV)
    for x in(27,49): blob(a,x,64,8,7,RK);line(a,x-4,62,x+4,66,LV[3])
    blob(a,cx,46,21,17,RK)
    for p in((24,40,32,48),(32,48,30,56),(50,38,46,48),(46,48,50,56),(36,54,40,58)): line(a,*p,LV[2],2);line(a,*p,LV[4],1)
    if m!=3: # Panzer
        blob(a,cx,42,14,10,ramp("402814","7c5020","b88430","f0c060"));line(a,cx,33,cx,51,hexc("402814"));blob(a,cx,42,4,4,ramp("901808","f04818","ffd060"))
    else: blob(a,cx,43,9,8,LV[1:])
    blob(a,cx,23,12,11,RK);blob(a,cx,30,8,5,RK)
    for sx in(-1,1): line(a,cx+sx*9,16,cx+sx*17,8,BK[3],4);line(a,cx+sx*17,8,cx+sx*16,2,BK[4],3);blob(a,cx+sx*5,22,2.8,2,LV[3:] if m!=3 else ramp("80a0c0","ffffff"))
    for x in range(-6,7,3): rect(a,cx+x,29,2,3,LV[3])
    for sx in(-1,1):
        ay=20 if u else 48;blob(a,cx+sx*25,36 if not u else 30,8,8,RK);blob(a,cx+sx*29,ay,6.5,8,RK);line(a,cx+sx*26,ay,cx+sx*32,ay+3,LV[3])
    hy=6 if u else 60;rect(a,65,min(hy,40),4,abs(hy-40)+4,WD[1]);rect(a,58,hy-5,17,11,ramp("404858","707c90","b0bccc")[1]);rect(a,58,hy-5,17,3,hexc("c0ccd8"));rect(a,58,hy+3,17,2,hexc("404858"));return outline(a)
save(sheet([ignar(i) for i in range(4)]),S+"ignar.png")
# ---------- Kharum ----------
def kharum(m):
    a=new(80,66);cx=40;G2=ramp("7c5410","c89020","f8d050","fff8b0");B2=ramp("182868","3050a8","6088e0")
    for y in range(4,62): # Kopftuch gestreift
        w=16+min(20,(y-4)*.62) if y<44 else 36-(y-44)*.4
        for x in range(int(cx-w),int(cx+w)):
            if y>44 and abs(x-cx)<16: continue
            a[y,x]=(G2[2 if x<cx else 1] if ((y+abs(x-cx)//3)//3)%2 else B2[1 if x<cx else 0])
    blob(a,cx,34,17,24,SD if m!=2 else ramp("5c4a3c","8c7860","b8a488","dccdb4"))
    for sx in(-1,1):
        rect(a,int(cx+sx*8-5),27,10,2,hexc("4c3010"));c=ramp("8c2010","ff5030","ffe080") if m==1 else ramp("185060","30a0b0","c0fff8")
        if m==2: line(a,cx+sx*8-3,32,cx+sx*8+3,32,hexc("3c2810"),2)
        else: blob(a,cx+sx*8,32,4,2.8,c);rect(a,int(cx+sx*8),30,1,4,OUT)
        line(a,cx+sx*12,34,cx+sx*15,40,hexc("4c3010"))
    line(a,cx,32,cx-1,41,SD[0]);rect(a,cx-3,41,6,1,SD[0]);rect(a,cx-6,46,12,2,hexc("6c3018"));rect(a,cx-3,52,6,12,G2[1]);[rect(a,cx-3,y,6,1,G2[3]) for y in(54,58,62)]
    blob(a,cx,8,5,5,G2);blob(a,cx,3.5,2.6,3.4,ramp("185060","30a0b0","c0fff8"));rect(a,cx-16,12,32,3,G2[2])
    if m==2: line(a,30,18,38,30,hexc("3c2810"));line(a,38,30,35,40,hexc("3c2810"));line(a,50,16,46,26,hexc("3c2810"))
    return outline(a)
save(sheet([kharum(i) for i in range(3)]),S+"kharum.png")
def khand(m):
    a=new(40,36);R=SD if m!=2 else ramp("5c4a3c","8c7860","b8a488")
    blob(a,20,22,14,10,R)
    for i in range(4): x=9+i*7;blob(a,x,(27 if m==1 else 12),3.8,7,R);line(a,x-2,(30 if m==1 else 9),x+2,(30 if m==1 else 9),ramp("7c5410","f8d050")[1])
    blob(a,33,21,4,6,R);rect(a,8,31,24,4,ramp("7c5410","c89020")[1])
    if m==2: line(a,12,14,20,24,hexc("3c2810"));line(a,20,24,28,20,hexc("3c2810"));line(a,20,24,18,31,hexc("3c2810"))
    return outline(a)
save(sheet([khand(i) for i in range(3)]),S+"kharum_hand.png")
# ---------- Zephar ----------
def zephar(m):
    a=new(92,72);cx=46;F1=ramp("1c3068","3458a8","6c9ce4","c0e4ff","ffffff");F2=ramp("8c7020","e0c040","fff4a0")
    wy={0:-1.4,1:1.1,2:2.2,3:2.6}[m]
    for sx in(-1,1):
        for i in range(9):
            x=cx+sx*(10+i*3.7);y=30+wy*i*(1.6 if m<2 else 1.3)-(3 if m<2 else 0);blob(a,x,y,4.6,7.4-i*.4,F1);line(a,x,y+3,x+sx*3,y+15-i*.8,F1[1+(i%3)],2);line(a,x+sx,y+4,x+sx*4,y+12-i*.6,F1[3] if i%2 else F2[1],1)
    for i in range(7): line(a,cx-6+i*2,48,cx-10+i*3.4,66-abs(i-3)*1.5,F1[1+i%3],2)
    blob(a,cx,40,11,15,F1);blob(a,cx,43,7,10,ramp("6c9ce4","c0e4ff","ffffff"))
    blob(a,cx,20,9,9,F1);blob(a,cx,14,8,5,ramp("c0e4ff","ffffff"))
    for i in range(5): line(a,cx-2+i,12,cx-8+i*4,1+abs(i-2)*2,F2[1+(i%2)],2)
    for sx in(-1,1): blob(a,cx+sx*4,20,2,2,F2[1:] if m!=3 else ramp("606878","a0a8b8"));rect(a,int(cx+sx*4),19,1,2,OUT);line(a,cx+sx*2,16,cx+sx*7,17,F1[0])
    blob(a,cx,26,3,4.4,F2);line(a,cx,24,cx,30,F2[0])
    for sx in(-1,1): line(a,cx+sx*5,53,cx+sx*6,62,F2[1],2);[line(a,cx+sx*6,62,cx+sx*6+k,66,F2[0],1) for k in(-3,0,3)]
    if m==2:
        for p in((14,20,20,34),(20,34,14,44),(78,18,72,32),(72,32,79,46)): line(a,*p,hexc("fffca0"),1)
    return outline(a)
save(sheet([zephar(i) for i in range(4)]),S+"zephar.png")
# ---------- Objekte ----------
a=new(18,20);rect(a,4,5,10,14,WD[1]);rect(a,4,5,3,14,WD[2]);rect(a,11,5,3,14,WD[0]);blob(a,9,5,6,3.4,WD);blob(a,9,4.6,3.4,1.7,ramp("707c90","c0ccd8"));save(outline(a),S+"peg.png")
a=new(18,28);rect(a,7,8,4,18,SN[1]);rect(a,7,8,1,18,SN[3]);rect(a,3,23,12,4,SN[1]);rect(a,3,23,12,1,SN[3]);[blob(a,9+np.cos(t)*5,6+np.sin(t)*4.4,1.6,1.6,GD) for t in np.linspace(0,6.28,22)];save(outline(a),S+"post.png")
def cactus():
    C_=ramp("1c5434","348048","68b058","b0e080");a=new(20,26);blob(a,10,15,4,10,C_);blob(a,4,12,2.4,4,C_);rect(a,4,14,6,3,C_[1]);blob(a,16,9,2.4,4,C_);rect(a,10,11,6,3,C_[1]);blob(a,10,4,2,1.6,ramp("c03060","ff90a8"))
    for x,y in((9,9),(11,13),(9,18),(4,11),(16,8)): a[y,x]=hexc("f8ffd8")
    return outline(a)
save(cactus(),S+"cactus.png")
def button(d):
    a=new(18,16);rect(a,1,3,16,12,SN[1]);rect(a,1,3,16,1,SN[3]);blob(a,9,8+d,6,4.4,ramp("901830","e03850","ffa0a0") if not d else ramp("286038","48a858","a0f0a0"));return outline(a)
save(sheet([button(0),button(2)]),S+"button.png")
def portal(m):
    a=new(28,38);blob(a,14,34,13,3.6,SN)
    for t in np.linspace(0,6.28,60): blob(a,14+np.cos(t)*10,17+np.sin(t)*14,1.8,1.8,ramp("8c5c18","d09828","f8d858","fff8c0"))
    for y in range(4,31):
        w=8.6*np.sqrt(max(0,1-((y-17)/13)**2))
        for x in range(int(14-w),int(14+w)+1): a[y,x]=ramp("3048a8","5888e0","a0d0ff","ffffff")[int(np.clip(1.4+1.5*np.sin(x*.5+y*.35+m*2.1),0,3))]
    return outline(a)
save(sheet([portal(i) for i in range(3)]),S+"portal.png")
def flm(i):
    a=new(24,32);blob(a,12,27,9,4,ramp("701808","c03810") if i==0 else LV[1:4])
    if i:
        h=[0,15,27][i]
        for y in range(h):
            w=6.5*np.sin(min(1,(1-y/h)*1.25)*1.57)*(1-.25*(y/h))+np.sin(y*.8)*.9
            for x in range(int(12-w),int(12+w)+1): d=abs(x-12)/(w+.5);a[29-y,min(23,max(0,x))]=LV[int(np.clip(4.4-d*3.2-y/h*1.6,0,4))]
    return a
save(sheet([flm(i) for i in range(3)]),S+"flame_spike.png")
def snd(i):
    if i==0: a=new(24,32);blob(a,12,27,9,4,SD[:2]);return a
    a=new(24,32);h=[0,16,27][i]
    for sx,k in((-5,.65),(5,.7),(0,1)):
        for y in range(int(h*k)): w=max(.6,3.8*(1-y/(h*k)));rect(a,int(12+sx-w),29-y,max(1,int(2*w)),1,SD[2]);a[29-y,int(12+sx-w)]=SD[4]
    return outline(a)
save(sheet([snd(i) for i in range(3)]),S+"sandspike.png")
def blt(i):
    a=new(24,32);blob(a,12,27,8 if i else 9,3.6,ramp("5060a0","8090d0") if i==0 else ramp("f0e050","ffffc0"))
    if i:
        x=12
        for y in range(28,-1,-4): nx=12+(5 if (y//4)%2 else -5)*(1 if y>0 else 0)*(1 if i==2 else .6);line(a,x,y+4 if y<28 else 28,nx,y,hexc("fff890"),4 if i==2 else 2);line(a,x,y+4 if y<28 else 28,nx,y,hexc("ffffff"),2 if i==2 else 1);x=nx
    return a
save(sheet([blt(i) for i in range(3)]),S+"bolt_spike.png")
P0=np.array(Image.open(S+"proj.png"))[:,:128];f=[P0]
a=new(16,16);blob(a,8,8,4.6,4.6,LV);blob(a,7,7,2,2,LV[3:]);f.append(a)
a=new(16,16);blob(a,8,8,4.2,4.2,SD);f.append(outline(a))
a=new(16,16);[line(a,*p,hexc("fff890"),3) for p in((3,4,8,9),(8,9,7,7),(7,7,13,13))];line(a,3,4,8,9,hexc("ffffff"));line(a,7,7,13,13,hexc("ffffff"));f.append(outline(a))
a=new(16,16);[blob(a,8+np.cos(t)*(6-t*.7),8+np.sin(t)*(6-t*.7),1.5,1.5,ramp("80d8c0","ffffff")) for t in np.linspace(0,7,40)];f.append(a)
save(np.concatenate(f,1),S+"proj.png")
# ---------- Kapitel 7 und Finale ----------
WO.update(a=hexc("140c24"),b=hexc("2c1c48"),c=hexc("503078"),d=hexc("8058b0"),r=hexc("ff50a0"),w=hexc("f0e0ff"))
save(sheet([outline(np.pad(asc(W0+l,WO,26),((2,1),(1,1),(0,0)))) for l in WL]),S+"shadowwolf.png")
def ghost(m):
    a=new(24,28);R=ramp("7078a8","a8b0dc","dce4fc","ffffff")
    for y in range(8,26):
        w=7.5+np.sin(y*.5+m*2)*.8-(y>22)*(y-22)*.6
        for x in range(int(12-w),int(12+w)):
            if y>21 and (x+m*2)%5<2: continue
            a[y,x]=R[int(np.clip(3.2-(x-12+w)/(2*w)*2.6,0,3))]
    blob(a,12,9,7.8,7.4,R)
    for sx in(-1,1): blob(a,12+sx*3,9,1.8,2.6 if m<2 else 3.4,ramp("20183c","38285c"));blob(a,12+sx*9,15-(5 if m==2 else 0),2.2,3,R)
    blob(a,12,14,1.6,1.4 if m<2 else 3,ramp("20183c","38285c"));return outline(a)
save(sheet([ghost(i) for i in range(3)]),S+"ghost.png")
def mush(m):
    a=new(22,22);w,h,z=((16,9,0),(18,7,0),(14,10,3))[m];blob(a,11,18-z,4.4,4,ramp("b8a890","ece0c8","fffcf0"));blob(a,11,12-z+(m==1)*2,w/2+1,h*.7,ramp("4c2070","8038a8","c070e0","f0c0ff"))
    for x,y in((7,11),(12,9),(15,12)): blob(a,x,y-z+(m==1)*2,1.4,1.2,ramp("b0f8f0","ffffff"))
    for x in(9,12): rect(a,x,17-z,1,2,hexc("301838"))
    return outline(a)
save(sheet([mush(i) for i in range(3)]),S+"mushling.png")
save(sheet([harpy(i,.72,ramp("90a0b8","c8d4e0","f0f4f8","ffffff"),ramp("d0d8e0","f8fcff","ffffff")) for i in range(3)]),S+"gull.png")
def eater(m):
    a=new(56,52)
    for i in range(7):
        t=i/6*np.pi;x=28+np.cos(t)*20
        for k in range(10): blob(a,x+np.sin(k*.6+i+m*2)*2.4,38+k*1.2,3.4-k*.25,2.4,NI[1:])
    blob(a,28,26,22 if m!=2 else 24,20,NI[1:],.05,rng)
    r=(8,9,15)[m];blob(a,28,30,r*1.2,r*.8,ramp("30081c","701838","b03860"))
    for k in range(9): x=int(28-r+k*r/4);rect(a,x,int(30-r*.72),2,4,hexc("f4ecff"));rect(a,x,int(30+r*.72)-4,2,4,hexc("f4ecff"))
    for x,y,q in((16,16,3.4),(28,12,4.4),(40,16,3.4)): blob(a,x,y,q,q,ramp("d060a0","ff9cd0","ffffff"));rect(a,x-1,y-1,2,3,hexc("180818"))
    for x,y in((12,30),(44,28),(20,40),(37,41)): blob(a,x,y,2.4,3,ramp("7078a8","c8d0f0"))
    return outline(a)
save(sheet([eater(i) for i in range(3)]),S+"eater.png")
def veyra(m):
    a=new(60,72);cx=30;SKN=ramp("8488b0","c0c4e4","f0f0ff");HA=ramp("c8c8e8","ecf0ff","ffffff")
    for y in range(30,71): # Gewand löst sich in Nebel auf
        w=8+(y-30)*.42+np.sin(y*.4+m)*1.4
        for x in range(int(cx-w),int(cx+w)):
            if y>58 and (x*3+y*5+m*4)%(74-y+1 if y<72 else 1)<3: continue
            a[y,x]=VI[int(np.clip(3.4-(x-cx+w)/(2*w)*3+((x+y)%7==0)*.7,0,4))]
    for sx in(-1,1):
        for i in range(18): blob(a,cx+sx*(7+np.sin(i*.4+m)*1.6+i*.35),12+i*1.9,3-i*.09,2.4,HA)
        ay=(34,35,20,40)[m];line(a,cx+sx*8,32,cx+sx*18,ay,VI[2],5);blob(a,cx+sx*20,ay,2.6,2.6,SKN)
        for k in(-1,0,1): line(a,cx+sx*20,ay,cx+sx*24,ay+k*3,SKN[1])
    blob(a,cx,31,8,6,VI);blob(a,cx,17,8.6,9,SKN);blob(a,cx,10,9.6,6,HA)
    for sx in(-1,1): blob(a,cx+sx*4,18,1.8,1.4 if m!=3 else .7,ramp("5020a0","b060ff"));line(a,cx+sx*4,20,cx+sx*4,25,hexc("8060d0"))
    rect(a,cx-1,23,3,1,hexc("8c5c90"));
    for i in range(5): x=cx-8+i*4;line(a,x,6,x+(i-2),0+abs(i-2)*2,hexc("b0b8e0"),2)
    blob(a,cx,5,2,2,ramp("8040c0","e0a0ff"));return outline(a)
save(sheet([veyra(i) for i in range(4)]),S+"veyra.png")
def morv(m):
    a=new(72,72);cx=36;AR=ramp("100c18","28202c","4c404c","847078","c0a8a8");CP=ramp("30081c","601030","982044")
    for y in range(26,68): # Umhang
        w=13+(y-26)*.36+np.sin(y*.35+m*1.6)*1.4
        for x in range(int(cx-w),int(cx+w)): a[y,x]=CP[int(np.clip(2.4-(x-cx+w)/(2*w)*2.4+((x+y//2)%6==0)*.6,0,2))]
    for x in(29,43): blob(a,x,62,5,7,AR);rect(a,x-5,66,10,3,AR[1])
    blob(a,cx,44,12,13,AR);blob(a,cx,52,10,7,AR);line(a,cx,35,cx,52,hexc("c89030"));line(a,28,40,44,40,hexc("c89030"))
    for sx in(-1,1): blob(a,cx+sx*14,34,7,6,AR);line(a,cx+sx*14,30,cx+sx*20,23,AR[4],3);ay=(48,48,28,52)[m] if sx>0 else 48;blob(a,cx+sx*18,ay,4.4,6,AR)
    blob(a,cx,20,9,10,AR if m!=3 else ramp("a87860","d8a888","f8d4b8"))
    if m!=3: rect(a,cx-6,19,13,3,hexc("0c0810"));c=hexc("ff4060");rect(a,cx-5,20,4,1,c);rect(a,cx+2,20,4,1,c)
    else: rect(a,cx-4,20,2,2,hexc("302028"));rect(a,cx+3,20,2,2,hexc("302028"));blob(a,cx,27,5,4,ramp("8c8894","c4c0cc"))
    for i in range(5): x=cx-9+i*4+1;line(a,x,12,x+(i-2),2+abs(i-2)*2,GD[1+(i%2)],2)
    rect(a,cx-9,11,19,3,GD[1]);rect(a,cx-9,11,19,1,GD[3]);blob(a,cx,12,2,2,ramp("901038","ff5080"))
    # Schwert
    if m==2: line(a,54,26,66,2,AR[3],5);line(a,54,26,66,2,hexc("ff80a0"),2)
    else: line(a,54,50,64,70 if m!=3 else 66,AR[3],5);line(a,54,50,64,70 if m!=3 else 66,hexc("ff80a0"),2)
    return outline(a)
save(sheet([morv(i) for i in range(4)]),S+"morvath.png")
def vael(m):
    a=new(104,92);cx=52
    for sx in(-1,1): # Schattenschwingen
        for i in range(8):
            t=i/7;x=cx+sx*(14+t*34);y=34-np.sin(t*2.4)*18+(m%2)*t*3;blob(a,x,y,5.5-t*2,12-t*6,NI);line(a,x,y+4,x+sx*2,y+22-t*10,NI[2+(i%2)],2)
    for y in range(36,90):
        w=12+(y-36)*.5+np.sin(y*.3+m)*2
        for x in range(int(cx-w),int(cx+w)):
            if y>76 and (x*5+y*3+m*7)%(92-y)<2: continue
            a[y,x]=NI[int(np.clip(3.2-(x-cx+w)/(2*w)*3+((x*2+y)%9==0),0,4))]
    for i,(x,y) in enumerate(((44,56),(60,60),(50,68),(57,74),(42,72),(63,70),(52,50))): blob(a,x,y,1.8,1.8,[ramp("f8e070","fffce0"),ramp("5890f0","c0e0ff"),ramp("f87030","ffe0a0"),ramp("c89840","fff0b0"),ramp("60d8b0","e8fff4"),ramp("a050e0","f0c0ff"),ramp("60d0e8","f0ffff")][i])
    blob(a,cx,40,14,9,NI[1:])
    for sx in(-1,1):
        ay=(50,51,26,58)[m];line(a,cx+sx*13,40,cx+sx*26,ay,NI[3],6);blob(a,cx+sx*28,ay,4.4,4.4,ramp("583880","b898d8","f0e0ff"))
        for k in(-2,-1,0,1): line(a,cx+sx*28,ay,cx+sx*34,ay+k*3,hexc("d8c0f0"),1)
    blob(a,cx,23,10,12,ramp("b8a8c8","e8dcf0","ffffff"));
    for sx in(-1,1): blob(a,cx+sx*4,22,3,3.6 if m!=3 else 1.4,ramp("180828","300848"));blob(a,cx+sx*4,22,1.3,1.5,ramp("ff3080","ffa0d0"));line(a,cx+sx*4,26,cx+sx*5,33,hexc("6040a0"))
    line(a,cx-3,30,cx+3,30,hexc("402060"));blob(a,cx,12,11,6,NI[1:])
    for i in range(7): t=(i-3);line(a,cx+t*3,9,cx+t*5,-1+abs(t)*2,[GD[1],GD[2]][i%2],2)
    rect(a,cx-10,9,21,3,GD[1]);rect(a,cx-10,9,21,1,GD[3]);return outline(a)
save(sheet([vael(i) for i in range(4)]),S+"vaelkor.png")
def veil(f):
    a=new(18,28);R=ramp("38206c","6840b0","a078e0","d8b8ff")
    for y in range(28):
        for x in range(18):
            v=np.sin(x*.7+f*2.1+y*.3)+np.sin(y*.55-f*2.1+x*.2)
            if v>-1.1: a[y,x]=R[int(np.clip(1.4+v*.9,0,3))]
    a[:3][:,::2]=0;return a
save(sheet([veil(i) for i in range(3)]),S+"veil.png")
a=new(22,26);rect(a,9,14,4,11,WD[1]);blob(a,11,10,9.5,9.5,ramp("c8b898","f8f0dc"));blob(a,11,10,6.6,6.6,ramp("a82028","e84048"));blob(a,11,10,3.6,3.6,ramp("e8e0d0","ffffff"));blob(a,11,10,1.6,1.6,ramp("c02030","ff5050"));save(outline(a),S+"target.png")
a=new(18,24)
for x,y,q in((6,12,5.4),(12,7,5.4)): rect(a,x-1,y,3,22-y,ramp("a8c0c8","e8f8f8")[1]);blob(a,x,y,q,q*.72,ramp("1c5c8c","30a0c8","88f0f8","e8ffff"))
save(outline(a),S+"shroom.png")
def ship():
    a=new(120,110)
    for y in range(66,100):
        k=(y-66)/34;x0=8+k*k*26;x1=114-k*k*20
        for x in range(int(x0),int(x1)): a[y,x]=WD[int(np.clip(2.6-k*2.2-(y%6==0)*.9,0,3))]
    rect(a,8,64,106,3,GD[1]);rect(a,84,52,28,14,WD[1]);rect(a,84,50,28,3,GD[1])
    for x in(90,98,106): rect(a,x,56,4,5,hexc("f8d878"))
    for x,h in((38,60),(70,64)): rect(a,x,64-h,4,h,WD[2]);rect(a,x,64-h,1,h,WD[3])
    for x,w,y0,y1 in((40,30,10,34),(40,34,36,58),(72,28,6,30),(72,32,32,56)):
        for y in range(y0,y1):
            q=w*(.86+.14*(y-y0)/(y1-y0));b=np.sin((y-y0)/(y1-y0)*np.pi)*5
            for x_ in range(int(x-q/2+b),int(x+q/2+b)): a[y,max(0,min(119,x_))]=ramp("b8b0c8","e4dcec","ffffff")[int(np.clip((x+q/2+b-x_)/q*3,0,2))]
    blob(a,45,22,5,5,ramp("4878c8","88c8f8"));line(a,72,0,84,3,hexc("d04048"),3);return outline(a)
save(ship(),S+"ship.png")
def soulsp(i):
    a=new(24,32);R=ramp("4c3088","7c58c0","b498ec","ecdcff");blob(a,12,27,9,4,R[:2])
    if i:
        h=[0,15,27][i]
        for sx,k in((-5,.6),(5,.7),(0,1)):
            for y in range(int(h*k)): w=max(.6,3*(1-y/(h*k)))+np.sin(y*.9+sx)*.6;rect(a,int(12+sx-w),29-y,max(1,int(2*w)),1,R[2 if sx else 3])
    return outline(a) if i else a
save(sheet([soulsp(i) for i in range(3)]),S+"soulspike.png")
P0=np.array(Image.open(S+"proj.png"))[:,:192];f=[P0]
a=new(16,16);blob(a,8,8,5.6,5.6,NI);blob(a,8,8,3,3,ramp("b03090","ff90d8"));f.append(outline(a))
a=new(16,16);blob(a,7,8,4.4,4.4,ramp("7058b0","b8a0f0","f4e8ff"));line(a,11,8,15,6,hexc("b8a0f0"),2);rect(a,5,7,1,2,OUT);rect(a,8,7,1,2,OUT);f.append(outline(a))
save(np.concatenate(f,1),S+"proj.png")
save(tree(ramp("1c1c4c","30307c","5454b0","8c8ce0","d0ccff"),36,46,21),S+"mystic0.png");save(tree(ramp("20385c","2c6078","409498","78d0c0","d0fff0"),36,46,22),S+"mystic1.png")
# Bäume und Häuser für Asche, Wüste, Himmel
def dead(seed,em):
    a=new(34,46);R=np.random.default_rng(seed)
    def br(x,y,an,l,w):
        x2=x+np.cos(an)*l;y2=y+np.sin(an)*l;line(a,x,y,x2,y2,RK[1],int(w));line(a,x,y,x2,y2,RK[3 if w>2 else 2],max(1,int(w)-2))
        if l>5:
            for k in(-1,1): br(x2,y2,an+k*(.35+R.random()*.35),l*.68,max(1,w-1.4))
    br(17,44,-1.57,15,6)
    if em:
        for _ in range(12):
            x,y=R.integers(4,30),R.integers(4,30)
            if a[y,x,3]: a[y,x]=LV[3]
    return outline(a)
save(dead(8,0),S+"voidtree0.png");save(dead(2,1),S+"deadtree0.png");save(dead(5,0),S+"deadtree1.png")
def dune(k):
    a=new(38,34);R=np.random.default_rng(k);blob(a,19,24,17,9,ramp("8c5c30","b88448","dcac68","f0cc90"),.05,R);blob(a,13+k*8,17,11,10,ramp("8c5c30","b88448","dcac68","f0cc90"),.05,R);blob(a,24-k*6,20,9,8,ramp("8c5c30","b88448","dcac68"),.05,R)
    for y in(14,19,24,28): line(a,4,y+k,34,y+2-k,ramp("a87040","c89454")[y%2]) if False else None
    z=a[...,3]>0
    for y in range(34):
        if y%5==0: a[y][z[y]]=(a[y][z[y]]*np.array([.86,.84,.82,1])).astype(np.uint8)
    return outline(a)
save(dune(0),S+"dune0.png");save(dune(1),S+"dune1.png")
def palm(k):
    a=new(40,48);x=20.
    for y in range(46,16,-1): x+=(-.12 if k else .12);rect(a,int(x)-2,y,5,1,ramp("6c4424","946438","bc8c54")[2 if y%4==0 else 1]);a[y,int(x)+2]=hexc("5c381c")
    for i in range(8):
        an=i*np.pi/4+.2+k*.3
        for t in np.linspace(0,1,24): px=x+np.cos(an)*t*17;py=16+np.sin(an)*t*8+t*t*8-3;blob(a,px,py,2.6*(1-t*.55),1.9*(1-t*.4),ramp("1c5c38","348c48","68bc50","b4e070"))
    for dx in(-3,1,4): blob(a,x+dx,18,2,2,ramp("6c3c1c","a87038"))
    return outline(a)
save(palm(0),S+"palm0.png");save(palm(1),S+"palm1.png");save(tree(ramp("70386c","a85c98","dc90c4","f8c4e4","fff0fc"),36,46,13),S+"blossom.png");save(drift().copy() if False else dune(0)[8:],S+"sanddrift.png")
def tint(src,dst,f):
    a=np.array(Image.open(S+src+".png")).astype(float);m=a[...,3]>0;a[m,:3]=np.clip(f(a[m,:3]),0,255);save(a.astype(np.uint8),S+dst+".png")
for i in range(5):
    tint(f"house{i}",f"mond{i}",lambda c:c*np.array([.72,.76,1.02])+np.array([8,8,24]))
    tint(f"house{i}",f"coast{i}",lambda c:c*.82+np.array([52,50,46]))
    tint(f"house{i}",f"ash{i}",lambda c:c*np.array([.78,.66,.66])+np.array([14,2,6]))
    # Lehmbauten: Flachdach mit Zinnen statt Schindeln
    a=np.array(Image.open(S+f"house{i}.png"));b=a.copy();cl=[ramp("a8703c","d09c5c","ecc48c","fce4b8"),ramp("a87048","d8a070","f0c89c","ffe8cc")][i%2];ac=[RED,BLU,PUR,ORA,GRN][i]
    b[:44]=0;rect(b,6,14,76,60,cl[1])
    R=np.random.default_rng(i)
    for y in range(14,72):
        for x in range(6,82):
            b[y,x]=cl[int(np.clip(2.2-(x/88)*1.4+(R.random()>.92)*-1,0,3))]
    for x in range(6,82,10): rect(b,x,8,6,7,cl[2]);rect(b,x,8,6,1,cl[3])
    rect(b,6,14,76,2,cl[3]);rect(b,6,40,76,2,cl[0]);rect(b,6,68,76,4,cl[0])
    for x in(14,30,50,66): rect(b,x,34,5,3,WD[1]);rect(b,x,34,5,1,WD[2])
    b[46:72,34:54]=a[46:72,34:54]
    for x in(15,62): rect(b,x,48,11,11,WD[0]);rect(b,x+1,49,9,9,hexc("f8d878"));rect(b,x+5,49,1,9,WD[1]);rect(b,x+1,53,9,1,WD[1])
    for k in range(5): rect(b,30+k*6,42,6,4+k%2,ac[2+(k%2)])
    save(outline(b),S+f"sand{i}.png")
# Weiches Licht
y,x=np.mgrid[0:256,0:256];d=np.hypot(x-127.5,y-127.5)/128;v=np.clip(1-d,0,1)**2;l=np.zeros((256,256,4),np.uint8);l[...,:3]=255;l[...,3]=v*255;save(l,S+"light.png")
# Kontaktbogen zur Sichtprüfung
def core(f): # Herz der Schöpfung
    a=new(40,48);R=ramp("b03878","f070b0","ffb8d8","fff4fa");k=1+.06*[0,1,0][f]
    for y in range(4,40):
        for x in range(2,38):
            u=(x-20)/14/k;v=-(y-20)/14/k+.15
            if (u*u+v*v-1)**3-u*u*v**3*1.2<0: a[y,x]=R[int(np.clip(1.9-u*1.1+v*1.0+((x+y)%6==0)*.5,0,3))]
    for x0,y0,x1,y1 in((20,12,12,22),(20,12,27,22),(12,22,20,36),(27,22,20,36),(12,22,27,22)): line(a,x0,y0,x1,y1,hexc("ffe0f0"))
    for i in range(7): t=i*2*np.pi/7+f*.3;blob(a,20+np.cos(t)*17,22+np.sin(t)*17,1.6,1.6,ramp("f8d860","fffce0"))
    rect(a,10,43,20,4,SW[3] if "SW" in globals() else hexc("5c6680"));return outline(a)
save(sheet([core(i) for i in range(3)]),S+"core.png")
P0=np.array(Image.open(S+"proj.png"))[:,:224];f=[P0]
a=new(16,16);line(a,3,8,8,8,WD[1],2);line(a,8,8,14,8,hexc("d8e8f8"),2);f.append(outline(a))
for c,t in(("f87030","fff0a0"),("60d0e8","ffffff")): a=new(16,16);line(a,1,8,12,8,WD[2],1);blob(a,12,8,3,3,ramp(c,t));rect(a,0,7,3,1,hexc(c));rect(a,0,9,3,1,hexc(c));f.append(outline(a))
a=new(16,16);line(a,0,8,14,8,hexc("ffd860"),3);line(a,2,8,15,8,hexc("ffffff"),1);f.append(a)
a=new(16,16);blob(a,8,8,4.4,4.4,ramp("e0b030","fff4a0","ffffff"));f.append(a)
save(np.concatenate(f,1),S+"proj.png")
import sys
if len(sys.argv)>1:
    C=new(420,420);rect(C,0,0,420,420,(100,120,116,255));y=0
    for row in(("vaelkor",),("morvath","ship"),("veyra","eater"),("ghost","mushling","gull","shadowwolf","veil","target","shroom"),("soulspike","mystic0","mystic1","mond1","coast2")):
        x=0;H=0
        for n in row: im=np.array(Image.open(S+n+".png"));paste(C,im,x,y);x+=im.shape[1]+4;H=max(H,im.shape[0])
        y+=H+1
    I_=np.array(Image.open(S+"icons.png"))[:,72*16:]
    C=new(420,420);rect(C,0,0,420,420,(100,120,116,255))
    for q in range(0,I_.shape[1]//16): paste(C,I_[:,q*16:q*16+16],4+(q%20)*20,4+(q//20)*20);Image.fromarray(C).resize((1260,1260),0).save(sys.argv[1])
