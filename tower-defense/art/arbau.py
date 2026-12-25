"""Bauwerke der Arachnae: gotischer Schwarzstahl auf Spinnenbeinen, Seidennetze, Kokons und violette Sanduhren"""
from bau import *; from arsp import *; from bau import P_,knolle,fangring,reif,run,TA,TB
from arinf import amats
ring=kit.ring; S=math.sin; C_=math.cos
def mats(): amats(); material('sn','#1c1a26',.1,.55,wear='#6a6480',wearAmt=.55,grime=.6,bump=1.0,seed=31,dust='#07060b')
def strebe(P,r,b,mat='ch',g=1,seg=9,r2=.03,rand=1):
    """Spinnenbein: Schaft mit stumpfer Rueckenkante, Gelenkringen und Borsten"""
    Q=[V3(p) for p in P]; tube(P,r,mat,b,seg=seg,r2=r2,sub=5); n=len(Q)
    for i in range(1,n-1):
        d=cr(Q,i+.1)-cr(Q,i-.1); reif(Q[i],d,r*(1.15-.3*i/n),r*.24,'st',b,seg=14); 
        if g: sph(r*.38,tuple(Q[i]+V3((0,r*.95,0))),'gl',b,u=8,v=6)
    if rand:
        for i in range(4): t=.35+.5*i*(n-1)/4; p=cr(Q,min(t,n-1.2)); e=V3((p[0],0,p[2])); e=e/max(.01,np.linalg.norm(e)); spike(tuple(p+e*r*.6),tuple(e+V3((0,.9,0))),r*.28,r*1.9,'st',b,seg=5)
def netz(f,n,m,b,r=.022,nuv=None):
    """Netz: f(u,v)->Punkt, n Speichen (v), m Faeden (u), durchhaengend"""
    for j in range(n+1): tube([f(u/4,j/n) for u in range(5)],r*1.3,'si',b,seg=5,sub=2)
    for i in range(1,m+1):
        for j in range(n): A,B=V3(f(i/m,j/n)),V3(f(i/m,(j+1)/n)); c=V3(f(max(0,i/m-.35/m),(j+.5)/n)); tube([tuple(A),tuple(c),tuple(B)],r,'si',b,seg=4,sub=3)
def scheibennetz(p,R,n,m,b,ax='y',r=.022,r0=.18):
    x,y,z=p; g=lambda a,q:(x+q*C_(a),y,z+q*S(a)) if ax=='y' else (x,y+q*S(a),z+q*C_(a))
    for j in range(n):
        a=j*6.2832/n; tube([g(a,r0),g(a,R)],r*1.4,'si',b,seg=5,sub=1)
        for i in range(m): q=r0+(R-r0)*(i+1)/m; tube([g(a,q),g(a+3.1416/n,q*.88),g(a+6.2832/n,q)],r,'si',b,seg=4,sub=3)
def kokon(p,l,r,b,rot=0,gl=1,k=0):
    """Seidenkokon mit Wickelfaeden, innen glimmt es"""
    x,y,z=p; knolle([(.02,-l/2),(r*.75,-l*.3),(r,0),(r*.8,l*.28),(r*.3,l*.45),(.03,l*.52)],p,'si',b,lob=((3,.05,k),(7,.025,1)),seg=18,rot=(rot,0,0)) if not rot else loft([(x-l/2,y,z),(x-l*.2,y,z),(x+l*.15,y,z),(x+l/2,y,z)],[.05,r,r*.95,.05],'si',b,seg=16)
    if not rot:
        for i in range(5): t=-.32+.15*i; torus(r*(1.04-abs(t)*1.05),.025,(x,y+l*t,z),'dk' if i%2 else 'si',b,rot=(12*(-1)**i,0,9),seg=16,ring=4)
        if gl: sph(r*.42,(x+r*.72,y+l*.05,z),'gl',b,sc=(.5,1.5,.8),u=12,v=9)
def zinne(p,h,r,b,g=1):
    """gotische Spitze"""
    x,y,z=p; lathe([(r,0),(r*1.15,h*.08),(r*.8,h*.16),(r*.7,h*.45),(r*.95,h*.5),(r*.6,h*.58),(.02,h)],p,'dk',b,seg=8,smooth=25); [spike((x+r*.7*C_(a),y+h*.55,z+r*.7*S(a)),(C_(a),.8,S(a)),r*.2,h*.16,'st',b,seg=5) for a in[k*1.5708+.785 for k in range(4)]]
    if g: sph(r*.36,(x,y+h*.52,z),'gl',b,u=8,v=6); reif((x,y+h*.3,z),(0.001,1),r*.76,r*.12,'br',b,seg=12)
