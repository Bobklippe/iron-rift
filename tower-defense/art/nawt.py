"""Lager der Vael-Brut: Wachturm (tl) und Beiwerk rund ums Hauptlager (ka Eiernest, kb Rippenbogen, kc Eisgrab)
python nawt.py bild.png tl,ka,kb,kc | art/bake.sh natb nawt "back b" """
from nabau import *; from tmat import skull; import tmat
def tl():
    b='tl_b'; G=3.4; knolle([(2.2,-.9),(2.1,-.2),(1.5,.25),(.9,.4)],(0,0,0),'ic',b,lob=((7,.07,0),(4,.05,1)),seg=44,tw=.1); knolle([(1.5,.0),(1.35,.4),(.8,.95),(.5,1.7),(.46,2.5),(.7,3.1),(.8,G)],(0,0,0),'hf',b,lob=((5,.07,0),(3,.05,1)),seg=32)
    for i in range(6): a=i*1.047+.3; tube([P_(a,.5,1.9),P_(a+.1,1.3,1.55),P_(a+.05,1.95,.7),P_(a-.1,2.35,-.45)],.24,'c2' if i%2 else 'ch',b,seg=10,r2=.05,sub=6); spike(P_(a+.08,1.45,1.45),P_(a,.6,1),.1,.75,'bn',b); spike(P_(a+.5,1.85,-.2),P_(a+.6,.6,1),.22,1.0+.3*(i%3),'ic',b,seg=5)
    for i in range(5): torus(.56-.02*i+.05*abs(i-2),.07,(0,1.35+.42*i,0),'fl',b,seg=22,ring=6)
    for i in range(3): a=i*2.094+.9; sac(P_(a,.72,1.0+.15*i),.36,b,sc=(1,1.25,1),rib=2)
    # Kopf: bleicher Augenkelch mit Stachelrohr, von Knochenfingern gehalten
    b='tl_t'; y=G+.8; lathe([(.75,G-.15),(.86,G+.05),(.7,G+.2)],(0,0,0),'fl',b,seg=20)
    H=Hull([E(-1.5,y+.25,.2,.2,.25),E(-1.0,y+.2,.65,.55,.7),E(-.2,y+.05,.85,.75,.95,.08),E(.55,y,.65,.6,.75),E(1.0,y-.02,.4,.4,.45)]); H.body('hf',b); H.plate(.5,2.9,0,1.9,'c2',b,th=.13,off=.06,nu=10,flare=.2); H.trim(2.9,0,1.9,b,w=.12,th=.12,o=.14,mat='ch'); ridge(H,.6,2.5,5,b,.95,r=.16)
    lathe([(.36,0),(.42,.25),(.26,.6),(.24,1.05),(.36,1.35),(.44,1.45),(.22,1.42)],(.95,y,0),'fl',b,rot=(0,0,-90),seg=18); [torus(.31-.02*k,.05,(1.3+.28*k,y,0),'ch',b,rot=(0,0,90),seg=20,ring=6) for k in range(3)]; sph(.25,(2.32,y,0),'gl',b,u=14,v=10); fangring((2.35,y,0),(1,0,0),.4,7,.6,.08,'bn',b,inn=.35)
    for s in S2:
        for k,(x,h,z,r) in enumerate(((.72,.32,.52,.2),(.35,.5,.68,.16),(.85,-.12,.5,.13),(.1,.18,.92,.14))): sph(r*1.3,(x,y+h,z*s),'dk',b,u=12,v=8); sph(r,(x+r*.4,y+h+.03,(z+r*.4)*s),'gl',b,u=12,v=8)
        tube([(-.4,y-.5,.75*s),(.5,y-.75,1.15*s),(1.5,y-.35,1.05*s),(2.2,y+.05,.6*s)],.17,'bn',b,seg=9,r2=.015,sub=6); tube([(-.9,y+.5,.45*s),(-1.1,y+1.4,.9*s),(-.4,y+2.1,1.15*s)],.16,'bn',b,seg=9,r2=.015,sub=6); sac((-1.0,y-.1,.6*s),.33,b,rib=2)
