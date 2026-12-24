"""Fahrzeuge der Kh'tar: python ktveh.py 1..5 bild.png [a|t|f]  |  python ktveh.py back a|b"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kt import *
import kit
def fly():
    """1 Aasfliege: schlanke Riesenhornisse mit vier Hautfluegeln"""
    b='k1'
    H=Hull([E(-1.7,2.6,.22,.22,.2),E(-1.2,2.75,.55,.5,.5),E(-.3,2.95,.95,.8,.88,.1),E(.8,2.8,.92,.8,.88,.12),E(1.7,2.45,.6,.55,.6),E(2.2,2.3,.25,.25,.24)]); H.body('fl',b)
    H.plate(2.5,4.4,0,2.7,'pl',b,th=.12,skew=.1,skew1=-.35,nu=8,off=.05); H.plate(1.5,2.75,0,2.5,'ch',b,th=.12,skew=.2,skew1=-.05,flare=.22,nu=8); H.plate(.65,1.75,0,2.3,'c2',b,th=.12,skew=.2,skew1=0,flare=.25,nu=7); ribs(H,2.6,4.1,[.9,1.7],b,'pl',off=.14); frill(H,2.55,.7,2.6,4,b,.5); ridge(H,1.0,2.2,3,b,.75,r=.11); saddle(H,3.0,b)
    sph(.6,(2.6,2.2,0),'ch',b,sc=(1.15,.8,1.0),u=22,v=15); fin([(2.0,2.75,-.42),(2.55,2.98,0),(2.0,2.75,.42)],[(3.1,2.35,-.25),(3.45,2.2,0),(3.1,2.35,.25)],.14,'pl',b,nu=12,nv=6,bulge=(0,.1,0)); spike((2.7,2.75,0),(.6,1,0),.12,.8,'bn',b,bend=(.4,0,0))
    for s in S2:
        eye((2.75,2.28,.42*s),.27,b,s); mandible((3.0,1.8,.16),1.0,b,s,r=.13); mandible((2.95,1.62,.08),.6,b,s,r=.08,open_=.3)
        tube([(3.1,2.6,.18*s),(3.6,3.2,.45*s),(4.4,3.3,.85*s),(5.2,2.8,1.1*s)],.06,'c2',b,seg=7,r2=.02,sub=6); tube([(1.7,2.95,.5*s),(2.05,3.45,.9*s),(1.85,3.8,1.2*s)],.1,'bn',b,seg=8,r2=.05,sub=5)
        for x,k in((1.1,1),(.3,1.15),(-.5,1.35)):
            K=(x+.2*k,2.25,1.35*s); A=(x-.55,1.0,1.35*s); tube([(x,2.3,.55*s),(x+.15,2.5,1.0*s),K],.17,'fl',b,seg=10,r2=.11,sub=5); fin([(x+.05,2.6,.6*s),(x+.25,2.78,1.05*s),(K[0]+.05,2.4,1.45*s)],[(x+.3,2.3,.6*s),(x+.45,2.4,1.05*s),(K[0]+.2,2.1,1.42*s)],.09,'ch',b,nu=9,nv=4)
            tube([K,(x-.05,1.55,1.5*s),A],.12,'ch',b,seg=9,r2=.07,sub=5); tube([A,(x-1.1,.62,1.15*s),(x-1.75,.8,.95*s)],.075,'bn',b,seg=8,r2=.015,sub=5); spike((x-.1,1.6,1.5*s),(-.8,.2,.4*s),.05,.38,'bn',b)
        sph(.24,(.35,3.5,.72*s),'c2',b,u=12,v=9); sph(.2,(-.5,3.4,.66*s),'c2',b,u=12,v=9)
    b='k1t'; P=[(-1.45,2.6),(-2.2,2.78),(-3.1,2.7),(-4.1,2.25),(-4.95,1.45),(-5.35,.6)]; R=[.24,.62,.86,.78,.5,.2]
    G=Hull([E(x,y,r,r*.95,r) for (x,y),r in zip(P,R)]); G.body('fl',b)
    for i in range(6): u=.45+i*.76; G.plate(u,min(5,u+.72),0,3.3,['ch','c2','pl'][i%3],b,th=.11,off=.03,flare=.2,nu=5); frill(G,u+.08,.8,2.6,3,b,.34,off=.2,r=.08)
    for i in range(5): glowseam(G,.95+i*.76,3.5,4.6,b,w=.1,n=3)
    tube([(-5.0,1.35,0),(-5.45,.55,0),(-5.35,-.25,0),(-4.7,-.75,0)],.26,'bn',b,seg=12,r2=.015,sub=7); sac((-4.85,.95,0),.3,b); [tube([(-4.9,1.2,.18*s),(-5.4,.7,.5*s),(-5.4,.1,.45*s)],.09,'ch',b,seg=8,r2=.015,sub=5) for s in S2]
def head(b,p,r,s0=1,horn=0):
    """Kaeferkopf mit Stirnplatte, Augengruppen, doppelten Kiefern und Tastern"""
    x,y,z=p; sph(r,p,'ch',b,sc=(1.1,.78,1.1),u=26,v=17); fin([(x-r*.7,y+r*.62,-r*.75),(x-r*.2,y+r*.95,0),(x-r*.7,y+r*.62,r*.75)],[(x+r*.9,y+r*.12,-r*.45),(x+r*1.22,y+r*.05,0),(x+r*.9,y+r*.12,r*.45)],r*.2,'pl',b,nu=14,nv=7,bulge=(0,r*.12,0))
    for s in S2:
        eye((x+r*.42,y+r*.1,r*.78*s),r*.3,b,s); mandible((x+r*.75,y-r*.42,r*.3),r*1.5*s0,b,s,r=r*.2); mandible((x+r*.7,y-r*.62,r*.12),r*.8,b,s,r=r*.11,open_=.35)
        tube([(x+r*.8,y+r*.35,r*.35*s),(x+r*1.5,y+r*1.0,r*.95*s),(x+r*2.5,y+r*.8,r*1.6*s)],r*.08,'c2',b,seg=7,r2=.02,sub=6)
        for k in range(3): spike((x-r*(.1+.35*k),y+r*(.1-.05*k),r*1.05*s),(-.5,.2,1*s),r*.1,r*.45,'bn',b)
def hopper():
    """2 Sprungkaefer: breiter Panzer, Gabelhorn, kraeftige Sprungbeine, Sporensaecke unter den Deckfluegeln"""
    b='k2'
    H=Hull([E(-3.9,2.1,.3,.3,.4),E(-3.2,2.35,1.0,.75,1.45),E(-1.8,2.5,1.5,.95,2.05,.1),E(-.2,2.5,1.5,.95,2.05,.14),E(1.1,2.4,1.15,.85,1.65,.14),E(2.0,2.2,.7,.6,1.0),E(2.4,2.1,.3,.3,.45)]); H.body('fl',b)
    H.plate(3.2,5.7,0,3.2,'pl',b,th=.17,skew=.1,skew1=-.45,nu=10,flare=.2); ribs(H,3.4,5.2,[.8,1.6,2.4],b,'pl',off=.17,w=.09); frill(H,3.3,.5,3.1,6,b,.75,off=.22,r=.15); saddle(H,4.1,b)
    for i in range(5): H.plate(.5+i*.55,1.0+i*.55,3.25,5.6,'c2',b,th=.1,off=.02,nu=3,flare=.1); glowseam(H,1.05+i*.55,3.3,4.2,b,w=.09,n=3,o=.06)
    for s in S2:
        for x,y,z,r in((-3.1,2.95,.95,.46),(-3.75,2.5,.5,.4),(-2.6,2.3,1.85,.4),(-3.6,2.0,1.2,.32)): sac((x,y,z*s),r,b,sc=(1.15,1,1))
        tube([(1.7,3.25,.8*s),(2.05,3.8,1.2*s),(1.85,4.1,1.5*s)],.12,'bn',b,seg=8,r2=.06,sub=5)
        fin([(1.9,2.7,1.25*s),(.9,2.6,1.75*s),(-.2,2.5,2.05*s)],[(2.6,2.2,1.9*s),(1.0,2.0,2.7*s),(-.5,2.1,2.7*s)],.2,'ch',b,nu=14,nv=5,bulge=(0,.2,0)); [spike((2.0-k*.75,2.2-.03*k,(2.2+.2*min(k,2))*s),(.2-.3*k,-.1,1*s),.12,.6,'bn',b) for k in range(4)]
    head(b,(2.6,1.95,0),.82)
    tube([(2.6,2.5,0),(3.6,3.0,0),(4.5,3.8,0)],.36,'ch',b,seg=14,r2=.2,sub=7); [torus(.33-.05*k,.05,(2.95+.45*k,2.68+.3*k,0),'bn',b,rot=(0,0,-60),seg=18,ring=6) for k in range(3)]
    for s in S2: tube([(4.4,3.7,0),(5.05,4.15,.4*s),(5.25,4.9,.85*s)],.2,'bn',b,seg=10,r2=.02,sub=6); spike((3.7,3.15,.15*s),(.3,.5,1*s),.1,.5,'bn',b)
    b='k2e'; H.plate(.35,3.2,.04,2.95,'ch',b,th=.17,off=.1,skew=.55,skew1=0,nu=13,both=False); ribs(H,.95,3.1,[.35,.75,1.15,1.95,2.35,2.75],b,off=.26,th=.06,w=.045,both=False,nu=10); H.plate(.85,3.1,1.35,1.75,'pl',b,th=.07,off=.26,skew=.1,nu=10,both=False)
    for i in range(5): p=H.S(.8+i*.5,2.85)+H.N(.8+i*.5,2.85)*.2; spike(tuple(p),(-.7,.35,.9),.12,.6,'bn',b)
    leg('k2l',(1.5,1.15),(2.7,-1.95),.32); leg('k2h',(1.9,1.75),(3.0,-1.95),.46,barb=3)
def grub():
    """3 Saeureraupe: gepanzerte Glieder, Reihen von Saeuresaecken, Speiruessel auf dem Ruecken"""
    seg=[('k3a',3.2,1.35,1.5),('k3b',.7,1.6,1.8),('k3c',-1.9,1.55,1.75),('k3d',-4.3,1.2,1.35)]
    for i,(b,x,h,w) in enumerate(seg):
        H=Hull([E(x-1.45,2.0,h*.5,.55,w*.55),E(x-.9,2.1,h*.95,.85,w*.95,.1),E(x+.1,2.1,h*1.05,.9,w,.14),E(x+1.0,2.05,h*.85,.8,w*.85,.08),E(x+1.5,2.0,h*.45,.5,w*.5)]); H.body('fl',b)
        H.plate(.55,2.2,0,2.9,'ch',b,th=.17,flare=.28,skew=.1,nu=8); H.plate(1.75,3.6,0,2.7,'pl' if i%2==0 else 'c2',b,th=.15,flare=.2,skew=.1,skew1=-.25,nu=8); ribs(H,1.9,3.3,[.5,1.2,1.9],b,'pl' if i%2==0 else 'c2',off=.14); frill(H,.62,.6,2.8,5,b,.7,off=.32,r=.14); glowseam(H,2.4,3.3,4.4,b,w=.12,n=4,o=.05); ridge(H,1.0,3.0,2,b,.9,r=.15)
        for s in S2:
            if i in(1,2): sac((x-.1,2.95,w*.72*s),.62,b,sc=(1.2,1,.95),rib=4); sac((x-1.0,2.5,w*.95*s),.36,b)
            for k in(-.65,.45): tube([(x+k,1.6,w*.72*s),(x+k+.1,1.35,w*1.15*s),(x+k-.05,.75,w*1.28*s),(x+k+.12,.08,w*1.18*s)],.24,'ch',b,seg=10,r2=.05,sub=6); spike((x+k,1.1,w*1.24*s),(-.2,.2,1*s),.08,.4,'bn',b)
    b='k3a'; head(b,(4.95,1.95,0),1.05,1.1); [tube([(3.6,3.0,.7*s),(4.3,3.9,1.2*s),(5.3,4.2,1.35*s)],.24,'bn',b,seg=10,r2=.02,sub=6) for s in S2]
    b='k3d'; [tube([(-5.4,2.3,.4*s),(-6.4,2.9,.8*s),(-7.3,3.9,.7*s)],.22,'bn',b,seg=10,r2=.02,sub=6) for s in S2]; sac((-5.6,2.3,0),.55,b)
    b='k3t'; X,Y=.7,3.7; sph(.85,(X,Y,0),'fl',b,sc=(1.15,.75,1.1),u=22,v=15); [fin([(X-.9,Y+.1,.5*s),(X,Y+.75,.95*s),(X+.95,Y+.3,.6*s)],[(X-.9,Y+.6,.05*s),(X,Y+1.1,.1*s),(X+1.0,Y+.75,.05*s)],.16,'ch',b,nu=12,nv=5,bulge=(0,.12,.1*s)) for s in S2]
    lathe([(.3,-.4),(.5,0),(.42,.5),(.3,1.0),(.26,1.5),(.42,1.95),(.52,2.1),(.3,2.08),(.2,1.6)],(X+.8,Y+.35,0),'fl',b,rot=(0,0,-84),seg=22); [torus(.46-.04*k,.075,(X+1.0+k*.36,Y+.37+k*.04,0),'c2',b,rot=(0,0,96),seg=20,ring=6) for k in range(4)]; ring(6,lambda a,c,s_,d:tube([(X+2.6,Y+.5+.36*c,.36*s_),(X+3.0,Y+.55+.55*c,.55*s_),(X+3.3,Y+.58+.34*c,.34*s_)],.09,'bn',b,seg=7,r2=.015,sub=5)); cyl(.26,.26,.1,(X+2.75,Y+.55,0),'gl',b,rot=(0,0,-84),seg=14); [sac((X-.7,Y+.35,.55*s),.42,b) for s in S2]
def rhino():
    """4 Stachelpanzer-Kaefer: Nashornkaefer mit Rammhorn, Zwillings-Stachelwerfer auf dem Ruecken"""
    b='k4'
    H=Hull([E(-5.0,2.9,.4,.4,.6),E(-4.2,3.2,1.3,.95,1.9),E(-2.4,3.4,1.95,1.2,2.6,.15),E(-.4,3.4,1.95,1.2,2.65,.2),E(1.5,3.3,1.75,1.15,2.35,.22),E(3.1,3.0,1.2,.95,1.7,.12),E(3.9,2.8,.5,.5,.8)]); H.body('fl',b)
    H.plate(3.05,5.7,0,3.3,'pl',b,th=.24,skew=.1,skew1=-.5,nu=11,flare=.32); ribs(H,3.3,5.2,[.7,1.4,2.1,2.8],b,'pl',off=.24,w=.1,th=.1); frill(H,3.15,.3,3.2,8,b,1.05,off=.35,r=.2)
    H.plate(.3,3.25,.04,3.0,'ch',b,th=.22,off=.1,skew=.6,skew1=0,nu=14); ribs(H,.95,3.1,[.35,.8,1.25,1.7,2.15,2.6],b,off=.32,th=.09,w=.055,nu=10); H.plate(.3,2.9,3.0,3.5,'c2',b,th=.2,off=.08,nu=9,flare=.15)
    for i in range(6): H.plate(.5+i*.5,.95+i*.5,3.6,5.6,'c2',b,th=.12,off=.02,nu=3,flare=.12); glowseam(H,.98+i*.45,3.55,4.4,b,w=.12,n=3,o=.08)
    for s in S2:
        fin([(3.6,3.3,1.5*s),(2.2,3.3,2.3*s),(.6,3.2,2.6*s)],[(4.6,2.5,2.5*s),(2.4,2.2,3.7*s),(.0,2.5,3.6*s)],.3,'ch',b,nu=16,nv=5,bulge=(0,.3,0)); [spike((3.9-k*.9,2.45,(2.75+.3*min(k,2))*s),(.4-.3*k,-.1,1*s),.2,.95,'bn',b) for k in range(5)]
        for x,z,r in((-4.4,1.5,.5),(-3.4,2.3,.42),(-5.0,.6,.42)): sac((x,3.4,z*s),r,b)
    head(b,(4.1,2.55,0),1.15,1.15)
    tube([(4.0,3.3,0),(5.3,3.6,0),(6.6,4.4,0),(7.4,5.9,0)],.55,'bn',b,seg=16,r2=.05,sub=9); [torus(.56-.06*k,.09,(4.5+.5*k,3.42+.14*k,0),'c2',b,rot=(0,0,-76),seg=22,ring=7) for k in range(4)]; [spike((5.7+.5*k,3.95+.45*k,0),(-.6,1,0),.16,.7,'bn',b) for k in range(2)]
    tube([(2.6,4.6,0),(3.7,5.5,0),(5.0,5.8,0)],.42,'ch',b,seg=14,r2=.03,sub=7)
    b='k4t'; X,Y=-.9,5.5; lathe([(1.35,-.35),(1.5,-.1),(1.25,.25),(.7,.55),(.2,.62)],(X,Y,0),'ch',b,seg=26); torus(1.42,.14,(X,Y-.1,0),'bn',b,seg=28,ring=7); sph(.75,(X-.1,Y+.7,0),'fl',b,sc=(1.3,.8,1.1),u=22,v=15); sac((X-1.0,Y+.75,0),.55,b)
    for s in S2: fin([(X-1.1,Y+.7,.75*s),(X,Y+1.45,.9*s),(X+1.1,Y+1.0,.8*s)],[(X-1.1,Y+1.2,.05*s),(X,Y+1.75,.08*s),(X+1.2,Y+1.3,.05*s)],.16,'pl',b,nu=12,nv=5,bulge=(0,.12,0))
    b='k4g'; gunpod((X+.6,Y+.75,.95),b,3.0,.36); spike((X+.4,Y+1.2,.95),(-.6,1,.2),.12,.6,'bn',b)
    leg('k4l',(2.3,1.55),(3.9,-3.0),.55)
def matron():
    """5 Schwarmmutter: turmhohe Brutkoenigin mit Nackenschild, gluehendem Brutsack und Saeuremoerser"""
    b='k5'
    H=Hull([E(-2.6,4.2,.7,.7,.9),E(-1.6,4.3,1.8,1.4,2.2,.1),E(.2,4.4,2.35,1.6,2.8,.2),E(2.2,4.3,2.1,1.5,2.6,.25),E(3.9,4.0,1.4,1.2,1.8,.15),E(4.7,3.7,.6,.6,.9)]); H.body('fl',b)
    H.plate(2.1,4.7,0,3.4,'pl',b,th=.28,skew=.1,skew1=-.45,nu=11,flare=.4); ribs(H,2.35,4.3,[.6,1.2,1.8,2.4,3.0],b,'pl',off=.28,w=.09,th=.12); frill(H,2.2,.3,3.3,9,b,1.3,off=.42,r=.24)
    H.plate(.25,2.4,0,3.4,'ch',b,th=.26,flare=.35,skew=.3,nu=10); ribs(H,.7,2.2,[.4,.9,1.4,1.9,2.4,2.9],b,off=.28,th=.1,w=.06); frill(H,.45,.8,3.2,5,b,.9,off=.4,r=.18)
    for i in range(6): H.plate(.6+i*.55,1.1+i*.55,3.6,5.7,'c2',b,th=.14,off=.02,nu=3,flare=.15); glowseam(H,1.1+i*.5,3.6,4.5,b,w=.14,n=4,o=.1)
    # Nackenschild: Faecher aus fuenf Hornklingen mit Haut dazwischen
    A=[-68,-36,0,36,68]
    for a in A:
        c,s_=math.cos(math.radians(a)),math.sin(math.radians(a)); tube([(3.2,5.6+.3*c,1.0*s_),(2.4,7.0+.9*c,2.4*s_),(1.3,7.6+2.3*c,3.9*s_)],.3,'bn',b,seg=10,r2=.03,sub=8)
    for a,a2 in zip(A,A[1:]):
        q=lambda t,a:(3.1-1.75*t,5.7+1.6*t+(.3+1.55*t)*math.cos(math.radians(a)),(1.0+2.6*t)*math.sin(math.radians(a))); fin([q(0,a),q(.45,a),q(.92,a)],[q(0,a2),q(.45,a2),q(.92,a2)],.13,'pl',b,nu=12,nv=6,edge=.7,tipth=.7); m=(a+a2)/2; [sph(.15-.02*k,tuple(np.array(q(.35+.18*k,m))+np.array([.12,.02,0])),'gl',b,sc=(.6,1,1),u=10,v=7) for k in range(3)]
    for s in S2:
        fin([(4.2,4.2,1.6*s),(2.6,4.3,2.5*s),(.6,4.2,2.8*s)],[(5.4,3.2,2.7*s),(2.9,2.9,4.1*s),(.0,3.3,3.9*s)],.34,'ch',b,nu=16,nv=5,bulge=(0,.35,0)); [spike((4.6-k*1.0,3.15,(3.0+.35*min(k,2))*s),(.4-.3*k,-.1,1*s),.24,1.15,'bn',b) for k in range(5)]
        tube([(3.6,4.0,1.3*s),(5.2,5.0,2.4*s),(6.6,4.4,2.3*s)],.34,'ch',b,seg=12,r2=.22,sub=6); fin([(6.4,4.7,2.35*s),(7.5,4.3,2.1*s),(8.4,2.6,1.6*s)],[(6.3,4.1,2.3*s),(7.0,3.6,2.1*s),(8.4,2.55,1.58*s)],.22,'bn',b,nu=14,nv=4,edge=.1,tipth=.3)
    head(b,(5.0,3.3,0),1.35,1.2); [tube([(4.6,4.2,.5*s),(5.2,5.4,1.0*s),(4.7,6.6,1.3*s)],.3,'bn',b,seg=12,r2=.03,sub=7) for s in S2]
    # Brutsack: eigener Teil, pulsiert und schwingt nach
    b='k5s'; P=[(-2.3,4.2),(-3.4,4.5),(-5.0,4.6),(-6.8,4.2),(-8.1,3.4),(-8.7,2.7)]; R=[.7,1.75,2.25,2.05,1.2,.35]; G=Hull([E(x,y,r,r*.95,r*1.02) for (x,y),r in zip(P,R)]); G.body('fl',b)
    for i in range(5): u=.35+i*.92; G.plate(u,min(5,u+.62),0,2.5,'ch' if i%2 else 'c2',b,th=.2,off=.03,flare=.3,nu=6); frill(G,u+.08,.5,2.4,4,b,.8,off=.32,r=.17)
    for i in range(4):
        u=1.0+i*.92
        for s in S2:
            for v,r in((2.95,.5),(3.9,.42),(4.8,.34)): p=G.S(u,v,s)+G.N(u,v,s)*r*.25; sac(tuple(p),r*(1-.1*abs(i-1.3)),b)
    b='k5t'; X,Y=-.6,6.9; lathe([(1.7,-.5),(1.9,-.15),(1.6,.3),(1.0,.65),(.3,.75)],(X,Y,0),'ch',b,seg=30); torus(1.8,.17,(X,Y-.15,0),'bn',b,seg=32,ring=7); sph(1.0,(X-.2,Y+.8,0),'fl',b,sc=(1.3,.8,1.15),u=24,v=16)
    lathe([(.75,-.6),(1.0,0),(.85,.6),(.6,1.2),(.62,1.6),(.85,1.9),(.55,1.88),(.4,1.3)],(X-.6,Y+1.3,0),'fl',b,rot=(0,0,-28),seg=26); ring(7,lambda a,c,s_,d:tube([(X+.15+.55*c,Y+2.75-.3*c,.72*s_),(X+.45+.75*c,Y+3.3-.4*c,.95*s_),(X+.75+.4*c,Y+3.75-.2*c,.5*s_)],.14,'bn',b,seg=8,r2=.02,sub=5)); sph(.52,(X+.25,Y+2.75,0),'gl',b,u=18,v=12); [sac((X-1.4,Y+1.0,.75*s),.6,b) for s in S2]
    b='k5g'; gunpod((X+.9,Y+.85,1.45),b,3.6,.42); fin([(X-.2,Y+1.3,1.3),(X+1.2,Y+1.75,1.5),(X+2.6,Y+1.3,1.5)],[(X-.2,Y+1.0,1.95),(X+1.2,Y+1.3,2.1),(X+2.6,Y+1.05,1.9)],.16,'pl',b,nu=12,nv=5)
    leg('k5l',(2.6,1.8),(4.4,-3.9),.68,barb=3)
MODELS={'1':(fly,{'k1':1,'k1t':1}),'2':(hopper,{'k2':1,'k2e':'m'}),'3':(grub,{'k3a':1,'k3b':1,'k3c':1,'k3d':1,'k3t':1}),'4':(rhino,{'k4':1,'k4t':1,'k4g':'g'}),'5':(matron,{'k5':1,'k5s':1,'k5t':1,'k5g':'g'})}
def legs(k,hips,y):
    out={}
    for x,z,a in hips:
        for s in S2:
            M=Matrix.Translation(Vector((x,y,z*s)))@Matrix.Rotation(-math.radians(a)*s,4,'Y')
            for q in'asf': out.setdefault(k+q,[]).append(M)
    return out
if __name__=='__main__':
    reset(); kit.BEV=.03; kit.AOD=.5; kmats(); a=sys.argv[1:]; I=Matrix.Identity(4); w=a[0]
    MI=Matrix.Diagonal((1,1,-1,1))
    if w=='back': # python ktveh.py back a|b  (a = Stufe 1-3, b = Stufe 4-5)
        PT={'a':['k1','k1t','k2','k2e','k2la','k2ls','k2lf','k2ha','k2hs','k2hf','k3a','k3b','k3c','k3d','k3t'],'b':['k4','k4t','k4g','k4la','k4ls','k4lf','k5','k5s','k5t','k5g','k5la','k5ls','k5lf']}[a[1]]
        for q in('123' if a[1]=='a' else '45'): MODELS[q][0]()
        finish('ktv'+a[1],{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in PT}},size=2048,samples=6,groups=PT,margin=.002,lod=.4); sys.exit()
    f,g=MODELS[w]; f(); inst={k:[I] if v==1 else [I,MI] for k,v in g.items()}
    if w=='2': inst.update(legs('k2l',[(1.5,1.3,35),(-.3,1.7,85)],2.0)); inst.update(legs('k2h',[(-2.0,1.6,135)],2.0))
    if w=='4': inst.update(legs('k4l',[(2.2,2.1,40),(-.4,2.4,90),(-2.9,2.1,140)],3.05))
    if w=='5': inst.update(legs('k5l',[(3.0,2.3,38),(.6,2.6,88),(-1.3,2.2,138)],3.95))
    big={'4':1.35,'5':1.75,'3':1.25}.get(w,1)
    cam={'a':(12,12,13),'t':(-8,18,11),'f':(16,6,8)}[a[2] if len(a)>2 else 'a']; preview(a[1],inst,cam=tuple(c*big for c in cam),tgt=(0,2.2*big,0),lens=52,spp=14,res=(780,540))