def pl():
    b='pl'; lathe([(2.35,-.9),(2.38,-.35),(2.2,-.05),(1.9,.05),(1.85,.3),(1.6,.38),(1.55,.52),(1.3,.55)],(0,0,0),'sn',b,seg=16,smooth=25); torus(1.72,.06,(0,.4,0),'gl',b,seg=40,ring=6); torus(2.2,.05,(0,.0,0),'br',b,seg=36,ring=5); scheibennetz((0,.59,0),1.35,8,3,b)
    for i in range(8): a=i*.7854+.39; strebe([P_(a,1.45,.35),P_(a,2.05,.85),P_(a,2.45,.3),P_(a,2.75,-.8)],.16,b,g=i%2)
def l2():
    b='l2'
    for i in range(3): a=i*2.094+.7; zinne(P_(a,1.98,.2),1.5,.2,b); kokon(P_(a+.55,1.95,.6),.75,.2,b,k=i)
def l3():
    b='l3'
    for i in range(6): a=i*1.047+.2; tube([P_(a,1.9,.1),P_(a,2.55,1.0),P_(a,2.35,2.0),P_(a,1.7,2.5)],.12,'st',b,seg=8,r2=.012,sub=5); sph(.09,P_(a,2.5,1.15),'gl',b,u=8,v=6)
def turm(b,h,r0,r1,n=6):
    """gerippter Mast mit Kreuzfaeden"""
    lathe([(r0,.5),(r0*1.1,.62),(r0*.8,.8),(r1*.8,h*.6),(r1,h-.18),(r1*1.15,h)],(0,0,0),'dk',b,seg=n*2,smooth=25)
    for i in range(n): a=i*6.2832/n; tube([P_(a,r0*1.25,.45),P_(a,r0*1.0,h*.4),P_(a,r1*1.0,h*.72),P_(a,r1*1.35,h)],.09,'ch',b,seg=7,r2=.07,sub=4); sph(.07,P_(a,r0*1.07,h*.4),'gl',b,u=8,v=6)
def leib(b,x,y,l,w,h,mat='ch'):
    """Spinnenhinterleib als Rumpf, Ruecken mit Sanduhr"""
    H=Hull([E(x-l*.5,y+.05,h*.25,h*.2,w*.25),E(x-l*.36,y+h*.12,h*.8,h*.6,w*.75,.04),E(x-l*.08,y+h*.15,h,h*.7,w,.06),E(x+l*.22,y+h*.05,h*.75,h*.6,w*.78,.04),E(x+l*.45,y,h*.4,h*.4,w*.42)]); H.body('ch',b); H.plate(.3,2.9,0,1.8,'pl',b,th=.1,off=.03,flare=.08); return H
def uhr(H,b,uc=1.75,l=.75,w=1.15,o=.13):
    """Sanduhr, die der Rueckenschale folgt"""
    for q in S2:
        for i in range(12): u0=uc+q*l*i/12; u1=uc+q*l*(i+1.03)/12; H.plate(min(u0,u1),max(u0,u1),0,w*(i+.5)/12,'gl',b,th=.035,off=o,nu=2)
def kopf_(b,x,y,s,n=8):
    """Spinnenkopf mit acht Augen und Giftklauen"""
    sph(.55*s,(x,y,0),'ch',b,sc=(1.1,.85,1),u=20,v=14)
    for k,(dy,dz,r) in enumerate(((.12,.14,.13),(.05,.34,.1),(.3,.12,.09),(.28,.3,.07))): [sph(r*s*1.25,(x+(.5-.35*dz)*s,y+dy*s,dz*s*q),'dk',b,u=12,v=8) for q in S2]; [sph(r*s,(x+(.545-.35*dz)*s,y+dy*s,dz*s*q),'gl',b,u=12,v=8) for q in S2]
    for q in S2: tube([(x+.35*s,y-.2*s,.2*s*q),(x+.72*s,y-.3*s,.3*s*q),(x+.8*s,y-.75*s,.22*s*q),(x+.62*s,y-1.05*s,.08*s*q)],.13*s,'fa',b,seg=9,r2=.012,sub=5); reif((x+.55*s,y-.26*s,.26*s*q),(1,-.3),.13*s,.035*s,'st',b,seg=12)
