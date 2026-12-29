"""Komponiert Musik und Klänge per Synthese (numpy). Alles eigenständig."""
import numpy as np,subprocess,os,re
from scipy.signal import butter,lfilter,fftconvolve
SR=32000;A="assets/audio/";R=np.random.default_rng(5)
N={n:i for i,n in enumerate("C C# D D# E F F# G G# A A# B".split())}
def f(n):
    m=re.match(r"([A-G]#?)(\d)",n);return 440*2**((N[m[1]]+12*int(m[2])-57)/12)
def lp(x,c): b,a=butter(2,min(.95,c/(SR/2)));return lfilter(b,a,x)
def hp(x,c): b,a=butter(2,c/(SR/2),"high");return lfilter(b,a,x)
def env(n,at,rel):
    e=np.ones(n);a=min(n,int(at*SR));e[:a]=np.linspace(0,1,a);r=min(n,int(rel*SR));e[n-r:]*=np.linspace(1,0,r);return e
def strings(fr,d,v=1):
    n=int((d+.25)*SR);t=np.arange(n)/SR;x=sum((2*((fr*k*t+R.random())%1)-1) for k in(1,1.004,.996,1.0075));return lp(x,900+fr*2.2)*env(n,.09,.3)*.13*v
def flute(fr,d,v=1):
    n=int((d+.08)*SR);t=np.arange(n)/SR;ph=2*np.pi*np.cumsum(fr*(1+.005*np.sin(2*np.pi*5.2*t)*np.clip(t*3,0,1)))/SR
    x=np.sin(ph)+.32*np.sin(2*ph)+.14*np.sin(3*ph)+lp(R.normal(size=n),2500)*.05;return x*env(n,.035,.1)*.3*v
def horn(fr,d,v=1):
    n=int((d+.12)*SR);t=np.arange(n)/SR;x=sum(np.sin(2*np.pi*fr*k*t)*np.exp(-k*.42)*np.clip(t*(14-k),0,1) for k in range(1,9));return x*env(n,.05,.14)*.42*v
def harp(fr,d,v=1):
    n=int(1.5*SR);p=int(SR/fr);b=lp(R.uniform(-1,1,p),5200);y=np.zeros(n);y[:p]=b
    for i in range(p,n,p): 
        m=min(p,n-i);pr=y[i-p:i];y[i:i+m]=(.5*(pr+np.roll(pr,1))*.994)[:m]
    return y*env(n,.002,.4)*.85*v
def bass(fr,d,v=1):
    n=int((d+.05)*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*fr*t)+.4*np.sin(4*np.pi*fr*t)+.15*np.sin(6*np.pi*fr*t))*np.exp(-t*1.3)*env(n,.01,.06)*.42*v
def drum(k,v=1):
    n=int(.5*SR);t=np.arange(n)/SR
    if k=="t": x=np.sin(2*np.pi*(62*t+ 5*(1-np.exp(-t*30))))*np.exp(-t*7)+lp(R.normal(size=n),500)*np.exp(-t*25)*.6
    elif k=="s": x=hp(lp(R.normal(size=n),5000),700)*np.exp(-t*17)*.5+np.sin(2*np.pi*185*t)*np.exp(-t*25)*.4
    else: x=hp(R.normal(size=n),6000)*np.exp(-t*55)*.22
    return x*.75*v
I=dict(s=strings,f=flute,h=horn,p=harp,b=bass)
def ir():
    n=int(1.5*SR);t=np.arange(n)/SR;return lp(R.normal(size=n)*np.exp(-t*4.2),3800)*.05
def song(name,bpm,bars,tracks,drums=None,beats=4,wet=.5):
    q=60/bpm;L=int(bars*beats*q*SR);o=np.zeros(L*2+SR*4)
    for ins,vol,txt in tracks:
        t=0.
        for tok in txt.replace("|"," ").split():
            n,d=tok.split(":") if ":" in tok else (tok,"1");d=float(d)
            if n!="-":
                for k in n.split("+"):
                    x=I[ins](f(k),d*q*.96,vol);i=int(t*q*SR);o[i:i+len(x)]+=x
            t+=d
        assert abs(t-bars*beats)<.01,(name,ins,t,bars*beats)
    if drums:
        P,vol=drums;s=len(P)
        for bar in range(bars):
            for i,c in enumerate(P):
                if c!=".": x=drum(c.lower(),vol*(1 if c.isupper() else .55));p=int((bar*beats+i*beats/s)*q*SR);o[p:p+len(x)]+=x
    w=fftconvolve(o,ir())[:len(o)];o=o+w*wet
    o[:L]+=o[L:2*L];o=o[:L]  # nahtlose Schleife
    out(name,o,.62,True)
