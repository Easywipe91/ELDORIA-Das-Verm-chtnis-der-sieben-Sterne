"""Stil 2: Skelett für alle menschlichen Figuren. 31 Bilder je Richtung (vorn, hinten, Seite), 32x32 Spielpixel, doppelt fein.
Reihenfolge wie gen_figuren.py: 0 Stand, 1-8 Gehen, 9-13 Hieb, 14 Schild, 15 hochhalten, 16 getroffen, 17-20 Rolle, 21 Atmen, 22 Blinzeln, 23-30 Gehen mit Schild.
Eigene Blätter nur für Kael: 31-38 Gehen mit erhobener Klinge, 39-46 Rennen, 47-54 Gehen mit Klinge auf der anderen Seite."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import puppe,numpy as np
from puppe import *
puppe.W,puppe.H,puppe.S=32,32,8
import puppe as _p
SW0,SW1=-1.9,1.45
GB=[-.05,-.35,.05,.4]*2;RB=[-.1,-.9,.2,1.0]*2      # Auf und Ab beim Gehen und beim Rennen
sin,cos,pi=np.sin,np.cos,np.pi
def ramp5(*c):
    """Aus drei oder vier Tönen eine fünfstufige Reihe machen: kühler Schatten, warmes Licht."""
    c=[hx(q) if isinstance(q,str) else np.array(q,float) for q in c]
    if len(c)>=5: return c[:5]
    d=c[0]*.62+np.array([6,2,16]);h=np.clip(c[-1]*.72+np.array([84,80,68]),0,255)
    if len(c)==2: return [d,c[0],(c[0]+c[1])/2,c[1],np.clip(c[1]*.8+np.array([56,52,44]),0,255)]
    if len(c)==3: return [d,c[0],c[1],c[2],h]
    return [c[0]*.75,c[0],c[1],c[2],c[3]]
class Fig:
    HIP,SH,KINN,TOP,HW=8.4,15.2,15.0,26.3,5.2
    def __init__(s,k,art="tunika",frisur="zacken",**o): s.k=k;s.art=art;s.fr=frisur;s.o=o;s.sw=o.get("sw",3.9);s.ww=o.get("ww",2.8);o.get("kind") and s.klein()
    def klein(s): s.HIP,s.SH,s.KINN,s.TOP=6.4,12.3,12.2,23.5;s.sw-=.4;s.ww-=.2
    # --- Zeichenhilfen
    def A(s,pts,f,glatt=False,**k): s.z.add(maske([(x+s.dx,y+s.dy) for x,y in pts],glatt),s.k[f] if isinstance(f,str) else f,**k)
    def L(s,pts,ws,f,**k): s.z.add(strang([(x+s.dx,y+s.dy) for x,y in pts],ws),s.k[f] if isinstance(f,str) else f,**k)
    def D(s,pts,ws,f,ton=0.): s.L(pts,ws,f,ton=ton,schatten=0,kontur=False)
    def E(s,x,y,rx,ry,f,**k): t=np.linspace(0,2*pi,21)[:-1];s.A([(x+cos(q)*rx,y+sin(q)*ry) for q in t],f,**k)
    def P(s,x,y,w,h,c,al=1.): s.st.append((x+s.dx,y+s.dy,w,h,c,al))      # fertige Bildpunkte, kommen zuletzt
    # --- Beine
    def knochen(s,pts,ton=0.):
        for a,b in zip(pts[:-1],pts[1:]): s.L([a,b],[1.35,1.25],"haut",rund=.7,ton=ton)
        for q in pts[1:-1]: s.E(q[0],q[1],.95,.9,"haut",rund=.7,ton=ton+.05)
    def bein(s,sg,lift=0.,sp=0.,ton=0.):
        """von vorn oder hinten"""
        if s.art=="knochen": d=s.dy;s.dy=0;x=sg*(1.9+sp);s.knochen([(sg*1.5,s.HIP+d),(x,max((s.HIP+d)*.52,lift+2.8)),(x,lift+.9)],ton);s.L([(x-.3*sg,lift+.6),(x+.9*sg,lift+.5)],[1.4,1.2],"haut",rund=.6,ton=ton);s.dy=d;return
        dy=s.dy;s.dy=0;hy=s.HIP+dy;x0=sg*1.7;x1=sg*(1.95+sp);b=1.62;kn=max(hy*.5,lift+3.2);f="ruest" if s.art=="ruestung" else "hose"
        s.A([(x0-b,hy+1),(x0+b,hy+1),(x1+b*.92,kn),(x1+b*.74,lift+2),(x1-b*.74,lift+2),(x1-b*.92,kn)],f,ton=ton-.05)
        h=min(3.7,hy-lift-1.2) if s.art!="kleid" else 3
        s.A([(x1-b*.92,lift+h),(x1+b*.92,lift+h),(x1+b*.86,lift+1.5),(x1+b*(1.0 if sg<0 else 1.28),lift+.7),(x1+b*(.92 if sg<0 else 1.2),lift),(x1-b*(.92 if sg>0 else 1.2),lift),(x1-b*(1.0 if sg>0 else 1.28),lift+.7),(x1-b*.86,lift+1.5)],"stiefel",rund=1.3,ton=ton-(.18 if lift>1 and s.ri==1 else 0))
        if s.art in("tunika","ruestung"): s.A([(x1-b*1.06,lift+h+.45),(x1+b*1.06,lift+h+.45),(x1+b,lift+h-.6),(x1-b,lift+h-.6)],"stiefel" if s.art=="tunika" else "gold",ton=ton+.2,rund=.8)
        s.dy=dy
    def bein_s(s,hx_,th,kb,ton=0.):
        """von der Seite: Oberschenkelwinkel, Kniebeuge"""
        if s.art=="knochen":
            d=s.dy;s.dy=0;hy=s.HIP+d;kx,ky=hx_+4*sin(th),hy-4*cos(th);fx,fy=kx+4*sin(th-kb),max(.8,ky-4*cos(th-kb));s.knochen([(hx_,hy),(kx,ky),(fx,fy)],ton);s.L([(fx-.2,fy-.2),(fx+1.6,fy-.2+(.6 if kb>1 else 0))],[1.3,1.1],"haut",rund=.6,ton=ton);s.dy=d;return
        dy=s.dy;s.dy=0;hy=s.HIP+dy+.4;L=4.1*s.HIP/8.4;kx,ky=hx_+L*sin(th),hy-L*cos(th);fx,fy=kx+L*sin(th-kb),ky-L*cos(th-kb);fy=max(fy,.55);f="ruest" if s.art=="ruestung" else "hose"
        L=L*s.HIP/8.4 if 0 else L;s.L([(hx_,hy),(kx,ky),(kx+(fx-kx)*.7,ky+(fy-ky)*.7)],[3.3,2.9,2.3],f,ton=ton-.04)
        g=th-kb;ax,ay=kx+(fx-kx)*.42,ky+(fy-ky)*.42
        s.L([(ax,ay),(fx,fy+.35)],[2.9,2.5],"stiefel",rund=1.3,ton=ton)
        if kb>1: s.L([(fx,fy+.4),(fx-.4*cos(g)-1.2,fy+.4+1.0)],[2.3,1.5],"stiefel",rund=1,ton=ton-.1)
        else: s.L([(fx-.3,fy+.15),(fx+1.9*cos(min(.5,abs(g))),fy+.15+1.4*sin(max(0,g))*.8)],[2.1,1.5],"stiefel",rund=1,ton=ton)
        if s.art in("tunika","ruestung"): s.L([(ax-1.3,ay+.1),(ax+1.3,ay+.1)],[1,1],"stiefel" if s.art=="tunika" else "gold",ton=ton+.2,rund=.6)
        s.dy=dy
    # --- Arm: Schulter, Ellbogen, Hand
    def arm(s,sh,el,ha,ton=0.,hand=True):
        s.haende.append((ha[0]+s.dx,ha[1]+s.dy))      # für die Waffen (data/hand.json)
        if s.art=="knochen": s.E(sh[0],sh[1]-.3,1.1,1,"haut",rund=.8,ton=ton);s.knochen([sh,el,ha],ton);s.E(ha[0],ha[1]-.4,1.05,1.1,"haut",rund=.8,ton=ton+.05);return
        kl="hemd" if s.o.get("hemdarm") else "ruest" if s.art=="ruestung" else "kleid";w=1.0 if s.art!="kleid" else .88
        if s.art=="robe": s.L([sh,el,ha],[2.5,2.9,3.5],"kleid",rund=1.5,ton=ton+.04)
        else:
            s.L([sh,el,ha],[2.45*w,2.2*w,1.85*w],kl,rund=1.3,ton=ton+.04)
            m=(el[0]*.5+ha[0]*.5,el[1]*.5+ha[1]*.5);s.L([m,(ha[0]*.85+el[0]*.15,ha[1]*.85+el[1]*.15)],[2.35*w,2.15*w],{"tunika":"gurt","ruestung":"gold"}.get(s.art,kl),rund=.9,ton=ton+.05)
        d=np.array(ha,float)-np.array(el,float);d=d/max(.1,np.hypot(*d))
        if hand: s.L([ha,(ha[0]+d[0]*.8,ha[1]+d[1]*.8)],[1.9,1.6],"hand" if "hand" in s.k else "haut",rund=.9,ton=ton+.06)
        if s.art=="ruestung": s.E(sh[0],sh[1]+.1,1.9,1.55,"ruest",ton=ton+.14,rund=1.3);s.D([(sh[0]-1.3,sh[1]-.7),(sh[0]+1.3,sh[1]-.7)],[.4,.4],"gold")
        elif s.o.get("puff"): s.E(sh[0],sh[1]-.1,1.75,1.55,"kleid",ton=ton+.1,rund=1.3)
    # --- Rumpf von vorn und hinten
    def rumpf(s,sway=0.):
        if s.art=="knochen":
            H,Sh=s.HIP,s.SH-.75;b=1. if s.ri!=2 else .72;D_=["181018","2c2028","443440"]
            s.A([(-2.9*b,Sh),(2.9*b,Sh),(2.7*b,H+1),(-2.7*b,H+1)],D_,ton=-.2);r=3.4*b
            s.A([(-r,H+1),(r,H+1),(r*1.15,H-2.4),(r*.6,H-1.8),(r*.3,H-3.4),(-.2,H-1.8),(-r*.5,H-3),(-r*.8,H-1.6),(-r*1.15,H-2.6)],"kleid");s.A([(-2.7*b,H+1.4),(-.9*b,H+.6),(.9*b,H+.6),(2.7*b,H+1.4),(2.2*b,H-.3),(-2.2*b,H-.3)],"haut",True,rund=.8);s.L([(-.6 if s.ri==2 else 0,Sh+1),(-.4 if s.ri==2 else 0,H+1)],[1.1,1.1],"haut",rund=.5)
            for i,w_ in enumerate((3.5,3.6,3.2,2.6)):
                y=Sh-.3-i*1.3;w_*=b;s.L([(-w_,y-.5),(-w_*.5,y+.05),(0,y-.35),(w_*.5,y+.05),(w_,y-.5)],[.75,.85,.7,.85,.75],"haut",rund=.4,ton=.04)
            return
        H,Sh=s.HIP,s.SH;tz=H+(Sh-H)*.32;sw,ww=s.sw,s.ww;v=s.ri==0;a=s.art
        if a=="robe":
            s.A([(-sw*.8,Sh),(sw*.8,Sh),(sw+.3,Sh-1.4),(ww+1,tz),(ww+2.2,3),(ww+2.4+sway,.9-s.dy),(1.4,.3-s.dy),(-1.4,.3-s.dy),(-ww-2.4+sway,.9-s.dy),(-ww-2.2,3),(-ww-1,tz),(-sw-.3,Sh-1.4)],"kleid",rund=3.2)
            for x in(-2.6,-.9,1.1,2.7): s.D([(x*.8,tz),(x*1.35+sway*.6,1.4-s.dy)],[.25,.55],"kleid",-.3)
            s.A([(-ww-2.4+sway,1.9-s.dy),(ww+2.4+sway,1.9-s.dy),(ww+2.4+sway,.8-s.dy),(1.4,.2-s.dy),(-1.4,.2-s.dy),(-ww-2.4+sway,.8-s.dy)],"tuch",rund=.6)
            if v and s.o.get("bahn",1): s.A([(-1.1,Sh-1),(1.1,Sh-1),(1.5,1.4-s.dy),(-1.5,1.4-s.dy)],"tuch",rund=1,ton=-.06)
            s.A([(-ww-1,tz+.6),(ww+1,tz+.6),(ww+1.1,tz-.5),(-ww-1.1,tz-.5)],"gurt",rund=.6)
        elif a=="kleid":
            sa=H*.36;rb=ww+1.8
            s.A([(-ww,tz),(ww,tz),(rb*.9,(tz+sa)/2),(rb+.3+sway,sa-s.dy*.5),(rb*.4+sway,sa-.55-s.dy*.5),(-rb*.4+sway,sa-.55-s.dy*.5),(-rb-.3+sway,sa-s.dy*.5),(-rb*.9,(tz+sa)/2)],"kleid",True,rund=3)
            for x in(-1.8,0,1.9): s.D([(x*.7,tz-.6),(x*1.4+sway,sa+.6)],[.2,.5],"kleid",-.28)
            s.A([(-sw*.75,Sh),(sw*.75,Sh),(sw*.95,Sh-1.1),(ww+.15,tz+1),(ww,tz-.3),(-ww,tz-.3),(-ww-.15,tz+1),(-sw*.95,Sh-1.1)],"kleid",rund=3)
            if s.o.get("schuerze") and v: s.A([(-ww*.6,Sh-1.4),(ww*.6,Sh-1.4),(ww*.7,tz),(rb*.6+sway,sa+.8),(-rb*.6+sway,sa+.8),(-ww*.7,tz)],"hemd",rund=2.4,ton=.04,schatten=.3)
            s.A([(-ww-.15,tz+.6),(ww+.15,tz+.6),(ww+.2,tz-.5),(-ww-.2,tz-.5)],"tuch",rund=.6)
            if s.o.get("schuerze") and not v: s.E(-.9,tz,1.1,.75,"hemd",rund=.6);s.E(.9,tz,1.1,.75,"hemd",rund=.6)
            if s.o.get("stern") and v: s.A(st5(0,Sh-2.2,1.25),"gold",rund=.6)
        else:
            sa=H*.6;rb=ww+.9;f="kleid"
            s.A([(-ww,tz+.3),(ww,tz+.3),(rb+sway*.4,sa+.2),(rb*.45,sa-.4),(0,sa+(1.2 if v else -.1)),(-rb*.45,sa-.4),(-rb+sway*.4,sa+.2)],"tuch" if a=="ruestung" else f,rund=2.4,ton=-.06)
            f="ruest" if a=="ruestung" else "kleid"
            s.A([(-sw*.74,Sh),(sw*.74,Sh),(sw,Sh-1.1),(ww+.25,tz+1),(ww,tz-.3),(-ww,tz-.3),(-ww-.25,tz+1),(-sw,Sh-1.1)],f,rund=3)
            if a=="ruestung": s.D([(0,Sh-.6),(0,tz+1)],[.4,.4],"ruest",-.32)
            if s.o.get("weste"): s.A([(-sw*.7,Sh),(-1.1,Sh),(-.7,tz),(-ww,tz),(-ww-.2,tz+1)],"weste",rund=1.4);s.A([(sw*.7,Sh),(1.1,Sh),(.7,tz),(ww,tz),(ww+.2,tz+1)],"weste",rund=1.4)
            if s.o.get("schuerze") and v: s.A([(-ww*.75,Sh-1.6),(ww*.75,Sh-1.6),(ww*.9,tz),(rb*.8,sa+.2),(-rb*.8,sa+.2),(-ww*.9,tz)],"hemd",rund=2.4,ton=.02,schatten=.3)
            if s.o.get("riemen"): s.L([(-sw*.72,Sh-.6),(ww*.7,tz+.5)] if v else [(sw*.72,Sh-.6),(-ww*.7,tz+.5)],[.95,.95],"gurt",rund=.6)
            s.A([(-ww-.2,tz+.6),(ww+.2,tz+.6),(ww+.25,tz-.55),(-ww-.25,tz-.55)],"gurt",rund=.7)
            if v: s.A([(-.75,tz+.7),(.75,tz+.7),(.75,tz-.65),(-.75,tz-.65)],"gold",rund=.6,schatten=.2)
            z=s.o.get("zier")
            if z: z(s,sw,Sh,tz,v,ww)
        if s.o.get("umhang") and s.ri==1:
            b=sw+1.2;s.A([(-sw*.8,Sh+.3),(sw*.8,Sh+.3),(b+.2,Sh-3),(b+.7+sway,3.2),(b*.4+sway,2.3),(0+sway,3),(-b*.4+sway,2.3),(-b-.7+sway,3.2),(-b-.2,Sh-3)],"umhang",rund=3)
            for x in(-2.4,0,2.4): s.D([(x*.6,Sh-2),(x*1.3+sway,3.4)],[.25,.6],"umhang",-.3)
    def rumpf_s(s,sway=0.):
        if s.art=="knochen":
            H,Sh=s.HIP,s.SH-.75;b=1. if s.ri!=2 else .72;D_=["181018","2c2028","443440"]
            s.A([(-2.9*b,Sh),(2.9*b,Sh),(2.7*b,H+1),(-2.7*b,H+1)],D_,ton=-.2);r=3.4*b
            s.A([(-r,H+1),(r,H+1),(r*1.15,H-2.4),(r*.6,H-1.8),(r*.3,H-3.4),(-.2,H-1.8),(-r*.5,H-3),(-r*.8,H-1.6),(-r*1.15,H-2.6)],"kleid");s.A([(-2.7*b,H+1.4),(-.9*b,H+.6),(.9*b,H+.6),(2.7*b,H+1.4),(2.2*b,H-.3),(-2.2*b,H-.3)],"haut",True,rund=.8);s.L([(-.6 if s.ri==2 else 0,Sh+1),(-.4 if s.ri==2 else 0,H+1)],[1.1,1.1],"haut",rund=.5)
            for i,w_ in enumerate((3.5,3.6,3.2,2.6)):
                y=Sh-.3-i*1.3;w_*=b;s.L([(-w_,y-.5),(-w_*.5,y+.05),(0,y-.35),(w_*.5,y+.05),(w_,y-.5)],[.75,.85,.7,.85,.75],"haut",rund=.4,ton=.04)
            return
        H,Sh=s.HIP,s.SH;tz=H+(Sh-H)*.32;a=s.art;b=2.95
        if s.o.get("umhang"): s.A([(-1.6,Sh+.4),(.2,Sh+.2),(-1.4,tz),(-2.6-sway*.4,3.4),(-5.4-sway,3),(-4.6-sway*.6,7),(-3.2,Sh-2)],"umhang",rund=1.6)
        if a=="robe":
            s.A([(-b*.8,Sh),(b*.8,Sh),(b+.3,Sh-2),(b+.4,tz),(b+1.4,3),(b+1.6+sway*.5,.9-s.dy),(0,.3-s.dy),(-b-1.8+sway*.5,.9-s.dy),(-b-1.2,3),(-b-.2,tz),(-b-.2,Sh-2)],"kleid",rund=3)
            for x in(-1.6,.2,1.7): s.D([(x*.7,tz),(x*1.4+sway*.4,1.4-s.dy)],[.25,.55],"kleid",-.3)
            s.A([(-b-1.8+sway*.5,1.9-s.dy),(b+1.6+sway*.5,1.9-s.dy),(b+1.6+sway*.5,.8-s.dy),(0,.2-s.dy),(-b-1.8+sway*.5,.8-s.dy)],"tuch",rund=.6);s.A([(-b-.3,tz+.6),(b+.4,tz+.6),(b+.5,tz-.5),(-b-.4,tz-.5)],"gurt",rund=.6)
        elif a=="kleid":
            sa=H*.36;r=b+1.3;s.A([(-b*.9,tz),(b*.9,tz),(r+sway*.4,(tz+sa)/2),(r+.5+sway,sa),(0+sway*.5,sa-.5),(-r-.5+sway*.4,sa),(-r*.95,(tz+sa)/2)],"kleid",True,rund=3)
            for x in(-1.2,.9): s.D([(x*.7,tz-.5),(x*1.6+sway*.6,sa+.6)],[.2,.5],"kleid",-.28)
            s.A([(-b*.75,Sh),(b*.6,Sh),(b*1.05,Sh-2.2),(b*.9,tz-.3),(-b*.9,tz-.3),(-b*.95,Sh-2)],"kleid",rund=2.4)
            if s.o.get("schuerze"): s.A([(b*.3,Sh-1.6),(b*1.0,Sh-1.9),(b*.95,tz),(r+.2+sway,sa+.7),(b*.4+sway*.5,sa+.7),(b*.2,tz)],"hemd",rund=1.4,schatten=.3)
            s.A([(-b*.95,tz+.6),(b*.95,tz+.6),(b,tz-.5),(-b,tz-.5)],"tuch",rund=.6)
            if s.o.get("schuerze"): s.E(-b-.2,tz+.1,.8,1.1,"hemd",rund=.6)
        else:
            sa=H*.68;s.A([(-b*.95,tz+.3),(b*.95,tz+.3),(b*1.08+sway*.2,sa+.1),(b*.3,sa-.5),(-b*.4,sa+.1),(-b*1.12+sway*.25,sa-.2)],"tuch" if a=="ruestung" else "kleid",rund=2,ton=-.06);f="ruest" if a=="ruestung" else "kleid"
            s.A([(-b*.75,Sh),(b*.7,Sh),(b*1.05,Sh-2),(b*.95,tz-.3),(-b*.95,tz-.3),(-b*1.0,Sh-2)],f,rund=2.5)
            if s.o.get("weste"): s.A([(-b*.75,Sh),(b*.2,Sh),(b*.2,tz),(-b*.95,tz),(-b,Sh-2)],"weste",rund=1.4)
            if s.o.get("schuerze"): s.A([(b*.3,Sh-1.6),(b*1.02,Sh-1.9),(b*.97,tz),(b*1.2,sa+.3),(b*.2,sa+.2)],"hemd",rund=1.4,schatten=.3)
            if s.o.get("riemen"): s.L([(-b*.5,Sh-.3),(b*.8,tz+.6)],[.95,.95],"gurt",rund=.6)
            s.A([(-b,tz+.6),(b,tz+.6),(b*1.03,tz-.55),(-b*1.03,tz-.55)],"gurt",rund=.7);s.A([(b*.55,tz+.65),(b*1.05,tz+.65),(b*1.05,tz-.6),(b*.55,tz-.6)],"gold",rund=.5,schatten=.2)
    def schal(s,weh=0.):
        if s.o.get("schal",1)==0: return
        Sh,sw=s.SH,s.sw
        if s.ri==2:
            g=getattr(s,"wind",0.);s.o.get("ende",1) and (s.L([(-1.6,Sh),(-3.1,Sh-.9+g*.5),(-4.3-g*.9,Sh-2.7+g*1.9+sin(weh)*.4),(-4.9-g*2.3,Sh-4.9+g*3.7+sin(weh+1)*.9)],[1.8,1.8,2.1,.9],"tuch",ton=-.12),s.L([(-1.6,Sh),(-2.8,Sh-1.2+g*.4),(-3.3-g*1.1,Sh-3.4+g*1.7+sin(weh+.8)*.5)],[1.7,1.8,.8],"tuch",ton=.02))
            s.A([(-2.1,Sh+.9),(2.2,Sh+.9),(2.4,Sh-.7),(1.2,Sh-1.5),(-1.8,Sh-1.0)],"tuch",rund=1.1);s.D([(-1.8,Sh-.1),(2.1,Sh-.3)],[.35,.45],"tuch",-.32)
        elif s.ri==0 or not s.o.get("ende",1):
            s.A([(-sw*.8,Sh+.7),(0,Sh+1),(sw*.8,Sh+.7),(sw*.82,Sh-.8),(sw*.3,Sh-1.7),(-sw*.3,Sh-1.7),(-sw*.82,Sh-.8)],"tuch",rund=1.2);s.D([(-sw*.7,Sh-.25),(0,Sh-.8),(sw*.7,Sh-.2)],[.35,.5,.35],"tuch",-.32)
        else:
            s.L([(-.9,Sh-.6),(-1.3,Sh-3.4),(-1.1+sin(weh)*.5,Sh-6)],[1.6,2,1.1],"tuch",ton=-.04);s.L([(.8,Sh-.6),(1.0,Sh-3),(1.4+sin(weh+1)*.5,Sh-5)],[1.5,1.8,.9],"tuch",ton=.02);s.A([(-sw*.8,Sh+.9),(sw*.8,Sh+.9),(sw*.85,Sh-.7),(0,Sh-1.3),(-sw*.85,Sh-.7)],"tuch",rund=1.2)
    # --- Kopf
    def kopf(s,zu=False,weh=0.):
        from frisuren import kopf_v,kopf_h,kopf_s
        k0,t0,d0=s.KINN,s.TOP,s.dy;s.dy+=k0-15;s.KINN,s.TOP=15.,26.3;sh=s.SH;s.SH=sh-k0+15      # Köpfe sind für Kinnhöhe 15 gezeichnet
        (kopf_v,kopf_h,kopf_s)[s.ri](s,zu,weh);s.KINN,s.TOP,s.dy,s.SH=k0,t0,d0,sh
    # --- ein Bild
    def bild(s,ri,f):
        s.haende=[];s.ri=ri;s.z=Puppe();s.dx=s.dy=0.;s.st=[];s.zu=f==22;Sh=s.SH-.75;sw=s.sw
        if f>=60: return s.hieb(ri,f-60)
        if 17<=f<=20: return s.rolle(ri,f-17)
        ph=(f-1)/8*2*pi if 1<=f<=8 else (f-47)/8*2*pi if f>=47 else (f-39)/8*2*pi if f>=39 else (f-31)/8*2*pi if f>=31 else (f-23)/8*2*pi if f>=23 else 0.;geh=1<=f<=8 or f>=23;sc=f==14 or 23<=f<31;la=9<=f<=13 or 31<=f<39 or f>=47;ruh=1<=f<=8;ren=39<=f<47;kd=0      # sc: Schild vorn, la: Klinge in der Hand (ab 31 im Gehen, zum Aufladen)
        if ri<2:
            a=sin(ph) if geh else 0;hoch=.8*(abs(cos(ph))<.6) if geh else (0 if f!=21 else -.35);hub=1.7 if ruh else 3.3 if ren else 2.7;l,r=max(0,a)*hub,max(0,-a)*hub
            if f==16 or sc: sp=.45
            else: sp=-.15 if ruh else -.35 if ren else 0
            if ruh: hoch=GB[f-1];kd=-hoch*.2
            if ren: i_=f-39;hoch=RB[i_];kd=RB[(i_-1)%8]*.35-RB[i_]*.35-.25
            s.dy=hoch-(.6 if sc else 0);k=1 if f>=47 else 0 if f>=31 else (f-9)/4;tw=a*.15 if ruh else a*.45 if ren else 0
            if 9<=f<=13: tw=np.interp(k,[0,1],[1,-1])*.9;s.dy=-(0,.8,.8,.8,0)[f-9]*(1 if ri==0 else -1);sp=.9
            if f==16: s.dy=.6;l=1.6
            s.bein(-1,l,sp);s.bein(1,r,sp);s.dx=tw
            ruhe=lambda sg:((sg*sw,Sh),(sg*(sw+.95),Sh-3.1),(sg*(sw+.75),Sh-6))
            def schw(sg,v):      # v>0 schwingt nach vorn
                n=v if ri==0 else -v;y=Sh+v*.3
                if ruh: return ((sg*sw,Sh),(sg*(sw+.75),Sh-3.05),(sg*(sw+.4-max(0,n)*.45),Sh-5.9+abs(n)*.35)),(1 if n>=0 else -1)      # Arme hängen locker
                if n>=0: return ((sg*sw,y),(sg*(sw+.75),y-2.9),(sg*(sw+.3-n*2.3),y-4.6+n*.7)),(2 if n>.4 else 1)      # Rennen: angewinkelt, eng am Körper
                return ((sg*sw,y),(sg*(sw+.95-n*.2),y-2.6),(sg*(sw+.1),y-4.2+n*.4)),-1
            AR=[]
            if ruh or ren: AR=[(schw(-1,-a),),(schw(1,a),)];AR=[AR[0][0],AR[1][0]]
            elif la:
                w=(pi/2 if ri==0 else -pi/2)+SW0+(SW1-SW0)*k;h=(cos(w)*8.4-tw*0,12-sin(w)*6.6-s.dy);sg=1 if cos(w)>0 else -1;w0=(sg*sw*.9,Sh);fern=sin(w)<-.15
                m=((w0[0]+h[0])/2+sg*.9,(w0[1]+h[1])/2-.3);AR=[((w0,m,(h[0]-tw,h[1])),-1 if fern else 2),(ruhe(-sg),-1 if ri==1 else 1)]
                if f>=31:      # Aufladen im Gehen: gleiche Haltung wie im Stand
                    H=s.HAND[ri][8 if f>=47 else 7];vz=1 if ri==0 else -1;S0=(vz*sw*.9,Sh);h=(H[0]-tw,H[1]-s.dy);AR=[((S0,s.knick(S0,h,(1 if f>=47 else -1)*vz),h),2),(ruhe(-vz),-1 if ri==1 else 1)]
            elif sc: AR=[(((-sw,Sh),(-sw-.7,Sh-2.8),(-1.9,Sh-4.2)),2 if ri==0 else -1),(((sw,Sh),(sw+.7,Sh-2.8),(1.9,Sh-4.2)),2 if ri==0 else -1)] if ri==0 else [(((-sw,Sh),(-sw-1,Sh-1.8),(-3.4,Sh+.6)),-1),(((sw,Sh),(sw+1,Sh-1.8),(3.4,Sh+.6)),-1)]
            elif f==15: AR=[(((-sw,Sh),(-sw-2,Sh+2.6),(-sw-2,Sh+7.4)),-1),(((sw,Sh),(sw+2,Sh+2.6),(sw+2,Sh+7.4)),-1)]
            elif f==16: AR=[(((-sw,Sh),(-sw-2.6,Sh-.3),(-sw-4.2,Sh+2.2)),1),(((sw,Sh),(sw+2.6,Sh-.3),(sw+4.2,Sh+2.2)),1)]
            else: AR=[(ruhe(-1),1),(ruhe(1),1)]
            if s.o.get("umhang") and ri==0: b=sw+1;s.A([(-sw*.8,Sh+1),(sw*.8,Sh+1),(b+.4,Sh-4),(b+1+a*.6,3),(b*.3,2.4),(-b*.3,2.4),(-b-1+a*.6,3),(-b-.4,Sh-4)],"umhang",ton=-.22)
            if s.fr in HINTEN and ri==0: HINTEN[s.fr](s,weh=a)
            for q,e in AR:
                if e==-1: s.arm(*q,ton=-.2 if not(la or 14<=f<=16 or sc) else -.04)
            s.rumpf(a*(.2 if ruh else .5 if ren else .35))
            for q,e in AR:
                if e==1: s.arm(*q)
            s.schal(ph);s.dy+=(-.35 if sc else .25 if f==16 else kd);s.dx=0 if ruh else -a*.25 if ren else s.dx;s.kopf(s.zu,a*(.4 if ruh else 1));s.dx=tw
            n0=len(s.z.l)
            for q,e in AR:
                if e==2: s.arm(*q)
        else:
            s.dy=(.7*(abs(cos(ph))<.72) if geh else (-.35 if f==21 else 0))-(.6 if sc else 0);rk=s.art in("robe",)
            amp=.66 if s.art not in("kleid","robe") else .46 if s.art=="kleid" else .3
            if sc: amp*=.8
            if ruh: amp*=.64;s.dy=GB[f-1];kd=-s.dy*.2
            if ren: i_=f-39;amp*=1.24;s.dy=RB[i_];kd=RB[(i_-1)%8]*.35-RB[i_]*.35-.25
            leg=lambda q:(amp*cos(q)+.06,.15+1.3*max(0,-sin(q)) if sin(q)<0 else .08);k=1 if f>=47 else 0 if f>=31 else (f-9)/4;lx=0;knie=.85 if ruh else 1.75 if ren else 1.3;leg=lambda q:(amp*cos(q)+(.04 if ruh else .08),.12+knie*max(0,-sin(q)) if sin(q)<0 else .07)
            def ew(q):      # Ellbogen und Hand: beim Gehen hängend, beim Rennen angewinkelt
                th,be=(.34*cos(q)-.04,.28+.14*cos(q)) if ruh else (.95*cos(q)-.2,1.15+.45*cos(q));e=(3.05*sin(th),Sh-3.05*cos(th));return e,(e[0]+2.85*sin(th+be),e[1]-2.85*cos(th+be))
            if geh: s.bein_s(-.1,*leg(ph+pi),ton=-.2)
            elif 9<=f<=13: s.bein_s(-.7,-.58,.1,ton=-.2)
            elif f in(14,16): s.bein_s(-.6,-.45,.1 if f==14 else .8,ton=-.2)
            else: s.bein_s(-.5,-.08,.02,ton=-.2)
            if 9<=f<=13: lx=np.interp(k,[0,.5,1],[-.8,.9,.9]);
            if f==16: lx=-1.2;s.dy+=.5
            if sc: lx=.7
            if ren: lx=.72
            if ruh or ren: e,h=ew(ph);s.dx=lx;s.arm((.4,Sh),(e[0]+.4,e[1]),(h[0]+.4,h[1]),ton=-.24)
            s.dx=0
            if geh: s.bein_s(.1,*leg(ph))
            elif 9<=f<=13: s.bein_s(.8,.6,.3)
            elif f in(14,16): s.bein_s(.7,.46 if f==14 else .6,.25)
            else: s.bein_s(.4,.08,.02)
            s.wind=.3 if ruh else 1. if geh else .35 if 9<=f<=16 else 0.;s.dx=lx;w=SW0+(SW1-SW0)*k;fern=la and sin(w)<-.6 and f<31
            if s.fr in HINTEN: HINTEN[s.fr](s,weh=ph,seite=True)
            if fern: h=(cos(w)*8.4-lx,12-sin(w)*6.6-s.dy);s.arm((0,Sh),(h[0]*.5-.6,(Sh+h[1])/2),h,ton=-.05)
            if f==15: s.arm((.5,Sh),(2.4,Sh+2.6),(2.6,Sh+7.2),ton=-.2)
            s.rumpf_s(-(.4 if ruh else 1.2)*(geh)*(.6+.4*sin(ph)));s.schal(ph*1. if geh else f*.8 if f==21 else 0);s.dy+=kd;s.dx=lx+(.38 if ren else 0);s.kopf(s.zu,ph if geh else 0);s.dy-=kd;s.dx=lx
            if ruh or ren: e,h=ew(ph+pi);s.arm((-.2,Sh),(e[0]-.2,e[1]),h)
            elif f>=31 and la: H=s.HAND[2][8 if f>=47 else 7];h=(H[0]-lx,H[1]-s.dy);s.arm((0,Sh),s.knick((0,Sh),h,-1 if f>=47 else 1),h)
            elif la and not fern: h=(cos(w)*8.4-lx,12-sin(w)*6.6-s.dy);s.arm((0,Sh),(h[0]*.5-.5,(Sh+h[1])/2-.7),h)
            elif sc: s.arm((0,Sh),(1.6,Sh-2.6),(4.6,Sh-3))
            elif f==15: s.arm((-.3,Sh),(1.4,Sh+2.8),(1.4,Sh+7.4))
            elif f==16: s.arm((0,Sh),(2.6,Sh+.2),(5,Sh+2.4))
            elif not la: s.arm((-.1,Sh),(-.6,Sh-3.1),(.1,Sh-6))
        a=raster(s.z,2)
        for x,y,w,h,c,al in s.st: px(a,x,y,w,h,c,al)
        return a
    # Hieb: 0 Ausholen, 1 Lösen, 2 Ausfallschritt, 3 Durchziehen, 4 Nachschwung, 5 Drehung im Sprung, 6 Landung mit Schlag, 7/8 Aufladen (Klinge hinten / vorn durch)
    HIEB=(-2.2,-1.3,-.05,.95,1.9,0.,.25,-2.2,1.9)      # Winkel der Klinge zur Blickrichtung
    # Handpunkte (x, Höhe über dem Boden) je Blick und Pose; player.gd HAND benutzt dieselben Werte
    HAND=(((6.4,14.2),(7.8,10.6),(1.8,5.4),(-3.4,6.),(-4.8,8.6),(.6,6.2),(.3,4.6),(6.4,14.6),(-4.8,7.8)),
          ((-6.6,9.6),(-7.8,12.4),(-1.6,18.6),(4.8,17.),(6.,11.8),(-.6,18.),(-.4,16.8),(-6.6,15.4),(6.,11.)),
          ((-5.6,13.6),(5.4,18.2),(10.6,11.4),(9.8,8.8),(8.,7.2),(9.4,12.4),(9.6,7.6),(-4.6,15.2),(7.2,7.8)))
    @staticmethod
    def knick(S,H,seite,l=3.35):      # Ellbogen aus zwei gleich langen Knochen; seite wählt, wohin er zeigt
        dx,dy=H[0]-S[0],H[1]-S[1];d=max(.01,np.hypot(dx,dy));h=np.sqrt(max(0,l*l-d*d/4));return ((S[0]+H[0])/2-dy/d*h*seite,(S[1]+H[1])/2+dx/d*h*seite)
    def hieb(s,ri,i):
        s.haende=[];s.ri=ri;s.z=Puppe();s.dx=s.dy=0.;s.st=[];s.zu=False;Sh=s.SH-.75;sw=s.sw;w=s.HIEB[i]
        dreh=(1.9,1.1,-.2,-1.3,-1.8,0,0,2.1,-2.0)[i]      # Schulterdrehung
        tief=(-.5,-.3,-1.7,-1.5,-1.0,1.0,-3.0,-1.7,-1.7)[i]
        if ri<2:
            vz=1 if ri==0 else -1;W=(pi/2 if ri==0 else -pi/2)+w;tw=dreh*.75*vz
            # Beine: der vordere Fuß setzt weit nach vorn, der hintere drückt ab
            v,h=((0,.6),(.3,.7),(-1.5,1.3),(-1.4,1.3),(-1.0,1.1),(3.2,.2),(-1.9,2.0),(-.3,1.5),(-.3,1.5))[i],((1.2,.5),(.8,.5),(1.7,1.0),(1.6,1.0),(.9,.9),(2.2,.1),(1.5,1.9),(.2,1.6),(.2,1.6))[i]
            if ri==1: v,h=h,v
            s.dy=tief;d0=s.dy;s.bein(1,max(0,h[0]),h[1],ton=-.08 if ri==0 else 0)
            if v[0]<0: s.dy=tief;s.bein(-1,0,v[1])
            else: s.bein(-1,v[0],v[1])
            s.dx=tw;r=8.9 if i in(1,2,3) else 8.4
            H=s.HAND[ri][i];sg=1 if cos(W)>=0 else -1;sg=vz if i in(0,1,7) else -vz if i in(4,8) else sg
            hy=H[1]-s.dy;hinten=ri==1 and i in(1,2,3,5,6);S0=(vz*sw*(.9 if i<4 or i>4 else .7),Sh+(.35 if i in(0,7) else -.2))
            m=s.knick(S0,(H[0]-tw,hy),(-1 if i in(0,1,7,2,5,6) else 1)*vz*(1 if ri==0 else 1))
            frei={0:((-vz*sw,Sh),(-vz*(sw+.5),Sh-2.6),(-vz*1.4,Sh-3.4)),1:((-vz*sw,Sh),(-vz*(sw+1.1),Sh-2.6),(-vz*(sw-.6),Sh-4.4)),7:((-vz*sw,Sh),(-vz*(sw+.4),Sh-2.6),(-vz*1.0,Sh-3.8))}.get(i,((-vz*sw,Sh),(-vz*(sw+2.3),Sh-1.7),(-vz*(sw+3.9),Sh-(3.4 if i!=5 else .2))))
            if i in(4,8): frei=((-vz*sw,Sh-.2),(-vz*(sw+1.8),Sh-2.3),(-vz*(sw+2.4),Sh-5))
            beide=i==6
            if beide: frei=((-vz*sw*.9,Sh),(-vz*(sw+.2),Sh-2.8),(H[0]-tw-vz*1.1,hy+.5))
            if s.o.get("umhang") and ri==0: b=sw+1.6;s.A([(-sw*.8,Sh+1),(sw*.8,Sh+1),(b+.6,Sh-4),(b+1.4-dreh*.9,3.4),(b*.3-dreh,2.6),(-b*.3-dreh,2.6),(-b-1.4-dreh*.9,3.4),(-b-.6,Sh-4)],"umhang",ton=-.22)
            if s.fr in HINTEN and ri==0: HINTEN[s.fr](s,weh=-dreh)
            vorn=not hinten and ri==0 or ri==1 and not hinten
            if not vorn: s.arm(S0,m,(H[0]-tw,hy),ton=-.06)
            fv=(i in(0,1,7,6))==(ri==0)
            if not fv: s.arm(*frei,ton=-.14)
            s.rumpf(-dreh*.75);
            if fv and i!=6: s.arm(*frei)
            s.schal(-dreh*.8);kx=s.dx;s.dx=tw*1.25;s.dy+=(-.5 if i in(2,3,6) and ri==0 else 0);s.kopf(False,-dreh*.35);s.dx=kx;s.dy=d0
            if fv and i==6: s.arm(*frei)
            if vorn: s.arm(S0,m,(H[0]-tw,hy))
        else:
            s.dy=tief;lx=(-1.5,-.7,2.3,2.5,1.9,.4,3.0,-1.7,.6)[i]
            hinterbein,vorbein=(((-.6,-.45,.25),(.8,.35,.3)),((-.6,-.6,.1),(.8,.6,.55)),((-.8,-1.02,.12),(1.0,1.0,.95)),((-.8,-1.02,.15),(1.0,.98,.95)),((-.7,-.85,.2),(.9,.8,.8)),((-.4,.35,1.75),(.6,1.15,1.9)),((-1.0,-1.12,.35),(1.1,1.25,1.5)),((-.9,-.7,.5),(.8,.75,.95)),((-.9,-.7,.5),(.8,.75,.95)))[i]
            s.bein_s(*hinterbein,ton=-.2);s.bein_s(*vorbein);s.wind=(.2,.5,1.2,1.,.6,1.2,1.,.3,.3)[i];s.dx=lx;H=s.HAND[2][i];hinten=False;h=(H[0]-lx,H[1]-s.dy)
            if s.fr in HINTEN: HINTEN[s.fr](s,weh=-dreh,seite=True)
            # freier Arm: beim Ausholen vor der Brust, im Hieb nach hinten gerissen
            fa={0:((.5,Sh),(2.6,Sh-1.8),(4.6,Sh-1.6)),1:((.5,Sh),(2.6,Sh-2.2),(4,Sh-3)),7:((.5,Sh),(2.6,Sh-2),(4.4,Sh-2.4)),5:((-.3,Sh),(-2.8,Sh-.8),(-4.8,Sh+.6)),6:((.6,Sh),(2.6,Sh-2.4),(h[0]-1.2,h[1]+.4))}.get(i,((-.3,Sh),(-2.6,Sh-1.4),(-4.8,Sh-1.4)))
            s.arm(*fa,ton=-.22)
            if hinten: s.arm((-.4,Sh+.2),(h[0]*.55-.8,(Sh+h[1])/2+.2),h,ton=-.05)
            s.rumpf_s((.9,.3,-1.5,-1.4,-.9,-.6,-1.6,.6,-.2)[i]);s.schal(-dreh);kx=s.dx;s.dx=lx+(-.2,.1,.9,.9,.6,.3,1.1,.2,.5)[i];s.dy+=(0,0,-.3,-.4,-.2,0,-.7,-.2,-.2)[i];s.kopf(False,-dreh*.4);s.dx=kx;s.dy=tief
            if not hinten: s.arm((0,Sh),s.knick((0,Sh),h,1 if i in(0,7) else -1),h)
        a=raster(s.z,2)
        for x,y,w_,h_,c,al in s.st: px(a,x,y,w_,h_,c,al)
        return a
    def rolle(s,ri,q):
        """zusammengekauert, überschlägt sich"""
        s.haende=[];s.z=Puppe();s.st=[];s.dx=0;s.dy=0;w=q*pi/2*(1 if ri!=1 else -1)
        def r(p): x,y=p;y-=7.2;return (x*cos(-w)-y*sin(-w),7.2+x*sin(-w)+y*cos(-w)) if ri==2 else (x,7.2+(y*cos(w)))
        vis=ri==2 or cos(w)>=-.1
        s.L([r((-3.4,4)),r((-1,1.8)),r((2.6,2.4))],[4.4,4,3.4],"hose",ton=-.1);s.L([r((2,2)),r((4.6,2.8))],[3,2.6],"stiefel",rund=1.4)
        s.E(*r((-1,6.6)),5.4,5.2,"ruest" if s.art=="ruestung" else "haut" if s.art=="knochen" else "kleid",rund=4);s.L([r((-2.6,8)),r((.6,4.6)),r((3.6,5))],[2.6,2.4,2],"ruest" if s.art=="ruestung" else "kleid",ton=.1,rund=1.3);s.E(*r((4.2,5)),1.1,1.1,"haut",rund=.9)
        if s.o.get("schal",1): s.L([r((-.6,10.4)),r((3.2,8.6))],[2.4,2.2],"tuch",rund=1.1)
        hx_,hy=r((2.2,11));f="ruest" if s.fr=="helm" else "haar" if s.fr not in("schaedel","uhr") else "haut" if s.fr=="schaedel" else "gold"
        s.E(hx_,hy,4.4,4.2,f,rund=3.4)
        if s.fr in("zacken","wuschel","glatt","lang","locken","zopf","dutt","zoepfe"):
            for g in range(5): t=w*(-1 if ri==2 else 0)+pi*(.25+g*.24);s.L([(hx_+cos(t)*2.6,hy+sin(t)*2.6),(hx_+cos(t)*5.2,hy+sin(t)*5)],[2.2,.3],f,rund=1,schatten=.2)
            if vis: gx,gy=r((4.4,9.4));s.E(gx,gy,2,2,"haut",rund=1.4,ton=.05)
        return raster(s.z,2)
def px(a,x,y,w,h,f,al=1.):
    X=int(round((x+16)*2));Y=int(round((30-y)*2))
    if X<0 or Y<0 or X+w>64 or Y+h>64: return
    z=a[Y:Y+h,X:X+w];z[...,:3]=(z[...,:3]*(1-al)+(hx(f) if isinstance(f,str) else np.array(f))*al).astype(np.uint8);z[...,3]=255
def st5(cx,cy,r,n=5,r2=.45): return [(cx+cos(pi/2+i*pi/n)*(r if i%2==0 else r*r2),cy+sin(pi/2+i*pi/n)*(r if i%2==0 else r*r2)) for i in range(2*n)]
from frisuren import HINTEN
def blatt(F): return np.concatenate([np.concatenate([F.bild(ri,f) for f in range(31)],1) for ri in range(3)],0)
