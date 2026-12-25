"""Lager des Kollektivs: Wachturm (tl) und Beiwerk rund ums Hauptlager (ka Strommast, kb Sarkophag, kc Schaedelhaufen)
python ncwt.py bild.png tl,ka,kb,kc | art/bake.sh nctb ncwt "back b" """
from ncbau import *
def tl():
    b='tl_b'; G=3.7
    for R,y,h in((2.15,-.7,.95),(1.7,.2,.4)): lathe([(R*1.04,0),(R,h*.55),(R*.95,h*.85),(R*.9,h),(R*.4,h)],(0,y,0),'co',b,seg=8,smooth=20); torus(R*.99,.05,(0,y+h*.7,0),'gl' if R>2 else 'gm',b,seg=8,ring=6)
    lathe([(1.05,.5),(1.0,.9),(.7,1.3),(.62,2.4),(.8,3.0),(1.0,3.3),(.92,G-.1)],(0,0,0),'gm',b,seg=8,smooth=20)
    for i in range(4): # Strebepfeiler, dazwischen eingemauerte Leiber und Leuchtschlitze
        a=i*1.5708+.7854; r=(0,-math.degrees(a),0); plate([(.6,0),(1.75,0),(1.6,.7),(1.15,1.5),(1.0,2.7),(1.35,3.5),(.9,3.6),(.55,2.8)],.24,(0,.4,0),'rd',b,rot=r); plate([(1.5,.1),(1.9,.1),(1.72,.8),(1.3,1.55),(1.2,1.4)],.4,(0,.4,0),'gm',b,rot=r)
        spike(P_(a,1.3,3.9),P_(a,.5,1),.1,1.15,'st',b,bend=P_(a,-.2,0)); skull(P_(a,1.72,1.15),.34,b,ry=-math.degrees(a)); cable([P_(a+.2,.8,3.2),P_(a+.28,1.35,2.3),P_(a+.25,1.5,1.1),P_(a+.3,1.75,.4)],.06,b)
        e=a+.7854; leib(P_(e,.82,1.35),.62,b,e) if i%2 else slit(e,.74,1.9,1.0,b,.28); slit(e,1.62,.4,.18,b,.5)
    # Kopf: Totenschaedel mit Zwillingskanone im Maul, Dornenkranz, Strahlauge
    b='tl_t'; y=G+.85; lathe([(.85,G-.1),(1.0,G+.08),(.8,G+.24),(.5,G+.3)],(0,0,0),'gm',b,seg=16); torus(.95,.05,(0,G+.06,0),'gl',b,seg=26,ring=6)
    bigskull((.15,y,0),1.05,b,'bo',pitch=-4,horns=False,jaw=False)
    lathe([(.75,0),(.85,.35),(.7,.8),(.35,1.1)],(-.45,y-.05,0),'rd',b,rot=(0,0,90),seg=12,smooth=25); torus(.78,.09,(-.5,y-.05,0),'gm',b,rot=(0,0,90),seg=24,ring=6)
    for s in S2:
        cyl(.24,.27,.9,(.95,y-.62,.3*s),'gm',b,rot=(0,0,-90),seg=14); cyl(.14,.15,1.3,(1.85,y-.62,.3*s),'st',b,rot=(0,0,-90),seg=12); [torus(.19,.04,(1.45+.32*k,y-.62,.3*s),'gm',b,rot=(0,0,90),seg=14,ring=5) for k in range(3)]; cyl(.21,.18,.24,(2.5,y-.62,.3*s),'gm',b,rot=(0,0,-90),seg=12); cyl(.1,.1,.03,(2.63,y-.62,.3*s),'gl',b,rot=(0,0,-90),seg=10)
        cyl(.34,.38,.28,(-.05,y-.05,.95*s),'gm',b,rot=(90,0,0),seg=14); torus(.25,.05,(-.05,y-.05,1.12*s),'gl',b,rot=(90,0,0),seg=18,ring=5); [cable([(.0,y+.1,.95*s),(-.5-.1*k,y+.55+.2*k,1.0*s),(-1.1,y+.2-.2*k,.45*s)],.06,b) for k in range(3)]
        for k in range(3): a=2.2+.42*k; spike((-.15-.25*k,y+.62-.1*k,(.45+.16*k)*s),(-.5,1,.5*s),.11,1.0-.15*k,'st',b)
    spike((-.1,y+.8,0),(-.45,1,0),.14,1.35,'st',b); torus(.62,.045,(-.35,y+1.0,0),'gl',b,rot=(0,0,22),seg=28,ring=5)
