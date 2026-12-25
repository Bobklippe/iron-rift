"""Rostfront, Einheimische Das Kollektiv: python rtcy.py 1-5 bild.png [a|t|f]  |  python rtcy.py back
1 Sprinter (Cyborg-Bluthund) · 2 Schrottsammler (Krabbler mit Kranarm) · 3 EMP-Laeufer (Zweibeiner mit Teslaspulen)
4 Moerserlaeufer (Vierbein mit Drillingsmoerser) · 5 Der Synod (schwebender Kathedralen-Leib aus Schaedeln und Kabeln)"""
from rthu import *
S=math.sin; C_=math.cos
def cmats():
    def m(n,*a,**k):
        if n in bpy.data.materials: bpy.data.materials.remove(bpy.data.materials[n])
        material(n,*a,**k)
    vmats()
    m('ar','#5a3322',.55,.55,wear='#a88a72',wearAmt=.7,grime=.8,bump=.6,seed=1); m('rd','#3a1230',.5,.36,wear='#b59ab8',wearAmt=.65,grime=.5,paint=1,bump=.35,seed=5)
    m('fl','#5a2420',0,.36,wearAmt=0,grime=.5,bump=1.0,organic=1,seed=3,cell=5,vein='#180608',dust='#0c0504')
def mleg(k,K,F,r):
    """Metallbein nach aussen: Schenkel a, Schiene s, Dornfuss f"""
    a,s,f=k+'a',k+'s',k+'f'; K,F=V3((*K,0)),V3((*F,0)); d=nz(K); e=nz(F-K); n=V3((-d[1],d[0],0)); m=V3((-e[1],e[0],0)); m=m if m[0]>0 else -m; q=lambda t,o=0,z=0:tuple(K*t+n*o*r+V3((0,0,z*r))); u=lambda t,o=0,z=0:tuple(K+(F-K)*t+m*o*r+V3((0,0,z*r)))
    sph(r*1.3,(0,0,0),'gm',a,u=18,v=12); cyl(r*.7,r*.7,r*2.9,(0,0,0),'br',a,rot=(90,0,0),seg=18); tube([q(0),q(.5),q(1)],r*.65,'dk',a,seg=12,sub=3); fin([q(-.02,.9,-.95),q(.45,1.45,-1.05),q(1.02,.9,-.75)],[q(-.02,.9,.95),q(.45,1.45,1.05),q(1.02,.9,.75)],r*.34,'ar',a,nu=13,nv=7,bulge=tuple(n*r*.4)); spike(q(.6,1.6),tuple(n-d*.4),r*.3,r*1.5,'bo',a)
    for w in S2: piston(q(.1,-.7,.6*w),q(.92,-.6,.5*w),r*.2,a); cable([q(.05,.2,1.1*w),q(.5,-.6,1.3*w),q(1.0,.1,1.0*w)],r*.13,a,'rd' if w>0 else 'cb')
    sph(r*.95,tuple(K),'gm',s,u=16,v=11); cyl(r*.5,r*.5,r*2.3,tuple(K),'gl',s,rot=(90,0,0),seg=14); tube([u(0),u(.5),u(1)],r*.55,'dk',s,seg=11,sub=3); fin([u(.03,.8,-.75),u(.4,1.3,-.8),u(.95,.6,-.4)],[u(.03,.8,.75),u(.4,1.3,.8),u(.95,.6,.4)],r*.32,'ar',s,nu=13,nv=6,bulge=tuple(m*r*.35)); [spike(u(.3+.28*i,1.45-.25*i),tuple(m+e*.5),r*.22,r*1.0,'bo',s) for i in range(2)]; piston(u(.05,-.8),u(.85,-.55),r*.18,s)
    X,Y=F[0],F[1]; sph(r*.6,(X,Y,0),'gm',f,u=14,v=10); lathe([(r*.55,.05),(r*.5,-r*.4),(r*.02,-r*1.5)],(X,Y,0),'st',f,seg=12); [spike((X+r*.3*C_(g),Y-r*.1,r*.3*S(g)),(C_(g),-.9,S(g)),r*.2,r*1.1,'bo',f) for g in(0,2.1,4.2)]
def tesla(p,h,r,b,n=6):
    x,y,z=p; cyl(r*.55,r*.7,h,(x,y+h/2,z),'dk',b,seg=16); [torus(r*(1.05-.07*i),r*.16,(x,y+h*(.12+.8*i/n),z),'br' if i%2 else 'gl',b,seg=22,ring=6) for i in range(n)]; sph(r*.95,(x,y+h+r*.6,z),'st',b,u=20,v=14); torus(r*1.0,r*.12,(x,y+h+r*.6,z),'gl',b,seg=22,ring=5)
