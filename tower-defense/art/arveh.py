"""Spinnenfahrzeuge der Arachnae: python arveh.py 1..5 bild.png [a|t|f]  |  python arveh.py back a|b
1 Springspinne · 2 Rennspinne · 3 Giftlaeufer · 4 Netzfestung · 5 Brutwagen-Koloss"""
from arsp import *
from ktveh import legs as legM
nz=lambda v:V3(v)/np.linalg.norm(V3(v))
def bein(k,K,F,r,fur=0,tip=1.,band='pl'):
    """Maschinenbein: Kolbenschenkel, Klingenschiene, Greifspitze (x nach aussen, y oben)"""
    a,s,f=k+'a',k+'s',k+'f'; K,F=V3((*K,0)),V3((*F,0)); d=nz(K); n=V3((-d[1],d[0],0)); e=nz(F-K); m=V3((-e[1],e[0],0)); m=m if m[0]>0 else -m; q=lambda t,o=0,z=0:tuple(K*t+n*o+V3((0,0,z))); u=lambda t,o=0,z=0:tuple(K+(F-K)*t+m*o+V3((0,0,z)))
    sph(r*1.3,(0,0,0),'dk',a,u=16,v=11); torus(r*1.2,r*.2,tuple(d*r*.5),'br',a,rot=(0,0,math.degrees(math.atan2(d[1],d[0]))-90),seg=18,ring=6); loft([(0,0,0),q(.45,r*.15),tuple(K)],[(r*.8,r*.75),(r*1.0,r*.8),(r*.6,r*.55)],'ch',a,seg=12)
    for w in S2: fin([q(.08,r*1.0),q(.4,r*1.55),q(.95,r*.95)],[q(.1,r*.15,r*1.05*w),q(.45,r*.35,r*1.35*w),q(.95,r*.1,r*.8*w)],r*.28,'pl',a,nu=12,nv=6,bulge=tuple(n*r*.25+V3((0,0,r*.3*w)))); tube([q(.15,-r*.75,r*.45*w),q(.9,-r*.75,r*.4*w)],r*.2,'st',a,seg=8,sub=2); tube([q(.35,-r*.75,r*.45*w),q(.65,-r*.75,r*.42*w)],r*.3,'dk',a,seg=9,sub=2)
    tube([q(.2,r*1.55),q(.75,r*1.42)],r*.16,'gl',a,seg=6,sub=3); [spike(q(.3+.22*i,r*1.4),tuple(n*.9-d*.45),r*.2,r*(1.15-.2*i),'st',a,seg=6) for i in range(3)]
    if fur: [spike(q(.12+.09*i,-r*.5,r*.5*(-1)**i),tuple(-n+d*.4+V3((0,0,.5*(-1)**i))),r*.13,r*.9,'fu',a,seg=5) for i in range(9)]
    sph(r*.85,tuple(K),'dk',s,u=14,v=10); torus(r*.72,r*.17,tuple(K),'gl',s,rot=(90,0,0),seg=20,ring=6); cyl(r*.35,r*.35,r*1.9,tuple(K),'br',s,rot=(90,0,0),seg=12)
    loft([tuple(K),u(.25,r*.25),u(.65,r*.1),tuple(F)],[(r*.6,r*.5),(r*.72,r*.52),(r*.42,r*.36),(r*.2,r*.2)],'ch',s,seg=11); fin([u(.0,r*1.15),u(.28,r*1.6),u(.62,r*.95),u(.98,r*.2)],[u(.02,r*.3),u(.28,r*.5),u(.62,r*.3),u(.98,0)],r*.42,band,s,nu=16,nv=5,edge=.12,tipth=.3); [torus(r*(.62-.12*i),r*.1,u(.35+.2*i,r*.1),'br' if i%2 else 'st',s,rot=(0,0,math.degrees(math.atan2(e[1],e[0]))-90),seg=16,ring=5) for i in range(3)]
    for w in S2: tube([u(.05,-r*.55,r*.3*w),u(.4,-r*.6,r*.3*w),u(.75,-r*.3,r*.2*w)],r*.1,'cb',s,seg=6,sub=4)
    sph(r*.42,tuple(F),'dk',f,u=10,v=8); spike(tuple(F+V3((0,r*.3,0))),(.1,-1,0),r*.38,r*1.6*tip,'st',f,seg=8)
    for g in(0,2.09,4.19): c,z=math.cos(g),math.sin(g); tube([tuple(F),tuple(F+V3((r*.8*c,r*.25,r*.8*z))),tuple(F+V3((r*1.5*c,-r*.7,r*1.5*z)))],r*.17,'st',f,seg=7,r2=.01,sub=5)