def gat():
    b='gat_b'; G=2.4; turm(b,G,.75,.55)
    b='gat_t'; y=G+.65; lathe([(.62,G-.05),(.7,G+.08),(.45,G+.2)],(0,0,0),'st',b,seg=18); H=leib(b,-.45,y,2.1,.72,.72); uhr(H,b); kopf_(b,.55,y-.02,.62)
    for s in S2:
        for k in range(4): strebe([(-.2+.12*k,y-.1,.55*s),(-.5+.35*k,y+.75-.1*k,1.15*s),(-.75+.55*k,y+.1,1.6*s),(-.8+.62*k,y-.75,1.65*s)],.075,b,g=0,rand=0)
        cyl(.24,.24,.7,(-.2,y+.05,.85*s),'st',b,rot=(0,0,90),seg=14); [reif((-.42+.22*k,y+.05,.85*s),(1,0),.25,.035,'gl' if k==1 else 'dk',b,seg=16) for k in range(3)]
    b='gat_s'; cyl(.3,.36,.4,(.95,y,0),'dk',b,rot=(0,0,-90),seg=16); ring(6,lambda a,c,s,d:(cyl(.07,.055,1.7,(1.95,y+.24*c,.24*s),'st',b,rot=(0,0,-90),seg=8),spike((2.75,y+.24*c,.24*s),(1,0,0),.05,.42,'st',b,seg=6),sph(.05,(1.3,y+.3*c,.3*s),'gl',b,u=7,v=5))); [reif((x,y,0),(1,0),.27,.055,'br',b,seg=20) for x in(1.45,2.35)]
def roc():
    b='roc_b'; K=1.8; turm(b,K,1.0,.8,8)
    b='roc_t'; y=K+.75; lathe([(.85,K-.05),(.95,K+.1),(.6,K+.25)],(0,0,0),'st',b,seg=20); H=leib(b,-.35,y,2.5,.95,.8); uhr(H,b)
    for s in S2:
        for k in range(2):
            A=V3((-.45+.1*k,y+.35+.5*k,(.85-.3*k)*s)); d=V3((.82,.55,.06*s)); d/=np.linalg.norm(d); at=lambda t:tuple(A+d*t); loft([at(-.35),at(0),at(1.0),at(1.5)],[.12,.27,.27,.31],'dk',b,seg=16); loft([at(.15),at(.5),at(.85)],[.29,.31,.29],'bl',b,seg=16); [reif(at(t),d,.29,.05,'br',b,seg=18) for t in(.12,.9)]; reif(at(1.5),d,.3,.06,'st',b,seg=18); sph(.22,at(1.44),'gl',b,u=12,v=9); fangring(at(1.5),d,.3,6,.32,.05,'st',b,inn=-.2); spike(at(-.3),tuple(-d),.12,.5,'st',b)
        strebe([(-.9,y-.2,.7*s),(-1.4,y+.7,1.3*s),(-1.1,y+.2,1.75*s),(-.9,y-.7,1.8*s)],.1,b,g=1,rand=0); strebe([(.5,y-.2,.6*s),(1.0,y+.45,1.2*s),(1.45,y-.1,1.5*s),(1.5,y-.8,1.5*s)],.1,b,g=1,rand=0)
    kopf_(b,.9,y-.1,.75)
def las():
    b='las_b'; G=2.8; turm(b,G,.7,.42); [tube([P_(a,.8,.6),P_(a+.8,.75,1.3),P_(a+1.6,.5,2.0),P_(a+2.4,.45,2.7)],.05,'gl',b,seg=6,sub=4) for a in(0,2.094,4.189)]
    b='las_t'; y=G+.75; lathe([(.5,G-.05),(.55,G+.1),(.3,G+.25)],(0,0,0),'st',b,seg=16); sph(.62,(0,y,0),'dk',b,u=22,v=15); sph(.5,(.24,y,0),'gl',b,u=24,v=16); reif((.42,y,0),(1,0),.5,.09,'br',b,seg=28); [sph(.13,(-.05+.1*C_(a*2),y+.62*S(a),.62*C_(a)),'gl',b,u=10,v=7) for a in(.7,1.57,2.44,3.9,5.5)]
    for i in range(8): a=i*.7854+.39; c,s=C_(a),S(a); q=lambda x,r:(x,y+r*c,r*s); tube([q(-.3,.5),q(-.55,1.15),q(.35,1.5),q(1.25,.95),q(1.7,.42)],.1,'ch',b,seg=8,r2=.02,sub=6); reif(q(.35,1.5),(1,-.1*c),.1,.03,'st',b,seg=10,rg=5); sph(.05,q(.35,1.62),'gl',b,u=7,v=5); 
    scheibennetz((-.5,y,0),1.25,8,3,b,ax='x',r0=.5)
