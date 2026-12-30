"""Alle kurzen Geräusche (seit 1.2.0): Holz, Metall, Stein und Fell aus Eigenschwingungen und gefiltertem Rauschen,
Stimmen aus Vokalformanten. Mehrere Fassungen je Klang (name_1, name_2 …), damit sich nichts maschinell wiederholt."""
import numpy as np,subprocess,glob,os
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;A="assets/audio/";R=np.random.default_rng(91)
T=lambda d:np.arange(int(d*SR))/SR
def filt(x,lo=None,hi=None,o=2):
    if lo: x=sosfilt(butter(o,lo/(SR/2),"high",output="sos"),x)
    if hi: x=sosfilt(butter(o,min(.98,hi/(SR/2)),output="sos"),x)
    return x
nz=lambda d,lo=None,hi=None,o=2:filt(R.normal(size=int(d*SR)),lo,hi,o)
def E(t,at,k): return np.clip(t/at,0,1)*np.exp(-np.maximum(t-at,0)*k)          # Anschlag, Ausklang
def glide(t,a,b,k=6): return np.sin(2*np.pi*np.cumsum(b+(a-b)*np.exp(-t*k))/SR)
def modes(t,fs,ks,vs,j=.012):                                                     # angeschlagener Körper
    return sum(v*np.sin(2*np.pi*q*(1+R.uniform(-j,j))*t+R.uniform(0,.6))*np.exp(-t*k) for q,k,v in zip(fs,ks,vs))
def sweep(d,f0,f1,bw=.5,shape=None):                                              # Rauschen mit wandernder Mitte: Luftzug
    t=T(d);x=np.zeros(len(t));n=24
    for i in range(n):
        c=f0*(f1/f0)**(i/(n-1));w=np.clip(1-abs(t/d*(n-1)-i),0,1);x+=nz(d,c*(1-bw/2),c*(1+bw/2),1)*w
    return x*(np.sin(np.pi*t/d)**2 if shape is None else shape(t/d))
IR=None
def room(x,wet=.12,d=.5,hi=4200):
    n=int(d*SR);t=np.arange(n)/SR;ir=filt(R.normal(size=n)*np.exp(-t*9/d*.8),200,hi);ir/=np.sqrt((ir**2).sum())
    y=np.concatenate([x,np.zeros(n-1)]);return y+fftconvolve(x,ir)*wet
def mix(*p):
    n=max(int(o*SR)+len(x) for o,x in p);y=np.zeros(n)
    for o,x in p: i=int(o*SR);y[i:i+len(x)]+=x
    return y
def out(name,x,rms):
    """Auf gleiche empfundene Lautstärke bringen: lauteste 50 ms bestimmen den Pegel."""
    x=x-x.mean();x=filt(x,35)
    y=filt(x,300,6000,1)+.35*x;w=int(.05*SR);m=np.sqrt(np.convolve(y*y,np.ones(w)/w,"same").max());x=x/m*rms*1.6
    p=abs(x).max()
    if p>.89: x=np.tanh(x/p*1.4)/np.tanh(1.4)*.89
    e=np.nonzero(abs(x)>4e-4)[0];x=x[:e[-1]+1] if len(e) else x
    a=min(40,len(x));x[:a]*=np.linspace(0,1,a);r=min(int(.012*SR),len(x));x[-r:]*=np.linspace(1,0,r)
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","s16le","-ar",str(SR),"-ac","1","-i","-",A+name+".wav"],input=(x*32767).astype("<i2").tobytes(),check=True)
def many(name,n,fn,rms):
    for i in range(n): out("%s_%d"%(name,i+1),fn(i),rms)
def pluck(q,d=.7,br=.5,k=6):                                                      # weiches Zupfen (Kalimba): Grundton, schnelle Obertöne
    t=T(d);return (np.sin(2*np.pi*q*t)*np.exp(-t*k)+.28*br*np.sin(2*np.pi*q*2.0*t)*np.exp(-t*k*2)+.16*br*np.sin(2*np.pi*q*5.4*t)*np.exp(-t*38))*np.clip(t/.003,0,1)+nz(d,300,1800)*np.exp(-t*150)*.05
hz=lambda m:440*2**((m-69)/12)
def wood(q,d=.25,k=30): t=T(d);return modes(t,[q,q*2.57,q*4.9,q*7.3],[k,k*1.5,k*2.4,k*3.5],[1,.5,.25,.12])*np.clip(t/.001,0,1)+nz(d,200,3000)*np.exp(-t*170)*.35
def metal(q,d=.8,k=7): t=T(d);return modes(t,[q,q*1.51,q*2.32,q*3.14,q*4.21,q*5.6],[k,k*1.2,k*1.6,k*2.2,k*3,k*4],[1,.7,.6,.4,.3,.2])*np.clip(t/.0008,0,1)
def thud(a=140,b=52,d=.3,k=16): t=T(d);return glide(t,a,b,28)*np.exp(-t*k)*np.clip(t/.002,0,1)