def kopf(b,P,k,jaw=None,cheli=1.,eyes='gz'):
    """Spinnenkopf: zwei grosse Linsen, sechs kleine Augen, Giftklauen mit Kolben, Kiefertaster"""
    x,y,z=P; o=lambda a,c,d=0:(x+a*k,y+c*k,z+d*k); j=jaw or b
    H=Hull([E(x-.9*k,y,.5*k,.45*k,.7*k),E(x-.2*k,y+.05*k,.62*k,.5*k,.82*k),E(x+.45*k,y,.5*k,.42*k,.66*k),E(x+.85*k,y-.05*k,.24*k,.26*k,.4*k)]); H.body('ch',b,sub=5); H.plate(.1,2.2,0,2.4,'pl',b,th=.1*k,off=.05*k,nu=10,flare=.1*k); H.trim(2.2,0,2.4,b,w=.06,th=.08*k,o=.1*k,mat='br')
    for s in S2:
        sph(.27*k,o(.72,.18,.24*s),eyes,b,u=20,v=14); torus(.28*k,.055*k,o(.7,.18,.24*s),'br',b,rot=(0,12*s,-90),seg=22,ring=7); sph(.12*k,o(.9,.2,.27*s),'gl',b,u=12,v=9)
        [sph(r*k,o(a,c,d*s),'gl',b,u=10,v=8) for a,c,d,r in((.5,.42,.5,.1),(.2,.6,.36,.09),(-.05,.62,.55,.075))]
        loft([o(.75,-.15,.22*s),o(1.15,-.25,.3*s),o(1.35,-.6,.3*s)],[(.2*k,.18*k),(.24*k,.2*k),(.17*k,.15*k)],'pl',j,seg=11); torus(.18*k,.04*k,o(1.33,-.58,.3*s),'br',j,rot=(0,0,-20),seg=14,ring=5); tube([o(1.35,-.6,.3*s),o(1.5,-1.0*cheli,.24*s),o(1.35,-1.45*cheli,.06*s)],.12*k,'fa',j,seg=10,r2=.012,sub=7); sph(.05*k,o(1.37,-1.38*cheli,.07*s),'gl',j,u=7,v=5)
        tube([o(.6,-.25,.55*s),o(1.2,.05,.95*s),o(1.75,-.35,.8*s),o(1.95,-.8,.62*s)],.1*k,'ch',b,seg=9,r2=.05*k,sub=6); [torus(.1*k,.03*k,o(*p),'st',b,rot=(0,30*s,-60),seg=12,ring=5) for p in((1.0,-.03,.84*s),(1.5,-.15,.88*s))]; [spike(o(1.95,-.8,.62*s),(.4*w,-1,.2*s),.05*k,.35*k,'st',b,seg=5) for w in(-.4,.8)]
        [spike(o(-.5+.25*i,.5,.35*s+.1*i*s),(-.6,.8,.5*s),.06*k,.45*k,'st',b,seg=6) for i in range(3)]
def sattel(x,y,b,w=.6):
    fin([(x-.75,y,-w),(x-.8,y+.1,0),(x-.75,y,w)],[(x+.75,y,-w*.8),(x+.8,y+.06,0),(x+.75,y,w*.8)],.15,'cb',b,nu=14,nv=8,bulge=(0,.12,0)); fin([(x-.72,y+.05,-w*.75),(x-1.0,y+.8,-w*.4),(x-1.05,y+.95,0)],[(x-.72,y+.05,w*.75),(x-1.0,y+.8,w*.4),(x-1.05,y+.95,.01)],.11,'pl',b,nu=10,nv=6); sanduhr((x-.95,y+.98,0),.12,.12,b)
    for s in S2: tube([(x+.75,y+.05,w*.6*s),(x+1.05,y+.45,w*.55*s),(x+.95,y+.7,w*.75*s)],.06,'st',b,seg=8,sub=5); tube([(x+.95,y+.7,w*.75*s),(x+.9,y+.75,w*1.0*s)],.08,'cb',b,seg=8,sub=2)
