"""Dinge der Zwischenwelten und Möbel (1.1.0)."""
exec(open("tools/gen_neu.py").read().split("# ---------- Igel")[0])
WD=ramp("442c24","6c4830","94683c","bc8c54","dcb47c");ST=ramp("343850","545c78","808aa0","acb4c4","dce0e8");CLO=ramp("6c2434","a03848","d05c60","f49488")
def one(n,a): save(outline(np.pad(a,((2,1),(1,1),(0,0)))),S+n+".png")
def many(n,fr): fin(n,fr)
# Mühle
a=new(96,104);body(a,[(26,44),(66,44),(76,103),(16,103)],ramp("a08c74","ccb898","e8dcc0","fff8e4"))
for y in range(50,103,9):
    for x in range(20+(y%2)*5,74,11): rect(a,x,y,5,1,H("b8a484"))
body(a,[(20,46),(46,18),(72,46)],ramp("5c2424","8c3c34","b85c48","dc8868"));rect(a,38,80,16,23,WD[0]);rect(a,40,82,12,21,WD[2]);rect(a,49,92,2,2,H("f8d860"));rect(a,40,58,12,11,WD[0]);rect(a,41,59,10,9,H("fff0a0"));rect(a,45,59,2,9,WD[1])
for k in range(4):
    t=k*np.pi/2+.42;ex,ey=46+np.cos(t)*44,40+np.sin(t)*38;line(a,46,40,ex,ey,WD[1],3)
    for q in range(5): u=.3+q*.15;x,y=46+np.cos(t)*44*u,40+np.sin(t)*38*u;line(a,x,y,x-np.sin(t)*11,y+np.cos(t)*11,H("f4ecd8"),4)
blob(a,46,40,4,4,WD);one("muehle",a)
# Heuballen, Karren, Zelt, Lagerfeuer
a=new(26,20);blob(a,13,11,12,8.5,ramp("a87820","d8a838","f0cc60","fff0a0"));[line(a,3+i*2.4,6+i%4,5+i*2.4,14+i%3,H("b88c2c")) for i in range(9)];line(a,8,3,8,19,WD[1]);line(a,18,3,18,19,WD[1]);one("heu",a)
a=new(40,28);rect(a,4,8,28,10,WD[2]);rect(a,4,8,28,2,WD[4]);[rect(a,x,10,1,8,WD[1]) for x in range(8,32,5)];line(a,32,14,39,19,WD[1],2)
for x in(9,26): blob(a,x,21,6,6,ramp("442c24","6c4830"));blob(a,x,21,3.6,3.6,ramp("94683c","bc8c54"));blob(a,x,21,1.5,1.5,WD)
for x,c in((10,"e06048"),(17,"70b050"),(24,"f0c848")): blob(a,x,7,4,4,ramp(c,"fff0c0"))
one("karren",a)
def zelt(r):
    a=new(46,36);body(a,[(22,2),(44,35),(1,35)],r);poly(a,[(22,8),(30,35),(15,35)],H("1c1428"));line(a,22,2,8,35,r[-1]);line(a,22,2,22,0,WD[2],2);return a