def cry():
    b='cry_b'; turm(b,2.2,.85,.5); [strebe([P_(a,.6,1.8),P_(a,1.5,2.6),P_(a,1.75,3.6),P_(a,1.2,4.4)],.13,b) for a in(1.5708,-1.5708)]; [kokon(P_(a,1.5,1.5),.9,.24,b,k=i) for i,a in enumerate((.6,2.6,3.9))]; [tube([P_(a,1.5,1.95),P_(a,.6,2.3)],.02,'si',b,seg=4) for a in(.6,2.6,3.9)]
    b='cry_s'; Y=3.55; lathe([(.32,-.2),(.38,0),(.32,.2)],(0,Y,0),'br',b,seg=18); sph(.3,(0,Y,0),'gl',b,sc=(1,1.5,1)); torus(1.5,.09,(0,Y,0),'dk',b,seg=48,ring=8); torus(1.5,.03,(0,Y+.1,0),'gl',b,seg=48,ring=5); scheibennetz((0,Y,0),1.48,10,5,b,r=.026,r0=.3); [spike(P_(a,1.55,Y),P_(a+.6,1,0),.07,.5,'st',b,seg=6) for a in[k*.628 for k in range(10)]]
def art():
    b='art_b'; K=1.75; lathe([(1.2,.5),(1.3,.7),(.9,1.0),(.85,1.4),(1.15,K)],(0,0,0),'dk',b,seg=16,smooth=25); [strebe([P_(a,.8,1.3),P_(a,1.8,2.1),P_(a,2.5,1.0),P_(a,2.95,-.7)],.2,b) for a in[k*.7854+.39 for k in range(8)]]
    b='art_t'; y=K+.8; lathe([(1.1,K-.05),(1.2,K+.12),(.8,K+.3)],(0,0,0),'st',b,seg=24); H=leib(b,-1.0,y+.1,3.0,1.1,1.0); uhr(H,b); d=V3((.88,.47,0)); d/=np.linalg.norm(d); A=V3((-.1,y+.35,0)); at=lambda t,u=0,z=0:tuple(A+d*t+V3((-d[1],d[0],0))*u+V3((0,0,z)))
    for z in(.34,-.34): loft([at(-.4,0,z),at(1.5,0,z),at(4.4,0,z*.8)],[.16,.13,.09],'st',b,seg=12)
    cyl(.2,.2,3.4,at(1.9,-.02),'bl',b,rot=(0,0,math.degrees(math.atan2(d[1],d[0]))-90),seg=16); [reif(at(t),d,.42-.04*t,.07,'dk' if i%2 else 'br',b,seg=22) for i,t in enumerate((.1,.8,1.5,2.2,2.9,3.6))]; spike(at(3.4),tuple(d),.2,1.7,'st',b,seg=10); [spike(at(4.2,0,.05*s),tuple(-d*.8+V3((0,0,.9*s))),.07,.5,'st',b,seg=6) for s in S2]
    for s in S2:
        tube([at(4.3,0,.27*s),at(3.6,.25,1.1*s),at(2.4,.2,1.75*s),at(1.3,.0,1.5*s)],.13,'ch',b,seg=9,r2=.05,sub=6); tube([at(1.3,0,1.5*s),at(.2,.1,.3*s)],.03,'si',b,seg=5); cyl(.42,.42,.32,(-.3,y-.05,1.15*s),'st',b,rot=(90,0,0),seg=20); torus(.36,.1,(-.3,y-.05,1.25*s),'si',b,rot=(90,0,0),seg=22); strebe([(-1.6,y,.8*s),(-2.2,y+1.0,1.5*s),(-2.2,y+.2,2.0*s),(-2.1,y-.7,2.1*s)],.11,b,rand=0)
    netz(lambda u,v:at(1.6+2.5*u,.28*S(v*3.14),(1.5-1.15*u)*(2*v-1)),6,4,b)