def ribc(b,x0,x1,y,r,n,mat='bo'):
    for i in range(n):
        x=x0+(x1-x0)*i/(n-1); [tube([(x-.1,y+r*.8,.05*s),(x,y+r*.6,r*.85*s),(x+.12,y-r*.1,r*1.0*s),(x+.2,y-r*.75,r*.45*s)],.07,mat,b,seg=7,r2=.04,sub=5) for s in S2]
def hund():
    b='c1'; H=Hull([(-2.0,[(0,2.75),(.25,2.7),(.42,2.45),(.35,2.15),(.18,2.0),(0,1.98)]),(-1.2,[(0,3.05),(.45,2.95),(.7,2.5),(.5,2.1),(.25,1.95),(0,1.92)]),(.2,[(0,2.95),(.35,2.88),(.55,2.5),(.42,2.15),(.2,2.0),(0,1.97)]),(1.4,[(0,3.25),(.5,3.12),(.78,2.6),(.6,1.95),(.3,1.7),(0,1.65)]),(2.1,[(0,3.0),(.3,2.95),(.45,2.6),(.35,2.2),(.18,2.05),(0,2.0)])]); H.body('dk',b,sub=5)
    H.plate(.15,1.2,0,2.4,'ar',b,th=.12,off=.05,nu=9); H.plate(2.3,3.75,0,2.6,'ar',b,th=.13,off=.06,nu=10); H.plate(1.25,2.25,0,1.0,'rd',b,th=.1,off=.05,nu=7); ribc(b,-.75,.75,2.4,.62,6); cyl(.2,.2,1.5,(0,2.4,0),'gl',b,rot=(0,0,90),seg=10)
    for i in range(7): x=-1.8+.6*i; spike((x,2.85+.12*S(i*1.1)+(.25 if i>4 else 0),0),(-.7,1,0),.12,.75+.12*(i%3),'bo',b)
    for s in S2: lathe([(.35,-.2),(.42,.02),(.3,.25)],(1.3,2.2,.62*s),'gm',b,rot=(90*s,0,0),seg=16); lathe([(.32,-.2),(.4,.02),(.28,.25)],(-1.3,2.3,.56*s),'gm',b,rot=(90*s,0,0),seg=16); nozzle((-1.7,2.85,.35*s),.16,.6,b,rot=(0,0,120)); cable([(-1.2,2.9,.5*s),(0,3.15,.55*s),(1.3,3.2,.5*s)],.06,b,'rd' if s>0 else 'cb'); fin([(1.6,3.3,.35*s),(.6,3.5,.6*s)],[(1.5,2.4,1.05*s),(.7,2.5,1.1*s)],.1,'ar',b,nu=9,nv=6,bulge=(0,.05,.15*s))
    tube([(1.7,2.7,0),(2.1,2.95,0),(2.5,3.1,0)],.34,'cb',b,seg=12,r2=.28,sub=4); [torus(.37,.05,(1.85+.22*i,2.8+.12*i,0),'st',b,rot=(0,0,-60),seg=16,ring=5) for i in range(3)]
    # Kopf: Hundeschaedel mit Stahlkiefer, ein Zielauge
    b='c1h'; K=Hull([(2.2,[(0,3.55),(.3,3.5),(.48,3.2),(.4,2.95),(.2,2.85),(0,2.83)]),(2.8,[(0,3.65),(.32,3.58),(.5,3.25),(.4,2.95),(.2,2.86),(0,2.85)]),(3.5,[(0,3.35),(.2,3.3),(.3,3.1),(.25,2.92),(.12,2.87),(0,2.86)]),(4.2,[(0,3.15),(.12,3.13),(.2,3.02),(.17,2.9),(.08,2.86),(0,2.85)]),(4.5,[(0,3.02),(.05,3.01),(.09,2.96),(.07,2.91),(.03,2.89),(0,2.88)])]); K.body('bo',b,sub=5); K.plate(.1,1.2,0,1.6,'ar',b,th=.08,off=.04,nu=7)
    for s in S2: sph(.17,(2.98,3.33,.38*s),'dk',b,u=12,v=9); sph(.12,(3.06,3.35,.41*s),'gl',b,u=12,v=9); [spike((3.3+.2*i,2.92,(.25-.03*i)*s),(.1,-1,0),.05,.22+.1*(i==3),'st',b,seg=6) for i in range(5)]; tube([(2.4,3.5,.3*s),(2.0,4.1,.55*s),(1.7,4.5,.5*s)],.09,'bo',b,seg=8,r2=.01,sub=5); cable([(2.2,3.0,.4*s),(2.7,2.75,.5*s),(3.2,2.95,.3*s)],.05,b,'rd')
    b='c1j'; fin([(2.5,2.78,-.36),(3.3,2.72,-.22),(4.05,2.78,-.08)],[(2.5,2.78,.36),(3.3,2.72,.22),(4.05,2.78,.08)],.16,'st',b,nu=12,nv=6,bulge=(0,-.08,0)); [spike((3.1+.2*i,2.8,(.22-.03*i)*s),(.1,1,0),.05,.2+.12*(i==4),'bo',b,seg=6) for i in range(5) for s in S2]; [piston((2.45,3.0,.36*s),(3.0,2.72,.28*s),.05,b) for s in S2]
    b='c1t'; tube([(-1.9,2.5,0),(-2.7,2.8,0),(-3.5,3.4,0),(-4.0,4.2,0)],.17,'cb',b,seg=10,r2=.05,sub=7); [torus(.19-.02*i,.05,tuple(cr([V3(q) for q in((-1.9,2.5,0),(-2.7,2.8,0),(-3.5,3.4,0),(-4.0,4.2,0))],.3+.45*i)),'st',b,rot=(0,0,60),seg=12,ring=5) for i in range(6)]; spike((-3.98,4.1,0),(-.1,1,0),.13,.8,'st',b); sph(.12,(-3.95,4.05,0),'gl',b,u=10,v=7)
    b='c1r'; lathe([(.35,-.1),(.4,.05),(.25,.25)],(.2,3.15,0),'gm',b,seg=18); box((.9,.4,.62),(.25,3.55,0),'ar',b,inset=.07)
    for s in S2: [cyl(.05,.05,1.3,(1.15,3.55+.1*C_(g),.22*s+.1*S(g)),'st',b,rot=(0,0,90),seg=8) for g in(0,2.1,4.2)]; torus(.15,.04,(1.5,3.55,.22*s),'gm',b,rot=(0,0,90),seg=14,ring=5); cable([(.0,3.7,.25*s),(-.4,3.9,.4*s),(-.6,3.2,.4*s)],.05,b)
    bein('c1l',(.38,-.85),(-.05,-1.75),.2,.9)