def leibH(b,P,R,m='ch',seam=3,uhr=None,spin=1):
    """Hinterleib: Kugelpanzer mit Leuchtnaehten, Sanduhr und Spinnduesen"""
    G=Hull([E(x,y,r*q,r*q*.92,r*.98) for (x,y,q),r in zip(P,R)]); G.body(m,b,sub=5); n=len(P)-1
    for i in range(n+1): u=.35+i*(n-.7)/(n+.6); G.plate(u,u+.62,0,2.6,'pl' if i%2 else 'ch',b,th=.09*max(R),off=.03,flare=.13*max(R),nu=6); G.trim(u+.03,0,2.5,b,w=.05,th=.06*max(R),o=.13*max(R),mat='br' if i%2 else 'st')
    for i in range(seam):
        for s in S2: a,c=.8+i*(n-1.4)/max(1,seam-1),.8+i*(n-1.4)/max(1,seam-1)+.35; tube([tuple(G.S(a,2.75,s)+G.N(a,2.75,s)*.05),tuple(G.S(c,3.6,s)+G.N(c,3.6,s)*.05),tuple(G.S(a+.1,4.5,s)+G.N(a+.1,4.5,s)*.05)],.05*max(R),'gl',b,seg=7,sub=4)
    if spin: x,y,_=P[-1]; [tube([(x+.3*max(R),y+.05,0),(x-.15*max(R),y+.25*max(R)*math.cos(a),.25*max(R)*math.sin(a)),(x-.4*max(R),y+.2*max(R)*math.cos(a),.2*max(R)*math.sin(a))],.1*max(R),'st',b,seg=9,r2=.045*max(R),sub=4) for a in np.arange(5)*1.257]; sph(.12*max(R),(x-.1*max(R),y,0),'gl',b,u=10,v=8)
    return G
def lauf(P,l,r,b,mat='st',glow=1,n=3):
    """Kanonenlauf nach +X mit Kuehlrippen"""
    x,y,z=P; lathe([(r*.7,-.4),(r*1.3,-.25),(r*1.35,.35),(r*.85,.5),(r*.75,l*.78),(r*1.15,l*.82),(r*1.2,l),(r*.65,l+.01),(r*.55,l*.8)],P,mat,b,rot=(0,0,-90),seg=20); [torus(r*1.02,r*.15,(x+.7+i*(l*.72-.7)/max(1,n-1),y,z),'br' if i%2 else 'dk',b,rot=(0,0,90),seg=18,ring=6) for i in range(n)]
    if glow: cyl(r*.56,r*.56,.06,(x+l*.86,y,z),'gl',b,rot=(0,0,-90),seg=14)
# ---------------------------------------------------------------- 1 Springspinne
def spring():
    b='a1'; H=Hull([E(-1.1,2.3,.35,.35,.5),E(-.5,2.4,.62,.55,.85),E(.4,2.4,.66,.58,.92,.05),E(1.2,2.35,.5,.5,.75),E(1.6,2.3,.3,.32,.5)]); H.body('ch',b,sub=5); H.plate(.3,3.6,1.2,3.0,'pl',b,th=.09,off=.05,nu=9,flare=.1); H.trim(.35,0,2.9,b,w=.08,th=.09,o=.1,mat='br'); H.trim(3.55,0,2.9,b,w=.08,th=.09,o=.1,mat='br'); sattel(.0,3.05,b,.5); kopf(b,(1.95,2.35,0),1.0)
    for s in S2:
        # Schubduesen fuer den Sprung
        lathe([(.12,-.55),(.24,-.4),(.27,.1),(.2,.3),(.3,.62),(.22,.62),(.14,.35)],(-.85,2.75,.72*s),'st',b,rot=(0,12*s,112),seg=18); torus(.27,.045,(-1.05,2.68,.76*s),'gl',b,rot=(0,12*s,112),seg=18,ring=6); [tube([(.9,2.75,.6*s),(.2,2.95,.85*s),(-.6,2.85,.75*s)],.05,'bl',b,seg=7,sub=5)]; [spike((-.2+.4*i,2.55,.9*s),(-.4,.4,1*s),.07,.45,'st',b,seg=6) for i in range(3)]
    leibH('a1t',[(-1.0,2.4,1),(-1.5,2.65,1),(-2.4,2.9,1),(-3.2,2.85,1),(-3.75,2.6,1)],[.3,.78,1.0,.78,.25]); sanduhr((-2.35,3.98,0),.42,.26,'a1t'); [spike((-2.9+.45*i,3.75,.35*s),(-.7,1,.4*s),.08,.55,'fu','a1t',seg=5) for i in range(4) for s in S2]
    bein('a1l',(1.05,1.0),(1.85,-2.0),.21,1); bein('a1h',(1.45,1.35),(2.35,-2.0),.27,1)
