"""Rostfront, Arachnae: python rtar.py 1|2 bild.png [a|t|f]  |  python rtar.py back
1 Netzkatapult (acht Beine am Rumpf, Wurfarm mit Netzkugel) · 2 Stahl-Tausendfuesser (gepanzerte Glieder, Strahlgeschuetz)"""
from arveh import *
def katapult():
    b='n1'; H=Hull([E(-2.4,2.0,.4,.45,.8),E(-1.6,2.15,.8,.65,1.35),E(0,2.25,.9,.72,1.55,.06),E(1.4,2.15,.75,.62,1.25),E(2.2,2.0,.42,.42,.8)]); H.body('ch',b,sub=5); H.plate(.3,1.7,0,2.9,'pl',b,th=.12,off=.05,nu=8,flare=.22); H.plate(1.65,3.7,.9,2.9,'ch',b,th=.12,off=.05,nu=9,flare=.18); [H.trim(u,0,2.9,b,w=.07,th=.1,o=.17,mat='br') for u in(.35,1.7,3.65)]; H.rivets(.5,1.5,2.6,5,b,o=.18,mat='br'); frill(H,.5,1.0,2.8,4,b,.7,off=.18,r=.11,mat='st'); kopf(b,(2.75,1.9,0),1.05)
    for s in S2:
        # Netzspulen an den Flanken
        cyl(.42,.42,.5,(-1.3,2.35,1.6*s),'si',b,rot=(90,0,0),seg=22); [lathe([(.08,-.04),(.56,-.04),(.6,0),(.56,.04),(.08,.04)],(-1.3,2.35,z*s),'st',b,rot=(90,0,0),seg=24) for z in(1.36,1.86)]; sph(.14,(-1.3,2.35,1.92*s),'gl',b,sc=(1,1,.5),u=12,v=9); tube([(-1.1,2.7,1.5*s),(-.6,3.3,1.0*s),(-.2,3.5,.4*s)],.05,'si',b,seg=6,sub=5)
    leibH('n1t',[(-2.1,2.1,1),(-2.6,2.15,.95),(-3.4,2.1,.9),(-4.1,1.9,.85)],[.4,.95,1.0,.4],seam=2); sanduhr((-3.0,3.12,0),.42,.26,'n1t')
    # Katapult auf Drehkranz: zwei Spinnenbeine als Boecke, Federarm mit Korb und Leuchtnetz
    b='n1r'; X,Y=-.2,3.0; lathe([(1.0,-.3),(1.12,-.05),(.95,.2),(.3,.3)],(X,Y,0),'ch',b,seg=26); torus(1.07,.08,(X,Y-.05,0),'br',b,seg=28,ring=6); torus(.85,.05,(X,Y+.22,0),'gl',b,seg=26,ring=6)
    for s in S2:
        loft([(X-.7,Y+.1,.75*s),(X-.45,Y+1.1,.8*s),(X+.15,Y+1.9,.62*s)],[(.26,.18),(.2,.15),(.24,.16)],'pl',b,seg=11); loft([(X+.85,Y+.1,.7*s),(X+.65,Y+1.0,.75*s),(X+.2,Y+1.85,.62*s)],[(.2,.15),(.16,.13),(.18,.14)],'st',b,seg=10); cyl(.26,.26,.3,(X+.17,Y+1.9,.62*s),'br',b,rot=(90,0,0),seg=18); torus(.24,.045,(X+.17,Y+1.9,.8*s),'gl',b,rot=(90,0,0),seg=18,ring=6); piston((X-.75,Y+.25,.45*s),(X-1.2,Y+1.75,.2*s),.09,b) if 0 else tube([(X-.6,Y+.25,.4*s),(X-.95,Y+1.7,.16*s)],.08,'st',b,seg=8,sub=2)
        [spike((X-.55+.1*i,Y+.6+.4*i,.85*s),(-.4,.2,1*s),.06,.4,'st',b,seg=6) for i in range(3)]
    b='n1c'
    P=[(X+1.3,Y+1.2,0),(X+.6,Y+1.65,0),(X+.1,Y+2.0,0),(X-.9,Y+2.75,0),(X-1.7,Y+3.75,0),(X-1.8,Y+4.7,0)]; loft(P,[(.3,.26),(.26,.24),(.34,.3),(.22,.22),(.17,.17),(.13,.13)],'ch',b,seg=13,sub=6); [torus(.27-.03*k,.06,tuple(cr([V3(q) for q in P],1.4+.75*k)),'br' if k%2 else 'gl',b,rot=(0,0,52+10*k),seg=18,ring=6) for k in range(4)]
    sph(.52,(X+1.45,Y+1.0,0),'dk',b,sc=(1,.9,1.2),u=18,v=12); [torus(.5,.07,(X+1.45,Y+1.0,z),'br',b,rot=(90,0,0),seg=20,ring=6) for z in(-.25,.25)]
    C=V3((X-1.55,Y+5.35,0)); sph(.62,tuple(C),'gl',b,u=20,v=14); [torus(.66,.055,tuple(C),'si',b,rot=(a,c,0),seg=26,ring=5) for a,c in((90,0),(35,0),(-35,0),(90,60),(0,0),(60,90))]
    for a in np.arange(6)*1.047+.3: c,q=math.cos(a),math.sin(a); tube([(X-1.8,Y+4.55,0),(C[0]-.1+.62*c,C[1]-.5,.62*q),(C[0]+.02+.85*c,C[1]+.05,.85*q),(C[0]+.1+.6*c,C[1]+.65,.6*q)],.075,'st',b,seg=8,r2=.012,sub=5)
    bein('n1l',(1.25,.8),(2.15,-1.85),.24)