def sammler():
    b='c2'; H=Hull([(-2.4,[(0,2.7),(.7,2.65),(1.2,2.3),(1.05,1.8),(.6,1.55),(0,1.5)]),(-.8,[(0,3.0),(1.0,2.9),(1.6,2.35),(1.35,1.7),(.7,1.4),(0,1.35)]),(1.0,[(0,2.9),(.9,2.8),(1.4,2.3),(1.2,1.7),(.6,1.45),(0,1.4)]),(2.2,[(0,2.4),(.5,2.35),(.8,2.1),(.65,1.75),(.35,1.6),(0,1.58)])]); H.body('dk',b,sub=5); H.plate(1.5,2.9,0,2.6,'ar',b,th=.13,off=.05,nu=11); H.plate(.1,1.4,1.6,3.2,'ar',b,th=.12,off=.05,nu=9); H.rivets(1.65,2.75,2.1,6,b) if 0 else None
    bigskull((2.15,2.15,0),.62,b,pitch=8,horns=False,jaw=True)
    # Korb voller Schrott und Schaedel
    for i in range(12): a=i*math.tau/12; x,z=-1.0+1.25*C_(a),1.2*S(a); tube([(x*.9-.1,2.7,z*.85),(x,3.3,z),(x*1.05,3.95,z*1.1)],.07,'st',b,seg=7,sub=3)
    for h,k in((3.2,.98),(3.65,1.05),(3.98,1.12)): torus(1.22*k,.07,(-1.0,h,0),'gm',b,seg=30,ring=6)
    rnd=np.random.RandomState(4)
    for i in range(20):
        a=rnd.rand()*6.28; r=rnd.rand()**.5*.9; p=(-1.0+r*C_(a),3.1+rnd.rand()*.75*(1.2-r*.6),r*S(a)); k=i%5; R=tuple(rnd.rand(3)*180)
        if k==0: bigskull(p,.32,b,pitch=int(rnd.rand()*40-20),horns=False,jaw=False)
        elif k==1: torus(.25,.09,p,'br',b,rot=R,seg=16,ring=6)
        elif k==2: box((.5,.18,.36),p,'rd',b,rot=R,inset=.04)
        elif k==3: cyl(.1,.1,.8,p,'st',b,rot=R,seg=10)
        else: box((.32,.32,.32),p,'gm',b,rot=R,inset=.05)
    for s in S2:
        nozzle((-2.4,2.3,.55*s),.25,.5,b); cable([(-2.0,2.6,1.0*s),(-.2,2.2,1.75*s),(1.6,2.4,1.0*s)],.08,b,'rd' if s>0 else 'cb'); sph(.2,(1.75,2.55,.62*s),'gl',b,u=12,v=9); torus(.21,.05,(1.8,2.55,.64*s),'br',b,rot=(0,20*s,90),seg=16,ring=5)
        tube([(1.8,1.8,.6*s),(2.5,1.7,1.0*s),(3.1,1.35,.7*s)],.13,'gm',b,seg=9,sub=4); [spike((3.05,1.35+.12*w,.7*s),(1,-.2+.5*w,-.3*s),.08,.6,'st',b) for w in S2]
    # Kranarm mit Schweissbrenner und Greifer
    b='c2r'; X,Y=.7,2.95; cyl(.55,.65,.3,(X,Y+.05,0),'gm',b,seg=24); torus(.6,.05,(X,Y+.18,0),'gl',b,seg=26,ring=5); box((.7,.6,.7),(X,Y+.5,0),'ar',b,inset=.1); A=(X,Y+.7,0); B=(X-.5,Y+2.1,0); D=(X+1.2,Y+2.75,0); T=(X+2.3,Y+1.9,0)
    for s in S2: tube([(A[0],A[1],.22*s),(B[0],B[1],.2*s)],.13,'dk',b,seg=9,sub=2); tube([(B[0],B[1],.16*s),(D[0],D[1],.13*s)],.11,'dk',b,seg=9,sub=2); piston((X+.35,Y+.6,.2*s),(X-.05,Y+2.1,.2*s),.08,b); cable([(X-.3,Y+.8,.3*s),(X-.9,Y+2.1,.3*s),(X+.4,Y+2.9,.2*s),(X+1.7,Y+2.6,.15*s)],.05,b,'rd' if s>0 else 'cb')
    fin([(A[0]+.15,A[1]+.1,-.3),(B[0]+.2,B[1],-.28)],[(A[0]+.15,A[1]+.1,.3),(B[0]+.2,B[1],.28)],.1,'ar',b,nu=8,nv=5); [sph(r,p,'gm',b,u=16,v=11) for p,r in((B,.32),(D,.27))]; [cyl(.18,.18,.75,p,'br',b,rot=(90,0,0),seg=14) for p in(B,D)]; tube([D,T],.13,'dk',b,seg=10,sub=2); lathe([(.12,-.1),(.22,.1),(.2,.4),(.1,.55)],T,'br',b,rot=(0,0,-125),seg=16); sph(.13,(T[0]+.42,T[1]-.32,0),'gl',b,u=12,v=9); [tube([(T[0]-.05,T[1]+.05,.2*s),(T[0]+.3,T[1]+.1,.5*s),(T[0]+.65,T[1]-.3,.25*s)],.07,'st',b,seg=7,r2=.02,sub=4) for s in S2]
    mleg('c2l',(1.15,.75),(2.0,-1.55),.24)