def bar():
    b='bar_b'; lathe([(2.6,-.9),(2.62,-.2),(2.4,.1),(2.1,.15),(2.05,.4),(1.8,.45)],(0,0,0),'sn',b,seg=18,smooth=25); torus(2.2,.05,(0,.22,0),'gl',b,seg=44,ring=5)
    for x in(-1.4,-.2,1.0): [strebe([(x,.2,1.9*s),(x-.05,1.7,2.15*s),(x,2.9,1.2*s),(x,3.2,-.1*s)],.17,b,g=1) for s in S2]
    for x in(-.8,.4): netz(lambda u,v:(x+(v-.5)*1.15,3.05-abs(2*u-1)**2.2*2.4,(2*u-1)*1.8),4,7,b)
    for i,(x,z,h) in enumerate(((-.9,.75,1.6),(-.85,-.8,1.75),(.2,.95,1.45),(.25,-.95,1.55),(-.3,0,1.9))): kokon((x,h-.1,z),1.35,.36,b,k=i); tube([(x,h+.55,z),(x,2.95,z*.5)],.03,'si',b,seg=4)
    [strebe([(1.5,.2,1.1*s),(2.2,1.9,1.2*s),(2.4,2.9,.55*s),(2.3,2.6,.05*s)],.2,b) for s in S2]; sanduhr((2.35,3.05,0),.34,.22,b); [zinne((1.9,.15,1.7*s),1.7,.24,b) for s in S2]; [sph(.12,(2.0,.55+.3*k,.55*s),'gl',b,u=8,v=6) for s in S2 for k in range(2)]
def wal():
    b='wal_b'; pos=[(-.055*(k*1.08)**2*.8+.35,k*1.08) for k in range(-3,4)]
    for i,(x,z) in enumerate(pos): h=2.7+.3*(i%2); lathe([(.42,-.9),(.4,.1),(.28,.3)],(x,0,z),'sn',b,seg=8); tube([(x-.05,.1,z),(x-.3,h*.45,z),(x+.05,h*.85,z),(x+.75,h*.98,z)],.17,'ch',b,seg=9,r2=.02,sub=6); [spike((x-.1+.1*k,.65+.6*k,z),(1,.35,.0),.11,.85-.1*k,'st',b) for k in range(3)]; sph(.1,(x-.12,h*.5,z+.0),'gl',b,sc=(1,1,1.9),u=8,v=6)
    for i in range(6):
        (x0,z0),(x1,z1)=pos[i],pos[i+1]; f=lambda u,v:(x0+(x1-x0)*v-.22+.1*S(v*3.14)+.3*u*u,.25+2.1*u-.2*S(v*3.14)*u,z0+(z1-z0)*v); netz(f,3,5,b,r=.028)
        if i in(1,4): kokon((x0-.05,1.3,(z0+z1)/2),1.1,.27,b,k=i)
def gen():
    b='gen_b'; lathe([(2.4,-.9),(2.42,-.2),(2.1,.05),(1.7,.15),(1.6,.5),(1.1,.6),(.95,1.4),(1.2,1.55)],(0,0,0),'sn',b,seg=16,smooth=25); torus(1.66,.05,(0,.36,0),'gl',b,seg=40,ring=5)
    for i in range(4): a=i*1.5708+.785; strebe([P_(a,1.7,.0),P_(a,2.4,1.6),P_(a,2.1,3.4),P_(a,1.2,4.7),P_(a,.6,4.85)],.2,b,r2=.03); zinne(P_(a+.785,1.95,.05),1.8,.24,b)
    for i in range(4): a=i*1.5708; netz(lambda u,v:P_(a-.785+1.5708*v,2.05-.5*abs(S(v*3.14)),1.1+1.9*u),4,4,b)
    b='gen_s'
    for s in S2: lathe([(.05,0),(.18,.12),(.5,.55),(.62,.95),(.55,1.05)],(0,3.05,0),'bl',b,rot=(0 if s>0 else 180,0,0),seg=20); lathe([(.66,1.0),(.75,1.08),(.66,1.2),(.2,1.32),(.03,1.5)],(0,3.05,0),'br',b,rot=(0 if s>0 else 180,0,0),seg=20)
    sph(.2,(0,3.05,0),'gl',b); [cyl(.045,.045,2.1,P_(a,.66,3.05),'st',b,seg=7) for a in[k*1.5708 for k in range(4)]]; [torus(1.15+.15*k,.05,(0,3.05,0),'st' if k else 'gl',b,rot=(25+50*k,0,20),seg=40,ring=6) for k in range(2)]