# ---------------------------------------------------------------- 2 Rennspinne
def renn():
    b='a2'; H=Hull([E(-2.2,1.9,.3,.35,.6),E(-1.5,2.0,.6,.5,1.15),E(-.2,2.1,.72,.58,1.35,.05),E(1.2,2.05,.62,.52,1.15,.05),E(2.2,1.85,.38,.36,.75),E(2.7,1.75,.2,.22,.45)]); H.body('ch',b,sub=5); H.plate(.5,2.3,.9,2.9,'pl',b,th=.11,off=.05,nu=8,flare=.2,skew=.25); H.plate(2.2,4.5,0,2.9,'pl',b,th=.11,off=.05,nu=10,flare=.12,skew=-.2); H.vent(1.0,1.5,2.5,5,b,o=.2); [H.trim(u,0,2.9,b,w=.07,th=.1,o=.15,mat='br') for u in(2.25,4.45)]; H.rivets(2.5,4.2,2.7,6,b,o=.18,mat='br')
    sattel(-.45,2.85,b,.6); kopf(b,(3.0,1.8,0),.95,cheli=.8)
    for s in S2:
        # Rallye-Finnen, Turbinen, Schildspulen
        fin([(-.4,2.5,1.25*s),(-1.6,2.8,1.4*s),(-2.9,3.4,1.5*s)],[(-.6,2.05,1.4*s),(-1.7,2.1,1.7*s),(-2.8,2.6,1.9*s)],.12,'pl',b,nu=14,nv=5,bulge=(0,.08,.1*s),edge=.15); tube([(-.6,2.35,1.42*s),(-1.8,2.55,1.66*s),(-2.85,3.05,1.76*s)],.045,'gl',b,seg=6,sub=5)
        lathe([(.2,-.8),(.36,-.6),(.42,.2),(.34,.6),(.46,1.0),(.36,1.0),(.24,.55)],(-1.5,2.2,.95*s),'st',b,rot=(0,0,90),seg=20); torus(.4,.06,(-2.4,2.2,.95*s),'gl',b,rot=(0,0,90),seg=22,ring=6); [torus(.44,.05,(-1.2-.25*k,2.2,.95*s),'br',b,rot=(0,0,90),seg=20,ring=5) for k in range(3)]
        cyl(.16,.2,.4,(.9,2.75,.85*s),'dk',b,seg=14); [torus(.2,.045,(.9,2.72+.13*k,.85*s),'br',b,seg=18,ring=6) for k in range(3)]; sph(.18,(.9,3.12,.85*s),'gl',b,u=14,v=10); [spike((1.5+.3*i,2.1-.05*i,(1.15-.12*i)*s),(.5,.1,1*s),.07,.5,'st',b,seg=6) for i in range(3)]
    G=leibH('a2t',[(-2.0,2.0,1),(-2.5,2.15,.9),(-3.4,2.3,.8),(-4.3,2.2,.78),(-4.9,2.0,.8)],[.35,.85,1.05,.75,.25],seam=2); sanduhr((-3.3,3.2,0),.5,.3,'a2t'); fin([(-3.6,3.1,.02),(-4.3,3.9,.02),(-5.0,4.1,.02)],[(-4.2,2.9,.02),(-4.6,3.5,.02),(-5.0,4.05,.02)],.09,'pl','a2t',nu=10,nv=4)
    bein('a2l',(1.3,.75),(2.35,-1.6),.25,0,1.,'pl')
