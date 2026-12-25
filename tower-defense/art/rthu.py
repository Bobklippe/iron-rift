"""Rostfront, Stahlbund: python rthu.py 1|2 bild.png [a|t|f]  |  python rthu.py back
1 Lanze (Raketenlaeufer auf zwei Sprungbeinen) · 2 Kriegskoloss (Riesenmech: Schienenkanone rechts, Kettenfaust links)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *; from shapes import *; from veha import vmats,S2
nz=lambda v:V3(v)/np.linalg.norm(V3(v))
def bein(k,K,F,r,zeh=1.,back=1):
    """Maschinenbein in Laufrichtung (x vor, y hoch): Schenkel a, Schienbein s, Fuss f"""
    a,s,f=k+'a',k+'s',k+'f'; K,F=V3((*K,0)),V3((*F,0)); d=nz(K); e=nz(F-K); n=V3((-d[1],d[0],0)); n=n if n[0]>0 else -n; m=V3((-e[1],e[0],0)); m=m if m[0]>0 else -m; q=lambda t,o=0,z=0:tuple(K*t+n*o*r+V3((0,0,z*r))); u=lambda t,o=0,z=0:tuple(K+(F-K)*t+m*o*r+V3((0,0,z*r)))
    sph(r*1.25,(0,0,0),'gm',a,u=20,v=13); cyl(r*.95,r*.95,r*2.7,(0,0,0),'dk',a,rot=(90,0,0),seg=22)
    for w in S2: cyl(r*.7,r*.7,r*.2,(0,0,r*1.4*w),'br',a,rot=(90,0,0),seg=18); cyl(r*.4,r*.4,r*.14,(0,0,r*1.52*w),'gl',a,rot=(90,0,0),seg=16); fin([q(-.05,.95,.5*w),q(.4,1.35,.6*w),q(.95,.95,.5*w)],[q(.0,.1,1.25*w),q(.45,.2,1.45*w),q(.95,.05,1.15*w)],r*.3,'ar',a,nu=12,nv=6,bulge=tuple(n*r*.2+V3((0,0,r*.25*w)))); piston(q(.12,-.8,.55*w),q(.92,-.85,.5*w),r*.2,a)
    fin([q(-.02,1.15,-.55),q(.45,1.6,-.6),q(.98,1.15,-.5)],[q(-.02,1.15,.55),q(.45,1.6,.6),q(.98,1.15,.5)],r*.3,'rd',a,nu=12,nv=6,bulge=tuple(n*r*.25)); tube([q(0),q(.5),q(1)],r*.62,'dk',a,seg=12,sub=3)
    sph(r*1.0,tuple(K),'gm',s,u=18,v=12); cyl(r*.62,r*.62,r*2.3,tuple(K),'st',s,rot=(90,0,0),seg=18); [cyl(r*.36,r*.36,r*.12,tuple(K+V3((0,0,r*1.2*w))),'gl',s,rot=(90,0,0),seg=14) for w in S2]; spike(tuple(K+n*r*.6),tuple(n-d*.25),r*.3,r*1.5,'bo',s)
    tube([u(0),u(.5),u(1)],r*.55,'dk',s,seg=12,sub=3); fin([u(.05,.95,-.8),u(.4,1.3,-.75),u(.92,.75,-.5)],[u(.05,.95,.8),u(.4,1.3,.75),u(.92,.75,.5)],r*.32,'ar',s,nu=13,nv=7,bulge=tuple(m*r*.35),edge=.35); fin([u(.25,1.75,-.12),u(.7,1.35,-.1)],[u(.25,1.75,.12),u(.7,1.35,.1)],r*.12,'gl',s,nu=8,nv=2)
    for w in S2: piston(u(.02,-.75,.5*w),u(.85,-.6,.4*w),r*.19,s); fin([u(.12,.5,.95*w),u(.5,.6,1.0*w),u(.88,.3,.7*w)],[u(.12,-.35,.95*w),u(.5,-.4,.95*w),u(.88,-.3,.65*w)],r*.2,'rd' if back else 'gm',s,nu=10,nv=5,bulge=(0,0,r*.2*w))
    X,Y=F[0],F[1]; sph(r*.75,(X,Y,0),'gm',f,u=16,v=11); cyl(r*.5,r*.5,r*1.7,(X,Y,0),'br',f,rot=(90,0,0),seg=16); lathe([(r*.6,0),(r*.95,-r*.35),(r*1.05,-r*.7),(r*.4,-r*.75)],(X,Y,0),'dk',f,seg=16)
    for g in(-.5,.5,3.14): c,z=math.cos(g),math.sin(g); fin([(X+.3*r*c-.4*r*z,Y-.05*r,.3*r*z+.4*r*c),(X+1.4*r*c*zeh-.42*r*z,Y-.15*r,1.4*r*z*zeh+.42*r*c),(X+2.5*r*c*zeh-.2*r*z,Y-.95*r,2.5*r*z*zeh+.2*r*c)],[(X+.3*r*c+.4*r*z,Y-.05*r,.3*r*z-.4*r*c),(X+1.4*r*c*zeh+.42*r*z,Y-.15*r,1.4*r*z*zeh-.42*r*c),(X+2.5*r*c*zeh+.2*r*z,Y-.95*r,2.5*r*z*zeh-.2*r*c)],r*.6,'ar',f,nu=10,nv=5,bulge=(0,r*.15,0)); spike((X+2.2*r*c*zeh,Y-.7*r,2.2*r*z*zeh),(c,-.45,z),r*.24,r*.75,'st',f)
def lanze():
    b='w1'; H=Hull([(-1.2,[(0,3.3),(.35,3.25),(.6,2.95),(.5,2.6),(.25,2.45),(0,2.4)]),(-.4,[(0,3.6),(.55,3.5),(.95,3.05),(.75,2.55),(.4,2.3),(0,2.25)]),(.6,[(0,3.55),(.5,3.45),(.85,3.05),(.7,2.55),(.35,2.3),(0,2.25)]),(1.5,[(0,3.1),(.3,3.05),(.5,2.8),(.4,2.5),(.2,2.35),(0,2.3)])]); H.body('dk',b,sub=5); H.plate(.1,1.4,0,1.95,'ar',b,th=.1,skew=.15,flare=.12); H.plate(1.3,2.8,0,1.95,'rd',b,th=.1,skew=.15,skew1=-.2); H.trim(1.35,.1,1.9,b,o=.12,w=.05); H.rivets(.3,1.1,1.7,4,b,r=.035,o=.12); bigskull((1.6,2.75,0),.52,b,pitch=14,horns=True,jaw=True)
    for s in S2: lathe([(.42,-.25),(.5,0),(.4,.3)],(0,2.75,.95*s),'gm',b,rot=(90*s,0,0),seg=18); torus(.46,.05,(0,2.75,1.0*s),'br',b,rot=(90,0,0),seg=22,ring=6); nozzle((-1.2,2.95,.28*s),.18,.4,b); cable([(-.7,2.5,.6*s),(0,2.2,.7*s),(.8,2.45,.5*s)],.05,b,'rd' if s>0 else 'cb')
    cyl(.75,.85,.2,(0,3.68,0),'gm',b,seg=26); torus(.8,.04,(0,3.76,0),'gl',b,seg=30,ring=5)
    # Turm: Kanzel, zwei Raketenkaesten, Zielauge, Antennen
    b='w1r'; X,Y=0,3.75; T=Hull([(-1.1,[(0,1.05),(.35,1.0),(.6,.7),(.5,.3),(.25,.15),(0,.1)]),(-.2,[(0,1.3),(.5,1.2),(.8,.75),(.65,.25),(.35,.08),(0,.06)]),(.8,[(0,1.0),(.4,.93),(.65,.62),(.5,.25),(.25,.1),(0,.08)]),(1.4,[(0,.6),(.15,.57),(.28,.45),(.22,.32),(.12,.24),(0,.22)])],off=(X,Y,0)); T.body('dk',b); T.plate(.15,1.6,0,1.95,'ar',b,th=.1,skew=.15,flare=.12); T.plate(1.5,2.85,0,1.9,'rd',b,th=.1,skew=.1,skew1=-.3); T.vent(.4,.5,1.4,4,b,o=.12); sph(.2,(X+1.0,Y+.68,0),'cb',b,sc=(1,.8,1.3),u=14,v=10); sph(.12,(X+1.14,Y+.7,0),'gl',b,sc=(.8,1,1.6),u=12,v=8)
    for s in S2:
        z=1.45*s; cyl(.2,.2,.75,(X-.05,Y+.85,.95*s),'gm',b,rot=(90,0,0),seg=16); box((1.9,1.35,1.05),(X+.05,Y+1.15,z),'ar',b,inset=.13,top=(.94,.86)); box((1.5,.1,.8),(X-.05,Y+1.86,z),'rd',b,inset=.15); box((.12,1.18,.9),(X+1.0,Y+1.13,z),'dk',b,inset=.1)
        for i in range(3):
            for j in range(3): p=(X+1.05,Y+.75+.38*i,z+(j-1)*.29); cyl(.13,.13,.14,p,'gm',b,rot=(0,0,-90),seg=14); lathe([(.095,-.1),(.095,.08),(.05,.2),(.005,.27)],p,'rd' if (i+j)%2 else 'bo',b,rot=(0,0,-90),seg=12); torus(.135,.018,(X+1.12,p[1],p[2]),'gl' if i==1 and j==1 else 'st',b,rot=(0,0,90),seg=14,ring=5)
        [box((.08,.3,.08),(X-.65+.5*k,Y+1.15,z+.53*s),'br' if k%2 else 'gl',b) for k in range(3)]; bigskull((X+.1,Y+1.2,z+.56*s),.0001,b) if 0 else None; [spike((X-.7+.55*k,Y+1.85,z+.3*s),(-.4,1,.3*s),.06,.42,'bo',b) for k in range(3)]; nozzle((X-.95,Y+1.15,z),.3,.3,b)
        tube([(X-.75,Y+1.0,.35*s),(X-.95,Y+2.0,.42*s),(X-1.05,Y+2.9,.44*s)],.022,'cb',b,seg=5,r2=.008,sub=3)
    lathe([(.04,0),(.3,.05),(.46,.2),(.42,.22),(.26,.1),(.03,.06)],(X-.45,Y+1.5,0),'st',b,rot=(0,0,-50),seg=18); cyl(.05,.07,.4,(X-.5,Y+1.32,0),'dk',b,seg=8)
    bein('w1l',(-.75,-.95),(-.05,-2.35),.3,1.)
def koloss():
    b='w2'
    # Becken mit Lendenschurz
    H=Hull([(-1.5,[(0,6.3),(.7,6.2),(1.15,5.7),(1.0,5.1),(.5,4.8),(0,4.7)]),(-.2,[(0,6.6),(.95,6.45),(1.6,5.8),(1.3,5.0),(.65,4.5),(0,4.4)]),(1.0,[(0,6.4),(.8,6.25),(1.3,5.75),(1.1,5.1),(.5,4.75),(0,4.65)]),(1.6,[(0,6.0),(.45,5.9),(.75,5.6),(.6,5.2),(.3,5.0),(0,4.95)])]); H.body('dk',b,sub=5); H.plate(1.4,2.95,0,1.9,'ar',b,th=.18,off=.04); H.plate(.05,1.35,0,1.9,'ar',b,th=.18,off=.04); H.trim(1.4,.1,1.9,b,o=.2,w=.08)
    bigskull((1.75,5.55,0),.75,b,pitch=6,horns=True,jaw=True); fin([(1.7,5.0,-.55),(1.75,5.0,.55)],[(2.0,2.7,-.4),(2.05,2.6,.4)],.08,'rd',b,nu=9,nv=11,bulge=(.15,0,0)); fin([(1.86,4.4,-.1),(1.88,4.4,.1)],[(2.08,3.0,-.08),(2.09,3.0,.08)],.05,'gl',b,nu=4,nv=6)
    for s in S2: lathe([(.95,-.4),(1.1,0),(.95,.5),(.6,.7)],(0,5.5,1.5*s),'gm',b,rot=(90*s,0,0),seg=24); torus(1.05,.1,(0,5.5,1.65*s),'br',b,rot=(90,0,0),seg=30,ring=7); fin([(.9,6.1,1.4*s),(-.9,6.1,1.4*s)],[(1.1,4.3,2.55*s),(-1.1,4.3,2.55*s)],.16,'ar',b,nu=11,nv=8,bulge=(0,.2,.35*s)); piston((-1.3,5.2,.5*s),(-.9,6.7,.4*s),.16,b)
    cyl(1.25,1.45,.35,(0,6.65,0),'gm',b,seg=32); torus(1.35,.07,(0,6.82,0),'gl',b,seg=40,ring=5)
    # Oberkoerper dreht sich als Turm: Brustpanzer, Totenschaedel-Kopf, Schultern, Reaktor, Waffenarme
    b='w2r'; Y=6.8; P=lambda x,y,z:(x,Y+y,z)
    for i in range(3): torus(.95+.12*i,.2,P(0,.15+.33*i,0),'dk' if i%2 else 'gm',b,seg=26,ring=8,sc=(.9,1,1.1))
    T=Hull([(-2.0,[(0,4.0),(1.1,3.9),(1.9,3.2),(1.6,2.0),(.8,1.2),(0,1.0)]),(-.6,[(0,4.5),(1.5,4.35),(2.6,3.4),(2.0,1.9),(1.0,.9),(0,.75)]),(1.0,[(0,4.1),(1.4,3.95),(2.35,3.2),(1.8,1.9),(.9,1.0),(0,.85)]),(2.0,[(0,3.2),(.8,3.1),(1.4,2.6),(1.1,1.8),(.55,1.3),(0,1.2)])],off=(0,Y,0)); T.body('dk',b,sub=5); T.plate(1.55,2.95,.0,1.9,'ar',b,th=.24,off=.05,skew1=-.1); T.plate(.1,1.5,0,1.9,'ar',b,th=.24,off=.05,flare=.3); T.plate(1.9,2.9,2.05,3.6,'rd',b,th=.2,off=.05); [T.trim(u,.1,1.9,b,o=.28,w=.1) for u in(1.5,2.9)]; T.rivets(1.7,2.7,1.7,6,b,r=.08,o=.32); T.vent(.4,.4,1.5,6,b,o=.3,du=.1); T.vent(2.2,2.3,3.3,5,b,o=.24,mat='gl',du=.08)
    bigskull(P(2.05,2.35,0),.7,b,pitch=8,horns=False,jaw=False)
    # Kopf tief zwischen den Schultern
    lathe([(.6,-.3),(.7,0),(.5,.3)],P(.9,4.1,0),'gm',b,seg=20); bigskull(P(1.35,4.75,0),1.05,b,pitch=6,horns=False,jaw=True); fin([P(1.9,5.35,-.62),P(2.1,5.45,0),P(1.9,5.35,.62)],[P(-.1,5.6,-.7),P(-.3,5.95,0),P(-.1,5.6,.7)],.2,'ar',b,nu=13,nv=8,bulge=(0,.3,0)); fin([P(1.9,5.5,0),P(.8,6.3,0),P(-.7,6.4,0)],[P(1.8,5.4,0),P(.7,5.75,0),P(-.5,5.7,0)],.16,'rd',b,nu=12,nv=4)
    for s in S2:
        # Schulterglocken mit Dornen und Bannern
        for j in range(3): h=.42*j; fin([P(-1.3+.1*j,4.7-h,(2.35+.3*j)*s),P(0,5.15-h,(2.7+.35*j)*s),P(1.3-.1*j,4.7-h,(2.35+.3*j)*s)],[P(-1.45+.1*j,3.6-h,(3.7+.28*j)*s),P(0,3.55-h,(4.25+.28*j)*s),P(1.45-.1*j,3.6-h,(3.7+.28*j)*s)],.24,'ar' if j!=1 else 'rd',b,nu=15,nv=8,bulge=(0,.3,.25*s))
        [spike(P(-.8+.8*k,5.0-.12*abs(k-1),3.0*s),(-.2+.2*k,1,.55*s),.2,1.15-.2*abs(k-1),'bo',b) for k in range(3)]; bigskull(P(0,4.1,4.15*s),.0001,b) if 0 else None; torus(.42,.09,P(0,4.05,4.3*s),'br',b,rot=(75,0,0),seg=22,ring=6); cyl(.28,.28,.14,P(0,4.05,4.3*s),'gl',b,rot=(75 if s>0 else 105,0,0),seg=16)
        sph(.75,P(0,3.5,2.9*s),'gm',b,u=20,v=13); tube([P(0,3.4,2.9*s),P(-.1,2.4,3.25*s),P(-.2,1.7,3.3*s)],.42,'dk',b,seg=14,sub=4); [piston(P(-.45+.7*k,3.1,3.0*s),P(-.5+.6*k,1.8,3.3*s),.13,b) for k in(0,1)]; sph(.6,P(-.2,1.6,3.3*s),'gm',b,u=18,v=12); torus(.55,.1,P(-.2,1.6,3.7*s),'br',b,rot=(90,0,0),seg=22,ring=7)
        # Reaktorschlote
        for k in(0,1): x,z=-1.9-.3*k,(.65+.75*k)*s; tube([P(x,3.4,z),P(x-.35,4.6,z*1.05),P(x-.6,5.7-.5*k,z*1.1)],.32,'dk',b,seg=14,sub=5); torus(.34,.08,P(x-.55,5.45-.5*k,z*1.09),'br',b,seg=18,ring=6); sph(.25,P(x-.62,5.75-.5*k,z*1.1),'gl',b,u=12,v=8)
        cable([P(-1.4,3.2,1.9*s),P(-.9,2.2,2.9*s),P(-.5,1.7,3.0*s)],.11,b,'rd'); tube([P(-1.9,4.0,1.9*s),P(-2.1,5.6,2.1*s),P(-2.2,7.4,2.15*s)],.06,'gm',b,seg=7,sub=3); fin([P(-2.2,7.3,2.15*s),P(-3.0,7.15,2.25*s),P(-3.8,7.3,2.1*s)],[P(-2.12,5.7,2.1*s),P(-2.9,5.4,2.3*s),P(-3.5,5.8,2.1*s)],.05,'rd',b,nu=11,nv=7,bulge=(0,0,.15*s))
    nozzle(P(-2.2,2.4,0),.85,.9,b)
    # rechts: Schienenkanone
    z=3.35; A=1.35; box((2.2,1.25,1.2),P(.7,A,z),'ar',b,inset=.14,top=(.9,.8)); box((1.6,.25,.7),P(.6,A+.72,z),'rd',b,inset=.15); cyl(.62,.62,.5,P(-.5,A,z),'gm',b,rot=(0,0,90),seg=22)
    for w in S2: box((4.3,.34,.62),P(3.7,A+.36*w,z),'dk',b,inset=.12,top=(1,.7) if w>0 else (1,1),bot=(1,1) if w>0 else (1,.7)); box((3.9,.1,.3),P(3.7,A+.57*w,z),'ar',b)
    cyl(.13,.13,4.2,P(3.7,A,z),'gl',b,rot=(0,0,90),seg=12); [torus(.62,.12,P(2.0+.8*k,A,z),'br' if k%2 else 'gm',b,rot=(0,0,90),seg=24,ring=7,sc=(1,1,.85)) for k in range(5)]; [fin([P(5.4,A+.62*w,z),P(6.1,A+.68*w,z),P(6.7,A+.4*w,z)],[P(5.4,A+.25*w,z),P(6.1,A+.3*w,z),P(6.7,A+.34*w,z)],.4,'ar',b,nu=8,nv=4) for w in S2]; bigskull(P(1.75,A+.2,z+.62),.0001,b) if 0 else None; [cyl(.2,.2,.75,P(.1+.5*k,A+.2,z+.68),'gl' if k==1 else 'st',b,seg=12) for k in range(3)]
    # links: Kettenfaust mit Krallen
    z=-3.35; lathe([(.45,-.6),(.8,-.3),(.9,.7),(.75,1.4),(.5,1.6)],P(.2,A,z),'ar',b,rot=(0,0,-90),seg=22,sq=2.8); torus(.85,.12,P(.9,A,z),'br',b,rot=(0,0,90),seg=26,ring=7); box((.9,1.15,1.15),P(2.1,A,z),'dk',b,inset=.16); [box((.5,.16,.8),P(1.0+.3*k,A+.86,z),'rd',b,inset=.1) for k in range(2)]
    for k,(dy,dz) in enumerate(((.42,-.42),(.5,0),(.42,.42),(-.45,-.25),(-.45,.25))): sg=1 if dy>0 else -1; tube([P(2.4,A+dy,z+dz),P(3.2,A+dy*1.75,z+dz*1.4),P(3.9,A+dy*1.2,z+dz*1.25)],.21,'ar',b,seg=11,r2=.15,sub=5); sph(.2,P(3.2,A+dy*1.72,z+dz*1.4),'br',b,u=11,v=8); spike(P(3.85,A+dy*1.22,z+dz*1.25),(1,-.55*sg,-.1*dz),.17,.95,'st',b)
    cyl(.3,.3,.16,P(2.6,A,z),'gl',b,rot=(0,0,90),seg=16); [cable([P(-.2,A+.5,z+.3*w),P(.9,A+1.15,z+.35*w),P(1.9,A+.6,z+.3*w)],.09,b,'cb') for w in S2]
    bein('w2l',(.35,-2.35),(-.1,-4.65),.72,.95,0)
MODELS={'1':(lanze,['w1','w1r']),'2':(koloss,['w2','w2r'])}
LEG={'1':('w1l',.95,2.75),'2':('w2l',1.55,5.5)}
if __name__=='__main__':
    reset(); kit.BEV=.025; kit.AOD=.5; vmats(); a=sys.argv[1:]; I=Matrix.Identity(4); w=a[0]
    if w=='back':
        PT=[]
        for q in'12': MODELS[q][0](); PT+=MODELS[q][1]+[LEG[q][0]+x for x in'asf']
        finish('rthu',{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in PT}},size=2048,samples=6,groups=PT,margin=.002,lod=.36); sys.exit()
    f,g=MODELS[w]; f(); k,z,y=LEG[w]; inst={q:[I] for q in g}; [inst.setdefault(k+x,[]).append(Matrix.Translation(Vector((0,y,z*s)))) for x in'asf' for s in S2]; big={'1':1.0,'2':2.0}[w]; cam={'a':(12,9,13),'t':(-8,16,11),'f':(16,6,8)}[a[2] if len(a)>2 else 'a']
    preview(a[1],inst,cam=tuple(c*big for c in cam),tgt=(0,3.0*big,0),lens=50,spp=10,res=(640,560),mood=1)
