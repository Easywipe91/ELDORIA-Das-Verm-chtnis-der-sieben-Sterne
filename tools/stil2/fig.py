import sys;sys.path.insert(0,'/home/claude/stil')
from puppe import *
PAL={"kael":dict(haar=["16163a","24306e","3a56a4","6a90d8","a8d0f8"],haut=["8c4434","cc7c54","f0ac7c","fcd0a4","ffe8c8"],tuch=["5c1430","9c2038","d83c40","f87058","ffa884"],kleid=["142c58","1f4a86","2f72b8","56a2dc","92d0f0"],hose=["241f3c","3a3458","58507c","7c74a0"],stiefel=["341a18","5c3020","8c5030","bc7c48","e0a868"],gurt=["40200f","70401c","a4682c","d09848"],gold=["9c6018","e0a830","ffe070","fff8c0"],iris="3c78d0",hemd=["8c8494","c0bcc8","e8e8ec","ffffff"]),
"lina":dict(haar=["5c1424","98282c","d04c3c","f07c54","ffb884"],haut=["944838","d08460","f4b48c","fcd8b4","ffeed4"],tuch=["a08868","dcc8a0","f8ecd0","ffffff"],kleid=["682850","9c4078","cc649c","ec94bc","ffc8dc"],hose=["6c5c64","a89898","dcd0cc","f8f4f0"],stiefel=["3c1c1c","683428","985438","c48050"],gurt=["40200f","70401c","a4682c","d09848"],gold=["9c6018","e0a830","ffe070","fff8c0"],iris="4c9450",hemd=["a89488","dcccbc","f8f0e4","ffffff"])}
SP=lambda pts:[(-x,y) for x,y in pts][::-1]
def figur(wer,hip=8.4,sh=15.6,kinn=15.4,top=27.2,hw=5.3,sw=4.1,ww=2.9,bein=1.75,arm=1.35,fein=1.,toene=1):
    c=PAL[wer];p=Puppe();A=lambda pts,f,**k:p.add(maske(pts,k.pop("glatt",True)),c[f],**k);ST=lambda pts,ws,f,**k:p.add(strang(pts,ws),c[f],**k)
    w=wer=="lina";hh=top-kinn;tail=sh-hip;tz=hip+tail*.32                                # tz = Taille
    if w:      # langes Haar hinten
        A([(-hw*1.12,top-hh*.35),(-hw*1.25,kinn+1),(-hw*1.18,sh-tail*.55),(-hw*.6,sh-tail*.75),(0,sh-tail*.4),(hw*.6,sh-tail*.75),(hw*1.18,sh-tail*.55),(hw*1.25,kinn+1),(hw*1.12,top-hh*.35),(0,top-1)],"haar",ton=-.28)
    else: # Schalende weht zur Seite
        ST([(1.5,sh-.4),(sw+1.2,sh-1.6),(sw+2.6,sh-3.6),(sw+4.2,sh-4.0)],[2.2,2.4,2.8,1.0],"tuch",ton=-.12)
    # Beine
    for s in(-1,1):
        x0=s*bein*.95;x1=s*(bein*1.05+.15);kn=hip*.52
        A([(x0-bein*.95,hip+1.2),(x0+bein*.95,hip+1.2),(x1+bein*.86,kn),(x1+bein*.72,hip*.24),(x1-bein*.72,hip*.24),(x1-bein*.86,kn)],"hose",ton=-.05)
        bo=hip*(.44 if not w else .36)
        A([(x1-bein*.92,bo),(x1+bein*.92,bo),(x1+bein*.84,1.6),(x1+bein*(1.05 if s<0 else 1.3),.7),(x1+bein*(.95 if s<0 else 1.25),0),(x1-bein*(.95 if s>0 else 1.25),0),(x1-bein*(1.05 if s>0 else 1.3),.7),(x1-bein*.84,1.6)],"stiefel",rund=1.4)
        if not w: A([(x1-bein*1.08,bo+.45),(x1+bein*1.08,bo+.45),(x1+bein*1.02,bo-.65),(x1-bein*1.02,bo-.65)],"stiefel",glatt=False,ton=.2,rund=.8)
    # Rock/Tunika
    sa=hip*(.62 if not w else .40);rb=ww+(.95 if not w else 1.9)
    if w: A([(-ww,tz),(ww,tz),(rb*.92,(tz+sa)/2),(rb+.35,sa),(rb*.4,sa-.55),(-rb*.4,sa-.55),(-rb-.35,sa),(-rb*.92,(tz+sa)/2)],"kleid",rund=3)
    else:
        A([(-ww,tz+.3),(ww,tz+.3),(rb,sa+.2),(rb*.45,sa-.35),(0,sa+1.35),(-rb*.45,sa-.35),(-rb,sa+.2)],"kleid",glatt=False,rund=2.4,ton=-.06)
    # Rumpf
    A([(-sw*.72,sh),(sw*.72,sh),(sw,sh-1.1),(ww+.25,tz+1),(ww,tz-.3),(-ww,tz-.3),(-ww-.25,tz+1),(-sw,sh-1.1)],"kleid",rund=3)
    if w:
        A([(-ww*.62,sh-1.4),(ww*.62,sh-1.4),(ww*.7,tz),(rb*.62,sa+.8),(-rb*.62,sa+.8),(-ww*.7,tz)],"hemd",glatt=False,ton=.04,rund=2.5,schatten=.3)
    else:
        ST([(-sw*.72,sh-.6),(ww*.7,tz+.6)],[.95,.95],"gurt",rund=.6)
    A([(-ww-.2,tz+.62),(ww+.2,tz+.62),(ww+.25,tz-.55),(-ww-.25,tz-.55)],"gurt" if not w else "tuch",glatt=False,rund=.7)
    if not w: A([(-.8,tz+.75),(.8,tz+.75),(.8,tz-.7),(-.8,tz-.7)],"gold",glatt=False,rund=.6,schatten=.2)
    # Arme
    for s in(-1,1):
        sx=s*(sw-.15);el=(s*(sw+.95),sh-(sh-hip)*.52);ha=(s*(sw+.65),hip+(.2 if s<0 else .5))
        ST([(sx,sh-1.1),el,ha],[arm*1.9,arm*1.75,arm*1.35],"kleid" if not w else "hemd",rund=1.3,ton=.04)
        ST([(el[0]*.45+ha[0]*.55,el[1]*.45+ha[1]*.55),ha],[arm*1.75,arm*1.6],"gurt" if not w else "hemd",rund=.9,ton=.05)
        ST([(ha[0],ha[1]-.5),(ha[0]-s*.12,ha[1]-1.25)],[arm*1.35,arm*1.15],"haut",rund=.9,ton=.05)
        ST([(sx*.93,sh-.85),(sx,sh-1.5)],[arm*1.9,arm*2.15],"kleid",rund=1.4,ton=.08)
    # Hals, Schal
    ST([(0,kinn+.8),(0,sh-.6)],[2.2,2.4],"haut",ton=-.3,kontur=False)
    if w: A([(-sw*.66,sh+.1),(-1,sh-1.5),(0,sh-1.9),(1,sh-1.5),(sw*.66,sh+.1),(0,sh-.6)],"tuch",rund=1)
    else:
        A([(-sw*.8,sh+.75),(0,sh+1.05),(sw*.8,sh+.75),(sw*.82,sh-.8),(sw*.3,sh-1.75),(-sw*.3,sh-1.75),(-sw*.82,sh-.8)],"tuch",rund=1.2)
        ST([(-sw*.7,sh-.25),(0,sh-.8),(sw*.7,sh-.2)],[.35,.5,.35],"tuch",ton=-.35,schatten=0,kontur=False)
    # Kopf
    my=kinn+hh*.42
    if not w: A([(-hw*1.02,top-hh*.42),(-hw*1.1,kinn+hh*.3),(-hw*.7,kinn+hh*.16),(hw*.7,kinn+hh*.16),(hw*1.1,kinn+hh*.3),(hw*1.02,top-hh*.42),(0,top-hh*.2)],"haar",ton=-.3)
    for s in(-1,1): ST([(s*hw*.94,my-.1),(s*hw*.93,my-hh*.1)],[1.5,1.1],"haut",ton=-.12)
    A([(-hw*.9,my+hh*.12),(-hw*.88,my-hh*.12),(-hw*.6,kinn+hh*.09),(-hw*.2,kinn),(hw*.2,kinn),(hw*.6,kinn+hh*.09),(hw*.88,my-hh*.12),(hw*.9,my+hh*.12),(hw*.6,top-hh*.2),(-hw*.6,top-hh*.2)],"haut",rund=2.6,flach=.35,ton=.16)
    # Haar oben und Strähnen
    pony=my+hh*.16;Q=lambda x,v:(x*hw,my+(top-my)*v)
    if not w:
        aus=[(-.98,-.16),(-1.3,-.06),(-1.1,.12),(-1.46,.26),(-1.14,.36),(-1.38,.62),(-.98,.6),(-1.02,.92),(-.62,.78),(-.42,1.08),(-.16,.88),(.12,1.2),(.32,.88),(.8,1.06),(.74,.74),(1.26,.8),(1.05,.5),(1.46,.4),(1.12,.24),(1.32,-.02),(.98,-.14),
             (.9,.16),(.74,.0),(.58,.26),(.3,.02),(.14,.3),(-.16,.04),(-.26,.32),(-.62,.02),(-.7,.24),(-.88,.04)]
        p.add(maske([Q(*q) for q in aus],False),c["haar"],rund=3.2,ton=.02)
        for a,b,z,t in(((-.5,.5),(-.75,.72),(-.98,.88),.16),((-.1,.55),(0,.85),(.1,1.12),.16),((.45,.5),(.6,.8),(.76,1.0),.1),((-.85,.3),(-1.1,.34),(-1.36,.27),.14),((-.3,.62),(-.4,.35),(-.6,.08),.17),((.12,.66),(-.02,.35),(-.14,.1),.15),((.62,.6),(.42,.3),(.3,.08),.1),((.85,.3),(1.15,.38),(1.36,.4),.02)):
            p.add(strang([Q(*a),Q(*b),Q(*z)],[1.9*hw/5.3,1.5*hw/5.3,.15]),c["haar"],rund=1.,ton=t,schatten=0,kontur=False)
        for a,b in(((-.2,.8),(-.28,.36)),((.34,.8),(.16,.36)),((-.66,.7),(-.72,.3)),((.78,.68),(.62,.32)),((-1.08,.4),(-.8,.44)),((1.05,.46),(.82,.5))):
            p.add(strang([Q(*a),Q(*b)],[.45,.2]),c["haar"],ton=-.5,schatten=0,kontur=False)
    else:
        aus=[(-1.04,-.1),(-1.14,.3),(-1.0,.72),(-.62,1.0),(0,1.1),(.62,1.0),(1.0,.72),(1.14,.3),(1.04,-.1),(.9,.1),(.7,.24),(.4,.28),(.0,.3),(-.4,.26),(-.72,.2),(-.9,.06)]
        p.add(maske([Q(*q) for q in aus]),c["haar"],rund=3.4)
        for a,b,z in(((.1,1.0),(-.5,.6),(-.86,.0)),((.14,1.0),(-.2,.6),(-.42,.1)),((.18,1.0),(.16,.6),(.02,.12)),((.22,1.0),(.52,.6),(.5,.1)),((.26,1.0),(.8,.6),(.88,.0))):
            p.add(strang([Q(*a),Q(*b),Q(*z)],[.8*hw/5.3,2.1*hw/5.3,.4]),c["haar"],rund=1.1,ton=.06,schatten=.3)
        for x in(-.78,-.42,-.02,.42,.74): p.add(strang([Q(x,.62),Q(x*1.06,.5)],[1.1,1.0]),c["haar"][2:],ton=.3,schatten=0,kontur=False)
        for s in(-1,1): ST([(s*hw*.98,my+hh*.15),(s*hw*1.13,kinn+.6),(s*hw*1.02,sh-tail*.35),(s*hw*.8,sh-tail*.55)],[1.7,2.3,2.0,.2],"haar",rund=1.2,schatten=.4)
    p.g=dict(my=my,kinn=kinn,hh=hh,hw=hw,top=top);p.c=c;p.w=w;return p