def rep():
    b='rep_b'; lathe([(2.4,-.9),(2.42,-.2),(2.1,.05),(1.7,.15),(1.3,.45),(.55,.6),(.4,2.6),(.6,2.8)],(0,0,0),'sn',b,seg=16,smooth=25); torus(1.9,.05,(0,.16,0),'gl',b,seg=40,ring=5)
    for i in range(6): a=i*1.047; strebe([P_(a,.4,2.6),P_(a,1.5,3.6),P_(a,2.3,2.7),P_(a,2.1,1.3)],.13,b); spike(P_(a,2.1,1.35),(0,-1,0),.05,.65,'st',b); tube([P_(a,2.1,1.0),P_(a+.3,1.6,.9),P_(a+.52,1.35,.75)],.022,'si',b,seg=4)
    for i in range(3): a=i*2.094+.52; cyl(.34,.34,.5,P_(a,1.4,.75),'si',b,seg=18); [cyl(.44,.44,.07,P_(a,1.4,.75+.28*s),'br',b,seg=18) for s in S2]; sph(.12,P_(a,1.4,1.12),'gl',b,u=9,v=7)
    b='rep_s'; torus(.95,.08,(0,3.25,0),'br',b,seg=36); scheibennetz((0,3.25,0),.95,8,3,b); sph(.34,(0,3.3,0),'gl',b,sc=(1,1.2,1)); [spike(P_(a,1.0,3.25),P_(a,1,.5),.05,.4,'st',b,seg=5) for a in[k*.7854 for k in range(8)]]
def cmp():
    b='cmp_b'; lathe([(3.5,-1),(3.52,-.2),(3.2,.05),(2.9,.1),(2.8,.45),(2.5,.5)],(0,0,0),'sn',b,seg=20,smooth=25); torus(2.98,.06,(0,.26,0),'gl',b,seg=52,ring=5); H=leib(b,-.5,2.1,5.0,1.75,1.75); uhr(H,b); [bolzen([tuple(H.S(u,2.4,s)+H.N(u,2.4,s)*.08) for u in(.8,1.4,2.0,2.6)],b,r=.13,mat='gl') for s in S2]
    for s in S2:
        for k in range(4): strebe([(-1.6+.75*k,1.9,1.2*s),(-2.3+1.25*k,4.0-.15*k,2.4*s),(-2.7+1.6*k,2.0,3.2*s),(-2.8+1.75*k,-.8,3.4*s)],.24,b)
        zinne((1.9,.3,1.5*s),3.4,.36,b); zinne((-2.3,.3,1.4*s),2.8,.32,b)
    box((.3,1.8,1.9),(1.75,1.25,0),'dk',b,top=(1,.75)); box((.12,1.45,1.35),(1.92,1.15,0),'gl',b,top=(1,.7)); [strebe([(2.0,.3,1.0*s),(2.4,1.6,1.05*s),(2.6,2.6,.4*s),(2.5,2.35,0)],.17,b,g=0) for s in S2]; kopf_(b,2.1,3.0,1.05); [kokon((2.6,.9,1.95*s),1.2,.32,b) for s in S2]
def rec():
    b='rec_b'; lathe([(2.9,-1),(2.92,-.2),(2.6,.1),(2.3,.8),(2.0,.9),(1.8,.5),(.6,.3)],(0,0,0),'sn',b,seg=18,smooth=25); torus(2.42,.06,(0,.5,0),'gl',b,seg=48,ring=5)
    for i in range(4): a=i*1.5708+.785; strebe([P_(a,2.2,.6),P_(a,2.7,2.2),P_(a,1.7,3.3),P_(a,.6,2.9),P_(a,.35,2.0)],.2,b,r2=.03); 
    for i in range(16): a=i*2.4; r=.3+.085*i; box((.4,.16,.3),P_(a,r,.55),('st','br','dk')[i%3],b,rot=(25*S(i),i*47,18*C_(i)))
    for s in S2: tube([(1.6,.6,.8*s),(2.7,1.2,1.1*s),(3.2,.9,.6*s),(3.3,.5,.15*s)],.2,'fa',b,seg=10,r2=.02,sub=5)
    b='rec_s'
    for R,y,n,sp in((1.15,1.35,12,0),(.72,1.75,8,.3)): torus(R*.86,.15,(0,y,0),'br' if sp else 'st',b,seg=32,ring=8); [box((.3,.22,.26),P_(a,R*1.02,y),'st',b,rot=(0,-math.degrees(a),0),top=(.7,.7)) for a in[k*6.2832/n+sp for k in range(n)]]; [box((R*1.5,.1,.13),(0,y,0),'dk',b,rot=(0,k*60,0)) for k in range(3)]
    cyl(.14,.14,1.7,(0,1.5,0),'dk',b,seg=12); sph(.26,(0,2.3,0),'gl',b)