def emp():
    b='c3'; H=Hull([(-.8,[(0,3.3),(.45,3.25),(.7,2.95),(.55,2.6),(.3,2.45),(0,2.4)]),(0,[(0,3.45),(.55,3.38),(.9,3.0),(.7,2.5),(.35,2.3),(0,2.25)]),(.8,[(0,3.25),(.4,3.2),(.62,2.95),(.5,2.6),(.28,2.45),(0,2.4)])]); H.body('dk',b,sub=5); H.plate(.2,1.8,0,1.6,'ar',b,th=.1,off=.04,nu=9); bigskull((.85,2.75,0),.42,b,pitch=8,horns=False,jaw=True); torus(.6,.06,(0,3.48,0),'gl',b,seg=26,ring=5)
    for s in S2: lathe([(.35,-.2),(.42,.02),(.32,.25)],(0,2.85,.85*s),'gm',b,rot=(90*s,0,0),seg=16); cable([(-.6,2.6,.4*s),(-.2,2.1,.6*s),(.5,2.5,.5*s)],.06,b,'rd')
    b='c3r'; Y=3.55; T=Hull([(-1.1,[(0,1.9),(.55,1.8),(.95,1.3),(.7,.6),(.35,.2),(0,.12)]),(0,[(0,2.1),(.7,2.0),(1.15,1.4),(.85,.55),(.4,.1),(0,.05)]),(1.0,[(0,1.7),(.5,1.6),(.85,1.2),(.65,.6),(.3,.25),(0,.2)])],off=(0,Y,0)); T.body('dk',b,sub=5); T.plate(.9,1.9,.0,2.2,'ar',b,th=.12,off=.05,nu=9); T.plate(.05,.85,0,2.2,'rd',b,th=.1,off=.05,nu=8)
    # freigelegter Schaedel im Brustkorb, Kopf im Kabelkranz
    bigskull((1.15,Y+1.0,0),.5,b,pitch=6,horns=False,jaw=True); tube([(.1,Y+1.8,0),(.5,Y+2.3,0),(.9,Y+2.45,0)],.24,'cb',b,seg=11,sub=4); bigskull((1.15,Y+2.55,0),.5,b,pitch=4,horns=False,jaw=True); [cable([(1.0+.1*C_(k),Y+2.9,.25*S(k)),(.2,Y+3.3+.2*C_(k),.8*S(k)),(-.7,Y+1.7,.6*S(k))],.055,b,'rd' if k%2 else 'cb') for k in range(6)]
    tesla((-.75,Y+1.75,0),1.7,.34,b,7)
    for s in S2:
        tesla((-.55,Y+1.6,.85*s),1.1,.26,b,5); sph(.45,(.1,Y+1.45,1.2*s),'gm',b,u=16,v=11); fin([(.75,Y+1.75,.9*s),(.1,Y+2.15,1.1*s),(-.6,Y+1.75,.95*s)],[(.75,Y+1.0,1.75*s),(.1,Y+1.05,2.0*s),(-.6,Y+1.0,1.75*s)],.13,'ar',b,nu=12,nv=7,bulge=(0,.1,.2*s)); spike((.1,Y+2.05,1.35*s),(-.2,1,.5*s),.12,.8,'bo',b)
        tube([(.1,Y+1.3,1.35*s),(.0,Y+.5,1.6*s),(.9,Y+.45,1.45*s)],.17,'dk',b,seg=10,sub=5); lathe([(.2,-.5),(.32,-.2),(.34,.4),(.22,.6)],(1.3,Y+.45,1.4*s),'gm',b,rot=(0,0,-90),seg=16); [torus(.36,.06,(1.05+.25*k,Y+.45,1.4*s),'gl' if k%2 else 'br',b,rot=(0,0,90),seg=20,ring=5) for k in range(4)]; [tube([(1.85,Y+.45+.2*C_(g),1.4*s+.2*S(g)),(2.3,Y+.45+.42*C_(g),1.4*s+.42*S(g)),(2.75,Y+.45+.16*C_(g),1.4*s+.16*S(g))],.06,'st',b,seg=7,r2=.015,sub=4) for g in(0,2.1,4.2)]; sph(.17,(2.2,Y+.45,1.4*s),'gl',b,u=12,v=9)
    bein('c3l',(-.55,-1.05),(.0,-2.45),.25,1.)
