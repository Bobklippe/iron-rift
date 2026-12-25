"""Rostfront, Kh'tar: python rtkt.py 1|2 bild.png [a|t|f]  |  python rtkt.py back
1 Giftmoerser (Bombardierkaefer, Hinterleib als Saeuremoerser) · 2 Brutkoloss (Herkuleskaefer mit Hornzange)"""
from ktveh import *; from sk import loft
def moerser():
    b='m1'
    H=Hull([E(-2.6,2.0,.4,.35,.7),E(-1.9,2.15,.95,.7,1.35),E(-.4,2.25,1.2,.8,1.7,.12),E(1.0,2.15,1.0,.78,1.45,.12),E(1.9,1.95,.6,.55,.9),E(2.3,1.85,.3,.3,.45)]); H.body('fl',b)
    H.plate(2.6,4.6,0,3.2,'pl',b,th=.16,skew=.1,skew1=-.4,nu=9,flare=.2); ribs(H,2.8,4.2,[.8,1.6,2.4],b,'pl',off=.16,w=.08); frill(H,2.7,.5,3.1,6,b,.7,off=.22,r=.14); H.plate(.3,2.7,0,3.3,'ch',b,th=.15,flare=.22,skew=.2,nu=10); ribs(H,.6,2.4,[.5,1.1,1.7,2.3,2.9],b,off=.17,th=.06,w=.045)
    for i in range(4): glowseam(H,.9+i*.6,3.4,4.3,b,w=.1,n=3,o=.06)
    for s in S2:
        fin([(1.8,2.4,1.1*s),(.7,2.35,1.55*s),(-1.6,2.3,1.6*s)],[(2.3,1.9,1.7*s),(.8,1.7,2.3*s),(-1.9,1.9,2.1*s)],.18,'ch',b,nu=14,nv=5,bulge=(0,.18,0)); [spike((1.8-k*.85,1.9,(1.95+.2*min(k,1))*s),(.2-.3*k,-.1,1*s),.11,.6,'bn',b) for k in range(4)]
        sac((-2.2,2.4,.7*s),.36,b)
    head(b,(2.5,1.75,0),.72); [tube([(2.4,2.3,.25*s),(3.1,2.9,.5*s),(3.3,3.7,.45*s)],.16,'bn',b,seg=10,r2=.02,sub=6) for s in S2]
    # Moerser: hochgereckter Hinterleib, der ueber den Ruecken nach vorn zielt
    b='m1t'; X,Y=-.7,3.0; lathe([(.95,-.35),(1.1,-.05),(.9,.25),(.3,.4)],(X,Y,0),'ch',b,seg=26); torus(1.05,.11,(X,Y-.08,0),'bn',b,seg=28,ring=7)
    P=[(X-.2,Y+.1),(X-1.0,Y+.9),(X-1.1,Y+2.0),(X-.35,Y+2.95),(X+.75,Y+3.45),(X+1.5,Y+3.7)]; R=[.5,.85,1.12,1.0,.68,.5]
    loft([(x,y,0) for x,y in P],[(r*.98,r) for r in R],'fl',b,seg=22,sub=6)
    for i in range(5):
        t=.55+i*.82; p=cr([V3((x,y,0)) for x,y in P],t); q=cr([V3((x,y,0)) for x,y in P],t+.12); d=q-p; a=math.degrees(math.atan2(d[1],d[0])); r=np.interp(t,range(6),R); n=V3((-d[1],d[0],0)); n/=np.linalg.norm(n)
        torus(r*1.02,.13,tuple(p),('ch','c2')[i%2],b,rot=(0,0,a-90),seg=28,ring=8,sc=(1,1.8,1))
        for g in(-1.0,-.5,0,.5,1.0): spike(tuple(p+n*r*1.02*math.cos(g)+V3((0,0,r*1.02*math.sin(g)))),tuple(n*math.cos(g)+V3((0,0,math.sin(g)))-d/np.linalg.norm(d)*.5),.12,.62-.05*i,'bn',b)
        if i<4:
            for s in S2: sac(tuple(p-n*r*.25+V3((0,0,r*.9*s))+d*2),.42-.05*i,b)
    d=V3((.82,.57,0)); M=V3((X+1.5,Y+3.7,0)); lathe([(.42,-.2),(.55,.1),(.5,.45),(.72,.8),(.8,.95),(.55,.92),(.38,.4)],tuple(M),'fl',b,rot=(0,0,-55),seg=24); sph(.46,tuple(M+d*.55),'gl',b,u=16,v=12); [tube([tuple(M+d*.7+V3((-.57*c,.82*c,0))*.68+V3((0,0,.68*s_))),tuple(M+d*1.25+V3((-.57*c,.82*c,0))*.95+V3((0,0,.95*s_))),tuple(M+d*1.7+V3((-.57*c,.82*c,0))*.55+V3((0,0,.55*s_)))],.12,'bn',b,seg=8,r2=.015,sub=5) for c,s_ in[(math.cos(a),math.sin(a)) for a in np.arange(7)*.898]]
    leg('m1l',(1.25,.95),(2.2,-1.75),.27)
