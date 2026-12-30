"""Musik und Klänge von 1.1.0: ein eigenes Stück je Boss, neue Gebiete, Umgebung je Region."""
import sys
exec(open("tools/gen_audio.py").read().split("\ngo();")[0])
CH.update({"F#":"F#3 C#4 F#4 A#4","B":"B3 D#4 F#4 B4","C#m":"C#3 G#3 C#4 E4","Fm":"F3 C4 F4 G#4","D7":"D3 A3 C4 F#4","G#m":"G#3 D#4 G#4 B4","Db":"C#3 G#3 C#4 F4","Bbm":"A#3 F4 A#4 C#5","Gb":"F#3 C#4 F#4 A#4"})
NN=list(N);NB=lambda n:N[n[:-1]]+12*int(n[-1]);BN=lambda b:NN[b%12]+str(b//12)
MOLL=(0,2,3,5,7,8,10);DUR=(0,2,4,5,7,9,11);PHRY=(0,1,4,5,7,8,10);DOR=(0,2,3,5,7,9,10)
def lied(ch,ton,skala,rhy,seed,lo=60,hi=81,beats=4):
    """Melodie aus einem wiederkehrenden Motiv: betonte Töne aus dem Akkord, dazwischen Schritte der Tonleiter."""
    r=np.random.default_rng(seed);cs=ch.split();S=[b for b in range(lo,hi+1) if (b-N[ton])%12 in skala];o=[];kont=[[int(r.integers(-2,3)) for _ in q] for q in rhy];p=S[len(S)//2]
    for i,c in enumerate(cs):
        T_=[NB(x)%12 for x in CH[c].split()];Rh=rhy[i%len(rhy)];K_=kont[(i//2)%2 if i%8<6 else 1] if len(kont)>1 else kont[0];pos=0.
        ziel=S[len(S)//2]+int(5*np.sin(i/len(cs)*np.pi*2-.6))
        for j,d in enumerate(Rh):
            if d<0: o.append(f"-:{-d}");pos-=d;continue
            if pos%2==0: q=[b for b in range(lo,hi+1) if b%12 in T_];p=min(q,key=lambda b:abs(b-(p*.45+ziel*.55))+(b==p)*1.2)
            else: k=min(range(len(S)),key=lambda z:abs(S[z]-p));p=S[int(np.clip(k+K_[j%len(K_)],0,len(S)-1))]
            o.append(f"{BN(p)}:{d}");pos+=d
        assert abs(pos-beats)<.01,(Rh,pos)
    return " ".join(o)
def chug(c,p):  # Akkordrhythmus: x Schlag, . Pause
    d=4/len(p) if len(p) in(8,16) else 3/len(p);return " ".join((("+".join(CH[x].split()[1:]) if q=="x" else "-")+f":{d}") for x in c.split() for q in p)
def boss(n,bpm,c,ton,sk,rhy,seed,dr,ch="x.xx.x.x",bs="r:0.5 r:0.5 r:0.5 f:0.5 r:0.5 r:0.5 f:0.5 r:0.5",solo="h",zweit="f",beats=4,hv=.72,extra=(),wet=.5,dv=.85):
    k=len(c.split());song("b_"+n if n!="duell" and n!="minikampf" and n!="flucht" else n,bpm,k,[("s",.7,chug(c,ch)),("b",.85,low(c,bs)),(solo,hv,lied(c,ton,sk,rhy,seed,beats=beats)),(zweit,.3,lied(c,ton,sk,[[beats]],seed+7,72,88,beats)),*extra],(dr,dv),beats=beats,wet=wet)
def los():
    R1=[[1.5,.5,1,1],[2,1,1]];R2=[[1,1,.5,.5,1],[3,1]];R3=[[.5,.5,1,.5,.5,1],[1.5,.5,2]];W1=[[1.5,.5,1],[2,1]];W2=[[1,.5,.5,1],[3]]
    boss("dorngar",126,"Em Em C D Em G Am B Em Em C D Am C B B","E",MOLL,R1,3,"T.t.S..tT.T.S.t.",bs="r:1 r:0.5 r:0.5 f:1 r:1")
    boss("aion",120,"Bm G Em F# Bm D Em F# G A Bm Bm Em G F# F#","B",MOLL,[[1,1,1,1],[.5,.5,1,2]],11,"h.h.S.h.T.h.S.hh",ch="x...x...",extra=[("p",.6,arp("Bm G Em F# Bm D Em F# G A Bm Bm Em G F# F#","03130323"))],hv=.6,wet=.9)
    boss("neryx",138,"Cm Ab Eb Bb Cm Fm G G Ab Bb Cm Eb Fm Ab G G","C",MOLL,W1,21,"T..s.hT..shh",ch="x.x.xx",bs="r:1.5 f:0.5 r:1",solo="f",zweit="h",beats=3,wet=1.0)
    boss("ignar",150,"Dm Dm F G Dm Dm Bb C Dm F G Bb Gm Bb A A","D",DOR,R3,31,"T.sTs.T.T.sTs.SS",bs="r:0.5 r:0.5 -:0.5 r:0.5 r:0.5 -:0.5 f:0.5 f:0.5",dv=1)
    boss("kharum",112,"E F E F Am G F E E F Dm F E G F E","E",PHRY,[[1.5,.25,.25,1,1],[1,.5,.5,2]],41,"T..tS.t.T.tTS.tt",ch="x..x..x.",wet=.9)
    boss("zephar",164,"Em D C D Em G D B C D Em G Am C B B","E",MOLL,R1,51,"TshsTshsTshsTsSS",ch="xxxxxxxx",hv=.68,zweit="f")
    boss("veyra",100,"Fm Db Ab Eb Fm Bbm C C Db Eb Fm Ab Bbm Db C C".replace("C C","G G"),"F",MOLL,W2,61,"T...s.t...s.",ch="x...x.",bs="r:2 f:1",solo="f",zweit="h",beats=3,wet=1.3,dv=.6)
    boss("morvath",140,"Dm Bb F C Dm Gm A A Bb F Gm Dm Bb Gm A A","D",MOLL,[[2,1,1],[1.5,.5,2]],71,"T.tsT.S.TttsT.sS",bs="r:0.5 r:0.5 f:0.5 r:0.5 r:1 f:1",hv=.8)
    boss("vaelkor",168,"Cm Db Cm Gb Cm Ab G G Fm Cm Db Ab Fm Db G G","C",(0,1,3,5,7,8,11),R3,81,"TsTsTsSsTsTsTSSS",ch="xx.xx.xx",hv=.78,dv=1)
    boss("vitra",116,"C#m A E B C#m F#m G#m G#m A B C#m E F#m A G#m G#m".replace("F#m","A"),"C#",MOLL,[[1,1,2],[1.5,.5,1,1]],91,"h.hhS.h.T.hhS.hh",ch="x...x...",solo="f",zweit="p",extra=[("p",.75,arp("C#m A E B C#m A G#m G#m A B C#m E A A G#m G#m","01320213"))],wet=1.2,dv=.6)
    boss("nefrun",96,"Am E F Dm Am C E E F G Am C Dm F E E","A",(0,2,3,5,7,8,11),R2,101,"T.t...S.t.T...S.",ch="x...xx..",bs="r:2 f:1 r:1",wet=1.2)
    boss("grahl",108,"Gm Gm Eb F Gm Bb Cm D Gm Gm Eb F Cm Eb D D","G",MOLL,[[1,1,1.5,.5],[3,1]],111,"T.T.S.t.TtT.S.tt",bs="r:0.5 r:0.5 r:1 f:0.5 f:0.5 r:1",ch="x.x.x...",dv=1)
    boss("lunara",132,"G Bm Em C Am Em D D G Bm C Cm G Em D D","G",DUR,W1,121,"T.h.h.T.h.hh",ch="x.x.x.",bs="r:1 f:1 f:1",solo="f",zweit="h",beats=3,wet=1.2,dv=.5)
    boss("astraios",144,"D A Bm G D F#m G A Bm F#m G D Em G A A","D",DUR,R1,131,"T.tsS.tsT.tsS.SS",ch="x.x.xx.x",hv=.75,extra=[("p",.4,arp("D A Bm G D F#m G A Bm F#m G D Em G A A","01230123"))])
    boss("minikampf",152,"Am Am F G Am C G E Dm Am F G Dm F E E","A",MOLL,R3,141,"T.sTT.s.T.sTT.ss")
    boss("duell",92,"Dm Am Bb F Gm Dm A A","D",MOLL,[[2,1,1],[3,1]],151,"T.......t...T...",ch="x.......",bs="r:3 f:1",solo="f",zweit="h",wet=1.4,dv=.7)
    boss("flucht",176,"Em Em C C Am Am B B","E",MOLL,[[.5,.5,.5,.5,1,1],[1,1,2]],161,"TsTsTsTsTsTsTsSS",ch="xxxxxxxx",dv=1)
    c="F C Dm Bb F C Bb C Dm Am Bb F Gm Bb C F"
    song("wiese",100,16,[("p",.7,arp(c,"01321231")),("s",.38,pad(c)),("b",.5,low(c)),("f",.55,lied(c,"F",DUR,[[1,.5,.5,2],[1.5,.5,1,1],[1,1,1,1],[3,-1]],7,67,84))],("t..h..h.t..h.hh.",.35),wet=.8)
    c="Am Em F Dm Am G F E"
    song("moor",66,8,[("s",.6,pad(c)),("b",.6,low(c,"r:4")),("p",.5,arp(c,"03-1-2-0".replace("-","2"))),("f",.45,lied(c,"A",MOLL,[[-1,1.5,.5,1],[3,1]],9,67,81))],("t.......h.......",.4),wet=1.4)
    # Effekte
    T=lambda d:np.arange(int(d*SR))/SR
    nz=lambda d,lo,hi:hp(lp(R.normal(size=int(d*SR)),hi),lo)
    d=17;t=T(d)
    def loop(n,x,p): k=SR;x=x.copy();x[:k]=x[:k]*np.linspace(0,1,k)+x[-k:]*np.linspace(1,0,k);out(n,x[:-k],p,True)
    def tupf(x,n,f_): 
        for _ in range(n): i=int(R.uniform(.6,d-2.2)*SR);z=f_();x[i:i+len(z)]+=z
        return x
    def ruf(lo,hi,l,wob,rep=1,pause=.13,v=.12):
        q=R.uniform(lo,hi);o=np.zeros(int((l+pause)*rep*SR)+SR//4)
        for j in range(int(rep)): z=T(l);x=np.sin(2*np.pi*np.cumsum(q+wob*np.sin(z*38+j))/SR)*np.sin(np.pi*z/l)**2;p=int(j*(l+pause)*SR);o[p:p+len(x)]+=x
        return o*v*R.uniform(.5,1)
    wind=lambda c,per,a=.6:lp(R.normal(size=d*SR),c)*(1+a*np.sin(2*np.pi*t/per))
    loop("amb_wiese",tupf(tupf(wind(420,8)*.9,16,lambda:ruf(2400,3900,.09,600,R.integers(2,5))),10,lambda:ruf(4300,4600,.03,60,9,.03,.05)),.4)
    loop("amb_wald",tupf(tupf(wind(600,11)*1.1,9,lambda:ruf(1200,1700,.22,120,2,.16,.12)),7,lambda:nz(.05,900,3000)*.5),.4)
    loop("amb_moor",tupf(tupf(wind(260,13)*1.1,13,lambda:ruf(170,260,.16,30,3,.1,.35)),10,lambda:(lambda z:np.sin(2*np.pi*np.cumsum(260+z*2600)/SR)*np.exp(-z*22)*.25)(T(.16))),.42)
    loop("amb_schnee",lp(R.normal(size=d*SR),900)*(.5+.5*np.sin(2*np.pi*t/6.1))*1.3+hp(lp(R.normal(size=d*SR),1700),1100)*np.clip(np.sin(2*np.pi*t/8.5),0,1)*.9,.42)
    loop("amb_wasser",tupf(lp(R.normal(size=d*SR),520)*(.55+.45*np.sin(2*np.pi*t/4.2))*1.2+hp(lp(R.normal(size=d*SR),2600),900)*.12,26,lambda:(lambda z:np.sin(2*np.pi*np.cumsum(R.uniform(420,900)+z*2200)/SR)*np.exp(-z*26)*.18)(T(.14))),.4)
    loop("amb_wueste",lp(R.normal(size=d*SR),1100)*(.45+.4*np.sin(2*np.pi*t/7.3)+.15*np.sin(2*np.pi*t/2.9))*1.1+hp(R.normal(size=d*SR),5200)*np.clip(np.sin(2*np.pi*t/7.3),0,1)*.1,.4)
    loop("amb_himmel",tupf(lp(R.normal(size=d*SR),1500)*(.5+.4*np.sin(2*np.pi*t/9))*.7,12,lambda:(lambda z,q:np.sin(2*np.pi*q*z)*np.exp(-z*2.6)*.09)(T(1.6),R.choice([1046,1174,1318,1568,1760]))),.38)
    loop("amb_mystik",tupf(tupf(wind(300,12)*.8,14,lambda:(lambda z,q:np.sin(2*np.pi*q*z+2*np.sin(9*z))*np.exp(-z*2)*.09)(T(1.9),R.choice([660,784,988,1175]))),6,lambda:ruf(380,460,.5,16,1,.1,.18)),.4)
    loop("amb_kueste",tupf(lp(R.normal(size=d*SR),900)*(.25+.75*np.clip(np.sin(2*np.pi*t/5.4),0,1)**1.5)*1.5,9,lambda:ruf(1500,2000,.2,330,R.integers(2,4),.08,.12)),.42)
    x=sum(np.sin(2*np.pi*q*t+np.sin(2*np.pi*t/p)*2)*.16 for q,p in((55,7),(82.5,9),(110.8,11)));loop("amb_leere",tupf(x+wind(200,6)*.6,7,lambda:ruf(210,320,1.1,24,1,.1,.2)),.42)
    feuer()
def feuer():
    """Kamin und Glut: warmes, tiefes Rauschen, nur ab und zu ein weicher Knacks. 45 s lang, damit man die Schleife nicht hört."""
    T=lambda l:np.arange(int(l*SR))/SR;G=np.random.default_rng(77);d=46;n=d*SR
    def langsam(f,tief): x=lp(np.repeat(G.normal(size=n//2000+2),2000)[:n],f);return np.clip(1+tief*x/x.std(),.15,2)
    def knack(c,l):
        z=T(l);x=lp(G.normal(size=len(z)),c)*np.exp(-z*G.uniform(60,140))*np.clip(z/.002,0,1);return x/abs(x).max()
    def bett(tief,hoch): return lp(G.normal(size=n),tief)*langsam(.35,.3)+hp(lp(G.normal(size=n),hoch),120)*langsam(1.2,.35)*.3
    def streu(x,zahl,laut,c0,c1):
        for _ in range(zahl):
            i=int(G.uniform(.5,d-1.5)*SR)
            for _ in range(G.integers(1,4)): z=knack(G.uniform(c0,c1),.09)*laut*G.uniform(.25,1)**1.5;x[i:i+len(z)]+=z;i+=int(G.uniform(.05,.3)*SR)
        return x
    def raus(name,x,rms):      # Pegel nach Durchschnitt, nicht nach dem lautesten Knacks
        k=SR;x=x-x.mean();x[:k]=x[:k]*np.linspace(0,1,k)+x[-k:]*np.linspace(1,0,k);x=x[:-k];x*=rms/np.sqrt((x**2).mean());out(name,x,abs(x).max(),True)
    b=bett(150,500);b/=np.sqrt((b**2).mean());raus("amb_fire",streu(b,16,3.2,500,1500),.016)
    b=bett(170,420);b/=np.sqrt((b**2).mean());raus("amb_asche",streu(b,12,2.6,450,1200),.045)
feuer() if "feuer" in sys.argv else los()
print(sum(os.path.getsize(A+x) for x in os.listdir(A) if x.endswith(("ogg","wav")))//1024,"KB")
