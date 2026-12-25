"""Rostfront, Einheimische Vael-Brut: python rtal.py 1-4 bild.png [a|t|f]  |  python rtal.py back
1 Brutpfleger (Honigtopf-Ameise mit Naehrsack) · 2 Sprengkaefer (praller, aufgeplatzter Leib) · 3 Spucker (Langhals mit Saeureblase)
4 Brutmutter Ysh'Kara (schwebende Gottesanbeterin-Koenigin: Fluegel, Knochenkrone, bleiches Gesicht, Eierleib)"""
from ktveh import *; from sk import loft
def amats():
    def m(n,*a,**k):
        if n in bpy.data.materials: bpy.data.materials.remove(bpy.data.materials[n])
        material(n,*a,**k)
    kmats(); m('ch','#1a1440',.55,.22,wear='#a8b4e0',wearAmt=.5,grime=.4,bump=.75,seed=1,dust='#05040c',chitin=1,alt='#0c4a52',cell=4.2); m('c2','#0d3a44',.5,.24,wear='#a8dce0',wearAmt=.5,grime=.4,bump=.8,seed=2,dust='#040a0c',chitin=1,alt='#3a1850',cell=5.5)
    m('pl','#5a1450',.4,.28,wear='#e0b0d4',wearAmt=.55,grime=.4,paint=1,bump=.7,seed=5,dust='#0c040a',chitin=.8,alt='#1c1050',cell=4.5); m('fl','#5c2a4c',0,.28,wearAmt=0,grime=.45,bump=1.1,organic=1,seed=3,cell=5,vein='#240a24',dust='#0e0510'); m('hf','#8a8398',0,.3,wearAmt=0,grime=.5,bump=.8,organic=1,seed=9,cell=8,vein='#4a3a5e',dust='#1c1424')
def pfleger():
    b='a1'; H=Hull([E(-1.0,2.3,.25,.25,.3),E(-.5,2.35,.5,.42,.55),E(.3,2.4,.62,.5,.7,.08),E(1.0,2.45,.45,.4,.5),E(1.35,2.5,.22,.22,.26)]); H.body('fl',b); H.plate(.6,3.4,0,2.6,'ch',b,th=.12,off=.04,nu=11,flare=.12); ribs(H,.9,3.1,[.6,1.3,2.0],b,off=.12,w=.05,th=.05)
    # Naehrsack, von Rippen gehalten, hoch ueber dem Ruecken
    sph(1.15,(-1.55,3.75,0),'gl',b,sc=(1.05,1,1),u=30,v=20); tube([(-.6,2.6,0),(-1.0,2.7,0),(-1.4,3.0,0)],.35,'fl',b,seg=14,sub=4)
    for i in range(8): a=i*math.tau/8; q=lambda t,r:(-1.55+math.cos(a)*r*math.sin(t)*1.05,3.75-math.cos(t)*r,math.sin(a)*r*math.sin(t)); tube([q(.15,1.17),q(.7,1.25),q(1.35,1.27),q(2.0,1.27),q(2.55,1.3),q(2.9,1.5)],.13,'c2' if i%2 else 'ch',b,seg=9,r2=.03,sub=5); spike(q(1.9,1.3),(math.cos(a),.6,math.sin(a)),.09,.5,'bn',b)
    torus(.5,.1,(-1.55,4.78,0),'bn',b,seg=20,ring=6); sph(.33,(-1.55,4.85,0),'fl',b,u=14,v=10)
    # Kopf: grosse Augen, Fuehler mit Leuchtspitze, pflegende Greifarme
    head(b,(1.65,2.75,0),.55)
    for s in S2:
        tube([(1.75,3.1,.2*s),(2.3,4.0,.5*s),(3.0,4.3,.6*s)],.07,'c2',b,seg=7,r2=.025,sub=6); sph(.14,(3.05,4.3,.6*s),'gl',b,u=11,v=8); tube([(1.0,2.2,.45*s),(1.8,1.9,.95*s),(2.6,2.4,.6*s)],.11,'fl',b,seg=8,r2=.05,sub=5); [spike((2.55,2.38,(.6+.08*w)*s),(1,.2*w,.3*w*s),.05,.4,'bn',b,seg=6) for w in(-1,0,1)]; sac((-.1,2.75,.55*s),.3,b)
        tube([(-1.1,3.0,.7*s),(.2,3.1,.9*s),(1.4,2.5,.6*s),(2.0,2.45,.45*s)],.075,'fl',b,seg=7,sub=6)
    leg('a1l',(1.1,.9),(1.95,-1.55),.2)