def glied(b,x,w,h,i,tail=0):
    """Ein Panzerglied mit Beinpaaren (die Beinspitzen bewegt der Shader)"""
    H=Hull([E(x-1.5,1.75,h*.55,.45,w*.6),E(x-1.0,1.85,h*.95,.6,w*.95,.05),E(x,1.9,h,.62,w,.08),E(x+1.0,1.85,h*.92,.6,w*.92,.05),E(x+1.5,1.75,h*.5,.45,w*.55)]); H.body('dk',b,sub=4)
    for u0,m in((.3,'ch'),(2.15,'pl')): H.plate(u0,u0+1.75,0,2.75,m,b,th=.15,off=.05,flare=.3,nu=8,skew=.15); H.trim(u0+.08,0,2.7,b,w=.08,th=.12,o=.26,mat='br'); H.rivets(u0+.9,u0+.92,1.6,1,b,o=.22,r=.07,mat='br'); H.trim(u0+1.0,.0,.6,b,w=.16,th=.05,o=.17,mat='gl')
    for s in S2:
        for k,u in((-.85,1.0),(.05,2.6),(.9,4.0)):
            r=.19; sph(r*1.25,(x+k,1.55,w*.9*s),'st',b,u=12,v=9); loft([(x+k,1.55,w*.85*s),(x+k+.12,1.95,w*1.35*s),(x+k+.05,1.55,w*1.75*s)],[r,r*1.1,r*.8],'ch',b,seg=10); torus(r*.8,r*.2,(x+k+.05,1.5,w*1.76*s),'gl',b,rot=(90,0,0),seg=14,ring=5); loft([(x+k+.05,1.55,w*1.75*s),(x+k-.02,.9,w*1.98*s),(x+k+.1,.05,w*1.8*s)],[r*.85,r*.62,.02],'st',b,seg=9); fin([(x+k+.1,1.95,w*1.2*s),(x+k+.08,2.15,w*1.5*s),(x+k+.02,1.45,w*1.95*s)],[(x+k+.25,1.7,w*1.2*s),(x+k+.25,1.8,w*1.5*s),(x+k+.12,1.4,w*1.9*s)],.09,'pl',b,nu=9,nv=4)
        [spike((x-.9+.95*q,2.3,w*.8*s),(-.5,.9,.7*s),.12,.75,'st',b,seg=7) for q in range(2)]
    [spike((x-1.0+1.0*q,1.85+h*.98,0),(-.7,1,0),.15,.8,'st',b,seg=7) for q in range(3) if not(i==1 and q)]