def moerser():
    b='c4'; H=Hull([(-2.0,[(0,2.6),(.7,2.5),(1.1,2.1),(.9,1.6),(.5,1.4),(0,1.35)]),(0,[(0,2.9),(1.0,2.8),(1.6,2.2),(1.3,1.5),(.7,1.2),(0,1.15)]),(2.0,[(0,2.5),(.6,2.4),(.95,2.05),(.8,1.6),(.4,1.4),(0,1.35)])]); H.body('dk',b,sub=5); H.plate(.05,.85,0,3.0,'ar',b,th=.14,off=.05,nu=9); H.plate(1.15,1.95,0,3.0,'ar',b,th=.14,off=.05,nu=9); bigskull((2.1,2.0,0),.6,b,pitch=6,horns=True,jaw=True); cyl(1.15,1.25,.25,(0,2.9,0),'gm',b,seg=30); torus(1.18,.06,(0,3.02,0),'gl',b,seg=34,ring=5)
    for s in S2:
        nozzle((-2.1,2.1,.45*s),.24,.5,b); cable([(-1.6,2.5,.7*s),(0,2.0,1.65*s),(1.7,2.3,.8*s)],.08,b,'rd' if s>0 else 'cb'); [cyl(.17,.17,.7,(-.7+.45*k,1.75,1.45*s),'br',b,seg=12) for k in range(4)]; [lathe([(.17,0),(.13,.15),(.01,.32)],(-.7+.45*k,2.1,1.45*s),'st',b,seg=12) for k in range(4)]; box((2.1,.12,.12),(0,1.6,1.65*s),'gm',b)
    b='c4r'; X,Y=-.1,3.05; lathe([(.9,-.1),(1.0,.1),(.8,.35),(.5,.45)],(X,Y,0),'gm',b,seg=26); d=V3((.6,.8,0)); n=V3((-.8,.6,0)); P=lambda t,o,z:tuple(V3((X-.45,Y+.55,z))+d*t+n*o)
    for z,L,o in((0,2.9,.12),(.78,2.35,0),(-.78,2.35,0)):
        tube([P(-.45,o,z),P(L,o,z)],.36,'dk',b,seg=20,sub=2); [torus(.4+.03*(k==4),.075,P(-.2+(L+.1)*k/4,o,z),'br' if k%2 else 'gm',b,rot=(0,0,-36.9),seg=22,ring=6) for k in range(5)]; fin([P(.2,o+.38,z-.24),P(L*.7,o+.4,z-.2)],[P(.2,o+.38,z+.24),P(L*.7,o+.4,z+.2)],.09,'ar',b,nu=8,nv=5); cyl(.29,.29,.1,P(L-.1,o,z),'gl',b,rot=(0,0,-36.9),seg=18); [spike(P(L-.1,o+.38*C_(g),z+.38*S(g)),tuple(d+n*.8*C_(g)+V3((0,0,.8*S(g)))),.07,.4,'bo',b,seg=6) for g in(0,1.26,2.51,3.77,5.03)]
    for s in S2: piston((X+.6,Y+.3,.38*s),P(1.5,-.3,.38*s),.12,b); fin([(X-.9,Y+.1,1.15*s),(X+.6,Y+.1,1.2*s)],[(X-.8,Y+1.5,1.25*s),(X+.3,Y+1.7,1.25*s)],.12,'ar',b,nu=9,nv=7,bulge=(0,0,.15*s)); sph(.17,(X+.65,Y+.65,1.1*s),'gl',b,u=12,v=9); tube([(X-.9,Y+.2,.9*s),(X-1.3,Y+1.8,1.0*s),(X-1.4,Y+3.0,1.0*s)],.03,'cb',b,seg=5,r2=.01,sub=3)
    mleg('c4l',(1.35,.9),(2.2,-1.75),.36)