def bombe():
    b='a2'; H=Hull([E(-2.6,2.1,.3,.3,.4),E(-2.0,2.3,1.0,.9,1.2),E(-.7,2.45,1.45,1.2,1.75,.1),E(.6,2.3,1.15,1.0,1.4,.1),E(1.4,2.05,.65,.6,.8),E(1.8,1.95,.3,.3,.4)]); H.body('fl',b)
    # aufgeplatzter Panzer: Glut quillt durch die Risse
    sph(1.5,(-.8,2.6,0),'gl',b,sc=(1.2,.93,1.13),u=34,v=22); 
    for i in range(5): H.plate(.35+.62*i,.8+.62*i,0,1.3+.35*(i%2),'c2' if i%2 else 'ch',b,th=.2,off=.32,nu=7,flare=.2,skew=.1); H.plate(.4+.62*i,.78+.62*i,1.75+.25*(i%2),3.3,'ch' if i%2 else 'pl',b,th=.18,off=.28,nu=6,flare=.2)
    frill(H,2.9,.4,2.8,6,b,.9,off=.4,r=.15); 
    for s in S2: [sac((-1.9+.85*k,3.35+.35*math.sin(k*1.4),(.85+.2*(k%2))*s),.42-.05*k,b) for k in range(4)]; [spike((-1.4+.8*k,3.0,1.75*s),(-.3+.1*k,.7,1*s),.15,1.0-.1*k,'bn',b,bend=(0,.2,0)) for k in range(3)]
    for k in range(3): tube([(-1.6+.7*k,3.8,0),(-1.7+.7*k,4.5,0),(-1.4+.7*k,4.95,0)],.2,'fl',b,seg=11,r2=.13,sub=4); torus(.15,.05,(-1.4+.7*k,4.95,0),'bn',b,seg=14,ring=5); sph(.11,(-1.4+.7*k,4.98,0),'gl',b,u=10,v=7)
    head(b,(1.95,1.9,0),.6); [mandible((2.3,1.7,.3),.9,b,s,r=.13) for s in S2]
    leg('a2l',(1.15,.85),(2.0,-1.6),.24)
def spucker():
    b='a3'; H=Hull([E(-2.4,2.6,.35,.35,.45),E(-1.6,2.7,.9,.8,1.1),E(-.2,2.75,1.0,.85,1.25,.1),E(1.1,2.65,.75,.7,.95,.1),E(1.8,2.55,.35,.35,.5)]); H.body('fl',b); H.plate(.3,3.8,0,3.0,'ch',b,th=.15,off=.06,nu=13,flare=.15); ribs(H,.6,3.5,[.6,1.2,1.8,2.4],b,off=.18,w=.055,th=.06); ridge(H,.4,3.6,6,b,.8,r=.14); [glowseam(H,.8+.7*i,3.15,4.0,b,w=.1,n=3,o=.06) for i in range(4)]
    head(b,(2.05,2.35,0),.58)
    tube([(-2.2,2.6,0),(-3.0,2.9,0),(-3.7,2.6,0)],.3,'fl',b,seg=12,r2=.05,sub=6); spike((-3.6,2.65,0),(-1,-.2,0),.13,.8,'bn',b)
    # Geschuetz: Saeureblase und langer, nach vorn oben gereckter Hals mit Trichtermaul
    b='a3r'; X,Y=-.4,3.5; lathe([(.8,-.2),(.92,0),(.72,.25),(.3,.35)],(X,Y,0),'c2',b,seg=24); sph(.92,(X-.65,Y+.85,0),'gl',b,sc=(1.1,.95,1),u=26,v=18)
    for i in range(7): a=-1.35+.45*i; tube([(X-.1,Y+.15,.85*math.sin(a)),(X-.75+.2*math.cos(a),Y+.9+.98*math.cos(a)*.9,1.02*math.sin(a)),(X-1.5,Y+1.0,.6*math.sin(a))],.11,'ch',b,seg=9,r2=.05,sub=6)
    P=[(X-.1,Y+.5),(X+.2,Y+1.5),(X+.8,Y+2.3),(X+1.7,Y+2.9),(X+2.4,Y+3.25)]; R=[.6,.5,.42,.4,.46]; loft([(x,y,0) for x,y in P],[(r,r) for r in R],'fl',b,seg=18,sub=6); q=[V3((x,y,0)) for x,y in P]
    for i in range(7):
        t=.3+.55*i; p=cr(q,t); d=cr(q,t+.08)-p; d/=np.linalg.norm(d); r=np.interp(t,range(5),R); n=V3((-d[1],d[0],0)); torus(r*1.03,.1,tuple(p),('ch','c2')[i%2],b,rot=(0,0,math.degrees(math.atan2(d[1],d[0]))-90),seg=22,ring=7,sc=(1,1.6,1)); spike(tuple(p+n*r),tuple(n-d*.7),.1,.75-.05*i,'bn',b)
        if i%2==0: [sac(tuple(p-n*r*.3+V3((0,0,r*.9*s))),.2,b) for s in S2]
    M=q[-1]; d=V3((.87,.48,0)); lathe([(.4,-.15),(.5,.1),(.48,.4),(.75,.85),(.88,1.1),(.6,1.0),(.36,.4)],tuple(M),'fl',b,rot=(0,0,-61),seg=24); sph(.4,tuple(M+d*.5),'gl',b,u=14,v=10)
    for g in range(6): a=g*1.047; o=V3((-.48*math.cos(a),.87*math.cos(a),math.sin(a))); tube([tuple(M+d*.75+o*.72),tuple(M+d*1.4+o*1.05),tuple(M+d*2.0+o*.55)],.13,'bn',b,seg=8,r2=.012,sub=5)
    leg('a3l',(1.25,1.1),(2.1,-2.0),.29)