one("zelt",zelt(CLO));one("zelt2",zelt(ramp("7c6848","b09868","dcc898","fff0cc")));one("zelt3",zelt(ramp("28304c","40507c","6078a8","98b4d8")))
def feuer(f):
    a=new(24,22)
    for x0,x1 in((3,20),(20,3)): line(a,x0,20,x1,16,WD[1],3)
    for x in range(1,22,4): blob(a,x+1,19.5,2.2,1.8,ST)
    h=[0,3,1,4][f];body(a,[(12,0+h),(16,8),(18,14),(14,18),(9,18),(5,14),(7,8),(9,9)],ramp("a82010","f06018","ffb838","fff0a0"));body(a,[(12,7+h//2),(15,13),(12,17),(9,13)],ramp("ffc850","fffce0"));return a
many("campfire",[feuer(i) for i in range(4)])
# Floß
a=new(40,30)
for i in range(5): rect(a,1,2+i*5,37,5,WD[2]);rect(a,1,2+i*5,37,1,WD[4]);rect(a,1,6+i*5,37,1,WD[0]);blob(a,37,4.5+i*5,2,2.4,WD)
for x in(7,30): rect(a,x,1,2,27,H("e8dcb8"));rect(a,x+2,1,1,27,H("9c8c68"))
save(outline(np.pad(a,((2,1),(1,1),(0,0)))),S+"raft.png")
# Glocke, Klangstein, Laterne, Keimlicht
def glock(on):
    a=new(28,38);rect(a,2,4,3,33,WD[1]);rect(a,23,4,3,33,WD[1]);rect(a,0,2,28,4,WD[2]);rect(a,0,2,28,1,WD[4]);r=ramp("7c5418","b88828","ecc850","fff4b0") if on else ramp("5c5868","8c8898","bcb8c4","e8e4ec")
    body(a,[(10,8),(18,8),(20,18),(23,24),(5,24),(8,18)],r);rect(a,5,23,19,2,r[0]);blob(a,14,26,2.4,2.4,r);return a
many("bell",[glock(0),glock(1)])
def stein(on):
    a=new(22,32);body(a,[(5,6),(11,1),(17,5),(20,31),(2,31)],ST);c=H("70f0ff") if on else H("3c4460")
    line(a,11,9,11,19,c,2);blob(a,9.5,20,2.6,2.2,[c]);line(a,12,9,15,11,c,1);line(a,6,26,16,26,c);return a
many("songstone",[stein(0),stein(1)])
def lat(on):
    a=new(18,34);rect(a,8,6,2,28,WD[1]);rect(a,4,33,10,1,WD[0]);line(a,9,5,14,6,WD[2],2);r=ramp("d06818","ffb040","fff0a0","ffffff") if on else ramp("584c60","786c80","a098a8");blob(a,13,13,4.5,5.5,r);rect(a,10,8,7,1,H("a03848"));rect(a,10,18,7,1,H("a03848"));line(a,13,19,13,22,H("f0c848"));return a
many("lantern",[lat(0),lat(1)])
def keim(f):
    a=new(20,24);blob(a,10,21,5,2.6,ramp("285030","448048"));line(a,10,20,10,11,H("60a850"),1);line(a,10,16,6,13,H("80c868"),2);line(a,10,17,14,14,H("80c868"),2);q=4+f*.5;blob(a,10,8,q,q,ramp("60d8a0","b8ffd0","ffffff"));return a
many("seedlight",[keim(i) for i in range(3)])
# kleine Spuren
a=new(18,10);
for i in range(60): t=i/60*6.28*1.6;a[int(5+np.sin(t*1.3)*3.2),int(1+i*.27)]=H("e02840" if i%3 else "ff7078")
save(np.pad(a,((2,1),(1,1),(0,0))),S+"thread.png")
a=new(16,14)
for x,y in((3,2),(9,6),(4,10)): blob(a,x+1,y+1,2.2,1.6,ramp("2c2030","403040"));a[y-1 if y else 0,x+3]=H("2c2030")
save(a,S+"track.png")
a=new(14,12);body(a,[(1,2),(11,0),(13,9),(3,11)],ramp("b8a070","e4d4a0","fffae0"));[line(a,4,y,10,y-1,H("806848")) for y in(4,6,8)];one("note_p",a)
a=new(14,14);line(a,2,13,12,1,H("fff0b0"),3);line(a,2,13,12,1,H("e0a830"));one("feather",a)
# Statuen, Wandbild, Altes
def statue(r,arm):
    a=new(26,44);rect(a,3,36,20,8,r[1]);rect(a,3,36,20,2,r[3]);body(a,[(8,16),(18,16),(21,36),(5,36)],r);blob(a,13,10,5,6,r);rect(a,10,9,2,2,r[0]);rect(a,14,9,2,2,r[0]);line(a,8,18,3,28 if not arm else 8,r[2],3);line(a,18,18,20,26,r[1],3)
    if arm: blob(a,3,6,3,3,ramp("f0c848","fff8c0"))
    return a
one("statue",statue(ST,1));one("statue2",statue(ramp("a87840","d0a868","ecd098","fff0c8"),0));one("statue3",statue(ramp("201438","3c2860","6448a0","9c80d8"),0))
MUR={"mural1":("Siegel",),"mural2":("Krone",),"mural3":("Schatten",),"mural4":("Mutter",)}
def mural(k):
    a=new(44,34);rect(a,0,0,44,34,H("a87840"));rect(a,2,2,40,30,H("e0c088"));rect(a,2,2,40,1,H("fff0c0"));c=H("9c3c28");b=H("2c5878");g=H("d89820")
    man=lambda x,y,q:(blob(a,x,y,2.2,2.2,[q]),body(a,[(x-2,y+3),(x+2,y+3),(x+4,y+12),(x-4,y+12)],[q]))
    if k==1: 
        for i in range(7): t=-np.pi+i*np.pi/6;blob(a,22+np.cos(t)*14,20+np.sin(t)*13,2,2,[[c,b,g][i%3]])
        blob(a,22,21,5,5,[g]);line(a,22,12,22,30,c)
    if k==2: man(14,12,b);man(29,12,c);line(a,10,8,12,5,g,1);line(a,14,8,14,4,g);line(a,18,8,16,5,g);line(a,18,18,25,18,c)
    if k==3: man(12,14,b);blob(a,29,16,9,11,[H("3c2048")]);rect(a,26,12,2,2,H("ff5060"));rect(a,31,12,2,2,H("ff5060"));line(a,16,18,21,16,H("3c2048"),2)
    if k==4: man(16,10,b);man(27,16,c);[blob(a,22,6,2.4,2.4,[g])];line(a,20,16,24,19,b)
    return a
for i in range(1,5): one("mural%d"%i,mural(i))
a=new(20,24);body(a,[(3,6),(10,1),(17,6),(18,23),(2,23)],ST);line(a,10,6,10,15,ST[0],2);line(a,7,9,13,9,ST[0],2);one("grab",a)
a=new(44,30);blob(a,22,14,20,12,ramp("a89c84","d8ccb0","f4ecd4","ffffff"));blob(a,13,15,5,5.5,[K]);blob(a,31,15,5,5.5,[K]);poly(a,[(20,20),(24,20),(22,15)],K);[rect(a,x,24,3,5,H("f4ecd4")) for x in range(10,35,5)];[rect(a,x,24,1,5,H("8c8068")) for x in range(9,36,5)];one("schaedel",a)
a=new(24,60);body(a,[(7,8),(12,0),(17,8),(21,59),(3,59)],ramp("a87840","d0a868","ecd098","fff0c8"));[line(a,8,y,16,y,H("a87840")) for y in range(14,56,8)];[rect(a,10+(y//8)%3,y+3,3,3,H("a87840")) for y in range(14,52,8)];one("obelisk",a)
# Wrack und Fernrohr
a=new(110,64);body(a,[(4,30),(96,34),(108,28),(96,58),(24,62)],WD);[line(a,8,36+i*7,100,39+i*6,WD[0]) for i in range(4)];line(a,44,34,52,2,WD[1],4);line(a,52,4,84,24,WD[1],2)
body(a,[(50,4),(20,10),(30,26),(46,28)],ramp("b0a890","e0dcc8","fffcf0"));poly(a,[(30,14),(36,12),(34,20)],(0,0,0,0));blob(a,88,46,7,7,ramp("7c5418","b88828","ecc850"));blob(a,88,46,2,2,[K]);line(a,88,34,88,58,H("d8b040"),2);rect(a,34,50,14,12,H("1c1428"));one("wrack",a)
a=new(44,48);rect(a,20,26,4,21,WD[1]);line(a,22,32,12,47,WD[1],3);line(a,22,32,33,47,WD[1],3);line(a,8,30,38,8,H("b88828"),9);line(a,8,28,36,6,H("f4dc80"),2);line(a,34,11,41,6,H("7c5418"),12);blob(a,40,7,4,5,ramp("5090c0","c0f0ff"));one("fernrohr",a)
# Kisten, Käfig, Banner, Vogelscheuche, Schneemann, Boot, Netz
a=new(20,20);rect(a,0,2,20,17,WD[2]);rect(a,0,2,20,2,WD[4]);rect(a,0,17,20,2,WD[0]);line(a,1,16,18,5,WD[1],2);rect(a,0,2,2,17,WD[3]);rect(a,18,2,2,17,WD[1]);one("kiste",a)
def kaefig(auf):
    a=new(30,34);rect(a,0,0,30,3,ST[1]);rect(a,0,31,30,3,ST[1]);[rect(a,x,3,2,28,ST[2]) for x in((0,28) if auf else range(0,30,7))]
    if auf: body(a,[(30-8,3),(30,8),(30,33),(22,31)],ST)
    return a
many("kaefig",[kaefig(0),kaefig(1)])
a=new(18,44);rect(a,8,0,2,44,WD[1]);body(a,[(10,3),(17,3),(17,24),(13,20),(10,24)],ramp("240810","581020","982838"));blob(a,13,11,2.4,2.4,ramp("e8c048","fff4a0"));one("banner",a)
a=new(30,40);rect(a,14,12,2,28,WD[1]);rect(a,3,16,24,2,WD[1]);body(a,[(8,15),(22,15),(23,30),(7,30)],ramp("2c4458","4c7494","88b0cc"));blob(a,15,9,5,5,ramp("d8a838","f8e08c"));rect(a,8,4,14,2,H("7c5020"));body(a,[(10,4),(15,0),(20,4)],ramp("7c5020","b08038"));a[8,13]=K;a[8,17]=K;line(a,2,17,0,21,H("e8c860"));line(a,27,17,29,21,H("e8c860"));one("scheuche",a)
SN=ramp("88a8cc","c4dcf0","f0f8ff","ffffff");a=new(26,34);blob(a,13,25,10,8.5,SN);blob(a,13,13,7,6.5,SN);blob(a,13,5,4.5,4,SN);rect(a,11,4,1,2,K);rect(a,15,4,1,2,K);line(a,13,6,17,7,H("f08030"));line(a,5,12,0,7,WD[1]);line(a,20,12,25,8,WD[1]);rect(a,8,9,11,2,H("d03848"));one("schneemann",a)
a=new(46,22);body(a,[(1,6),(45,4),(38,21),(8,21)],WD);body(a,[(5,7),(41,6),(36,13),(9,13)],[WD[0],WD[1]]);rect(a,18,5,4,9,WD[3]);line(a,30,2,38,16,WD[3],2);one("boot",a)
a=new(34,30);rect(a,1,0,2,30,WD[1]);rect(a,31,0,2,30,WD[1]);[line(a,2,2+i*5,32,5+i*5,H("d8ccb0")) for i in range(5)];[line(a,5+i*6,3,3+i*6,28,H("b0a488")) for i in range(5)];one("netz",a)
# große Eiche mit Gesicht: Moosbart
a=new(92,96);body(a,[(28,40),(62,40),(66,78),(84,95),(6,95),(24,78)],ramp("3c2420","5c3c2c","84583c","ac8054"));G5=ramp("24483c","346850","508850","78b060","b0dc84")
for x,y,q in((46,22,24),(22,30,17),(70,30,17),(34,12,14),(58,12,14)): blob(a,x,y,q,q*.75,G5,.25,R)
rect(a,34,54,8,4,K);rect(a,49,54,8,4,K);rect(a,37,54,3,3,H("ffe880"));rect(a,52,54,3,3,H("ffe880"));line(a,33,51,41,49,H("508850"),2);line(a,58,51,50,49,H("508850"),2);blob(a,45.5,62,4,4.5,ramp("5c3c2c","ac8054"));rect(a,38,69,15,3,K)
for i in range(16): line(a,34+i*1.6,71,33+i*1.7,80+(i*7)%9,G5[1+i%3],2)
one("moosbart",a)
a=new(22,30);line(a,11,29,11,12,H("e8d8c0"),5);blob(a,11,10,10,7,ramp("2c5c8c","4898c0","90e0f0","e0ffff"));[blob(a,x,y,1.5,1.2,[W]) for x,y in((6,9),(12,6),(16,11))];one("leuchtpilz",a)
a=new(30,28);[ (line(a,x0,27,x1,y1,c,3),line(a,x1,y1,x1+d,y1-5,c,2)) for x0,x1,y1,d,c in((12,7,14,-4,H("e06080")),(15,15,8,4,H("f08898")),(18,23,13,4,H("c04870")))];one("koralle",a)
a=new(24,36);body(a,[(12,0),(18,12),(21,35),(3,35),(6,12)],ramp("5890c8","98d0f0","d8f8ff","ffffff"));line(a,12,3,11,33,W);one("eiszapfen",a)
# ---------- Möbel ----------
def bett(r):
    a=new(28,40);rect(a,0,0,28,39,WD[1]);rect(a,1,1,26,5,WD[3]);rect(a,2,6,24,32,H("f4ecdc"));blob(a,14,11,9,4,ramp("d8d0c8","ffffff"));rect(a,2,16,24,22,r[1]);rect(a,2,16,24,3,r[2]);rect(a,2,36,24,2,r[0]);[rect(a,x,y,3,3,r[2]) for x in(6,13,20) for y in(23,30)];return a
for n,r in(("bett",ramp("28385c","3c5488","88acd8")),("bett2",ramp("7c2838","b84858","f0a0a0")),("bett3",ramp("2c5434","4c8c58","a0d090"))): one(n,bett(r))
a=new(42,28);rect(a,3,14,3,13,WD[0]);rect(a,36,14,3,13,WD[0]);rect(a,0,2,42,15,WD[2]);rect(a,0,2,42,2,WD[4]);rect(a,0,15,42,3,WD[0]);blob(a,12,8,4,2.5,ramp("a0a8b8","f0f4f8"));blob(a,28,8,5,3,ramp("a86030","e0a060"));rect(a,19,3,3,6,H("e8e0c8"));a[2,20]=H("ffb040");one("tisch",a)
a=new(16,20);rect(a,2,0,12,3,WD[3]);rect(a,2,3,2,9,WD[2]);rect(a,12,3,2,9,WD[2]);rect(a,1,10,14,4,WD[3]);rect(a,1,14,2,6,WD[1]);rect(a,13,14,2,6,WD[1]);one("stuhl",a)
def regal(k):
    a=new(34,38);rect(a,0,0,34,38,WD[1]);rect(a,2,2,30,34,WD[0]);RR=np.random.default_rng(k)
    for y in(3,14,25):
        rect(a,1,y+9,32,2,WD[3]);x=3
        while x<29:
            w=int(RR.integers(2,5));h=int(RR.integers(5,9))
            if k==2 and RR.random()<.6: blob(a,x+2,y+6,2.4,2.8,ramp(["3c8c68","b84858","4878b8"][int(RR.integers(3))],"e8f8ff"))
            else: rect(a,x,y+9-h,w,h,H(["a03848","3c6c98","5c8c48","c09038","7c5498"][int(RR.integers(5))]));rect(a,x,y+10-h,1,h-1,H("f0e0b0"))
            x+=w+1
    return a
one("regal",regal(1));one("regal2",regal(2))
def ofen(f):
    a=new(34,42);rect(a,8,0,16,18,ST[1]);rect(a,8,0,4,18,ST[2]);rect(a,2,16,30,25,ST[1]);rect(a,2,16,30,3,ST[3]);[rect(a,x+(y%2)*3,y,1,4,ST[0]) for y in(20,28,36) for x in range(4,30,7)];rect(a,9,25,16,15,K);blob(a,17,37,6-f%2,5+f%2*2,ramp("a82010","f06018","ffb838","fff0a0"));return a
many("stove",[ofen(0),ofen(1)])
def teppich(r):
    a=new(64,34);rect(a,0,0,64,34,r[0]);rect(a,2,2,60,30,r[1]);rect(a,6,6,52,22,r[2]);rect(a,8,8,48,18,r[1]);
    for i in range(5): body(a,[(8+i*10,17),(12+i*10,12),(16+i*10,17),(12+i*10,22)],[r[3]])
    for y in range(1,34,3): rect(a,0,y,1,1,W);rect(a,63,y,1,1,W)
    return a
save(teppich(ramp("5c1c28","9c3840","d07058","f8d890")),S+"teppich.png");save(teppich(ramp("1c3454","34608c","5c94b8","d8ecf0")),S+"teppich2.png")
a=new(18,28);blob(a,9,21,6,6,ramp("7c3c20","b86438","e8a068"));[line(a,9,16,x,y,H("508850"),2) for x,y in((2,6),(6,2),(12,1),(16,7))];blob(a,6,2,2,2,ramp("f06880","ffc0c8"));blob(a,12,2,2,2,ramp("f06880","ffc0c8"));one("pflanze",a)
a=new(26,22);rect(a,0,6,26,14,WD[2]);rect(a,0,6,26,2,WD[4]);rect(a,2,2,22,6,H("f4ecdc"));blob(a,8,6,3,3,ramp("dc9468","fcc898"));rect(a,11,5,12,4,H("88acd8"));rect(a,2,19,3,3,WD[0]);rect(a,21,19,3,3,WD[0]);one("wiege",a)
a=new(30,36);rect(a,1,0,3,36,WD[1]);rect(a,26,0,3,36,WD[1]);rect(a,0,2,30,3,WD[3]);rect(a,0,28,30,3,WD[3]);[rect(a,x,5,1,23,H("fff4e0") if x%4 else H("d0c0a0")) for x in range(5,26,2)];rect(a,5,14,21,14,H("b84858"));[rect(a,5,y,21,1,H("f0c848")) for y in(17,23)];one("webstuhl",a)
a=new(26,20);body(a,[(1,4),(25,3),(20,9),(17,10),(18,17),(22,19),(5,19),(9,17),(9,10)],ST);rect(a,3,4,20,1,ST[4]);one("amboss",a)
a=new(20,26);[ (rect(a,1,y,18,3,WD[3]),rect(a,1,y+2,18,1,WD[1])) for y in(1,8,15,22)];rect(a,0,0,2,26,WD[1]);rect(a,18,0,2,26,WD[1]);one("leiter",a)
a=new(16,18);blob(a,8,11,7,6.5,ramp("304050","506478","8ca4b4"));rect(a,2,5,12,3,H("8ca4b4"));rect(a,4,3,8,2,H("e8c890"));one("topf",a)
a=new(30,24);[blob(a,x,y,6,5,ramp("8c7450","bca070","e4d0a0")) for x,y in((8,17),(21,17),(14,9))];[line(a,x,y,x+2,y-1,H("5c4830")) for x,y in((7,13),(20,13),(13,5))];one("saecke",a)
a=new(26,30);[line(a,13,29,x,y,H("a87838"),2) for x,y in((5,6),(13,2),(21,6))];[blob(a,x,y,3,4,ramp("d8a838","fff0a0")) for x,y in((5,6),(13,3),(21,6))];rect(a,8,17,11,3,H("d03848"));one("garbe",a)
a=new(12,20);rect(a,4,8,4,9,H("fff4e0"));rect(a,4,8,1,9,W);rect(a,7,8,1,9,H("d8c8a0"));rect(a,1,16,10,3,H("b88828"));rect(a,1,16,10,1,H("f4dc80"));body(a,[(6,0),(8,5),(6,8),(4,5)],ramp("f06018","ffc850","fffce0"));one("candle",a)
for n,c in(("wreath","f06880"),): 
    a=new(26,26)
    for i in range(14): t=i*np.pi/7;blob(a,13+np.cos(t)*9,13+np.sin(t)*9,3,3,ramp("346850","78b060") if i%2 else ramp(c,"fff0c0"))
    one(n,a)
def feuer0():
    a=new(24,22)
    for x0,x1 in((3,20),(20,3)): line(a,x0,20,x1,15,WD[2],3)
    line(a,12,20,12,12,WD[3],3)
    for x in range(1,22,4): blob(a,x+1,19.5,2.2,1.8,ST)
    return a
one("campfire0",feuer0())
a=new(18,20);rect(a,0,0,18,20,H("141c34"));rect(a,0,0,18,5,H("7090b8"));[rect(a,x,4,2,3+(x*7)%5,H("506c94")) for x in range(0,18,2)];rect(a,0,0,18,1,H("e8f4ff"));rect(a,0,16,18,4,H("0c1020"));save(a,S+"kluft.png")
RW=ramp("140c1c","2c1c34","4c3050","6c4868");a=new(22,28)
for x0,y0,x1,y1,w in((2,27,8,4,4),(8,4,18,2,3),(20,27,13,6,4),(13,6,4,10,3),(6,27,14,14,3),(16,27,9,16,3),(1,16,20,20,2)): line(a,x0,y0,x1,y1,RW[1],w);line(a,x0-1,y0,x1-1,y1,RW[3],1)
for x,y in((8,4),(18,2),(4,10),(20,20)): body(a,[(x,y-4),(x+2,y+1),(x-2,y+1)],ramp("a01c50","f05890"))
one("wurzel",a)
print("Dinge ok")