def synod():
    # Schwebender Rumpf: Wirbelsaeule, Kabelschleppe, Glockenrock aus Panzerplatten mit eingemauerten Schaedeln
    b='c5'
    for i in range(10): a=i*math.tau/10; r=1; fin([(1.0*C_(a-.27),4.3,1.0*S(a-.27)),(1.55*C_(a-.28),3.0,1.55*S(a-.28)),(1.7*C_(a-.24),1.9-.35*(i%2),1.7*S(a-.24))],[(1.0*C_(a+.27),4.3,1.0*S(a+.27)),(1.55*C_(a+.28),3.0,1.55*S(a+.28)),(1.7*C_(a+.24),1.9-.35*(i%2),1.7*S(a+.24))],.13,'ar' if i%2 else 'rd',b,nu=13,nv=7,bulge=(.15*C_(a),0,.15*S(a))); spike((1.6*C_(a),2.0-.3*(i%2),1.6*S(a)),(C_(a),-.8,S(a)),.1,.6,'bo',b)
    for i in range(5): a=i*math.tau/5; T=Matrix; x,z=1.55*C_(a+.31),1.55*S(a+.31); sph(.3,(x,3.0,z),'bo',b,sc=(1,1.15,1),u=16,v=12); [sph(.085,(x+.24*C_(a+.31)-.11*w*S(a+.31),3.03,z+.24*S(a+.31)+.11*w*C_(a+.31)),'gl',b,u=9,v=7) for w in S2]; torus(.34,.05,(x*.98,3.0,z*.98),'br',b,rot=(0,-math.degrees(a+.31),90),seg=18,ring=5)
    for i in range(18): a=i*.349*2.618; r=.35+.055*i; h=.9*((i*5)%4)/4; cable([(r*.8*C_(a),2.9,r*.8*S(a)),(r*1.1*C_(a+.2),1.4,r*1.1*S(a+.2)),(r*.9*C_(a+.5)-.4,.3+h,r*.9*S(a+.5))],.075+.02*(i%3),b,('cb','rd','fl')[i%3]); i%3==0 and spike((r*.9*C_(a+.5)-.4,.35+h,r*.9*S(a+.5)),(-.2,-1,0),.09,.45,'st',b)
    cyl(1.05,1.15,.3,(0,4.35,0),'gm',b,seg=30); torus(1.1,.07,(0,4.52,0),'gl',b,seg=36,ring=5); lathe([(.9,0),(.5,-.5),(.02,-.8)],(0,2.6,0),'gl',b,seg=20)
    b='c5r'; Y=4.6
    for i in range(6): torus(.42-.02*i,.13,(0,Y+.1+.27*i,0),'st' if i%2 else 'dk',b,seg=20,ring=7); 
    [tube([(-.1,Y+.55+.35*k,.1*s),(.45,Y+.65+.35*k,(.75+.1*k)*s),(1.0,Y+.5+.35*k,.35*s)],.085,'bo',b,seg=7,r2=.05,sub=5) for k in range(4) for s in S2]; sph(.42,(.3,Y+1.1,0),'gl',b,u=18,v=13); [cable([(-.2,Y+.1,.3*C_(k)),(.7,Y+.6,.6*C_(k)),(.2,Y+1.9,.5*C_(k*1.7))],.055,b,'fl' if k%2 else 'rd') for k in range(6)]
    T=Hull([(-.9,[(0,2.9),(.7,2.8),(1.2,2.3),(.9,1.8),(.4,1.6),(0,1.55)]),(.1,[(0,3.1),(.9,3.0),(1.6,2.4),(1.1,1.85),(.5,1.65),(0,1.6)]),(1.0,[(0,2.7),(.6,2.6),(1.0,2.2),(.75,1.85),(.35,1.7),(0,1.68)])],off=(0,Y,0)); T.body('dk',b,sub=5); T.plate(.05,1.95,0,2.6,'ar',b,th=.14,off=.05,nu=12); bigskull((1.1,Y+2.1,0),.48,b,pitch=6,horns=False,jaw=False)
    # Haupt: grosser Schaedel mit Mitra, Heiligenschein aus Klingen, Kabelhaar
    tube([(.2,Y+2.8,0),(.5,Y+3.2,0),(.7,Y+3.4,0)],.36,'cb',b,seg=12,sub=3); bigskull((1.0,Y+3.75,0),.85,b,pitch=6,horns=False,jaw=True); fin([(1.25,Y+4.3,-.5),(1.1,Y+5.4,-.42),(.75,Y+6.3,0)],[(1.25,Y+4.3,.5),(1.1,Y+5.4,.42),(.75,Y+6.3,0)],.14,'rd',b,nu=14,nv=7,bulge=(.25,0,0)); fin([(1.52,Y+4.5,-.08),(1.4,Y+5.6,-.05)],[(1.52,Y+4.5,.08),(1.4,Y+5.6,.05)],.05,'gl',b,nu=7,nv=2); fin([(.0,Y+4.2,-.5),(-.05,Y+5.3,-.4),(.45,Y+6.2,0)],[(.0,Y+4.2,.5),(-.05,Y+5.3,.4),(.45,Y+6.2,0)],.12,'ar',b,nu=12,nv=6,bulge=(-.2,0,0))
    torus(1.75,.09,(-.35,Y+4.1,0),'br',b,rot=(0,0,90),seg=44,ring=7); torus(1.5,.05,(-.33,Y+4.1,0),'gl',b,rot=(0,0,90),seg=40,ring=5)
    for i in range(16):
        a=i*math.tau/16; L=1.0 if i%2 else .55; spike((-.35,Y+4.1+1.78*C_(a),1.78*S(a)),(-.12,C_(a),S(a)),.12,L,'st' if i%2 else 'bo',b,seg=6)
    for i in range(9): a=-1.3+.325*i; cable([(.5,Y+4.0+.35*C_(a),.5*S(a)),(-.6,Y+3.9+.5*C_(a),1.0*S(a)),(-1.1,Y+2.4,1.3*S(a)),(-1.4,Y+.8+.4*(i%3),1.5*S(a))],.085,b,('cb','rd','fl')[i%3])
    for s in S2:
        [fin([(.8-.1*j,Y+3.05-.3*j,(1.2+.25*j)*s),(0,Y+3.4-.3*j,(1.45+.25*j)*s),(-.8+.1*j,Y+3.05-.3*j,(1.2+.25*j)*s)],[(.9-.1*j,Y+2.2-.3*j,(2.0+.25*j)*s),(0,Y+2.2-.3*j,(2.35+.25*j)*s),(-.9+.1*j,Y+2.2-.3*j,(2.0+.25*j)*s)],.15,'ar' if j%2==0 else 'rd',b,nu=13,nv=7,bulge=(0,.2,.2*s)) for j in range(3)]; [spike((-.5+.5*k,Y+3.25,1.6*s),(-.3+.3*k,1,.5*s),.12,.75,'bo',b) for k in range(3)]
        # oberes Armpaar: Laserlanzen, unteres: Sensenklauen
        tube([(.1,Y+2.3,1.8*s),(-.2,Y+1.4,2.4*s),(1.0,Y+1.25,2.2*s)],.22,'dk',b,seg=11,sub=5); sph(.3,(-.15,Y+1.4,2.4*s),'gm',b,u=14,v=10); lathe([(.25,-.7),(.42,-.35),(.42,.5),(.28,.8),(.2,1.3)],(1.6,Y+1.25,2.15*s),'gm',b,rot=(0,0,-90),seg=18); [torus(.4-.03*k,.07,(1.2+.4*k,Y+1.25,2.15*s),'br' if k%2 else 'gl',b,rot=(0,0,90),seg=22,ring=6) for k in range(5)]; cyl(.12,.12,1.5,(3.3,Y+1.25,2.15*s),'gl',b,rot=(0,0,90),seg=10); [tube([(2.6,Y+1.25+.26*C_(g),2.15*s+.26*S(g)),(3.5,Y+1.25+.34*C_(g),2.15*s+.34*S(g)),(4.3,Y+1.25+.1*C_(g),2.15*s+.1*S(g))],.075,'st',b,seg=7,r2=.02,sub=4) for g in(0,2.1,4.2)]
        tube([(.4,Y+1.9,1.0*s),(1.1,Y+1.0,1.6*s),(1.8,Y+.2,1.0*s)],.15,'st',b,seg=9,sub=5); sph(.2,(1.1,Y+1.0,1.55*s),'br',b,u=12,v=9); [tube([(1.75,Y+.25,(1.0+.12*k)*s),(2.4,Y+.35-.15*k,(1.0+.3*k)*s),(2.9,Y-.35-.1*k,(.7+.25*k)*s)],.07,'st',b,seg=7,r2=.01,sub=5) for k in(-1,0,1)]