def mutter():
    b='a4'
    # Eierleib: haengt schwer nach hinten unten, von Chitinspangen gehalten
    P=[(.3,4.4),(-.6,3.7),(-1.9,3.2),(-3.5,3.0),(-4.9,2.6),(-5.9,1.9)]; R=[.55,.8,1.35,1.5,1.05,.35]; loft([(x,y,0) for x,y in P],[(r,r*1.02) for r in R],'hf',b,seg=26,sub=6); q=[V3((x,y,0)) for x,y in P]
    for i in range(9):
        t=.5+.5*i; p=cr(q,t); d=cr(q,t+.08)-p; d/=np.linalg.norm(d); r=np.interp(t,range(6),R); n=V3((-d[1],d[0],0)); n=n if n[1]>0 else -n
        for s in S2: fin([tuple(p+n*r*1.12-d*.05),tuple(p+n*r*.85+V3((0,0,r*.75*s))),tuple(p+V3((0,0,r*1.12*s)))],[tuple(p+n*r*1.1+d*.45),tuple(p+n*r*.8+V3((0,0,r*.75*s))+d*.42),tuple(p+V3((0,0,r*1.1*s))+d*.3)],.13,('ch','c2')[i%2],b,nu=10,nv=5,bulge=tuple(n*r*.12)); i in(1,2,3,4,5,6) and sac(tuple(p-n*r*.35+V3((0,0,r*.92*s))),.42-.03*abs(i-3),b)
        spike(tuple(p+n*r*1.1),tuple(n+d*.6),.16,1.0-.07*abs(i-3),'bn',b)
    spike((-5.75,2.0,0),(-1,-.75,0),.24,1.7,'bn',b); 
    # haengende duerre Beine
    for k,(x,z,l) in enumerate(((-.2,.6,1),(-1.0,.95,1.15),(-1.9,1.15,1.05))):
        for s in S2: A=(x,3.6-.15*k,z*s); B=(x+.3-.35*k,3.0-.1*k,(z+1.3*l)*s); D=(x-.1-.5*k,.9,(z+1.15*l)*s); tube([A,B],.2,'c2',b,seg=10,r2=.14,sub=3); sph(.19,B,'ch',b,u=12,v=9); tube([B,((B[0]+D[0])/2+.15,2.0,B[2]*1.06),D],.14,'bn',b,seg=9,r2=.015,sub=5); spike((B[0],B[1]+.1,B[2]),(0,.7,1*s),.09,.6,'bn',b)
    b='a4r'; Y=4.5; T=Hull([E(-.75,Y+.75,.5,.75,.5),E(-.1,Y+1.0,.85,.95,.85,.05),E(.6,Y+1.15,.8,.85,.75,.05),E(1.05,Y+1.2,.4,.45,.4)]); T.body('hf',b); T.plate(.15,2.6,0,1.6,'c2',b,th=.12,off=.05,nu=9,flare=.1); ribs(T,.5,2.3,[2.3,2.9,3.5,4.1],b,'bn',off=.05,w=.06,th=.06); lathe([(.75,-.35),(.85,-.05),(.6,.2)],(0,Y,0),'ch',b,seg=24)
    tube([(.3,Y+1.8,0),(.35,Y+2.6,0),(.75,Y+3.2,0)],.3,'hf',b,seg=13,r2=.22,sub=5)
    # Gesicht: bleich, augenlos, zu breites Grinsen, Mandibeln, Knochenkrone
    K=Hull([E(.2,Y+3.7,.5,.4,.42),E(.75,Y+3.75,.75,.65,.62,.05),E(1.35,Y+3.65,.65,.75,.55),E(1.75,Y+3.5,.35,.5,.32)]); K.body('hf',b); K.plate(.05,1.9,0,1.3,'ch',b,th=.12,off=.06,nu=10)
    fin([(1.6,Y+3.35,-.62),(1.92,Y+3.12,0),(1.6,Y+3.35,.62)],[(1.55,Y+3.15,-.6),(1.84,Y+2.92,0),(1.55,Y+3.15,.6)],.05,'gl',b,nu=14,nv=3); [spike((1.62+.3*math.cos(g*1.3),Y+3.33-.2*math.cos(g*1.3),.6*math.sin(g*1.25)),(.25,-1,0),.045,.26,'bn',b,seg=6) for g in np.linspace(-1.1,1.1,13)]
    for s in S2:
        [sph(.1-.015*k,(1.45-.12*k,Y+3.95+.14*k,(.3+.13*k)*s),'gl',b,u=10,v=7) for k in range(3)]; mandible((1.55,Y+3.05,.42),1.0,b,s,r=.12)
        for k in range(5): a=.15+.36*k; tube([(.6-.12*k,Y+4.3-.1*k,(.12+.12*k)*s),(.1-.35*k*.5,Y+5.3-.25*k,(.3+.42*k)*s),(.55-.25*k,Y+6.7-.75*k,(.35+.65*k)*s)],.17-.012*k,'bn',b,seg=9,r2=.012,sub=7)
        [cable([(.0,Y+3.9,.3*s*w),(-.7,Y+3.3,.6*s*w),(-1.0,Y+1.9,.75*s*w),(-1.3,Y+.7,.6*s*w)],.08,b,'fl') for w in(.5,1.1)]
        # Schulterdornen, Sensenarme erhoben, kleine Arme mit Saeurekelch
        fin([(.7,Y+1.75,.55*s),(-.1,Y+2.1,.75*s),(-.8,Y+1.7,.55*s)],[(.75,Y+1.35,1.5*s),(-.1,Y+1.6,1.85*s),(-.9,Y+1.3,1.4*s)],.15,'pl',b,nu=12,nv=6,bulge=(0,.2,0)); [spike((.3-.5*k,Y+1.8,1.35*s),(-.2-.3*k,1,.8*s),.13,1.1-.15*k,'bn',b) for k in range(3)]
        tube([(.1,Y+1.4,1.0*s),(.6,Y+1.9,2.3*s)],.24,'fl',b,seg=11,r2=.17,sub=3); fin([(.0,Y+1.7,1.2*s),(.65,Y+2.15,2.4*s)],[(.1,Y+1.35,1.35*s),(.7,Y+1.75,2.55*s)],.14,'ch',b,nu=8,nv=5); sph(.25,(.6,Y+1.9,2.3*s),'c2',b,u=14,v=10); tube([(.6,Y+1.9,2.3*s),(1.9,Y+2.6,2.35*s),(2.6,Y+2.75,2.2*s)],.2,'c2',b,seg=10,r2=.14,sub=5)
        fin([(2.45,Y+2.95,2.2*s),(3.3,Y+2.6,2.0*s),(4.0,Y+1.4,1.7*s),(4.15,Y+.2,1.4*s)],[(2.4,Y+2.45,2.2*s),(2.95,Y+2.1,2.0*s),(3.55,Y+1.2,1.7*s),(4.12,Y+.12,1.4*s)],.12,'bn',b,nu=16,nv=5,tipth=.15); [spike((2.75+.28*k,Y+2.3-.33*k-.04*k*k,(2.05-.09*k)*s),(-.6,-1,0),.06,.32,'bn',b,seg=6) for k in range(5)]
        tube([(.8,Y+.9,.5*s),(1.5,Y+.3,1.05*s),(2.3,Y+.7,.5*s)],.13,'hf',b,seg=9,r2=.08,sub=5)
    lathe([(.1,-.25),(.4,-.05),(.55,.35),(.42,.4),(.2,.1)],(2.45,Y+.75,0),'pl',b,rot=(0,0,-50),seg=20); sph(.36,(2.7,Y+.95,0),'gl',b,u=16,v=12)
    # Fluegel: zerfetzte Haeute mit Adern
    for b,L,w,u in(('a4w',5.6,1.0,.55),('a4v',4.2,.85,-.35)):
        fin([(.15,Y+1.6,.5),(.3,Y+1.9+u*2.2,.5+L*.5),(-.6,Y+1.5+u*3.0,.5+L)],[(-.6,Y+1.3,.5),(-1.9*w,Y+1.0+u*1.7,.4+L*.5),(-1.9*w,Y+1.0+u*2.4,.4+L*.86)],.035,'fl',b,nu=18,nv=8,bulge=(0,.12,0)); tube([(.15,Y+1.6,.45),(.3,Y+1.93+u*2.2,.5+L*.5),(-.6,Y+1.53+u*3.0,.5+L)],.12,'c2',b,seg=9,r2=.03,sub=8)
        for k in range(5): t=.2+.17*k; A=(.25-.5*t*t,Y+1.68+u*3.1*t,.5+L*t); tube([A,(A[0]-.9*w,A[1]-.18,A[2]-.05),(A[0]-1.75*w,A[1]-.5,A[2]-.35)],.045,'gl' if k%2 else 'bn',b,seg=6,r2=.015,sub=4); spike((A[0]-1.65*w,A[1]-.46,A[2]-.33),(-1,-.4,0),.06,.7,'bn',b,seg=6); spike(A,(.6,.7,.3),.07,.4,'bn',b,seg=6)