def dri():
    b='dri_b'; lathe([(2.9,-1),(2.8,-.4),(2.3,-.05),(1.3,.05)],(0,0,0),'sn',b,seg=16,smooth=25); H=leib(b,-.55,4.3,2.8,.95,.95); uhr(H,b); kopf_(b,.95,4.2,.85); [strebe([P_(a,.6,4.1),P_(a,2.0,5.3),P_(a,2.8,3.0),P_(a,3.1,-.7)],.17,b) for a in[k*.7854+.39 for k in range(8)]]
    b='dri_s'; loft([(0,3.9,0),(0,2.6,0),(0,.9,0),(0,-.5,0)],[.3,.36,.3,.04],'fa',b,seg=14); tube([P_(t*.9,.44-.026*t,3.3-.25*t) for t in range(15)],.08,'st',b,seg=6,r2=.03); [torus(.42,.08,(0,y,0),'br',b,seg=20) for y in(3.5,2.9)]; torus(.4,.05,(0,3.2,0),'gl',b,seg=20)
def op():
    b='op_b'; lathe([(5.4,-1.3),(5.42,-.3),(5.0,.02),(4.4,.05),(4.3,.35),(3.2,.4)],(0,0,0),'sn',b,seg=24,smooth=25); torus(4.55,.07,(0,.2,0),'gl',b,seg=64,ring=5); scheibennetz((0,.46,0),4.1,16,5,b,r=.03,r0=1.8); lathe([(1.9,.3),(2.0,.6),(1.4,.9),(1.1,2.2),(1.5,2.9),(1.6,3.0)],(0,0,0),'dk',b,seg=16,smooth=25)
    for i in range(8): a=i*.7854+.39; strebe([P_(a,1.2,2.4),P_(a,3.2,3.9),P_(a,4.7,2.4),P_(a,5.3,-.8)],.27,b); tube([P_(a,1.75,.5),P_(a,1.3,1.4),P_(a,1.6,2.9)],.12,'ch',b,seg=8,r2=.09)
    for i in range(8): a=i*.7854; netz(lambda u,v:tuple((V3(P_(a-.39+.785*v,3.2+1.5*u-.35*S(v*3.14),3.8-1.45*u)))),3,3,b,r=.03); (zinne(P_(a,4.0,.3),2.0,.3,b) if i%2 else kokon(P_(a,3.4,1.2),1.4,.36,b,k=i))
    b='op_t'; y=3.75; lathe([(.85,2.95),(.95,3.1),(.5,3.3)],(0,0,0),'st',b,seg=20); H=leib(b,-.5,y,2.3,.8,.75); uhr(H,b); kopf_(b,.65,y,.75); [cyl(.09,.06,1.7,(1.6,y+.25,.42*s),'st',b,rot=(0,0,-90),seg=9) for s in S2]; [sph(.1,(2.45,y+.25,.42*s),'gl',b,u=9,v=7) for s in S2]
