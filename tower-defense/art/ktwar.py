"""Schwarmkrieger der Kh'tar in vier Gruselrichtungen: python ktwar.py A|B|C|D bild.png [a|k]   (a = ganz, k = Kopf nah)
A Klingenschwarm (heutiger Stil) · B Leichenernter (Schaedel und Rippen) · C Fleischparasit (Maul im Bauch) · D Bleiches Gesicht (augenlos, Menschengrinsen)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ktveh import *
import kit,shapes
shapes.PGLOW=(.42,1,.04,1)
def wmats():
    kmats(); material('bo','#c9b88f',0,.5,wear='#f2e8cc',wearAmt=.4,grime=.95,bump=.7,seed=8,dust='#2a1608'); material('cb','#070405',0,.6,wearAmt=0,grime=.2,seed=9)
    material('br','#3a2a14',.4,.4,seed=10); material('gm','#17120f',.3,.4,seed=11)
    material('me','#7a1410',0,.16,wearAmt=0,grime=.55,bump=1.3,organic=2,seed=12,cell=4.5,vein='#22040c',dust='#1a0405',alt='#b8503c')
    material('sk','#8c6a5c',0,.3,wearAmt=0,grime=.6,bump=1.0,organic=2,seed=13,cell=3.5,vein='#5c1420',dust='#2a0c0c',alt='#7a2a28')
    material('pa','#c6bcae',0,.3,wearAmt=0,grime=.7,bump=.8,organic=2,seed=14,cell=2.6,vein='#5a3a62',dust='#2c1622',alt='#a07a80')
    material('th','#e2d6b4',0,.22,wear='#fff6da',wearAmt=.2,grime=.8,bump=.2,seed=15,dust='#4a2a10')
def scythe(b,s,mu='fl',ch='ch',bl='bn',k=1.,thin=1.,lift=0):
    """Erhobener Sensenarm: Oberarm, gezahnter Unterarm, gebogene Klinge"""
    S=(.45,3.35,.62*s); E1=(.75,4.3+lift,1.75*s); W=(2.1*k,4.95+lift,1.85*s); T=(3.7*k,2.7+lift*.4,.95*s); r=.27*thin
    sph(r*1.5,S,ch,b,u=16,v=11); tube([S,(.65,3.95+lift*.5,1.25*s),E1],r,mu,b,seg=12,r2=r*.75,sub=6); fin([(.35,3.6,.95*s),(.5,4.25+lift*.6,1.8*s),(.95,4.75+lift,1.9*s)],[(.95,3.35,1.0*s),(1.05,3.9+lift*.6,1.7*s),(1.25,4.35+lift,1.75*s)],.16,ch,b,nu=12,nv=5,bulge=(0,0,.12*s))
    sph(r*1.05,E1,ch,b,u=14,v=10); tube([E1,(1.6*k,4.95+lift,1.75*s),W],r*.85,mu,b,seg=11,r2=r*.6,sub=5); fin([(1.0,4.6+lift,1.75*s),(1.7*k,5.3+lift,1.8*s),(2.45*k,5.2+lift,1.4*s)],[(1.1,4.3+lift,1.8*s),(1.7*k,4.75+lift,1.6*s),(2.3*k,4.75+lift,1.42*s)],.2,ch,b,nu=12,nv=4)
    for i in range(4): spike((1.25*k+.28*i,4.55+lift+.07*i,1.48*s),(.25,-1,0),.07*thin,.42,bl,b)
    sph(r*.95,W,ch,b,u=14,v=10)
    T=(3.25*k,2.35+lift*.4,1.1*s); A=[(2.15*k,5.2+lift,1.86*s),(2.95*k,5.1+lift,1.8*s),(3.55*k,4.35+lift*.8,1.62*s),(3.62*k,3.3+lift*.5,1.4*s),T]; B=[(2.25*k,4.8+lift,1.85*s),(2.8*k,4.68+lift,1.79*s),(3.2*k,4.1+lift*.8,1.61*s),(3.38*k,3.25+lift*.5,1.39*s),(T[0]-.02,T[1]+.03,T[2])]
    fin(A,B,.3*thin,bl,b,nu=26,nv=6,edge=.05,tipth=.2); fin([(p[0]+.03,p[1]+.05,p[2]) for p in A[:4]],[((p[0]*2+q[0])/3,(p[1]*2+q[1])/3,p[2]) for p,q in zip(A[:4],B)],.38*thin,ch,b,nu=18,nv=4,edge=.4,tipth=.35)
    Bc=[V3(p) for p in B]
    for i in range(8): t=.35+2.9*i/7; p=cr(Bc,t); d=cr(Bc,t+.05)-p; d/=np.linalg.norm(d); spike(tuple(p+np.array([d[1]*-.04,d[0]*.04,0])),(d[1]+d[0]*.5,-d[0]+d[1]*.5,0),.05*thin,.24-.012*i,bl,b)
def thorax(b,m='fl',w=1.):
    P=[(-.35,1.9),(-.1,2.45),(.25,3.0),(.55,3.5),(.8,3.95)]; R=[.55,.62,.7,.62,.3]
    tube([(x,y,0) for x,y in P[:2]]+[(x,y,0) for x,y in P[2:]],.62*w,m,b,seg=20,r2=.34*w,sub=5); sph(.74*w,(.3,3.2,0),m,b,sc=(.85,1.05,1.0),u=22,v=16); return P
def abdomen(b,m='fl',plates=True,k=1.):
    P=[(-.2,1.95),(-.9,2.05),(-1.8,2.1),(-2.7,1.85),(-3.4,1.45),(-3.75,1.1)]; R=[.4,.72,.88,.76,.45,.14]; G=Hull([E(x,y,r*k,r*.92*k,r*k) for (x,y),r in zip(P,R)]); G.body(m,b)
    if plates:
        for i in range(5): u=.35+i*.92; G.plate(u,min(5,u+.8),0,3.0,['ch','c2','pl','ch','c2'][i],b,th=.12,off=.03,flare=.24,nu=6); frill(G,u+.08,.8,2.6,3,b,.42,off=.24,r=.09); glowseam(G,.75+i*.85,3.4,4.4,b,w=.09,n=3)
    return G
def warA():
    b='w'; thorax(b); abdomen(b)
    for i in range(3): fin([(.0+.28*i,2.55+.5*i,-.72),(.42+.3*i,2.75+.5*i,0),(.0+.28*i,2.55+.5*i,.72)],[(.15+.28*i,2.2+.5*i,-.66),(.78+.25*i,2.35+.5*i,0),(.15+.28*i,2.2+.5*i,.66)],.13,['c2','ch','pl'][i],b,nu=14,nv=5,bulge=(.1,0,0))
    for i in range(5): spike((-.45+.27*i,2.55+.38*i,0),(-1,.55,0),.13,.75,'bn',b,bend=(-.1,.25,0))
    head(b,(1.25,4.2,0),.62,1.1)
    for s in S2: scythe(b,s); spike((.2,3.8,.75*s),(-.6,1,.5*s),.14,.8,'bn',b)
    leg('wl',(1.35,1.0),(2.35,-1.75),.24)
def warB():
    """Leichenernter: Menschenschaedel als Kopf, Kiefer brechen seitlich heraus, Brustkorb und Wirbelsaeule aussen, Trophaeen am Ruecken"""
    b='w'; thorax(b,'me',.8); G=abdomen(b,'me',False)
    for i in range(10): t=i/9; p=(-.55+1.25*t,2.15+1.75*t,0); box((.24,.17,.3),p,'bo',b,rot=(0,0,55)); spike(p,(-1,.6,0),.09,.5+.25*math.sin(3*t),'bo',b)
    for i in range(6): # Rippenbogen offen nach vorn
        y=2.2+.3*i; x=-.25+.19*i; w=.72+.14*math.sin(math.pi*(i+1)/7)
        for s in S2: tube([(x-.2,y+.1,.1*s),(x-.1,y+.16,w*.8*s),(x+.45,y+.02,w*s),(x+.95,y-.16,w*.62*s),(x+1.1,y-.25,.2*s)],.085,'bo',b,seg=9,r2=.05,sub=7)
    sac((.55,2.95,0),.4,b,sc=(.8,1.3,.8))
    for i in range(5):
        u=.5+i*.85; G.plate(u,min(5,u+.6),0,2.4,'c2' if i%2 else 'ch',b,th=.11,off=.05,flare=.3,nu=6)
        for s in S2: p=G.S(u+.3,2.6,s); tube([tuple(G.S(u+.3,.4,s)+np.array([0,.22,0])),tuple(p+np.array([0,.05,.2*s])),tuple(G.S(u+.2,4.2,s)+np.array([0,-.05,.12*s]))],.09,'bo',b,seg=8,r2=.04,sub=6)
    bigskull((1.42,4.3,0),1.0,b,'bo',pitch=-8,horns=False)
    for s in S2:
        mandible((1.55,3.72,.42),1.35,b,s,r=.17,open_=.6); mandible((1.7,3.62,.2),.8,b,s,r=.1)
        tube([(1.2,4.75,.3*s),(1.0,5.3,.55*s),(1.5,5.75,.8*s),(2.3,5.7,.9*s)],.09,'ch',b,seg=8,r2=.015,sub=6)
        scythe(b,s,'me','ch','bo')
        for k,(x,y,z,sz) in enumerate([(-.55,3.35,.55,.42),(-1.15,2.95,.78,.36),(-.25,3.85,.4,.32)]): bigskull((x,y,z*s),sz,b,'bo',pitch=20-15*k,horns=False,jaw=k!=1); tube([(x-.05,y+.3*sz,z*s),(x-.3,y+.7*sz+.2,z*.6*s),(x-.1,y+.2,0)],.035,'me',b,seg=6,sub=5)
        for k in range(3): tube([(-.9-.7*k,2.7-.1*k,.55*s),(-1.1-.7*k,1.9,1.05*s),(-1.0-.7*k,1.1-.2*k,1.0*s)],.05,'me',b,seg=6,r2=.02,sub=5); sph(.09,(-1.0-.7*k,1.05-.2*k,1.0*s),'bo',b,u=8,v=6)
    leg('wl',(1.35,1.0),(2.35,-1.75),.22)
def warC():
    """Fleischparasit: Panzer von innen aufgeplatzt, senkrechtes Maul vom Hals bis zum Bauch, Tentakel, Augentrauben, Eiersaecke mit Larven"""
    b='w'; thorax(b,'me',1.12); G=abdomen(b,'me',False,1.22)
    # senkrechtes Maul
    M=lambda t:(.42+.62*math.sin(math.pi*(.18+.66*t)),2.0+1.75*t); wd=lambda t:.42*math.sin(math.pi*t)**.7
    for s in S2:
        L=[(M(t)[0]+.05,M(t)[1],wd(t)*s) for t in np.linspace(0,1,9)]; tube([(x-.02,y,z+.05*s) for x,y,z in L],.17,'sk',b,seg=10,sub=4)
        for i,t in enumerate(np.linspace(.1,.9,11)): x,y=M(t); spike((x+.08,y,(wd(t)+.02)*s),(.5,(-.12 if i%2 else .12),-1*s),.055,.5+.18*(i%2),'th',b,bend=(.05,0,0))
        for i,t in enumerate(np.linspace(.2,.8,6)): x,y=M(t); spike((x-.12,y,(wd(t)-.02)*s),(.3,0,-1*s),.04,.32,'th',b)
    fin([(.75,2.15,0),(.95,2.9,0),(.85,3.6,0)],[(.75,2.15,.01),(.95,2.9,.02),(.85,3.6,.01)],.02,'cb',b,nu=6,nv=2); sph(.55,(.62,2.88,0),'cb',b,sc=(.75,1.45,.7),u=18,v=14); sph(.16,(.98,2.85,0),'gl',b,sc=(.6,1.6,.8),u=12,v=9)
    tube([(.8,2.5,0),(1.7,2.3,.1),(2.4,2.75,-.15),(2.9,2.35,.1),(3.3,2.5,.25)],.17,'me',b,seg=11,r2=.03,sub=7)
    # Kopf: gespaltener Kaeferkopf, daraus Tentakel und Augentraube
    sph(.55,(1.05,4.2,0),'me',b,sc=(1.05,.9,1.0),u=22,v=16)
    for s in S2:
        fin([(.6,4.5,.15*s),(1.1,4.95,.35*s),(1.7,4.55,.5*s)],[(.6,4.0,.6*s),(1.15,4.2,.85*s),(1.7,4.05,.7*s)],.13,'ch',b,nu=13,nv=5,bulge=(0,.1,.12*s)); mandible((1.4,3.95,.3),1.0,b,s,r=.13,open_=.7)
        for i,(a,r,l) in enumerate([(.2,.11,1.6),(.6,.09,1.9),(1.0,.1,1.4)]): tube([(1.1,4.5,.15*s),(1.2+.3*i,5.1+.2*i,(.2+a*.6)*s),(1.7+.35*i,5.35-.1*i,(.35+a)*s),(1.9+.45*i,4.7+.25*i,(.4+a*1.4)*s),(2.4+.4*i,4.6+.5*i,(.3+a*1.5)*s)],r,'me',b,seg=9,r2=.02,sub=7)
    for i in range(13): a=i*2.4; q=.075*math.sqrt(i)*1.25; sph(.115-.004*i,(1.52-.35*q,4.32+q*math.cos(a)*1.1,q*math.sin(a)*1.1),'gl' if i%3 else 'th',b,u=11,v=8); 
    for i in range(4): G.plate(.5+i*1.05,min(5,1.15+i*1.05),0,1.5-.1*i,'ch' if i%2 else 'c2',b,th=.13,off=.12,flare=.45,nu=5,skew=.3)
    for s in S2:
        for k,(u,v,r) in enumerate([(1.0,2.8,.42),(1.9,2.4,.52),(2.8,2.7,.44),(1.5,4.0,.38),(2.4,4.1,.36),(3.5,2.6,.3)]):
            p=G.S(u,v,s)+G.N(u,v,s)*r*.35; sph(r,tuple(p),'gl',b,u=18,v=13); torus(r*.99,.05,tuple(p),'sk',b,rot=(90,0,20*k),seg=20,ring=6); torus(r*.99,.05,tuple(p),'sk',b,rot=(25*k,90,0),seg=20,ring=6); tube([tuple(p+np.array([-r*.5,r*.2,r*.75*s])),tuple(p+np.array([0,r*.55,r*.85*s])),tuple(p+np.array([r*.5,0,r*.82*s])),tuple(p+np.array([r*.1,-r*.4,r*.9*s]))],r*.16,'cb',b,seg=8,r2=.02,sub=5)
        for k in range(4): tube([(-.2-.75*k,1.5,.45*s),(-.1-.7*k,.95,.9*s),(-.45-.7*k,.55+.1*k,1.15*s),(-.2-.7*k,.25+.15*k,1.35*s)],.08,'me',b,seg=8,r2=.015,sub=6)
    scythe(b,1,'me','ch','bn',1.15,1.35,.1); scythe(b,-1,'me','sk','th',.92,.95,-.15)
    leg('wl',(1.35,1.0),(2.35,-1.75),.27)
def warD():
    """Bleiches Gesicht: augenlose, fast menschliche Maske mit viel zu breitem Grinsen, duerr, lange Glieder, Haende unter den Klingen"""
    b='w'; thorax(b,'pa',.78); G=abdomen(b,'pa',False,.82)
    for i in range(6):
        y=2.35+.25*i; x=-.02+.15*i; w=.55+.1*math.sin(math.pi*(i+1)/7)
        for s in S2: tube([(x-.35,y+.1,.12*s),(x-.05,y+.12,w*.95*s),(x+.4,y-.04,w*.78*s),(x+.6,y-.16,.12*s)],.075,'pa',b,seg=8,r2=.05,sub=6)
    for i in range(9): t=i/8; sph(.12,(-.6+1.1*t,2.35+1.75*t,0),'pa',b,u=10,v=8); spike((-.6+1.1*t,2.35+1.75*t,0),(-1,.5,0),.06,.32,'th',b)
    for i in range(5): torus(.7-.07*abs(i-1.3)*1.1,.06,(-.9-.55*i,2.05-.12*i*i*.25,0),'pa',b,rot=(0,0,90+6*i),seg=26,ring=7)
    # Kopf: lang gezogener kahler Schaedel, glatte Augenmulden, Grinsen von Ohr zu Ohr
    X,Y=1.35,4.45; H=Hull([E(X-1.9,Y+.55,.16,.16,.2),E(X-1.3,Y+.42,.42,.36,.42),E(X-.5,Y+.25,.62,.55,.56),E(X+.15,Y+.08,.6,.75,.55),E(X+.5,Y-.05,.42,.72,.44),E(X+.66,Y-.12,.2,.5,.24)]); H.body('pa',b,sub=6)
    for s in S2:
        sph(.17,(X+.52,Y+.14,.23*s),'sk',b,sc=(.6,.75,1.05),u=14,v=10); fin([(X+.3,Y+.36,.42*s),(X+.62,Y+.33,.2*s),(X+.66,Y+.24,.04*s)],[(X+.3,Y+.24,.45*s),(X+.64,Y+.22,.22*s),(X+.69,Y+.12,.05*s)],.07,'pa',b,nu=8,nv=3)
        tube([(X+.7,Y-.38,.0),(X+.62,Y-.36,.22*s),(X+.35,Y-.24,.45*s),(X-.05,Y-.02,.57*s)],.055,'me',b,seg=8,r2=.02,sub=6); tube([(X+.68,Y-.66,.0),(X+.6,Y-.64,.2*s),(X+.32,Y-.46,.44*s),(X-.05,Y-.04,.57*s)],.055,'me',b,seg=8,r2=.02,sub=6)
        q=lambda t:(np.array(cr([V3((X+.66,Y-.39,.03)),V3((X+.58,Y-.37,.24)),V3((X+.33,Y-.26,.44)),V3((X-.02,Y-.05,.55))],t*3)))
        for i in range(9):
            t=.02+.1*i; p=q(t); hh=.13*(1-.55*t); [box((.05,hh*1.05,.075*(1-.3*t)),(p[0]+.03,p[1]-hh*.5-(hh*1.02 if d else 0),p[2]*s),'th',b,rot=(0,(-62*t)*s,0),bot=(.8,.85) if d==0 else (1,1)) for d in(0,1)]
        for k in range(2): tube([(X-.2-.45*k,Y+.55-.02*k,.45*s),(X-.1-.45*k,Y+.1,.62*s),(X-.25-.4*k,Y-.35,.5*s)],.03,'me',b,seg=6,r2=.01,sub=5)
        scythe(b,s,'pa','pa','th',1.12,.72,.35)
        # kleine Menschenhaende vor der Brust
        W=(1.35,2.75,.35*s); tube([(.45,3.15,.45*s),(.8,2.65,.75*s),W],.09,'pa',b,seg=9,r2=.065,sub=5); sph(.11,W,'pa',b,sc=(1.2,.6,1),u=10,v=8)
        for k in range(5): a=-.55+.28*k; tube([W,(W[0]+.28,W[1]+.08,W[2]+.24*a*s),(W[0]+.5-.12*(k==0),W[1]-.05,W[2]+.34*a*s),(W[0]+.58-.16*(k==0),W[1]-.24,W[2]+.32*a*s)],.034,'pa',b,seg=6,r2=.012,sub=5)
    for i in range(5): glowseam(G,.8+i*.8,3.2,4.4,b,w=.06,n=3,o=-.02)
    leg('wl',(1.6,1.5),(2.65,-1.75),.16)
    ren={'ch':'pa','c2':'pa','pl':'pa','fl':'pa','bn':'th'}
    for o,_,_ in parts:
        if o['bone'] in('wla','wls','wlf'):
            m=o.data.materials
            for i in range(len(m)):
                n=m[i].name
                if n in ren: m[i]=MATS[ren[n]][0]
WAR={'A':warA,'B':warB,'C':warC,'D':warD}
if __name__=='__main__':
    reset(); kit.BEV=.03; kit.AOD=.35; wmats(); k,fn=sys.argv[1:3]; v=sys.argv[3] if len(sys.argv)>3 else 'a'; WAR[k](); I=Matrix.Identity(4); inst={'w':[I]}; inst.update(legs('wl',[(.1,.45,42),(-.75,.6,125)],1.78 if k!='D' else 1.78))
    if v=='k': preview(fn,inst,cam=(10.2,4.2,1.7),tgt=(1.2,3.85,0),lens=62,spp=18,res=(720,440),mood=1)
    else: preview(fn,inst,cam=(13.4,4.6,5.0),tgt=(.5,2.75,0),lens=54,spp=18,res=(720,640),mood=1)