# ---------------------------------------------------------------- 3 Giftlaeufer
def gift():
    b='a3'; H=Hull([E(-1.6,2.8,.45,.5,.8),E(-.9,2.95,.85,.75,1.35),E(.5,3.0,.95,.82,1.5,.06),E(1.8,2.9,.75,.7,1.2),E(2.5,2.75,.45,.5,.8)]); H.body('ch',b,sub=5); H.plate(.4,1.7,0,2.9,'ch',b,th=.13,off=.05,nu=7,flare=.25); H.plate(1.6,3.6,0,2.9,'pl',b,th=.13,off=.05,nu=9,flare=.2); [H.trim(u,0,2.9,b,w=.07,th=.11,o=.18,mat='br') for u in(.45,1.65,3.55)]; frill(H,.6,1.2,2.9,4,b,.75,off=.2,r=.12,mat='st'); kopf(b,(3.0,2.75,0),1.3)
    # Hinterleib: glaeserner Gifttank in Stahlrippen
    b='a3t'; x,y=-3.2,3.5; sph(1.25,(x,y,0),'gl',b,sc=(1.3,.95,1),u=28,v=20); [torus(1.29*math.cos(math.radians(a)),.12,(x+1.25*1.3*math.sin(math.radians(a)),y,0),'st' if k%2 else 'ch',b,rot=(0,0,90),seg=32,ring=7,sc=(.96,1,1)) for k,a in enumerate((-62,-38,-13,13,38,62))]
    for g in(0,.9,1.7,2.45,3.14,-.9,-1.7,-2.45): c,q=math.cos(g),math.sin(g); fin([(x+1.5,y+.35*c,.4*q),(x+.4,y+1.25*c,1.32*q),(x-1.0,y+.95*c,1.0*q),(x-1.6,y+.3*c,.3*q)],[(x+1.5,y+.35*math.cos(g+.25),.4*math.sin(g+.25)),(x+.4,y+1.25*math.cos(g+.22),1.32*math.sin(g+.22)),(x-1.0,y+.95*math.cos(g+.25),1.0*math.sin(g+.25)),(x-1.6,y+.3*math.cos(g+.3),.3*math.sin(g+.3))],.14,'pl',b,nu=16,nv=3)
    sph(.5,(-1.7,3.0,0),'dk',b,u=16,v=11); lathe([(.35,-.3),(.6,-.15),(.55,.15),(.2,.4)],(x-1.65,y,0),'st',b,rot=(0,0,90),seg=20); spike((x-1.9,y,0),(-1,.15,0),.22,1.1,'fa',b,bend=(0,-.3,0)); [tube([(x+.8,y+.95,.6*s),(x+1.6,y+1.0,.7*s),(-.9,3.75,.55*s)],.1,'bl',b,seg=8,sub=6) for s in S2]; [spike((x-.6+.5*i,y+1.25-.06*i*i,.3*s),(-.5,1,.35*s),.1,.65,'st',b,seg=6) for i in range(3) for s in S2]
    # Turm: Zwillings-Injektoren
    b='a3r'; X,Y=.3,4.05; lathe([(.95,-.25),(1.05,-.05),(.9,.2),(.4,.4)],(X,Y,0),'ch',b,seg=26); torus(1.0,.08,(X,Y-.05,0),'br',b,seg=28,ring=6); G=Hull([E(X-.9,Y+.55,.3,.3,.5),E(X-.2,Y+.65,.5,.4,.75),E(X+.6,Y+.55,.36,.32,.55),E(X+.95,Y+.5,.16,.2,.3)]); G.body('ch',b,sub=5); G.plate(.3,2.4,0,2.6,'pl',b,th=.1,off=.04,nu=8,flare=.15); G.trim(2.35,0,2.6,b,w=.07,th=.08,o=.1,mat='br'); [sph(.12-.02*i,(X+.85-.14*i,Y+.72+.08*i,(.14+.13*i)*s),'gl',b,u=10,v=8) for s in S2 for i in range(3)]
    b='a3g'; x,y,z=X+.35,Y+.55,.85; loft([(x-.5,y,z-.2),(x,y,z),(x+.4,y,z)],[(.26,.24),(.36,.32),(.26,.26)],'ch',b,seg=12); sph(.33,(x-.3,y+.42,z),'gl',b,sc=(1.25,1,1),u=16,v=12); [torus(.34,.05,(x-.5+.2*k,y+.42,z),'st',b,rot=(0,0,90),seg=18,ring=5) for k in range(3)]; lauf((x+.35,y,z),1.7,.2,b); tube([(x+1.7,y,z),(x+2.75,y,z)],.075,'st',b,seg=9,r2=.012,sub=2); sph(.1,(x+1.95,y,z),'gl',b,u=9,v=7); tube([(x-.1,y+.55,z),(x+.6,y+.45,z+.15),(x+1.1,y+.15,z+.1)],.06,'bl',b,seg=7,sub=5)
    bein('a3l',(1.6,1.0),(2.75,-2.75),.33)