def hq():
    b='hq_b'; lathe([(7.8,-2.2),(7.82,-.5),(7.2,-.05),(6.4,0),(6.3,.5),(5.4,.55),(5.3,1.1),(4.6,1.15)],(0,0,0),'sn',b,seg=32,smooth=25); torus(6.6,.09,(0,.18,0),'gl',b,seg=90,ring=6); torus(5.55,.07,(0,.8,0),'gl',b,seg=80,ring=5)
    H=leib(b,-1.4,5.6,8.4,3.0,3.2); uhr(H,b); H.vent(1.2,2.6,3.2,5,b,du=.1,o=.12); kopf_(b,3.2,5.4,2.1); [bolzen([tuple(H.S(u,2.2,s)+H.N(u,2.2,s)*.14) for u in(.7,1.2,1.7,2.2,2.7)],b,r=.22,mat='gl') for s in S2]
    lathe([(4.2,1.0),(4.0,1.5),(2.6,2.2),(2.2,3.4),(3.0,4.4)],(-.8,0,0),'dk',b,seg=20,smooth=25); [tube([(-.8+4.2*C_(a),1.0,4.2*S(a)),(-.8+3.0*C_(a),2.3,3.0*S(a)),(-.8+2.6*C_(a),3.6,2.6*S(a)),(-.8+3.1*C_(a),4.7,3.1*S(a))],.22,'ch',b,seg=9,r2=.16) for a in[k*.628 for k in range(10)]]
    for s in S2:
        for k in range(4): strebe([(-1.8+1.15*k,5.2,2.2*s),(-4.2+2.45*k,9.6-.35*abs(k-1.3),4.9*s),(-5.6+3.4*k,5.0,6.7*s),(-6.0+3.8*k,-1.6,7.6*s)],.46,b); [spike((-4.2+2.45*k,9.7-.35*abs(k-1.3),4.9*s),(-.2,1,.4*s),.22,1.3,'st',b)]
        zinne((4.6,.9,2.9*s),6.2,.62,b); zinne((5.7,.3,1.6*s),3.6,.42,b); zinne((-5.4,.4,2.6*s),5.2,.55,b); zinne((-.8,.9,4.8*s),4.4,.5,b)
    box((.5,2.8,2.6),(4.3,2.2,0),'dk',b,top=(1,.7)); box((.2,2.3,1.9),(4.55,2.0,0),'gl',b,top=(1,.65)); [strebe([(4.6,.9,1.5*s),(5.4,3.0,1.6*s),(5.7,4.3,.6*s),(5.5,3.9,0)],.26,b,g=0) for s in S2]
    for s in S2: netz(lambda u,v:(-4.0+7.2*v,9.2-4.4*u-.5*S(v*9.42)**2,(4.6+1.9*u)*s),6,6,b,r=.04); [kokon((-2.4+2.3*k,3.0+.4*(k%2),5.6*s),2.2,.55,b,k=k) for k in range(3)]; [tube([(-2.4+2.3*k,4.0+.4*(k%2),5.6*s),(-2.6+2.3*k,8.0,4.9*s)],.035,'si',b,seg=4) for k in range(3)]
    b='hq_s'; Y=11.6; [lathe([(.05,0),(.25,.2),(.75,.8),(.9,1.3),(.8,1.42)],(-.4,Y,0),'bl',b,rot=(0 if s>0 else 180,0,0),seg=22) for s in S2]; [lathe([(.95,1.35),(1.08,1.45),(.95,1.62),(.3,1.8),(.04,2.1)],(-.4,Y,0),'br',b,rot=(0 if s>0 else 180,0,0),seg=22) for s in S2]; sph(.32,(-.4,Y,0),'gl',b); [torus(1.7+.25*k,.08,(-.4,Y,0),'st' if k else 'gl',b,rot=(22+55*k,0,15),seg=48,ring=6) for k in range(2)]
    b='hq_2'
    for i in range(4): a=i*1.5708+.785; p=P_(a,7.0,-.4); lathe([(1.0,0),(1.05,.4),(.7,.7),(.55,2.6),(.85,3.0),(.8,3.2)],p,'dk',b,seg=12,smooth=25); zinne((p[0],2.8,p[2]),3.0,.6,b); [tube([(p[0]+.95*C_(q),0,p[2]+.95*S(q)),(p[0]+.7*C_(q),1.6,p[2]+.7*S(q)),(p[0]+1.0*C_(q),2.9,p[2]+1.0*S(q)),(p[0]+1.5*C_(q),3.4,p[2]+1.5*S(q))],.12,'ch',b,seg=8,r2=.02) for q in[k*1.047 for k in range(6)]]; sph(.35,(p[0]+.5*C_(a),2.0,p[2]+.5*S(a)),'gl',b)
    b='hq_3'
    for i in range(8): a=i*.7854+.39; strebe([P_(a,7.3,-.8),P_(a,8.9,2.0),P_(a,8.5,5.4),P_(a,6.9,7.4)],.36,b,r2=.03); netz(lambda u,v:P_(a+.785*v,8.7-.9*S(v*3.14)-.3*u,1.6+3.2*u),4,4,b,r=.035)
F={k:v for k,v in globals().items() if k in TA+TB+['pl','l2','l3']}
if __name__=='__main__': run(mats,F,'ar',(.62,.16,1,1),alias=(('gm','dk'),))