def ka():
    """Strommast: Obelisk mit Kabeln und schwebendem Ring"""
    b='ka_b'; box((1.5,.6,1.5),(0,.1,0),'co',b,inset=.1); box((1.1,.4,1.1),(0,.55,0),'gm',b,inset=.06); box((.8,3.6,.8),(0,2.5,0),'co',b,top=(.55,.55),inset=.05); spike((0,4.2,0),(0,1,0),.22,1.5,'st',b)
    for i in range(4): a=i*1.5708; r=(0,-math.degrees(a),0); box((.06,2.2,.16),P_(a,.37,2.3),'gl',b,rot=r); box((.16,.5,.34),P_(a+.7854,.62,.9),'rd',b,rot=(0,-math.degrees(a+.7854),0),inset=.03); spike(P_(a+.7854,.42,3.9),P_(a+.7854,1,.6),.07,.7,'st',b)
    skull((.5,3.3,0),.42,b); torus(.75,.06,(0,4.6,0),'gm',b,seg=28,ring=6); torus(.66,.035,(0,4.6,0),'gl',b,seg=28,ring=5)
    for k in range(4): a=.5+1.6*k; cable([P_(a,.45,3.8),P_(a+.2,1.2,2.6),P_(a+.3,1.5,.9),P_(a+.4,2.1,-.1)],.07,b)
def kb():
    """offener Sarkophag: halbfertiger Krieger in gluehendem Kern"""
    b='kb_b'; lathe([(1.7,-.4),(1.65,.1),(1.35,.3),(.6,.32)],(0,0,0),'co',b,seg=8,smooth=20); torus(1.5,.05,(0,.24,0),'gl',b,seg=8,ring=5)
    surf(lambda u,v:(-.1-.85*math.sin(v*math.pi)*(1-.25*u*u),.3+3.3*u,(v-.5)*2.0*(1-.35*u**3)),8,12,.2,'rd',b); box((.1,2.3,.8),(-.62,1.8,0),'gl',b,inset=.02); leib((-.1,1.25,0),1.05,b,0)
    for s in S2:
        plate([(0,0),(.95,.15),(1.05,2.2),(.5,3.1),(0,3.0)],.14,(-.05,.3,1.05*s),'gm',b,rot=(0,-32*s,0)); tube([(-.1,1.1,.35*s),(.15,.75,.4*s),(.1,.35,.35*s)],.1,'st',b,seg=7); [cable([(-.7,3.2-.3*k,.5*s),(-1.4,2.6-.4*k,(.9+.2*k)*s),(-1.5,.9,(1.0+.2*k)*s),(-1.3,0,(1.2+.25*k)*s)],.07,b) for k in range(3)]
        spike((-.4,3.4,.55*s),(-.2,1,.35*s),.11,1.1,'st',b)
    bigskull((-.25,3.7,0),.55,b,'bo',pitch=0,horns=False,jaw=False)
def kc():
    """Schaedelhaufen mit Funkmast und Trophaeen"""
    b='kc_b'; n=0
    for y,R,m in((.1,1.3,8),(.52,.85,5),(.95,.35,2)):
        for i in range(m): a=i*math.tau/m+y; skull(P_(a,R*(1+.08*((i*7)%3-1)),y+.06*((i*5)%3)),.56,b,ry=-math.degrees(a)+25*((i*3)%3-1)); n+=1
    knolle([(1.6,-.5),(1.3,.1),(.8,.7),(.3,1.1)],(0,0,0),'dk',b,seg=20); tube([(0,.6,0),(.05,2.4,0),(-.05,4.4,0)],.12,'st',b,seg=8,r2=.05); [tube([(0,2.2+.7*k,-.75+.15*k),(.05,2.35+.7*k,0),(0,2.2+.7*k,.75-.15*k)],.06,'gm',b,seg=7) for k in range(3)]
    for s in S2: skull((.1,1.95,.75*s),.34,b); cable([(0,2.2,.75*s),(.3,1.3,1.1*s),(.4,.2,1.5*s)],.05,b); sph(.09,(0,2.95,.6*s),'gl',b,u=10,v=7)
    sph(.16,(-.05,4.45,0),'gl',b,u=12,v=9); surf(lambda u,v:(.06+.12*math.sin(u*5+v*3),3.9-1.5*u-.25*abs(math.sin(v*9))*u,.08+.95*v*(1-.15*u)),8,8,.04,'rd',b)
F={'tl':tl,'ka':ka,'kb':kb,'kc':kc}
if __name__=='__main__': run(mats,F,'nc',(.62,.12,1,1),extra=['tl','ka','kb','kc'],size=1024)