def tausend():
    glied('n2b',.7,1.35,1.15,1); glied('n2c',-2.2,1.3,1.1,2); glied('n2d',-5.0,1.1,.95,3,1); glied('n2a',3.6,1.25,1.05,0)
    b='n2a'; kopf(b,(5.9,1.75,0),1.45,cheli=.7)
    for s in S2:
        # Greifzangen und lange Fuehler
        P=[(5.6,1.5,1.0*s),(6.6,1.45,1.75*s),(7.8,1.3,1.6*s),(8.6,1.2,.55*s)]; loft(P,[(.34,.3),(.4,.32),(.26,.24),(.02,.02)],'pl',b,seg=12,sub=6); [spike(tuple(cr([V3(q) for q in P],1.2+.45*k)),(.2,0,-1*s),.09,.4,'fa',b,seg=6) for k in range(3)]; torus(.36,.07,(5.75,1.5,1.1*s),'br',b,rot=(0,40*s,90),seg=18,ring=6); tube([(6.4,2.4,.35*s),(7.2,3.5,.9*s),(8.6,3.8,1.6*s),(9.8,3.2,2.1*s)],.09,'cb',b,seg=7,r2=.015,sub=7)
    b='n2d'
    for s in S2: P=[(-6.3,1.9,.45*s),(-7.4,2.6,.95*s),(-8.4,3.7,.8*s)]; loft(P,[(.3,.26),(.22,.2),(.02,.02)],'st',b,seg=10,sub=6); tube([(-6.6,2.25,.6*s),(-7.4,2.8,.98*s)],.06,'gl',b,seg=6,sub=4)
    sph(.4,(-6.5,1.9,0),'gl',b,u=14,v=10); torus(.42,.09,(-6.45,1.9,0),'br',b,rot=(0,0,90),seg=20,ring=6)
    # Strahlgeschuetz: Auge zwischen vier Spiegelklauen
    b='n2t'; X,Y=.7,3.15; lathe([(1.05,-.35),(1.2,-.1),(1.0,.2),(.4,.35)],(X,Y,0),'ch',b,seg=28); torus(1.12,.09,(X,Y-.08,0),'br',b,seg=30,ring=7)
    G=Hull([E(X-1.2,Y+.75,.35,.4,.55),E(X-.4,Y+.9,.62,.55,.85),E(X+.6,Y+.85,.5,.48,.7),E(X+1.2,Y+.8,.3,.34,.42)]); G.body('ch',b,sub=5); G.plate(.2,2.5,0,2.7,'pl',b,th=.13,off=.05,nu=9,flare=.2); G.trim(2.45,0,2.7,b,w=.08,th=.1,o=.13,mat='br'); sanduhr((X-.4,Y+1.6,0),.3,.2,b)
    lauf((X+1.1,Y+.8,0),1.9,.3,b,n=4); sph(.3,(X+3.15,Y+.8,0),'gl',b,u=16,v=11)
    for a in(.785,2.356,3.927,5.498): c,q=math.cos(a),math.sin(a); tube([(X+2.5,Y+.8+.3*c,.3*q),(X+3.1,Y+.8+.72*c,.72*q),(X+3.8,Y+.8+.5*c,.5*q)],.1,'st',b,seg=8,r2=.012,sub=5)
    for s in S2: sph(.36,(X-.9,Y+.9,.75*s),'gl',b,sc=(1.2,1,.8),u=16,v=12); [torus(.38,.055,(X-1.1+.2*k,Y+.9,.75*s),'st',b,rot=(0,0,90),seg=18,ring=5) for k in range(3)]; tube([(X-.6,Y+1.1,.85*s),(X+.4,Y+1.15,.8*s),(X+1.3,Y+.9,.4*s)],.06,'bl',b,seg=7,sub=5)
MODELS={'1':(katapult,['n1','n1t','n1r','n1c']),'2':(tausend,['n2a','n2b','n2c','n2d','n2t'])}
LEG={'1':[('n1l',[(1.55,.95,34),(.55,1.2,68),(-.6,1.2,106),(-1.6,.95,144)],1.9)],'2':[]}
if __name__=='__main__':
    reset(); kit.BEV=.025; kit.AOD=.5; amats(); kit.MATS.setdefault('gm',kit.MATS['cb']); a=sys.argv[1:]; I=Matrix.Identity(4); w=a[0]
    if w=='back':
        PT=[]
        for q in'12': MODELS[q][0](); PT+=MODELS[q][1]+[k+x for k,_,_ in LEG[q] for x in'asf']
        finish('rtar',{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in PT}},size=2048,samples=6,groups=PT,margin=.002,lod=.36); sys.exit()
    f,g=MODELS[w]; f(); inst={k:[I] for k in g}; [inst.update(legM(*l)) for l in LEG[w]]; big={'1':1.05,'2':1.4}[w]; cam={'a':(12,9,13),'t':(-8,16,11),'f':(16,6,8)}[a[2] if len(a)>2 else 'a']
    preview(a[1],inst,cam=tuple(c*big for c in cam),tgt=(0,2.5*big,0),lens=50,spp=10,res=(640,480),mood=1)