def out(name,x,pk=.8,ogg=False):
    x=np.tanh(x/np.max(abs(x))*1.15)/np.tanh(1.15)*pk;d=(x*32767).astype("<i2").tobytes()
    ext="ogg" if ogg else "wav";c=["-c:a","libvorbis","-q:a","4"] if ogg else []
    subprocess.run(["ffmpeg","-y","-loglevel","error","-f","s16le","-ar",str(SR),"-ac","1","-i","-",*c,A+name+"."+ext],input=d,check=True)
CH={"C":"C3 G3 C4 E4","Dm":"D3 A3 D4 F4","Em":"E3 B3 E4 G4","F":"F3 C4 F4 A4","G":"G3 D4 G4 B4","Am":"A3 E4 A4 C5","Bb":"A#3 F4 A#4 D5","E":"E3 B3 E4 G#4","A":"A3 E4 A4 C#5","D":"D3 A3 D4 F#4","Bm":"B3 F#4 B4 D5","Gm":"G3 D4 G4 A#4","Eb":"D#3 A#3 D#4 G4","Cm":"C3 G3 C4 D#4","Ab":"G#3 D#4 G#4 C5","F#m":"F#3 C#4 F#4 A4"}
def arp(cs,pat="01232321"): return " ".join(CH[c].split()[int(i)]+":0.5" for c in cs.split() for i in pat)
def pad(cs,b=4): return " ".join("+".join(CH[c].split()[1:])+f":{b}" for c in cs.split())
def low(cs,p="r:2 r:1 f:1"):
    o=[]
    for c in cs.split():
        r,q=CH[c].split()[:2];dn=lambda n:n[:-1]+str(int(n[-1])-1)
        o+=[p.replace("r",dn(r)).replace("f",dn(q))]
    return " ".join(o)