# ---------------------------------------------------------------- 4 Netzfestung
def netz():
    b='a4'; H=Hull([E(-3.6,3.0,.6,.6,1.2),E(-2.7,3.2,1.15,.95,2.1),E(-.6,3.35,1.35,1.1,2.6,.08),E(1.5,3.25,1.2,1.0,2.3,.06),E(2.9,2.95,.8,.75,1.5),E(3.5,2.8,.45,.5,.9)]); H.body('ch',b,sub=5); H.plate(.3,1.6,0,2.95,'pl',b,th=.2,off=.06,nu=8,flare=.35); H.plate(1.55,3.0,1.1,3.0,'ch',b,th=.2,off=.06,nu=8,flare=.25); H.plate(2.95,4.6,0,2.95,'pl',b,th=.2,off=.06,nu=9,flare=.25); [H.trim(u,0,2.95,b,w=.08,th=.14,o=.25,mat='br') for u in(.35,1.6,3.0,4.55)]; [H.rivets(a,a+.9,2.6,5,b,o=.28,r=.08,mat='br') for a in(.5,1.8,3.3)]; frill(H,.45,.7,2.9,6,b,1.1,off=.3,r=.17,mat='st'); H.vent(.75,1.4,2.3,5,b,du=.1,o=.3); kopf(b,(4.0,2.75,0),1.55,cheli=.9)
    for s in S2:
        # Netzspulen an den Flanken
        for x in(-1.8,.2): cyl(.62,.62,.7,(x,3.0,2.75*s),'si',b,rot=(90,0,0),seg=26); [torus(.6,.055,(x,3.0,(2.5+.12*k)*s),'si',b,rot=(90,0,0),seg=26,ring=5) for k in range(5)]; [lathe([(.1,-.05),(.82,-.05),(.86,0),(.82,.05),(.1,.05)],(x,3.0,z*s),'st',b,rot=(90,0,0),seg=28) for z in(2.42,3.1)]; sph(.2,(x,3.0,3.17*s),'gl',b,sc=(1,1,.5),u=14,v=10); [tube([(x+.25*math.cos(a),3.0+.25*math.sin(a),3.14*s),(x+.72*math.cos(a),3.0+.72*math.sin(a),3.14*s)],.05,'br',b,seg=6,sub=1) for a in np.arange(5)*1.257]
        tube([(1.0,3.6,2.4*s),(2.2,3.9,2.2*s),(3.2,3.4,1.5*s)],.12,'bl',b,seg=8,sub=6); [spike((2.0-.6*i,2.6,(2.35+.1*min(i,2))*s),(.1-.2*i,-.15,1*s),.15,.85,'st',b,seg=7) for i in range(3)]
    leibH('a4t',[(-3.4,3.1,1),(-4.1,3.5,1),(-5.3,3.9,1),(-6.4,3.7,1),(-7.1,3.2,1)],[.6,1.45,1.8,1.35,.45],seam=3); sanduhr((-5.2,5.85,0),.85,.5,'a4t')
    b='a4r'; X,Y=-.5,4.85; lathe([(1.7,-.4),(1.85,-.1),(1.6,.25),(.9,.5),(.3,.55)],(X,Y,0),'ch',b,seg=30); torus(1.78,.12,(X,Y-.1,0),'br',b,seg=34,ring=7); torus(1.5,.07,(X,Y+.32,0),'gl',b,seg=34,ring=6)
    for s in S2: loft([(X-.3,Y+.4,.95*s),(X-.1,Y+1.2,1.05*s),(X+.1,Y+1.6,.8*s)],[(.4,.22),(.34,.22),(.22,.2)],'pl',b,seg=12); cyl(.3,.3,.35,(X+.05,Y+1.45,1.05*s),'st',b,rot=(90,0,0),seg=18); torus(.3,.05,(X+.05,Y+1.45,1.25*s),'gl',b,rot=(90,0,0),seg=18,ring=6)
    lathe([(.35,-1.1),(.62,-.95),(.7,-.2),(.52,.3),(.6,.9),(.5,1.5),(.72,1.75),(.5,1.75),(.36,1.2)],(X+.35,Y+1.45,0),'ch',b,rot=(0,0,-90),seg=26); [torus(.62-.02*k,.09,(X-.35+.42*k,Y+1.45,0),'br' if k%2 else 'st',b,rot=(0,0,90),seg=26,ring=7) for k in range(5)]
    # Spreizklauen und Netz in der Schuessel
    C=(X+2.15,Y+1.45,0); A=np.arange(8)*math.pi/4+.39; T=lambda a,t:(C[0]+.05+1.15*t,C[1]+(.55+1.15*t-.2*t*t)*math.cos(a),(.55+1.15*t-.2*t*t)*math.sin(a))
    for i,a in enumerate(A):
        tube([T(a,0),T(a,.5),T(a,1.0),(C[0]+1.55,C[1]+1.45*math.cos(a),1.45*math.sin(a))],.13,'st' if i%2 else 'pl',b,seg=9,r2=.015,sub=5); a2=A[(i+1)%8]
        for t in(.2,.45,.7,.95): p,q=V3(T(a,t)),V3(T(a2 if i<7 else a2+2*math.pi,t)); tube([tuple(p),tuple((p+q)/2+V3((-.1,0,0))-(V3((0,(p+q)[1]/2-C[1],(p+q)[2]/2)))*.12),tuple(q)],.03,'gl',b,seg=5,sub=4)
    sph(.38,(C[0]-.05,C[1],0),'gl',b,u=18,v=13); [sph(.3-.05*i,(X-1.1+.05*i,Y+.95+.55*i,0),'gl' if i==1 else 'dk',b,u=12,v=9) for i in range(3)]; fin([(X-1.4,Y+.5,-.8),(X-1.55,Y+2.0,-.5),(X-1.5,Y+2.4,0)],[(X-1.4,Y+.5,.8),(X-1.55,Y+2.0,.5),(X-1.5,Y+2.4,.02)],.16,'pl',b,nu=12,nv=8,bulge=(-.15,0,0)); sanduhr((X-1.5,Y+2.45,0),.2,.25,b)
    bein('a4l',(1.95,1.25),(3.4,-2.95),.46)