MODELS={'1':(pfleger,['a1']),'2':(bombe,['a2']),'3':(spucker,['a3','a3r']),'4':(mutter,['a4','a4r','a4w','a4v'])}
LEGS={'1':('a1l',[(.75,.5,35),(.1,.62,85),(-.5,.45,140)],2.05),'2':('a2l',[(1.0,1.0,38),(-.5,1.3,90),(-1.8,.95,142)],1.7),'3':('a3l',[(1.1,.85,40),(-.3,1.0,90),(-1.6,.8,142)],2.4)}
if __name__=='__main__':
    reset(); kit.BEV=.025; kit.AOD=.5; amats(); a=sys.argv[1:]; I=Matrix.Identity(4); w=a[0]
    if w=='back':
        PT=[]
        for q in'1234': MODELS[q][0](); PT+=MODELS[q][1]+([LEGS[q][0]+x for x in'asf'] if q in LEGS else [])
        finish('rtal',{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in PT}},size=2048,samples=6,groups=PT,margin=.0015,lod=.34); sys.exit()
    MODELS[w][0](); inst={k:[I] for k in MODELS[w][1]}; w in LEGS and inst.update(legs(*LEGS[w]))
    if w=='4': [inst.__setitem__(k,[I,Matrix.Scale(-1,4,Vector((0,0,1)))]) for k in('a4w','a4v')]
    big={'1':.8,'2':.9,'3':1.1,'4':1.6}[w]; cam={'a':(12,9,13),'t':(-8,16,11),'f':(16,6,8)}[a[2] if len(a)>2 else 'a']; preview(a[1],inst,cam=tuple(c*big for c in cam),tgt=(0,{'1':3,'2':2.6,'3':3.6,'4':5}[w],0),lens=52,spp=10,res=(640,560),mood=1)
