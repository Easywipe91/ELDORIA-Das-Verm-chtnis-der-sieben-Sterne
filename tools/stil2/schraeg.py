"""Kael schräg von vorn (Zeile 0, blickt nach rechts unten) und schräg von hinten (Zeile 1, blickt nach rechts oben).
Ein Blatt je Rüstung (kael*_schraeg.png), 64 Spalten: 0-30 wie im Hauptblatt, 31-38 Gehen mit erhobener Klinge, 39-46 Rennen,
47-54 Gehen mit Klinge vorn, 55-63 Hieb (Posen wie Fig.hieb). Aufruf: python3 schraeg.py"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import figuren as fg,puppe,multiprocessing as mp
from rig import *
from frisuren import mass,Qf,straehnen,ZACK
from PIL import Image
AUS="assets/hd/sprites/"
# Klingenwinkel zur Blickrichtung und Handpunkte je Pose, player.gd (POSEN, HAND) benutzt dieselben Werte
WQ=((-2.2,-1.2,-.05,.95,1.9,0.,.25,-2.53,1.9),(-2.2,-1.3,-.05,.45,1.15,0.,.25,-1.41,1.15))
HQ=(((-6.2,14.),(4.2,12.2),(6.6,9.8),(1.,6.4),(-5.6,8.2),(5.2,10.6),(5.4,7.),(-6.2,14.8),(-5.4,7.8)),
    ((-7.2,11.2),(-4.8,17.2),(5.6,17.4),(8.,13.8),(7.8,10.2),(5.6,16.8),(7.4,13.6),(-6.4,15.2),(7.6,10.4)))
class Q(Fig):
    warp=0
    def _w(s,pts):
        """Rumpf um eine halbe Vierteldrehung drehen: Umrisse werden schmaler, Einzelheiten wandern um die Rundung"""
        if not s.warp: return pts
        x=[p[0] for p in pts];b=s.sw
        if max(x)>.55*b and min(x)<-.55*b: return [(q*.88,y) for q,y in pts]
        return [(b*.9*sin(np.clip(np.arcsin(np.clip(q/(b*1.08),-1,1))+s.warp,-1.5,1.5)),y) for q,y in pts]
    def A(s,pts,f,glatt=False,**k): Fig.A(s,s._w(pts),f,glatt,**k)
    def L(s,pts,ws,f,**k): Fig.L(s,s._w(pts),ws,f,**k)
    def bein(s,x0,th,kb,yo=0.,ton=0.):
        """Oberschenkelwinkel und Kniebeuge wie von der Seite, in die Schräge gekippt: nach vorn heißt auch nach unten (oder nach oben)"""
        dy=s.dy;s.dy=0;hy=s.HIP+dy+.3;L=4.1;g=th-kb;ty=-.2 if s.h==0 else .2;X=.76
        P=lambda f,h:(x0+f*X,h+f*ty*(1-h/9)+.75+yo*(1-h/9)-.4*(h/9))
        kf,kh=L*sin(th),hy-L*cos(th);ff,fh=kf+L*sin(g),max(kh-L*cos(g),0);k=P(kf,kh);f=P(ff,fh);f=(f[0],max(f[1],.45));hu=(x0,hy)
        s.L([hu,k,(k[0]+(f[0]-k[0])*.7,k[1]+(f[1]-k[1])*.7)],[3.4,2.95,2.4],"hose",ton=ton-.04)
        a=(k[0]+(f[0]-k[0])*.42,k[1]+(f[1]-k[1])*.42);s.L([a,(f[0],f[1]+.35)],[3.,2.6],"stiefel",rund=1.3,ton=ton-(.12 if s.h and kb>.8 else 0))
        if kb>1: s.L([(f[0],f[1]+.4),(f[0]-.9,f[1]+.4+(.9 if s.h==0 else .3))],[2.4,1.7],"stiefel",rund=1,ton=ton-.1)
        else: s.L([(f[0]-.2,f[1]+.2),(f[0]+1.25,f[1]+(-.12 if s.h==0 else .5))],[2.2,1.75],"stiefel",rund=1,ton=ton)
        s.L([(a[0]-1.35,a[1]+.1),(a[0]+1.35,a[1]+.1)],[1,1],"stiefel",ton=ton+.2,rund=.6);s.dy=dy
    def rumpf(s,sway=0.):
        s.ri=s.h;s.warp=.55 if s.h==0 else -.55;c=s.o.get("umhang")
        if s.h: s.o["umhang"]=None
        Fig.rumpf(s,sway);s.o["umhang"]=c;s.warp=0
        if c and s.h:
            b=s.sw*.88+1;Sh=s.SH;w=getattr(s,"wind",0.)
            s.A([(-3.2,Sh+.3),(2.4,Sh+.3),(b-.4,Sh-3),(b-1.0+sway-w,3.6),(b*.3+sway-w*1.4,2.5),(-.8+sway-w*1.6,3.1),(-b*.6+sway-w*1.8,2.3),(-b-1.3+sway-w*2,3.4),(-b-.7,Sh-3)],"umhang",rund=3)
            for x in(-2.6,-.7,1.4): s.D([(x*.7-.4,Sh-2),(x*1.25-.5+sway-w*1.5,3.6)],[.25,.6],"umhang",-.3)
    def schal(s,weh=0.):
        Sh=s.SH;g=getattr(s,"wind",0.)
        if s.h==0: s.ri=0;s.warp=.55;Fig.schal(s,weh);s.warp=0;s.D([(-1.2,Sh-.5),(1.2,Sh-1.0),(2.6,Sh-.5)],[.3,.5,.3],"tuch",-.3)
        else:
            s.L([(-1.8,Sh-.6),(-2.4-g*.8,Sh-3.2+g*.8),(-2.3-g*2.2+sin(weh)*.5,Sh-5.8+g*2.6)],[1.6,2,1.1],"tuch",ton=-.04);s.L([(-.4,Sh-.6),(-.5-g*.6,Sh-2.9+g*.6),(-.2-g*1.8+sin(weh+1)*.5,Sh-4.9+g*2)],[1.5,1.8,.9],"tuch",ton=.02)
            s.A([(-3.1,Sh+.9),(2.9,Sh+.9),(3.1,Sh-.6),(.6,Sh-1.2),(-3.2,Sh-.7)],"tuch",rund=1.2)
    def ende(s,weh=0.):      # Schalende hinter dem Rücken, schräg von vorn
        if s.h: return
        Sh=s.SH;g=getattr(s,"wind",0.);s.L([(-1.8,Sh),(-3.4,Sh-.9+g*.5),(-4.4-g*.8,Sh-2.6+g*1.7+sin(weh)*.4),(-4.9-g*1.9,Sh-4.6+g*3.2+sin(weh+1)*.8)],[1.8,1.8,2.,.9],"tuch",ton=-.12)
    def mantel(s,a=0.):
        if s.o.get("umhang") and s.h==0:
            Sh=s.SH-.75;b=s.sw*.88+1;g=getattr(s,"wind",0.);s.A([(-3.6,Sh+1),(2.4,Sh+1),(b-.5,Sh-4),(b-.4+a*.4,3.4),(b*.2,2.7),(-b*.5-g,2.6),(-b-1.8-g*2+a*.4,3.4),(-b-1.0-g*.6,Sh-4)],"umhang",ton=-.22)
    # --- Kopf
    def kopf(s,zu=False,weh=0.):
        hw,ki,top,hh,my=mass(s);k=s.k;q=Qf(s)
        if s.h==0:
            s.A([(-5.2,top-hh*.42),(-5.4,ki+hh*.3),(-4.0,ki+hh*.1),(-1,ki+hh*.12),(3.6,ki+hh*.2),(4.6,top-hh*.42),(0,top-hh*.2)],"haar",True,ton=-.3)
            s.L([(-3.5,my-.1),(-3.4,my-1.3)],[1.8,1.4],"haut",ton=-.08)
            s.A([(-3.3,my+1.6),(-3.1,my-1.7),(-1.5,ki+.8),(.8,ki),(2.4,ki),(3.9,ki+1.1),(4.6,my-1.4),(4.85,my-.2),(4.6,my+1.4),(3.2,top-2.4),(-2.2,top-2.4)],"haut",True,rund=2.6,flach=.35,ton=.16)
            y=my-hh*.05;dk=k["haar"][0];ir=hx(k["iris"])
            for x,b in((-.5,4),(3.,3)):
                if zu: s.P(x,y-.5,b,1,dk);continue
                s.P(x,y+1,b,1,dk);b==4 and s.P(x-.5,y+.5,1,1,dk);s.P(x,y+.5,b,4,"ffffff");i=x+(1 if b==4 else .5)
                s.P(i,y+.5,2,4,ir);s.P(i,y+.5,2,2,ir*.32+np.array([4,4,18]));s.P(i,y+.5,1,1,"ffffff");s.P(i,y-1,2,1,ir*.55+np.array([112,112,112]))
            s.P(0,y+2.2,3,1,k["haar"][1]);s.P(3.,y+2.2,3,1,k["haar"][1])
            s.P(2.5,y-1.7,1,1,k["haut"][1]);s.P(1.6,ki+hh*.1,2,1,"a04c40");s.P(1.1,ki+hh*.1+.5,1,1,"a04c40");s.P(2.6,ki+hh*.1+.5,1,1,"a04c40")
            s.P(-1.2,y-1.7,2,1,"f08c70",.5);s.P(3.7,y-1.7,1,1,"f08c70",.5)
            Z=[(x*(1.07 if x<0 else .95),v) for x,v in ZACK]
            s.A([q(*p) for p in Z+[(.95,.14),(.88,.0),(.76,.28),(.54,.04),(.4,.32),(.12,.02),(-.02,.32),(-.36,-.02),(-.44,.2),(-.6,-.02),(-.72,-.3),(-.92,-.12),(-.98,-.34)]],"haar",rund=3.2,ton=.02)
            straehnen(s,[(((-.4,.5),(-.72,.72),(-1.0,.86)),[1.9,1.5,.15],.14),(((-.02,.55),(.06,.85),(.12,1.06)),[1.9,1.5,.15],.16),(((.5,.5),(.62,.8),(.7,.96)),[1.8,1.4,.15],.1),(((-.8,.34),(-1.12,.34),(-1.4,.26)),[1.9,1.5,.15],.08),(((-.8,.1),(-1.0,.02),(-1.24,-.05)),[1.6,1.2,.15],.0),
              (((-.06,.62),(-.18,.32),(-.34,.04)),[1.9,1.5,.15],.17),(((.34,.66),(.24,.35),(.14,.08)),[1.8,1.4,.15],.15),(((.72,.6),(.64,.3),(.56,.1)),[1.5,1.2,.15],.1),
              (((.0,.8),(-.06,.36)),[.4,.2],-.5),(((.5,.8),(.4,.36)),[.4,.2],-.5),(((-.46,.7),(-.54,.2)),[.4,.2],-.5),(((.84,.66),(.78,.34)),[.35,.2],-.5),(((-.7,.56),(-.86,.1)),[.4,.2],-.45)])
        else:
            s.A([(1,my+2),(4.7,my+1.2),(4.75,my-.6),(4.3,my-2),(3.4,ki+.9),(1.4,ki+.5),(0,my)],"haut",True,rund=2.2,flach=.6,ton=.3)
            Z=[(x*(1.0 if x<0 else .98),v) for x,v in ZACK]
            s.A([q(*p) for p in Z+[(.9,.12),(.8,-.02),(.7,.14),(.6,-.06),(.5,-.38),(.34,-.24),(.14,-.5),(-.06,-.28),(-.28,-.55),(-.46,-.28),(-.68,-.48),(-.78,-.2),(-.96,-.32)]],"haar",rund=3.4)
            s.E(3.15,my-.75,.95,1.25,"haut",rund=.8,ton=.2);s.D([(3.2,my-.3),(3.1,my-1.2)],[.4,.3],"haut",-.3)
            straehnen(s,[(((-.2,.7),(-.55,.5),(-.96,.56)),[1,1.8,.2],.14),(((-.2,.7),(-.5,.2),(-.68,-.36)),[1,1.9,.2],.08),(((-.15,.7),(-.22,.2),(-.28,-.44)),[1,1.9,.2],.12),(((-.1,.7),(.1,.2),(.14,-.4)),[1,1.9,.2],.04),(((0,.7),(.4,.3),(.5,-.26)),[1,1.8,.2],.0),(((0,.72),(.6,.5),(1.05,.52)),[1,1.8,.2],.08),(((-.1,.75),(.05,1.05)),[1.4,.2],.14),(((-.25,.75),(-.5,.98)),[1.4,.2],.16),(((.2,.78),(.6,.96)),[1.4,.2],.1),
              (((-.3,.6),(-.42,-.2)),[.3,.4],-.42),(((-.02,.6),(-.04,-.2)),[.3,.4],-.42),(((-.5,.5),(-.82,0)),[.3,.4],-.42),(((.2,.5),(.36,-.05)),[.3,.4],-.42),(((.5,.5),(.8,.24)),[.3,.35],-.42)])
    # --- ein Bild
    def schulter(s,nah):      # vorn liegt der nahe Arm links im Bild, hinten rechts
        l=nah==(s.h==0);return (-s.sw*.74 if l else s.sw*.72,s.SH-.75-(0 if nah else -.15))
    def bild(s,h,f):
        s.h=h;s.ri=h;s.warp=0;s.haende=[];s.z=Puppe();s.dx=s.dy=0.;s.st=[];s.wind=0.;Sh=s.SH-.75;kd=0
        if f>=55: return s.hieb(f-55)
        if 17<=f<=20: s.ri=2;return Fig.rolle(s,2,f-17)
        ruh=1<=f<=8;ren=39<=f<47;la=31<=f<39 or 47<=f<55;sc=f==14 or 23<=f<31;geh=ruh or ren or la or 23<=f<31;ha=9<=f<=13
        i=f-1 if ruh else f-39 if ren else f-31 if 31<=f<39 else f-47 if f>=47 else f-23 if f>=23 else 0;ph=i/8*2*pi
        s.dy=(.7*(abs(cos(ph))<.72) if geh else (-.35 if f==21 else 0))-(.6 if sc else 0);amp=.66*(.8 if sc else 1)
        if ruh: amp*=.64;s.dy=GB[i];kd=-s.dy*.2
        if ren: amp*=1.2;s.dy=RB[i];kd=RB[(i-1)%8]*.35-RB[i]*.35-.25
        if f==16: s.dy=.5
        knie=.85 if ruh else 1.75 if ren else 1.3;leg=lambda q:(amp*cos(q)+(.04 if ruh else .08),.12+knie*max(0,-sin(q)) if sin(q)<0 else .07)
        g=1 if h==0 else -1;b=1.0 if geh and not sc else 1.45;fern,nah=b*g,-b*g      # Hüften
        FB,NB=((leg(ph+pi),leg(ph)) if geh else ((-.42,.1),(.42,.25)) if f==14 else ((-.45,.7),(.55,.3)) if f==16 else ((-.5,.1),(.5,.3)) if ha else ((-.06,.02),(.06,.02)))
        if h==0 and not geh and f not in(0,15,21,22): FB,NB=NB,FB      # breiter Stand statt gekreuzter Beine
        s.bein(fern,*FB,yo=.55,ton=-.16);s.bein(nah,*NB,yo=0)
        s.dx=.55 if ren else .5 if sc else -.9 if f==16 else 0;s.wind=.3 if ruh else 1. if ren else .7 if geh else .3 if 9<=f<=16 else 0.
        fs,ns=s.schulter(False),s.schulter(True);aus=-.55*g;ty=-.12 if h==0 else .12
        def ew(q,S,o):
            th,be=(.34*cos(q)-.04,.28+.14*cos(q)) if ruh else (.95*cos(q)-.2,1.15+.45*cos(q));X=.78
            e=(3.05*sin(th),-3.05*cos(th));k=(e[0]+2.85*sin(th+be),e[1]-2.85*cos(th+be));return S,(S[0]+e[0]*X+o,S[1]+e[1]+e[0]*ty),(S[0]+k[0]*X+o*.8,S[1]+k[1]+k[0]*ty)
        ruhe=lambda S,o:(S,(S[0]+o-.1,S[1]-3.05),(S[0]+o*.8+.25,S[1]-5.95))
        V=[];H=[];hd=lambda x,y:(x-s.dx,y-s.dy)      # V: vor dem Rumpf, H: dahinter
        if ruh or ren: H.append((ew(ph,fs,-aus),-.2));V.append((ew(ph+pi,ns,aus),0))
        elif la:
            p=8 if f>=47 else 7;k=hd(*HQ[h][p])
            if h==0: V.append(((ns,s.knick(ns,k,-1 if p==7 else 1),k),0));H.append((ruhe(fs,-aus),-.2))
            elif p==7: V+=[((fs,s.knick(fs,k,1),k),0),(ruhe(ns,aus),0)]
            else: H.append(((fs,s.knick(fs,k,-1),k),-.05));V.append((ruhe(ns,aus),0))
        elif sc:
            if h==0: H.append(((fs,(fs[0]+1.2,Sh-2.4),(4.4,Sh-3.6)),-.1));V.append(((ns,(ns[0]+.6,Sh-3),(2.2,Sh-4.4)),0))
            else: H+=[((fs,(-2,Sh-1),(2,Sh+.4)),-.1),((ns,(ns[0]+1.4,Sh-1.6),(5.2,Sh+.2)),-.02)]
        elif f==15: [H.append(((S,(S[0]+o*2.6,Sh+2.6),(S[0]+o*2.6,Sh+7.4)),0)) for S,o in((fs,g),(ns,-g))]
        elif f==16: V+=[((ns,(ns[0]-2.2*g,Sh-.4),(ns[0]-3.8*g,Sh+2)),0)];H.append(((fs,(fs[0]+2.2*g,Sh),(fs[0]+3.8*g,Sh+2.2)),-.1))
        elif ha:
            w=(pi/4 if h==0 else -pi/4)+SW0+(SW1-SW0)*(f-9)/4;k=hd(cos(w)*8.4,12-sin(w)*6.6);hint=sin(w)<-.15;S=ns if (cos(w)>-.2)==(h==1) or h==0 else fs;an=fs if S is ns else ns
            (H if hint else V).append(((S,s.knick(S,k,1 if k[0]>S[0] else -1),k),-.05 if hint else 0));(V if an is ns else H).append((ruhe(an,aus if an is ns else -aus),0 if an is ns else -.2))
        else: H.append((ruhe(fs,-aus),-.2));V.append((ruhe(ns,aus),0))
        s.mantel(sin(ph) if geh else 0);s.ende(ph if geh else 0)
        for q,t in H: s.arm(*q,ton=t)
        s.rumpf(-(.25 if ruh else .7)*geh*(.6+.4*sin(ph)))
        if h==1 or not (la or ha or sc): [s.arm(*q,ton=t) for q,t in V]
        s.schal(ph if geh else 0);d=s.dy;s.dy+=kd-(.3 if sc else 0);x=s.dx;s.dx+=.3 if ren else 0;s.kopf(f==22);s.dy=d;s.dx=x
        if h==0 and (la or ha or sc): [s.arm(*q,ton=t) for q,t in V]
        return s.fertig()
    def fertig(s):
        a=raster(s.z,2)
        for x,y,w,h,c,al in s.st: px(a,x,y,w,h,c,al)
        return a
    def hieb(s,i):
        h=s.h;g=1 if h==0 else -1;Sh=s.SH-.75;s.dy=(-.5,-.3,-1.6,-1.4,-1.,1.,-2.8,-1.2,-1.4)[i];lx=(-1.2,-.4,1.8,1.7,1.,.3,2.2,-1.1,.5)[i]
        FB,NB=(((-.45,.25),(.35,.3)),((-.55,.1),(.55,.5)),((-.95,.12),(.95,.9)),((-.95,.15),(.92,.9)),((-.8,.2),(.75,.75)),((.3,1.6),(1.05,1.7)),((-1.05,.35),(1.15,1.4)),((-.6,.45),(.65,.8)),((-.65,.45),(.7,.85)))[i]
        if h==0: FB,NB=NB,FB
        s.bein(1.45*g,*FB,yo=.55,ton=-.16);s.bein(-1.45*g,*NB);s.dx=lx;s.wind=(.2,.5,1.1,.9,.5,1.1,.9,.25,.25)[i];fs,ns=s.schulter(False),s.schulter(True)
        k=(HQ[h][i][0]-lx,HQ[h][i][1]-s.dy);hint=h==1 and i not in(0,7);S=ns if h==0 else fs;an=fs if h==0 else ns
        s.mantel(-s.wind);s.ende(-1.)
        if h==0: fr=(an,(an[0]+1.6,Sh-2.2),(an[0]+2.6,Sh-3.4)) if i in(0,1,7) else (an,(k[0]*.6+an[0]*.4+1,Sh-3),(k[0]+1.0,k[1]+.4)) if i==6 else (an,(an[0]+1.5,Sh-2.4),(an[0]+1.9,Sh-4.9))
        else: fr=(an,(an[0]+1.5,Sh-2.3),(an[0]+2.4,Sh-3.8)) if i in(0,1,7) else (an,(an[0]+1.7,Sh-1.7),(an[0]+2.2,Sh+.8)) if i==6 else (an,(an[0]+.9,Sh-2.8),(an[0]+.2,Sh-5.5))
        arm=(S,s.knick(S,k,(-1 if i in(0,7) else 1 if i in(3,4,8) else -1) if h==0 else (1 if i in(0,7) else -1)),k)
        if h==0: s.arm(*fr,ton=-.16)
        if hint: s.arm(*arm,ton=-.05)
        s.rumpf((.7,.2,-1.1,-1.,-.6,-.4,-1.2,.4,-.2)[i])
        if h==1: s.arm(*fr); 
        if h==1 and not hint: s.arm(*arm)
        s.schal(-1.);d=s.dy;s.dx=lx+(-.2,.1,.7,.7,.4,.2,.9,.1,.3)[i];s.dy+=(0,0,-.3,-.4,-.2,0,-.6,-.2,-.2)[i];s.kopf();s.dx=lx;s.dy=d
        if h==0: s.arm(*arm)
        return s.fertig()
def neu(a,t,c): k=fg.kael(a,t,c);k.__class__=Q;return k
def mach(j):
    a,t,c=j;n="kael"+("_"+a if a else "")+("_tide" if t else "")+("_cape" if c else "")+"_schraeg";L=neu(*j)
    Image.fromarray(np.concatenate([np.concatenate([L.bild(h,f) for f in range(64)],1) for h in(0,1)],0)).save(AUS+n+".png",optimize=True)
    open(AUS+n+".png.import","w").write(open(AUS+"kael_hieb.png.import").read().replace("kael_hieb.png",n+".png"));return n
if __name__=="__main__":
    puppe.W=puppe.H=32;puppe.S=8
    with mp.Pool(2) as P_: print(len(list(P_.imap_unordered(mach,[(a,t,c) for a in fg.RU for t in(0,1) for c in(0,1)]))),"schräge Blätter")