def go():
    c="Am F C G Am F G Em F G Am Am Dm F E E"
    song("title",76,16,[("p",.5,arp(c)),("s",.75,pad(c)),("b",.6,low(c,"r:4")),
     ("h",.62,"- :4".replace(" ","")+" -:4 E4:2 G4:2 B4:3 A4:1 C5:3 B4:0.5 A4:0.5 A4:2 C5:2 D5:3 B4:1 G4:4 A4:2 C5:2 B4:2 D5:2 E5:3 D5:0.5 C5:0.5 C5:4 F5:2 E5:1 D5:1 C5:2 A4:2 B4:4 G#4:4"),
     ("f",.32,"-:32 C5:2 F5:2 D5:2 G5:2 A5:4 E5:4 A5:2 G5:1 F5:1 E5:2 C5:2 E5:4 B4:4")])
    c="D Bm G A D Bm G A G A F#m Bm G Em A A"
    song("village",104,16,[("p",.6,arp(c,"02132321")),("s",.4,pad(c)),("b",.6,low(c)),
     ("f",.62,"F#5:1.5 E5:0.5 D5:1 A4:1 B4:1.5 C#5:0.5 D5:2 B4:1 D5:1 G5:1 F#5:1 E5:3 -:1 F#5:1.5 G5:0.5 A5:1 F#5:1 D5:1.5 E5:0.5 F#5:2 G5:1 F#5:1 E5:1 D5:1 C#5:3 -:1 "
      "B4:1 D5:1 G5:2 A5:1 G5:0.5 F#5:0.5 E5:2 F#5:1.5 E5:0.5 C#5:2 D5:3 -:1 B4:1 D5:1 G5:1 B5:1 A5:1 G5:1 E5:2 E5:1 F#5:1 G5:1 E5:1 A5:3 -:1")],("T..h..T.S..h..h.".replace("S","h"),.35))
    c="Em C D Bm Em C D D Am Em C G Am C D D"
    song("forest",112,16,[("p",.5,arp(c,"01230123")),("s",.55,pad(c)),("b",.7,low(c,"r:1.5 r:0.5 f:1 r:1")),
     ("h",.52,"E4:1.5 G4:0.5 B4:2 C5:1 B4:1 G4:2 A4:1.5 B4:0.5 A4:1 F#4:1 F#4:3 -:1 E4:1.5 G4:0.5 B4:2 E5:1.5 D5:0.5 C5:2 D5:1 C5:1 B4:1 A4:1 F#4:3 -:1 "+"-:32"),
     ("f",.5,"-:32 C5:1 E5:1 A5:2 G5:1.5 F#5:0.5 E5:2 E5:1 G5:1 C6:1 B5:1 B5:2 G5:2 A5:1.5 G5:0.5 E5:2 G5:1 E5:1 C5:1 E5:1 F#5:4 A5:2 F#5:2")],("T..hs.h.T.T.s.hh",.42))
    c="Cm Ab Fm Gm".replace("Fm","Eb")+" Cm Ab Bb Gm"
    song("temple",66,8,[("s",.7,pad(c)),("b",.6,low(c,"r:4")),("p",.42,arp(c,"0-3-2-1-".replace("-","3"))),("f",.36,"-:4 G5:3 D#5:1 -:4 D5:2 A#4:2 -:2 C5:1 D5:1 D#5:3 C5:1 F5:2 D5:2 -:4")],None,wet=1.1)
    c="Dm Dm Bb C Dm Dm Bb A Gm Dm Bb F Gm Bb A A".replace(" C "," F ")
    song("boss",148,16,[("s",.7," ".join("+".join(CH[x].split()[1:])+":0.5" + " -:0.5 "+"+".join(CH[x].split()[1:])+":0.5 "+"+".join(CH[x].split()[1:])+":0.5 -:0.5 "+"+".join(CH[x].split()[1:])+":0.5 -:0.5 "+"+".join(CH[x].split()[1:])+":0.5" for x in c.split())),
     ("b",.8,low(c,"r:0.5 r:0.5 r:0.5 f:0.5 r:0.5 r:0.5 f:0.5 r:0.5")),
     ("h",.72,"D4:2 F4:1 A4:1 G4:1.5 F4:0.5 E4:2 F4:2 D4:1 F4:1 A4:3 G4:1 D4:2 F4:1 A4:1 D5:3 C5:1 A#4:2 G4:1 A#4:1 A4:4 A#4:2 D5:2 A4:2 F4:2 A#4:1 C5:1 D5:1 F5:1 C5:4 D5:2 A#4:2 F5:2 D5:2 C#5:2 E5:2 A4:4")],("T.t.S.t.T.T.S.st",.8))
    CH.update({"F#":"F#3 C#4 F#4 A#4","B":"B3 D#4 F#4 B4","C#m":"C#3 G#3 C#4 E4","Fm":"F3 C4 F4 G#4","D7":"D3 A3 C4 F#4"})
    c="Bm G D A Bm G Em F#m G A Bm D G Em A A"
    song("mountain",96,16,[("s",.7,pad(c)),("b",.7,low(c,"r:2 r:0.5 f:0.5 r:1")),("p",.5,arp(c,"03230323")),
     ("h",.6,"F#4:3 A4:1 B4:3 A4:1 F#4:2 D4:2 E4:4 F#4:3 A4:1 D5:3 B4:1 G4:2 B4:2 A4:4 B4:3 D5:1 C#5:2 A4:2 D5:3 C#5:1 A4:4 B4:2 G4:2 G4:2 B4:2 C#5:2 B4:2 A4:4"),("f",.3,"-:32 D5:4 E5:4 F#5:4 A5:4 G5:4 E5:4 E5:4 C#5:4")],("T...h...T.h.h...",.5),wet=.8)
    c="G C G D Em C A D C G Am Em C D G G"
    song("snowtown",92,16,[("p",.75,arp(c,"02312032")),("s",.45,pad(c)),("b",.55,low(c)),
     ("f",.55,"B4:1 D5:1 G5:2 E5:1.5 D5:0.5 C5:2 B4:1 D5:1 G5:1 B5:1 A5:3 -:1 G5:1.5 F#5:0.5 E5:2 E5:1 D5:1 C5:2 C#5:1 E5:1 A5:2 F#5:3 -:1 E5:1 G5:1 C6:2 B5:1.5 A5:0.5 G5:2 A5:1 G5:1 E5:2 G5:3 -:1 E5:1 D5:1 C5:2 D5:1 E5:1 F#5:2 G5:4 -:4")],("h...h...h...h.h.",.4),wet=.8)
    c="Am F Dm E Am F Bb E"
    song("chrono",120,8,[("p",.6,arp(c,"0.1.2.1.".replace(".","3"))),("s",.65,pad(c)),("b",.6,low(c,"r:1 -:1 r:1 -:1".replace("-","f"))),("f",.4,"E5:3 C5:1 A4:4 D5:2 F5:2 E5:4 E5:3 G5:1 F5:2 C5:2 D5:2 A#4:2 B4:4")],("h.h.h.h.h.h.h.hs",.75),wet=.9)
    c="F Am Bb C F Dm Gm C Bb F Gm Dm Bb C F F"
    song("lake",88,16,[("p",.7,arp(c,"01232132")),("s",.5,pad(c)),("b",.5,low(c,"r:3 f:1")),
     ("f",.6,"A4:2 C5:2 E5:3 C5:1 D5:2 F5:2 E5:3 -:1 F5:2 A5:2 F5:2 D5:2 A#4:2 D5:2 C5:4 D5:1 F5:1 A#5:2 A5:2 F5:2 G5:1.5 F5:0.5 D5:2 F5:4 D5:2 F5:2 E5:2 G5:2 F5:4 -:4")],None,wet=.9)
    c="Em C Am B Em G F# B".replace("F#","Am")
    song("deep",72,8,[("s",.75,pad(c)),("b",.7,low(c,"r:4")),("p",.45,arp(c,"03231323")),("h",.42,"-:2 E4:2 G4:4 A4:2 E4:2 F#4:4 -:2 G4:2 B4:4 C5:2 A4:2 F#4:4")],None,wet=1.2)
    c="Cm Cm Ab Bb Cm Eb Ab G Fm Cm Ab Eb Fm Ab G G"
    song("boss2",160,16,[("s",.7," ".join(f"{q}:0.5 {q}:0.5 -:0.5 {q}:0.5 {q}:0.5 -:0.5 {q}:0.5 -:0.5" for q in("+".join(CH[x].split()[1:]) for x in c.split()))),("b",.85,low(c,"r:0.5 r:0.5 f:0.5 r:0.5 r:0.5 f:0.5 r:0.5 f:0.5")),
     ("h",.72,"C4:1.5 D#4:0.5 G4:2 F4:1 D#4:1 D4:2 D#4:2 G#4:2 G4:1 F4:1 A#4:2 C5:3 A#4:1 G4:4 G#4:2 C5:2 B4:2 G4:2 G#4:1.5 A#4:0.5 C5:2 D#5:2 C5:2 C5:1 A#4:1 G#4:2 G4:4 F4:1 G#4:1 C5:2 D#5:2 C5:2 D5:2 B4:2 G4:4"),("f",.3,"-:32 C5:4 G5:4 D#5:4 A#4:4 C5:4 D#5:4 D5:4 B4:4")],("T.sTt.S.T.sTt.Ss",.85))
    c="Dm Dm Bb A Dm Gm A A Dm F C Gm Bb Gm A A"
    song("ash",92,16,[("s",.75,pad(c)),("b",.8,low(c,"r:1.5 r:0.5 f:1 r:1")),("h",.6,"D4:3 E4:1 F4:2 E4:1 D4:1 D4:2 F4:2 E4:4 F4:2 A4:2 A#4:2 G4:2 A4:4 C#5:4 D5:3 A4:1 C5:2 A4:2 G4:2 E4:2 A#4:3 G4:1 F4:2 A#4:2 D5:2 A#4:2 A4:4 -:4"),("p",.3,arp(c,"03330333"))],("T...t.h.T.t.h.h.",.75),wet=.8)
    c="Gm Eb Bb F Gm Cm D D Eb Bb Cm Gm Eb F G G"
    song("glut",108,16,[("p",.65,arp(c,"02321232")),("s",.45,pad(c)),("b",.7,low(c)),("h",.5,"G4:1.5 A#4:0.5 D5:2 D#5:1 D5:1 A#4:2 F4:1.5 A#4:0.5 D5:2 C5:3 -:1 D5:1.5 C5:0.5 A#4:1 G4:1 G4:2 D#5:2 D5:4 F#4:3 -:1 G4:2 A#4:2 D5:2 F5:2 D#5:1.5 D5:0.5 C5:2 A#4:2 G4:2 G4:1 A#4:1 D#5:2 C5:2 A4:2 B4:4 -:4")],("T.h.s.h.T.h.s.hh",.6))
    c="Dm Bb Gm A Dm C Bb A"
    song("forge",126,8,[("s",.65,pad(c)),("b",.9,low(c,"r:0.5 r:0.5 -:0.5 r:0.5 f:0.5 r:0.5 -:0.5 r:0.5")),("h",.5,"D4:2 A4:2 A#4:1.5 A4:0.5 F4:2 G4:2 A#4:1 G4:1 A4:4 D5:2 A4:2 G4:1.5 E4:0.5 C4:2 D4:2 F4:2 C#4:4")],("T..sT.s.T..sTsS.",.9),wet=.7)
    c="E F E F Am G F E E Dm F E Am F E E"
    song("desert",96,16,[("p",.6,arp(c,"01230212")),("s",.5,pad(c)),("b",.6,low(c,"r:1.5 r:1 f:1.5")),("f",.6,"E5:2 F5:0.5 E5:0.5 D5:1 C5:3 A4:1 B4:1 C5:0.5 B4:0.5 G#4:2 A4:4 E5:1.5 F5:0.5 E5:1 C5:1 D5:1.5 C5:0.5 B4:2 A4:1 C5:1 A4:1 F4:1 G#4:4 B4:2 E5:2 F5:1.5 E5:0.5 D5:2 C5:1 A4:1 C5:2 B4:4 C5:1 E5:1 A5:2 A5:1 G5:0.5 F5:0.5 C5:2 E5:4 -:4")],("T..hT.h.s..hT.h.",.6))
    c="C Am F G C Em F G Am Em F C Dm F G C"
    song("oasis",84,16,[("p",.75,arp(c,"03212321")),("s",.4,pad(c)),("b",.5,low(c,"r:3 f:1")),("f",.55,"G4:1 C5:1 E5:2 E5:1 D5:1 C5:2 A4:1 C5:1 F5:2 D5:3 -:1 E5:1 G5:1 C6:2 B5:1 G5:1 E5:2 F5:1 A5:1 F5:2 G5:3 -:1 E5:2 C5:2 G5:2 E5:2 A5:1.5 G5:0.5 F5:2 E5:4 F5:1 D5:1 A4:2 C5:2 F5:2 D5:2 B4:2 C5:3 -:1")],("h..hs..hh..hs.h.",.4),wet=.8)
    c="Am F Dm E Am Dm E Am"
    song("tomb",64,8,[("s",.75,pad(c)),("b",.75,low(c,"r:4")),("p",.35,arp(c,"03331333")),("f",.4,"-:2 E5:1 F5:1 E5:4 -:2 D5:1 E5:1 G#4:4 A4:2 C5:2 D5:2 F5:2 E5:4 -:4")],("t.......t.....t.",.5),wet=1.3)
    c="G D Em C G D C D Em Bm C G Am C D D"
    song("sky",120,16,[("p",.6,arp(c,"01232321")),("s",.65,pad(c)),("b",.6,low(c)),("h",.5,"G4:1 B4:1 D5:2 A4:1 D5:1 F#5:2 G5:3 F#5:1 E5:4 D5:1 G5:1 B5:2 A5:3 F#5:1 G5:2 E5:2 F#5:4 G5:2 E5:1 G5:1 F#5:2 D5:2 E5:2 G5:1 E5:1 D5:4 C5:1 E5:1 A5:2 G5:2 E5:2 F#5:2 A5:2 D5:4"),("f",.28,"-:32 B5:4 B5:4 C6:4 B5:4 A5:4 G5:4 F#5:4 A5:4")],("T.h.h.h.T.hhs.h.",.5),wet=.8)
    c="C G Am F C G F F Dm Em F C Dm F G G"
    song("aerion",76,16,[("p",.8,arp(c,"02313202")),("s",.55,pad(c)),("b",.45,low(c,"r:4")),("f",.5,"E5:3 G5:1 D5:4 C5:2 E5:2 A5:4 G5:2 E5:1 C5:1 D5:4 F5:2 E5:1 D5:1 C5:4 A5:2 F5:2 G5:2 B5:2 A5:2 F5:2 G5:4 F5:2 A5:2 C6:2 A5:2 G5:4 -:4")],None,wet=1.1)
    c="Em D C B Em G Am B"
    song("storm",132,8,[("s",.7,pad(c)),("b",.75,low(c,"r:1 r:0.5 r:0.5 f:1 r:1")),("p",.5,arp(c,"03232323")),("h",.45,"E4:1.5 G4:0.5 B4:2 A4:2 F#4:2 G4:1.5 E4:0.5 C5:2 B4:4 E5:2 B4:2 D5:1.5 B4:0.5 G4:2 C5:2 E5:2 D#5:4")],("T.hhs.hhT.hTs.hh",.7),wet=.9)
    c="Em Am C Bm Em Am D Em"
    song("whisper",80,8,[("p",.6,arp(c,"03213231")),("s",.55,pad(c)),("b",.5,low(c,"r:4")),("f",.5,"-:1 B4:1 E5:2 D5:1 C5:1 A4:2 G4:2 C5:2 B4:3 -:1 E5:1 G5:1 F#5:2 E5:2 C5:2 D5:1.5 A4:0.5 F#4:2 G4:4")],None,wet=1.3)
    c="G Bm C D Em C Am D G Bm C Cm G D G G"
    song("moontown",72,16,[("p",.75,arp(c,"02313202")),("s",.45,pad(c)),("b",.45,low(c,"r:4")),("f",.5,"D5:2 B4:2 F#5:3 D5:1 E5:2 G5:2 F#5:4 G5:2 B5:2 A5:1 G5:1 E5:2 C5:2 E5:2 D5:4 D5:2 G5:2 F#5:2 B5:2 G5:2 E5:2 D#5:4 D5:2 B4:2 A4:2 F#4:2 G4:4 -:4")],None,wet=1.1)
    c="Dm Bb Gm A Dm F Gm A"
    song("souls",70,8,[("s",.8,pad(c)),("b",.7,low(c,"r:4")),("p",.4,arp(c,"03230323")),("f",.42,"A4:3 F4:1 D5:4 -:1 A#4:1 G4:2 C#5:4 D5:2 F5:2 C5:4 A#4:2 D5:2 C#5:4")],("t.......t.......",.5),wet=1.4)
    c="D G D A Bm G A D G D Em A D G A D"
    song("harbor",116,16,[("p",.65,arp(c,"02132132")),("s",.4,pad(c)),("b",.65,low(c)),("f",.55,"F#5:1 A5:1 F#5:1 D5:1 B4:1 D5:1 G5:2 F#5:1 E5:1 D5:1 F#5:1 E5:3 -:1 D5:1 F#5:1 B5:2 A5:1 G5:1 D5:2 E5:1 C#5:1 A4:2 D5:3 -:1 B4:1.5 D5:0.5 G5:2 F#5:1.5 D5:0.5 A4:2 G5:1 E5:1 B4:2 C#5:3 -:1 F#5:1 A5:1 F#5:1 D5:1 B4:1 D5:1 G5:2 E5:1 G5:1 C#5:2 D5:4")],("T.hhs.h.T.hhs.hh",.5))
    c="Cm Ab Fm G Cm Eb Bb G"
    song("void",84,8,[("s",.8,pad(c)),("b",.8,low(c,"r:3 f:1")),("h",.5,"C4:3 D#4:1 G#3:4 F4:2 G#4:2 G4:4 -:2 C5:2 A#4:3 G4:1 F4:2 D4:2 B3:4"),("p",.35,arp(c,"03330333"))],("T.......t...h...",.6),wet=1.2)
    c="Em C Am B Em G C B Am Em C G Am C B B"
    song("fortress",124,16,[("s",.75,pad(c)),("b",.85,low(c,"r:0.5 r:0.5 f:0.5 r:0.5 r:1 f:1")),("h",.62,"E4:1.5 F#4:0.5 G4:1 B4:1 C5:2 G4:2 A4:1.5 B4:0.5 C5:1 A4:1 B4:4 E5:2 B4:2 D5:1.5 C5:0.5 B4:2 G4:2 C5:2 B4:2 F#4:2 A4:2 C5:2 E5:2 B4:2 G4:2 E4:2 G4:4 A4:2 E5:2 C5:2 G4:2 F#4:2 B4:2 D#5:4")],("T..sT.t.T.tsT.ss",.8),wet=.8)
    c="Dm Bb F C Dm Bb Gm A Bb C Dm F Gm Bb A A"
    song("finale",152,16,[("s",.75," ".join(f"{q}:0.5 -:0.5 {q}:0.5 {q}:0.5 {q}:0.5 -:0.5 {q}:0.5 {q}:0.5" for q in("+".join(CH[x].split()[1:]) for x in c.split()))),("b",.85,low(c,"r:0.5 r:0.5 r:0.5 f:0.5 r:0.5 r:0.5 f:0.5 f:0.5")),("p",.35,arp(c,"01230123")),
     ("h",.75,"D4:1 F4:1 A4:2 D5:3 A#4:1 C5:2 A4:2 G4:4 D4:1 F4:1 A4:2 D5:2 F5:2 D5:2 A#4:2 C#5:4 D5:3 A#4:1 E5:3 C5:1 F5:2 D5:2 C5:4 A#4:2 D5:2 F5:2 D5:2 E5:2 C#5:2 A4:4")],("T.tsT.S.TttsT.SS",.9))
    c="C G Am F C G F G Am Em F C Dm F G C"
    song("ending",80,16,[("p",.7,arp(c)),("s",.75,pad(c)),("b",.6,low(c,"r:4")),("h",.5,"E4:2 G4:2 B4:3 A4:1 C5:4 A4:4 G4:2 E4:2 D4:2 G4:2 A4:2 C5:2 B4:4 C5:3 B4:1 G4:4 A4:2 F4:2 E4:4 D4:2 F4:2 A4:2 C5:2 B4:2 D5:2 C5:4"),("f",.4,"-:32 E5:4 G5:4 F5:4 E5:4 F5:4 A5:4 G5:4 E5:4")],None,wet=1.0)
    def jing(n,b,tr):
        q=60/b;o=np.zeros(SR*6)
        for ins,v,tx in tr:
            t=0
            for k in tx.split():
                a,d=k.split(":")
                if a!="-":
                    for z in a.split("+"): x=I[ins](f(z),float(d)*q,v);i=int(t*SR);o[i:i+len(x)]+=x
                t+=float(d)*q
        o+=fftconvolve(o,ir())[:len(o)]*.6;e=np.nonzero(abs(o)>1e-3)[0][-1];out(n,o[:e],.7,True)
    jing("j_item",150,[("h",.6,"G4:0.5 C5:0.5 E5:0.5 G5:2"),("p",.7,"C4:0.5 E4:0.5 G4:0.5 C5+E5:2")])
    jing("j_victory",132,[("h",.7,"D5:0.5 D5:0.5 D5:0.5 G5:1.5 F#5:0.5 G5:0.5 A5:3"),("s",.8,"G3+B3+D4:3 C4+E4+G4:1 D4+F#4+A4:3")])
    jing("j_over",70,[("s",.9,"A3+C4+E4:1.5 F3+A3+C4:1.5 E3+G#3+B3:2"),("f",.6,"E5:1.5 C5:1.5 B4:2")])
    jing("j_secret",170,[("p",.9,"B4:0.5 D5:0.5 F#5:0.5 A5:0.5 C#6:0.5 E6:1.5")])
    # Effekte
    def T(d): return np.arange(int(d*SR))/SR
    def nz(d,lo,hi): return hp(lp(R.normal(size=int(d*SR)),hi),lo)
    def e(t,k): return np.exp(-t*k)*np.clip(t*400,0,1)
    def sw(t,a,b): return np.sin(2*np.pi*np.cumsum(a+(b-a)*t/t[-1])/SR)
    t=T(.2);out("swing",nz(.2,900,5200)*np.sin(np.pi*np.clip(t/.16,0,1))**2,.42)
    t=T(.34);out("spin",nz(.34,700,4800)*abs(np.sin(np.pi*t/.17))**1.5*np.exp(-t*2),.5)
    t=T(.22);out("hit",nz(.22,200,3200)*e(t,28)+sw(t,210,70)*e(t,18),.75)
    t=T(.35);out("die",nz(.35,300,2600)*e(t,10)*.6+sw(t,420,60)*e(t,9),.6)
    t=T(.3);out("hurt",sw(t,300,120)*e(t,10)+nz(.3,300,2000)*e(t,20)*.7,.7)
    t=T(.35);out("block",sum(np.sin(2*np.pi*q*t)*e(t,k) for q,k in((820,14),(1310,18),(2240,26),(3170,30)))+nz(.35,2000,8000)*e(t,60),.5)
    t=T(.22);out("dodge",nz(.22,300,1800)*np.sin(np.pi*t/.22)**2,.45)
    t=T(.8);out("boom",nz(.8,30,900)*e(t,6)*1.6+sw(t,110,30)*e(t,5)+nz(.8,500,4000)*e(t,18)*.5,.9)
    t=T(.5);out("bow",sw(t,900,1700)*e(t,9)*.5+np.sin(2*np.pi*2640*t)*e(t,12)*.3+nz(.5,2000,7000)*e(t,25)*.4,.5)
    t=T(.28);out("arrow",nz(.28,1200,6000)*e(t,20),.4)
    t=T(.5);out("magic",sum(np.sin(2*np.pi*q*t+3*np.sin(2*np.pi*7*t))*e(t,6) for q in(392,587,784)),.45)
    t=T(.5);out("charge",sum(np.sin(2*np.pi*q*t)*e(np.maximum(t-i*.05,0),9)*(t>i*.05) for i,q in enumerate((784,1175,1568))),.38)
    def bell(n,qs,g,k,p): t=T(.14+g*len(qs)+.3);out(n,sum((np.sin(2*np.pi*q*(t-i*g))+.3*np.sin(4*np.pi*q*(t-i*g)))*np.exp(-np.maximum(t-i*g,0)*k)*(t>i*g) for i,q in enumerate(qs)),p)
    bell("coin",(1318,1760),.06,13,.35);bell("pickup",(880,1108),.05,14,.35);bell("heal",(523,659,784,1046),.07,9,.4);bell("save",(587,740,880,1174),.11,6,.4);bell("ui",(700,),.0,40,.22);bell("ok",(660,990),.045,20,.28);bell("back",(520,390),.05,22,.26);bell("no",(196,174),.09,13,.4)
    t=T(.6);out("chest",nz(.6,150,900)*e(t,9)+sw(t,120,190)*e(t,7)*.5,.55)
    t=T(.7);out("door",nz(.7,60,700)*(np.exp(-t*4)+.8*np.exp(-abs(t-.4)*30)),.65)
    t=T(.5);out("push",nz(.5,80,500)*np.sin(np.pi*t/.5),.5)
    t=T(.25);out("grass",nz(.25,2000,8000)*e(t,16),.35)
    t=T(.09);out("step",nz(.09,150,900)*e(t,50),.22)
    t=T(.8);out("roar",(sw(t,95,55)+.6*np.sign(sw(t,71,48))+nz(.8,80,900)*1.4)*np.sin(np.pi*t/.8)**.6,.8)
    # Umgebung (Schleifen)
    def loop(n,x,p): k=SR;x=x.copy();x[:k]=x[:k]*np.linspace(0,1,k)+x[-k:]*np.linspace(1,0,k);out(n,x[:-k],p,True)
    d=17;t=T(d);w=lp(R.normal(size=d*SR),420)*(1+.6*np.sin(2*np.pi*t/8))*1.2
    b=np.zeros(d*SR)
    for _ in range(15):
        i=int(R.uniform(1,d-2)*SR);fq=R.uniform(2200,3800)
        for j in range(R.integers(2,5)): z=T(.09);x=np.sin(2*np.pi*np.cumsum(fq+700*np.sin(z*60))/SR)*np.sin(np.pi*z/.09)**2;p=i+int(j*.13*SR);b[p:p+len(x)]+=x*R.uniform(.05,.16)
    loop("amb_out",w+b,.4)
    q=R.normal(size=d*SR);loop("amb_wind",lp(q,700)*(.5+.5*np.sin(2*np.pi*t/5.3))*1.6+hp(lp(q,1500),900)*np.clip(np.sin(2*np.pi*t/8),0,1)*.8,.42)
    x=lp(R.normal(size=d*SR),160)*1.8
    for _ in range(9):
        i=int(R.uniform(1,d-2)*SR);z=T(.5);x[i:i+len(z)]+=np.sin(2*np.pi*R.uniform(900,1500)*z)*np.exp(-z*18)*.12
    x+=fftconvolve(x,ir())[:len(x)]*.8;loop("amb_cave",x,.4)
go();print(sum(os.path.getsize(A+x) for x in os.listdir(A))//1024,"KB")