MODELS={'1':(hund,['c1','c1h','c1j','c1t','c1r']),'2':(sammler,['c2','c2r']),'3':(emp,['c3','c3r']),'4':(moerser,['c4','c4r']),'5':(synod,['c5','c5r'])}
LEG={'1':('c1l',[(1.3,.62,0),(-1.3,.58,0)],2.2),'2':('c2l',[(1.2,1.1,38),(-.4,1.4,90),(-1.9,1.05,142)],1.95),'3':('c3l',[(0,.85,0)],2.85),'4':('c4l',[(1.4,1.05,48),(-1.4,1.05,132)],2.0),'5':None}
def inst_(w,sag):
    k,hips,y=LEG[w]; L=[]
    for x,z,a in hips:
        for s in S2: L.append(Matrix.Translation(Vector((x,y,z*s)))@Matrix.Rotation(-math.radians(a)*s if not sag else 0,4,'Y'))
    return{k+p:L for p in'asf'}
if __name__=='__main__':
    reset(); kit.BEV=.022; kit.AOD=.5; cmats(); a=sys.argv[1:]; I=Matrix.Identity(4); w=a[0]
    if w=='back':
        PT=[]
        for q in'12345': MODELS[q][0](); PT+=MODELS[q][1]+([LEG[q][0]+x for x in'asf'] if LEG[q] else [])
        finish('rtcy',{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in PT}},size=2048,samples=6,groups=PT,margin=.0015,lod=.34); sys.exit()
    f,g=MODELS[w]; f(); inst={q:[I] for q in g}
    if LEG[w]: inst.update(inst_(w,w in'13'))
    big={'1':.75,'2':.95,'3':1.1,'4':1.0,'5':1.5}[w]; cam={'a':(12,9,13),'t':(-8,16,11),'f':(16,6,8)}[a[2] if len(a)>2 else 'a']; preview(a[1],inst,cam=tuple(c*big for c in cam),tgt=(0,{'1':2.4,'2':3,'3':3.6,'4':2.8,'5':5}[w],0),lens=52,spp=10,res=(640,560),mood=1)