def saite(q,d=.9,hell=2600,daempf=.996,hart=.35):                               # gezupfte Darmsaite wie die Harfe in der Musik
    n=int(d*SR);P=SR/q;N=int(P);b=filt(R.uniform(-1,1,N*3),None,hell)[N:2*N];b=(b-b.mean())/abs(b).max();y=np.zeros(n+N+2);y[:N]=b*np.hanning(N)**hart
    for i in range(N,n,N):
        m=min(N,n-i);v=y[i-N:i];y[i:i+m]=((.5*v+.25*np.roll(v,1)+.25*np.roll(v,-1))*daempf)[:m]
    y=y[:n];t=T(d);return y[:len(t)]*np.clip(t/.004,0,1)*np.clip((d-t)/.08,0,1)+nz(d,250,1400)[:len(t)]*np.exp(-t*190)*.05
def flacker(n,f,tief=.6): x=filt(R.normal(size=n+SR),None,f)[SR:];return np.clip(1+tief*x/x.std(),.05,3)
def knister(d,n,ab):                                                                # einzelne Funken: kurze, dumpfe bis helle Knackser
    y=np.zeros(int((d+.05)*SR))
    for _ in range(n):
        o=d*R.random()**ab;k=int(o*SR);l=int(.03*SR);c=R.uniform(700,3200);x=filt(R.normal(size=l),c*.6,c*1.5)*np.exp(-np.arange(l)/SR*R.uniform(180,520));y[k:k+l]+=x/abs(x).max()*R.uniform(.15,1)**2
    return y
def tritt(koerper,k1,korn,kk,zeh=.055,zv=.4):                                      # Ferse, dann leiser der Ballen
    def einer(v): return filt(nz(.14,*koerper,2)*E(T(.14),.003,k1),60)*1.0*v+nz(.14,*korn,1)*E(T(.14),.004,kk)*.16*v+thud(105,58,.14,38)*.55*v
    return mix((0,einer(1)),(zeh+R.uniform(-.006,.006),einer(zv)))
VOK={"a":(750,1150,2500),"o":(470,850,2400),"e":(460,1850,2500),"u":(330,760,2200),"m":(260,950,2100)}
def silbe(q,vok,d=.085,hauch=.03,weich=1.0,rauh=0.0):
    """Eine gemurmelte Silbe: Grundton mit Formanten, runde Hüllkurve."""
    t=T(d);w=q*(1+.05*np.sin(np.pi*t/d)-.05*t/d)*(1+rauh*filt(R.normal(size=len(t)),None,90)*3);ph=2*np.pi*np.cumsum(w)/SR;x=np.zeros(len(t))
    for h in range(1,26):
        f=h*q
        if f>5200: break
        g=sum(a/(1+((f-c)/b)**2) for c,b,a in zip(VOK[vok],(95,120,190),(1,.5,.16)))+.10/h
        x+=np.sin(ph*h+h*.7)*g/h**(.35*weich)
    x+=nz(d,900,4200)*hauch*3
    return x*np.sin(np.pi*np.clip(t/d,0,1))**.8