# ---------------------------------------------------------------- 5 Brutwagen-Koloss
def brut():
    b='a5'; H=Hull([E(-3.0,4.6,.7,.7,1.3),E(-2.0,4.8,1.45,1.3,2.3),E(.2,5.0,1.75,1.45,2.85,.1),E(2.4,4.8,1.55,1.35,2.5,.1),E(4.0,4.4,1.05,1.0,1.7),E(4.7,4.1,.55,.6,1.0)]); H.body('ch',b,sub=5); H.plate(.3,1.6,0,3.0,'pl',b,th=.26,off=.08,nu=8,flare=.45); H.plate(1.55,3.0,1.2,3.1,'ch',b,th=.26,off=.08,nu=8,flare=.35); H.plate(2.95,4.7,0,3.0,'pl',b,th=.26,off=.08,nu=10,flare=.35); [H.trim(u,0,3.0,b,w=.09,th=.18,o=.32,mat='br') for u in(.35,1.6,3.0,4.65)]; [H.rivets(a,a+1.0,2.6,6,b,o=.36,r=.1,mat='br') for a in(.45,1.75,3.3)]; frill(H,.4,.5,3.0,7,b,1.5,off=.4,r=.22,mat='st'); frill(H,3.1,.6,3.0,6,b,1.2,off=.38,r=.19,mat='st'); kopf(b,(5.2,4.0,0),2.1,cheli=1.)
    for s in S2:
        tube([(1.5,5.6,2.6*s),(3.2,5.8,2.2*s),(4.6,5.0,1.5*s)],.17,'bl',b,seg=9,sub=6); [spike((2.8-.8*i,4.0,(2.6+.12*min(i,2))*s),(.1-.2*i,-.15,1*s),.22,1.2,'st',b,seg=7) for i in range(4)]
        for x in(-1.4,.0,1.4): cyl(.3,.36,.7,(x,6.2,1.75*s),'st',b,rot=(14*s,0,0),seg=16); torus(.32,.08,(x,6.55,1.84*s),'gl',b,rot=(14*s,0,0),seg=18,ring=6)
    # Hinterleib: Eikapseln in Stahlspangen
    b='a5s'; G=leibH(b,[(-2.7,4.7,1),(-3.7,5.4,1),(-5.4,6.0,1),(-7.2,5.7,1),(-8.5,4.9,1),(-9.0,4.4,1)],[.9,2.0,2.65,2.2,1.2,.4],seam=3); sanduhr((-5.3,8.95,0),1.25,.75,b)
    for i in range(4):
        for s in S2:
            for v,r in((1.7,.62),(2.75,.7),(3.8,.55)): u=.95+i*.95; p=G.S(u,v,s)+G.N(u,v,s)*r*.35; r*=1-.12*abs(i-1.3); sph(r,tuple(p),'bl' if (i+int(v))%2 else 'gl',b,sc=(1,1.1,1),u=18,v=13); N=G.N(u,v,s); [torus(r*1.04,r*.09,tuple(p),'st',b,rot=(q,20*s,90),seg=20,ring=5) for q in(35*s,-35*s)]
    # Turm: Netzkanonen links und rechts, Brutmoerser
    b='a5r'; X,Y=.1,7.0; lathe([(2.2,-.55),(2.4,-.15),(2.1,.3),(1.3,.7),(.4,.8)],(X,Y,0),'ch',b,seg=34); torus(2.3,.16,(X,Y-.15,0),'br',b,seg=38,ring=7); torus(1.9,.09,(X,Y+.4,0),'gl',b,seg=36,ring=6); [spike((X+2.35*math.cos(a),Y-.1,2.35*math.sin(a)),(math.cos(a),.35,math.sin(a)),.16,.8,'st',b,seg=6) for a in np.arange(10)*.628+.314]
    G=Hull([E(X-1.3,Y+1.0,.5,.6,.9),E(X-.4,Y+1.25,.8,.8,1.25),E(X+.8,Y+1.1,.6,.65,.95),E(X+1.35,Y+1.0,.28,.35,.5)]); G.body('ch',b,sub=5); G.plate(.2,2.5,0,2.7,'pl',b,th=.17,off=.06,nu=10,flare=.25); G.trim(2.45,0,2.7,b,w=.08,th=.13,o=.17,mat='br'); [sph(.2-.03*i,(X+1.2-.2*i,Y+1.35+.13*i,(.24+.2*i)*s),'gl',b,u=12,v=9) for s in S2 for i in range(4)]
    lathe([(.7,-.9),(.95,-.4),(.9,.5),(.72,1.2),(.95,1.6),(.7,1.62),(.52,1.0)],(X-.6,Y+2.2,0),'st',b,rot=(0,0,-26),seg=26); [torus(.94-.06*k,.1,(X-.6+.17*k,Y+2.2+.36*k,0),'br' if k%2 else 'dk',b,rot=(0,0,-26),seg=28,ring=6) for k in range(3)]; sph(.55,(X+.08,Y+3.6,0),'gl',b,u=18,v=13); [tube([(X+.0+.75*math.cos(a),Y+3.5-.3*math.cos(a),.8*math.sin(a)),(X+.35+.9*math.cos(a),Y+4.0-.35*math.cos(a),.95*math.sin(a)),(X+.6+.45*math.cos(a),Y+4.55-.2*math.cos(a),.5*math.sin(a))],.13,'fa',b,seg=8,r2=.015,sub=5) for a in np.arange(6)*1.047]
    b='a5g'; x,y,z=X+.7,Y+1.0,1.65; loft([(x-.9,y,z-.5),(x-.2,y+.05,z),(x+.5,y,z)],[(.45,.4),(.62,.55),(.42,.42)],'ch',b,seg=14); fin([(x-.9,y+.5,z-.5),(x+.2,y+.75,z),(x+1.3,y+.45,z)],[(x-.9,y+.1,z+.45),(x+.2,y+.2,z+.68),(x+1.3,y+.1,z+.45)],.15,'pl',b,nu=12,nv=5,bulge=(0,.1,.1)); lauf((x+.5,y,z),2.2,.32,b,n=4); torus(.62,.06,(x-.25,y+.02,z),'gl',b,rot=(0,0,90),seg=22,ring=6)
    for a in np.arange(5)*1.257: tube([(x+2.55,y+.32*math.cos(a),z+.32*math.sin(a)),(x+3.0,y+.62*math.cos(a),z+.62*math.sin(a)),(x+3.5,y+.42*math.cos(a),z+.42*math.sin(a))],.085,'st',b,seg=8,r2=.012,sub=5)
    bein('a5l',(2.6,1.75),(4.5,-4.1),.64)