def ka():
    """Eiernest: Brutbeutel, einer aufgeplatzt"""
    b='ka_b'; knolle([(1.9,-.5),(1.7,.0),(1.1,.3),(.4,.35)],(0,0,0),'fl',b,lob=((7,.1,0),(4,.06,1)),seg=40)
    for i,(a,R,r) in enumerate(((0,.95,.62),(1.1,1.05,.5),(2.2,.95,.66),(3.3,1.05,.52),(4.3,.9,.6),(5.3,1.1,.45),(.6,.1,.78))):
        p=P_(a,R,.55+.25*(i==6)); sac(p,r,b,sc=(1,1.35,1),rib=3); sph(r*.42,(p[0]+r*.72*C_(a),p[1]+.1,p[2]+r*.72*S(a)),'dk',b,sc=(.5,1.1,.8),u=10,v=8)
        for k in range(4): e=a+k*1.5708; tube([(p[0]+r*1.0*C_(e),p[1]-.6*r,p[2]+r*1.0*S(e)),(p[0]+r*1.15*C_(e),p[1]+.3*r,p[2]+r*1.15*S(e)),(p[0]+r*.45*C_(e),p[1]+1.35*r,p[2]+r*.45*S(e))],.07,'c2',b,seg=7,r2=.02,sub=5)
    for i in range(6): a=i*1.05+.4; tube([P_(a,1.5,.05),P_(a+.2,2.1,.2),P_(a+.4,2.6,-.2)],.13,'fl',b,seg=8,r2=.03); spike(P_(a+.5,1.75,-.1),P_(a,.5,1),.16,.8,'ic',b,seg=5)
def kb():
    """Rippenbogen: Gerippe eines Riesen, von der Brut bewachsen"""
    b='kb_b'; q=[(-2.2,.5,0),(-1.1,1.0,0),(0,1.15,0),(1.1,.95,0),(2.2,.35,0)]; tube(q,.26,'bn',b,seg=10,r2=.16,sub=6); Q=[V3(p) for p in q]
    for i in range(7):
        t=.35+.55*i; p=cr(Q,t); h=1.9-.22*abs(i-3); torus(.3,.1,tuple(p),'bn',b,rot=(0,0,90),seg=14,ring=6); spike(tuple(p),(-.2,1,0),.12,.55,'bn',b)
        for s in S2: tube([tuple(p),(p[0]-.1,p[1]+h*.75,.95*s),(p[0]+.1,p[1]+h*1.0,1.75*s),(p[0]+.25,p[1]+h*.35,2.2*s)] if (i+s)%5 else [tuple(p),(p[0]-.1,p[1]+h*.6,.9*s)],.15,'bn',b,seg=8,r2=.03,sub=6)
    for i,(x,z,r) in enumerate(((-1.2,.4,.45),(-.2,-.45,.55),(.8,.35,.42),(1.4,-.3,.32))): sac((x,1.35,z),r,b,rib=3); tube([(x,.9,z),(x+.2,.4,z*2),(x+.3,-.3,z*3)],.1,'fl',b,seg=7,r2=.04)
    knolle([(1.5,-.5),(1.2,.0),(.5,.25)],(0,0,0),'ic',b,lob=((5,.08,0),),seg=30,sc=(1.7,1,1))
def kc():
    """Eisgrab: Splitter um einen eingefrorenen Krieger, von Fangarmen umschlungen"""
    b='kc_b'
    for i in range(11): a=i*2.4; R=.35+.13*i; l=3.4-.24*i; spike(P_(a,R,-.4),P_(a,.28+.03*i,1),.55-.025*i,l,'ic',b,seg=5)
    skull((.75,1.7,.1),.5,b); tube([(.7,1.35,.1),(.75,.8,.05),(.8,.2,.1)],.15,'bn',b,seg=8); [tube([(.75,1.2,.1),(1.0,1.35,(.1+.5*s)),(1.15,1.9,.1+.7*s)],.09,'bn',b,seg=7) for s in S2]
    for i in range(3): a=i*2.1+.5; tube([P_(a,1.9,-.4),P_(a+.4,1.6,.6),P_(a+1.0,1.25,1.3),P_(a+1.7,1.0,1.9),P_(a+2.3,.75,2.5)],.24,'hf',b,seg=10,r2=.04,sub=7); [sph(.09,P_(a+.4+.35*k,1.68-.17*k,.6+.36*k),'gl',b,u=8,v=6) for k in range(5)]
F={'tl':tl,'ka':ka,'kb':kb,'kc':kc}
if __name__=='__main__': run(mats,F,'na',(1,.1,.5,1),extra=['tl','ka','kb','kc'],alias=(('gm','c2'),('st','bn'),('bo','bn'),('cb','dk')),size=1024)