def go():
    for old in glob.glob(A+"*.wav"): os.remove(old)
    # --- Gespräche: Stimmen je Alter und Art, Erzähler als leiser Federstrich
    for n,q,rau,hau,w,d in(("tief",112,.0,.02,1.2,.09),("mann",146,0,.02,1.15,.085),("frau",226,0,.04,1.25,.08),("kind",330,0,.03,1.3,.07),("alt",128,.05,.07,1.2,.1),("dunkel",82,.05,.06,1.0,.12),("geist",262,0,.16,1.6,.11)):
        for i,(v,st) in enumerate((("m",0),("o",2),("a",3),("e",0),("u",-2))): out("stimme_%s_%d"%(n,i+1),room(silbe(q*2**(st/12),v,d,hau,w,rau),.5 if n in("geist","dunkel") else .06,.7 if n in("geist","dunkel") else .15),.040)
    many("feder",3,lambda i:nz(.05,1800+300*i,5200)*E(T(.05),.012,60),.010)
    many("wuff",2,lambda i:glide(T(.13),420+60*i,190,22)*E(T(.13),.012,26)+nz(.13,300,1600)*E(T(.13),.01,34)*.6,.07)
    # --- Menü: Holz und Kalimba statt Piepsen
    many("ui",3,lambda i:saite(hz((62,64,60)[i]),.16,1500,.93,.6),.020)
    out("ok",room(mix((0,saite(hz(62),.8,2000)),(.045,saite(hz(69),.9,2200)*.9),(.09,saite(hz(74),1.0,2400)*.7)),.3,.8,3000),.042)
    out("back",room(mix((0,saite(hz(69),.6,1700,.985)*.8),(.06,saite(hz(62),.7,1500,.985))),.25,.7,2600),.034)
    out("no",mix((0,saite(hz(45),.22,700,.95)),(.11,saite(hz(44),.28,650,.95))),.048)
    out("save",room(mix(*[(i*.075,pluck(hz(m),.9,.7,5)) for i,m in enumerate((67,72,76,79,84))]),.35,.9),.065)
    # --- Aufheben
    many("coin",3,lambda i:room(mix((0,metal(2350+90*i,.35,17)*.6),(.045,metal(3130+120*i,.5,12))),.08),.050)
    out("pickup",room(mix((0,pluck(hz(76),.4,.6,12)),(.05,pluck(hz(81),.4,.6,11)),(.1,pluck(hz(88),.55,.6,9))),.2),.055)
    out("heal",room(mix(*[(i*.07,pluck(hz(m),1.0,.3,4.5)*(1-.07*i)) for i,m in enumerate((65,69,72,77,81))])+.0,.5,1.1),.060)
    # --- Schritte je Untergrund
    many("step_erde",4,lambda i:thud(95+8*i,48,.12,42)*.7+nz(.12,180,1100)*E(T(.12),.004,48),.021)
    many("step_gras",4,lambda i:nz(.13,1300+200*i,5200)*E(T(.13),.018,42)*.7+thud(80,45,.13,46)*.5,.019)
    many("step_stein",5,lambda i:room(tritt((170+15*i,620),62,(1100,3000),95),.10,.3,1800),.015)
    many("step_schnee",4,lambda i:nz(.17,700,3400)*E(T(.17),.03,30)*(1+.8*(R.random(int(.17*SR))>.985)),.022)
    many("step_sand",4,lambda i:nz(.16,900,4600)*E(T(.16),.03,32),.017)
    many("step_holz",5,lambda i:room(tritt((95+8*i,340),34,(500,1300),70,.06,.5)+0,.07,.2,900),.019)
    many("step_wasser",4,lambda i:nz(.2,350,2600)*E(T(.2),.02,24)+glide(T(.2),700+80*i,300,18)*E(T(.2),.03,28)*.25,.026)
    # --- Kampf
    many("swing",3,lambda i:sweep(.19+.015*i,700+80*i,2600+250*i,.9),.060)
    out("spin",mix((0,sweep(.24,600,2600,.9)),(.16,sweep(.24,700,3000,.9)),(.32,sweep(.3,800,2400,.9)*.8)),.075)
    many("hit",3,lambda i:thud(190+15*i,62,.2,24)+nz(.2,500,3200)*E(T(.2),.001,55)*.8+wood(240+20*i,.2,40)*.3,.120)
    many("hurt",2,lambda i:mix((0,thud(230,75,.28,15)),(.01,silbe(196+16*i,"o",.17,.1,.9,.03)*.6)),.110)
    out("die",room(mix((0,nz(.35,250,2400)*E(T(.35),.01,11)),(0,glide(T(.4),380,70,7)*E(T(.4),.01,9)*.6),(.08,nz(.35,2500,7000)*E(T(.35),.06,12)*.25)),.15),.085)
    many("block",3,lambda i:room(mix((0,metal(760+60*i,.45,13)),(0,wood(210,.2,30)*.9)),.12),.090)
    out("dodge",sweep(.24,380,1300,1.0),.045)
    out("bow",mix((0,wood(310,.14,42)*.6),(0,glide(T(.16),210,150,20)*E(T(.16),.002,26)*.7),(.015,sweep(.22,1500,3600,.7)*.8)),.065)
    many("arrow",2,lambda i:sweep(.2,3000-300*i,1200,.7),.045)
    many("spit",3,lambda i:mix((0,glide(T(.14),300+40*i,130,24)*E(T(.14),.004,26)),(.01,nz(.14,500,2200)*E(T(.14),.01,34)*.6)),.060)
    many("boom",2,lambda i:room(mix((0,thud(120,34,.8,5.5)*1.2),(0,nz(.9,40,700)*E(T(.9),.004,6)*1.5),(0,nz(.4,700,3500)*E(T(.4),.002,22)*.6),(.12,nz(.7,300,1500)*E(T(.7),.05,8)*.35*(1+(R.random(int(.7*SR))>.997)*5))),.3,1.0,1800),.170)
    out("donner",room(mix((0,nz(.25,300,2600)*E(T(.25),.002,20)*.7),(.05,nz(2.4,30,320)*E(T(2.4),.08,1.7)*2*(1+.5*np.sin(T(2.4)*17)*np.sin(T(2.4)*7.3)))),.4,1.4,900),.110)
    # --- Zauber
    out("magic",room(mix((0,sweep(.5,900,3200,.6)*.35),*[(.03*i,pluck(hz(m),.8,.35,5.5)*(.9**i)) for i,m in enumerate((69,76,81,85))]),.45,1.0),.070)
    out("charge",room(mix(*[(i*.05,pluck(hz(m),.7,.8,7)) for i,m in enumerate((81,86,93))]),.35,.8),.050)
    def feuer(i):
        d=1.1;t=T(d);n=len(t);h=np.clip(t/.07,0,1)*np.exp(-np.maximum(t-.12,0)*3.4)
        return mix((0,nz(d,70,420)*flacker(n,13,.55)*h*1.5),(0,nz(d,350,1300)*flacker(n,21,.6)*np.clip(t/.05,0,1)*np.exp(-t*5.5)*.55),(.04,knister(.85,26,1.5)*.55))
    many("feuer",2,feuer,.075)
    # --- Dinge
    out("chest",room(mix((0,wood(190,.2,26)*.8),(.05,glide(T(.32),150,255,5)*E(T(.32),.08,7)*.16*(1+np.sign(np.sin(2*np.pi*34*T(.32))))+nz(.32,300,1300)*E(T(.32),.1,8)*.25),(.33,wood(135,.3,20))),.2),.085)
    out("door",room(mix((0,wood(230,.12,45)*.6),(.05,nz(.35,250,1000)*E(T(.35),.12,7)*.25+glide(T(.35),190,240,4)*E(T(.35),.1,8)*.10*(1+np.sign(np.sin(2*np.pi*27*T(.35))))),(.36,thud(130,58,.35,14)+wood(120,.35,20)*.8)),.22),.085)
    out("push",nz(.55,90,620)*np.clip(T(.55)/.05,0,1)*np.clip((.55-T(.55))/.12,0,1)*(1+.5*filt(R.normal(size=int(.55*SR)),None,45)*9),.070)
    many("grass",3,lambda i:mix((0,sweep(.14,2200,4200,1.0)),(.05,nz(.2,1500+200*i,6000)*E(T(.2),.02,20)*.5)),.035)
    many("bruch",2,lambda i:mix((0,wood(260+30*i,.2,26)),*[(.02+R.random()*.16,wood(R.uniform(420,1500),.1,55)*R.uniform(.2,.6)) for _ in range(9)],(0,nz(.22,400,3800)*E(T(.22),.002,24)*.6)),.100)
    many("klopf",2,lambda i:mix((0,wood(200+16*i,.16,34)),(.13,wood(188+16*i,.16,34)*.8)),.055)
    out("lunte",nz(.5,2600,8000)*E(T(.5),.03,5)*(.7+.6*R.random(int(.5*SR))),.030)
    out("blatt",mix((0,sweep(.2,1500,3600,1.0)*.8),(.12,nz(.12,1600,5000)*E(T(.12),.01,34)*.6)),.030)
    out("splash",mix((0,nz(.6,300,3000)*E(T(.6),.015,8)),*[(.03+.07*i+R.random()*.03,glide(T(.12),R.uniform(500,800),R.uniform(900,1400),16)*E(T(.12),.01,32)*.32) for i in range(5)]),.080)
    # --- Tiere, Gegner, Bosse
    many("growl",3,lambda i:filt((lambda t:np.sign(glide(t,(105,128,92)[i],(74,86,62)[i],5))*.6+nz(.42,90,900)*1.1)(T(.42)),70,1300)*np.sin(np.pi*np.clip(T(.42)/.42,0,1))**.7*(1+.5*np.sin(2*np.pi*31*T(.42))),.085)
    many("geist",2,lambda i:room(sweep(.6,420+60*i,900,.35)*1.2+glide(T(.6),300+30*i,470,2.5)*np.sin(np.pi*T(.6)/.6)**2*.35*(1+.4*np.sin(2*np.pi*6*T(.6))),.6,1.0),.055)
    def roar(i):
        t=T(1.15);ph=np.cumsum((118-14*i)*np.exp(-t*.9)*(1+.07*filt(R.normal(size=len(t)),None,40)*12))/SR
        x=(2*(ph%1)-1)+.8*(2*((ph*.502)%1)-1);x=sum(filt(x,c*.75,c*1.3)*g for c,g in((330,1.3),(640,1),(1150,.5),(2300,.18)))+nz(1.15,150,1900)*.5
        return room(x*np.clip(t/.09,0,1)*np.clip((1.15-t)/.55,0,1)**1.3*(1+.35*np.sin(2*np.pi*23*t)),.35,1.0,2400)
    many("roar",2,roar,.150)
    t=T(2.4);out("glocke",room(modes(t,[330,660,794,990,1322,1785],[1.7,2.4,3,3.8,4.6,6.5],[1,.6,.35,.2,.28,.14],.001)*np.clip(t/.002,0,1),.3,1.2),.085)
if __name__=="__main__": go()