MODELS={'1':(spring,['a1','a1t']),'2':(renn,['a2','a2t']),'3':(gift,['a3','a3t','a3r','a3g']),'4':(netz,['a4','a4t','a4r']),'5':(brut,['a5','a5s','a5r','a5g'])}
LEG={'1':[('a1l',[(1.0,.75,32),(.35,.85,68),(-.3,.85,104)],2.05),('a1h',[(-.8,.7,142)],2.05)],'2':[('a2l',[(1.6,1.0,38),(.6,1.2,72),(-.5,1.2,108),(-1.4,1.0,144)],1.65)],'3':[('a3l',[(1.7,1.15,36),(.6,1.4,70),(-.4,1.4,108),(-1.1,1.1,146)],2.8)],'4':[('a4l',[(2.3,1.9,36),(.8,2.3,70),(-.9,2.3,108),(-2.4,1.9,146)],3.0)],'5':[('a5l',[(3.1,2.0,34),(1.2,2.5,68),(-.7,2.5,106),(-2.1,2.0,144)],4.15)]}
if __name__=='__main__':
    reset(); kit.BEV=.025; kit.AOD=.5; amats(); kit.MATS.setdefault('gm',kit.MATS['cb']); a=sys.argv[1:]; I=Matrix.Identity(4); w=a[0]; MI=Matrix.Diagonal((1,1,-1,1))
    if w=='back':
        PT=[]
        for q in('123' if a[1]=='a' else '45'): MODELS[q][0](); PT+=MODELS[q][1]+[k+x for k,_,_ in LEG[q] for x in'asf']
        finish('arv'+a[1],{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in PT}},size=2048,samples=6,groups=PT,margin=.002,lod=.36); sys.exit()
    f,g=MODELS[w]; f(); inst={k:[I,MI] if k[-1]=='g' else [I] for k in g}; [inst.update(legM(*l)) for l in LEG[w]]; big={'1':.8,'2':.95,'3':1.15,'4':1.45,'5':2.0}[w]; cam={'a':(12,9,13),'t':(-8,16,11),'f':(16,6,8)}[a[2] if len(a)>2 else 'a']
    preview(a[1],inst,cam=tuple(c*big for c in cam),tgt=(-.5,2.4*big,0),lens=50,spp=12,res=(700,520),mood=1)