def herkules():
    b='m2'
    H=Hull([E(-4.4,3.0,.5,.5,.8),E(-3.5,3.3,1.5,1.05,2.0),E(-1.6,3.5,2.0,1.25,2.6,.15),E(.4,3.4,1.9,1.2,2.55,.2),E(2.0,3.1,1.4,1.05,1.95,.15),E(2.9,2.8,.7,.65,1.1)]); H.body('fl',b)
    H.plate(.3,3.2,.04,3.0,'ch',b,th=.24,off=.1,skew=.55,skew1=0,nu=14); ribs(H,.9,3.1,[.35,.8,1.25,1.7,2.15,2.6],b,off=.34,th=.1,w=.06,nu=10); H.plate(3.0,4.7,0,3.3,'pl',b,th=.24,skew=.1,skew1=-.4,nu=10,flare=.35); ribs(H,3.25,4.4,[.6,1.3,2.0,2.7],b,'pl',off=.24,w=.1,th=.1); frill(H,3.1,.3,3.2,8,b,1.15,off=.36,r=.2); frill(H,.6,.6,3.0,5,b,.8,off=.35,r=.16)
    for i in range(5): H.plate(.5+i*.55,.98+i*.55,3.6,5.6,'c2',b,th=.13,off=.02,nu=3,flare=.12); glowseam(H,1.0+i*.5,3.55,4.4,b,w=.13,n=3,o=.08)
    for s in S2:
        fin([(2.6,3.3,1.5*s),(1.2,3.4,2.3*s),(-1.4,3.3,2.6*s)],[(3.4,2.4,2.4*s),(1.3,2.3,3.5*s),(-1.8,2.5,3.5*s)],.3,'ch',b,nu=16,nv=5,bulge=(0,.3,0)); [spike((2.7-k*1.0,2.45,(2.7+.3*min(k,2))*s),(.4-.3*k,-.1,1*s),.2,1.0,'bn',b) for k in range(5)]
        # Brutsaecke: die Larven reisen auf dem Ruecken mit
        for x,y,z,r in((-3.5,4.15,1.35,.66),(-2.3,4.6,1.75,.62),(-4.3,3.5,.75,.55),(-1.1,4.75,1.85,.5)): sac((x,y,z*s),r,b)
    # Kopf mit Unterhorn, das Oberhorn waechst aus dem Nackenschild
    b='m2h'; sph(1.25,(3.5,2.6,0),'ch',b,sc=(1.1,.85,1.05),u=26,v=17); fin([(2.7,3.55,-1.05),(3.2,3.85,0),(2.7,3.55,1.05)],[(4.6,2.9,-.6),(5.0,2.85,0),(4.6,2.9,.6)],.26,'pl',b,nu=14,nv=7,bulge=(0,.15,0))
    tube([(3.2,3.6,0),(4.4,4.7,0),(6.2,5.2,0),(8.0,4.7,0),(8.9,3.9,0)],.62,'bn',b,seg=18,r2=.06,sub=10); [torus(.63-.06*k,.09,(3.75+.62*k,4.15+.34*k-.03*k*k,0),'c2',b,rot=(0,0,-48-9*k*-1),seg=22,ring=7) for k in range(4)]; [spike(tuple(cr([V3(q) for q in((3.2,3.6,0),(4.4,4.7,0),(6.2,5.2,0),(8.0,4.7,0),(8.9,3.9,0))],1.75+.45*k)-V3((0,.12,0))),(-.15,-1,0),.2,.75-.1*k,'bn',b) for k in range(3)]; tube([(4.6,4.85,0),(5.4,4.95,0),(6.4,5.15,0)],.09,'gl',b,seg=7,sub=5)
    for s in S2: eye((4.0,2.75,.95*s),.36,b,s); tube([(4.4,3.3,.45*s),(5.2,3.9,1.2*s),(6.4,3.7,2.0*s)],.1,'c2',b,seg=7,r2=.02,sub=6); [tube([(2.9,3.7,.6*s),(3.2,4.9,1.2*s),(4.0,5.9,1.4*s)],.28,'bn',b,seg=11,r2=.025,sub=7)]
    b='m2j'; tube([(3.6,2.1,0),(5.0,1.7,0),(6.5,2.2,0),(7.6,3.3,0)],.52,'bn',b,seg=16,r2=.05,sub=9); [spike(tuple(cr([V3(q) for q in((3.6,2.1,0),(5.0,1.7,0),(6.5,2.2,0),(7.6,3.3,0))],1.5+.5*k)+V3((0,.1,0))),(-.3,1,0),.17,.6,'bn',b) for k in range(2)]; [torus(.52-.06*k,.08,(4.0+.5*k,1.98-.1*k,0),'c2',b,rot=(0,0,-100+8*k),seg=20,ring=7) for k in range(3)]
    for s in S2: mandible((4.4,1.9,.45),1.6,b,s,r=.2); mandible((4.2,1.7,.25),1.0,b,s,r=.13,open_=.35)
    leg('m2l',(2.1,1.4),(3.5,-2.75),.6)
MODELS={'1':(moerser,['m1','m1t']),'2':(herkules,['m2','m2h','m2j'])}
LEGS={'1':('m1l',[(1.2,1.1,35),(-.3,1.4,88),(-1.6,1.15,140)],1.75),'2':('m2l',[(1.8,1.8,38),(-.5,2.2,90),(-2.7,1.9,140)],2.8)}
if __name__=='__main__':
    reset(); kit.BEV=.03; kit.AOD=.5; kmats(); a=sys.argv[1:]; I=Matrix.Identity(4)
    if a[0]=='back':
        PT=[]
        for q in'12': MODELS[q][0](); PT+=MODELS[q][1]+[LEGS[q][0]+x for x in'asf']
        finish('rtkt',{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in PT}},size=2048,samples=6,groups=PT,margin=.002,lod=.36); sys.exit()
    w=a[0]; MODELS[w][0](); inst={k:[I] for k in MODELS[w][1]}; inst.update(legs(*LEGS[w])); big={'1':1.0,'2':1.4}[w]
    cam={'a':(12,9,13),'t':(-8,16,11),'f':(16,6,8)}[a[2] if len(a)>2 else 'a']; preview(a[1],inst,cam=tuple(c*big for c in cam),tgt=(.6*big,2.5*big,0),lens=52,spp=10,res=(640,480),mood=1)
