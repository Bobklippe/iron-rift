"""Handwaffen von ARES-7: python art/aresw.py rifle|gat|blade bild.png  |  python art/aresw.py back
Griff der rechten Hand im Ursprung, Waffe zeigt nach +X, Schneide der Klinge nach -Y"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *
from shapes import *
reset(); kit.BEV=.028; kit.AOD=.45
material('ar','#2b2e35',.78,.38,wear='#b3b8c0',wearAmt=.75,grime=.6,panel=1.6,bump=.3,seed=1)
material('gm','#23262b',.85,.36,wear='#8f959d',wearAmt=.55,grime=.55,seed=9)
material('dk','#141519',.6,.5,wear='#6d727a',wearAmt=.55,grime=.5,bump=.25,seed=2)
material('st','#858b94',.95,.24,wear='#e6eaf0',wearAmt=.55,grime=.75,bump=.35,seed=3)
material('rd','#9c1a14',.35,.38,wear='#b4b7bc',wearAmt=.8,grime=.55,paint=1,bump=.3,seed=4)
material('bo','#d9ccae',0,.55,wear='#f2ead6',wearAmt=.3,grime=.95,bump=.8,seed=5)
material('cb','#0d0e10',.1,.65,wearAmt=.1,grime=.4,seed=6)
material('br','#b0813a',.9,.3,wear='#e8c98a',wearAmt=.5,grime=.8,seed=7)
material('gl','#400c06',0,.4,wearAmt=0,grime=0,emis=1)
X90=(0,0,90)
def loft(rows,mat,b,smooth=30):
    """Reihen gleich langer, geschlossener Querschnitte [(x,y,z),...]"""
    bm=bmesh.new(); V=[[bm.verts.new(p) for p in r] for r in rows]; n=len(rows[0])
    for a,c in zip(V,V[1:]):
        for j in range(n): bm.faces.new((a[j],a[(j+1)%n],c[(j+1)%n],c[j]))
    bm.faces.new(V[0]); bm.faces.new(V[-1][::-1]); bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.0005); bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:]); kit._add(kit._xf(bm,(0,0,0),(0,0,0)),mat,b,smooth=smooth)
def xplate(poly,th,z,mat,b,**k):
    """Platte in der X-Y-Ebene (Umriss [(x,y)]), Dicke in z"""
    plate([(x,y) for x,y in poly],th,(0,0,z),mat,b,rot=(0,90,0),**k)
def blade():
    b='blade'
    # Griff fuer zwei Haende, Wicklung, Knauf mit Dornen
    cyl(.1,.1,1.75,(-.55,0,0),'cb',b,rot=X90,seg=12)
    for i in range(11): torus(.108,.03,(-1.3+i*.145,0,0),'cb' if i%5 else 'br',b,rot=X90,seg=14,ring=6)
    lathe([(.09,-.2),(.2,-.1),(.24,.05),(.15,.2),(.1,.26)],(-1.52,0,0),'br',b,rot=X90,seg=16)
    for a in range(4): w=a*math.pi/2+.78; spike((-1.55,.16*math.cos(w),.16*math.sin(w)),(-.7,math.cos(w),math.sin(w)),.07,.32,'st',b)
    spike((-1.65,0,0),(-1,0,0),.12,.5,'st',b)
    # Triebwerksblock mit Auspuffrohren, Kolben und Kabeln
    box((.95,.92,.56),(.72,.04,0),'ar',b,inset=.16,top=(.85,.8),bot=(.8,.8)); 
    for s in(1,-1):
        box((.62,.5,.1),(.74,.04,.3*s),'rd',b,inset=.14); cyl(.17,.17,.1,(.74,.04,.36*s),'gm',b,rot=(90,0,0),seg=18); cyl(.1,.1,.04,(.74,.04,.42*s),'gl',b,rot=(90,0,0),seg=14); torus(.17,.03,(.74,.04,.4*s),'br',b,rot=(90,0,0),seg=20,ring=6)
        cable([(.3,.2,.2*s),(.2,.5,.36*s),(.6,.62,.36*s),(1.1,.5,.26*s)],.05,b); cable([(.3,-.15,.22*s),(.25,-.42,.36*s),(.7,-.52,.34*s),(1.15,-.4,.22*s)],.045,b,'br')
        nozzle((.12,.66,.2*s),.12,.6,b,rot=(0,0,62)); piston((.35,-.5,.17*s),(1.55,-.36,.17*s),.055,b)
    for k in range(4): box((.09,.16,.5),(.46+k*.17,.56,0),'gm',b,inset=.2)
    # Parierstange: gebogene Hoerner
    for s in(1,-1):
        tube([(.42,.3*s,0),(.36,.8*s,0),(.62,1.25*s,0),(1.2,1.5*s,0)],.17,'bo',b,seg=12,r2=.012,sub=7); torus(.2,.045,(.36,.62*s,0),'br',b,rot=(0,0,0),seg=18,ring=6); torus(.17,.035,(.4,.86*s,0),'gm',b,rot=(0,0,-18*s),seg=16,ring=6)
        spike((.3,.45*s,.12),(-.5,.6*s,.6),.06,.3,'st',b); spike((.3,.45*s,-.12),(-.5,.6*s,-.6),.06,.3,'st',b)
    bigskull((1.02,.02,0),.62,b,horns=False,jaw=True)
    # Klinge: Richtbeil-Form, dick, mit Hohlkehle; Schneide unten glueht
    N=26; bk=lambda t:.4+.1*t+.05*math.sin(t*9)*0; 
    def eg(t): return -(.44+.1*math.sin(min(1,t*1.6)*math.pi*.5)+.26*max(0,t-.45)**1.0*1.35) if t<.84 else None
    rows=[];gl=[];x0,x1=1.05,6.35
    for i in range(N+1):
        t=i/N; x=x0+(x1-x0)*t; yb=bk(t); 
        if t<.8: ye=eg(t)
        else: ye=eg(.8)+(yb-.02-eg(.8))*((t-.8)/.2)**1.75   # Beilspitze zieht hoch
        xs=x; h=yb-ye; e=min(.34,h*.42); d=.13*(1-.45*t); 
        rows.append([(xs,yb,d*.75),(xs,yb-h*.16,d),(xs,yb-h*.3,d*.62),(xs,ye+e+.02,d*.66),(xs,ye+e,d),(xs,ye,.006),(xs,ye+e,-d),(xs,ye+e+.02,-d*.66),(xs,yb-h*.3,-d*.62),(xs,yb-h*.16,-d),(xs,yb,-d*.75)])
        gl.append((x,ye,d,e))
    loft(rows,'st',b,smooth=28)
    loft([[(x,y+e*.5,d*.62),(x,y-.045,.012),(x,y-.045,-.012),(x,y+e*.5,-d*.62)] for x,y,d,e in gl[1:-1]],'gl',b)
    # Plasmakanal mit Rippen, Nieten und Zaehnen
    for s in(1,-1):
        for k in range(7): xplate([(1.62+k*.5,.0),(1.98+k*.5,.0),(2.05+k*.5,-.07),(1.98+k*.5,-.14),(1.62+k*.5,-.14),(1.55+k*.5,-.07)],.03,.085*s*(1-.045*k),'gl',b)
        for k in range(8): xplate([(1.42+k*.5,.3),(1.55+k*.5,.3),(1.6+k*.5,-.2),(1.47+k*.5,-.2)],.05,.115*s*(1-.045*k),'gm',b)
        bolts([(1.5+k*.5,.33,.118*s*(1-.045*k)) for k in range(9)],.035,'br',b,axis='z')
    for k in range(9):
        x=1.75+k*.45; h=.34 if k%2==0 else .2; xplate([(x-.18,.36+.02*k/2),(x+.2,.38+.02*k/2),(x-.22,.42+h+.012*k)],.13-.006*k,0,'st',b)
    # Ketten am Knauf-Ende der Parierstange
    for k in range(5): torus(.075,.02,(.3-.03*k,-1.0-.13*k,.0),'gm',b,rot=(90*(k%2),0,90*(k%2)),seg=12,ring=5,sc=(1,1,1))
    sph(.12,(.16,-1.72,0),'bo',b,u=12,v=9)
def rifle():
    """Plasmalanze: langer Lauf zwischen zwei Schienen, Spulen, Totenkopf-Gehaeuse, Bajonett"""
    b='rifle'
    box((1.75,.56,.44),(.55,.14,0),'ar',b,inset=.12); box((1.1,.2,.34),(.45,.5,0),'dk',b,top=(.85,.7)); box((.75,.42,.3),(-.62,.06,0),'dk',b,top=(1,.8),inset=.1); box((.2,.62,.3),(-1.04,.0,0),'cb',b,inset=.1); box((.5,.14,.32),(-.6,.32,0),'rd',b,inset=.1)
    for s in(1,-1):
        box((1.0,.36,.08),(.5,.16,.25*s),'rd',b,inset=.16); bolts([(.1,.28,.3*s),(.9,.28,.3*s),(.1,.04,.3*s),(.9,.04,.3*s)],.03,'br',b,axis='z')
        cable([(-.2,-.05,.2*s),(.3,-.25,.32*s),(1.1,-.22,.3*s),(1.6,.0,.2*s)],.05,b)
    # Zielfernrohr
    cyl(.12,.12,.8,(.4,.76,0),'gm',b,rot=X90,seg=16); lathe([(.12,-.1),(.17,.0),(.17,.18),(.13,.18),(.12,.1)],(.86,.76,0),'dk',b,rot=(0,0,-90),seg=16); cyl(.12,.12,.03,(.98,.76,0),'gl',b,rot=X90,seg=14); [box((.1,.16,.12),(x,.62,0),'gm',b) for x in(.15,.65)]
    # Lauf mit Spulen
    cyl(.1,.1,2.9,(2.7,.16,0),'gl',b,rot=X90,seg=12)
    for k in range(9): torus(.17-.004*k,.052,(1.6+k*.27,.16,0),'br' if k%3 else 'gm',b,rot=X90,seg=16,ring=7)
    for s in(1,-1): box((2.75,.13,.3),(2.65,.16+.3*s,0),'ar',b,inset=.16,top=(.98,.7)); [box((.16,.5,.4),(1.5+k*.82,.16,0),'dk',b,inset=.16) for k in range(3)] if s>0 else None
    for k in range(6): xplate([(1.5+k*.38,.5),(1.72+k*.38,.5),(1.42+k*.38,.72)],.07,0,'st',b)
    lathe([(.16,-.35),(.3,-.28),(.33,-.05),(.26,.06),(.34,.2),(.3,.3),(.17,.26),(.15,.0)],(4.15,.16,0),'gm',b,rot=(0,0,-90),seg=18); torus(.24,.04,(4.38,.16,0),'gl',b,rot=X90,seg=18,ring=6)
    for a in range(3): w=a*2.094+.52; spike((4.2,.16+.3*math.cos(w),.3*math.sin(w)),(1,.35*math.cos(w),.35*math.sin(w)),.07,.5,'st',b)
    # Bajonett
    rows=[]
    for i in range(9): t=i/8; x=2.4+1.95*t; yt=-.3; yb=-.3-.34*(1-t**2.2)-.01; d=.055*(1-.5*t); rows.append([(x,yt,d*.6),(x,(yt+yb)/2,d),(x,yb,.004),(x,(yt+yb)/2,-d),(x,yt,-d*.6)])
    loft(rows,'st',b); box((.35,.32,.24),(2.35,-.28,0),'gm',b,inset=.14)
    # Energiezelle, Griffe
    cyl(.27,.27,.5,(1.02,-.36,0),'gm',b,rot=(90,0,0),seg=20); [torus(.27,.045,(1.02,-.36,z),'br',b,rot=(90,0,0),seg=20,ring=6) for z in(-.2,.2)]; [cyl(.15,.15,.03,(1.02,-.36,z),'gl',b,rot=(90,0,0),seg=14) for z in(-.26,.26)]
    box((.19,.52,.18),(0,-.26,0),'cb',b,rot=(0,0,-16)); tube([(.12,-.1,0),(.4,-.32,0),(.5,-.1,0)],.03,'gm',b,seg=6,sub=4); box((.24,.42,.22),(1.75,-.28,0),'cb',b,rot=(0,0,8),inset=.1)
    bigskull((1.42,.2,0),.36,b,horns=True,jaw=False)
def gat():
    """Rotationskanone: sieben dicke Laeufe, zwei Trommeln, Schulterstuetze, Schutzschild mit Dornen"""
    b='gat'
    box((1.4,.86,.8),(.3,.16,0),'ar',b,inset=.12); box((.8,.3,.62),(.2,.7,0),'rd',b,top=(.8,.7),inset=.1); cyl(.52,.52,.32,(1.12,.16,0),'gm',b,rot=X90,seg=26); torus(.52,.06,(1.0,.16,0),'br',b,rot=X90,seg=28,ring=7)
    for k in range(7): a=k*2*math.pi/7; y,z=.16+.31*math.cos(a),.31*math.sin(a); cyl(.095,.095,2.5,(2.4,y,z),'st',b,rot=X90,seg=11); lathe([(.095,0),(.13,.04),(.13,.24),(.075,.24),(.06,.1)],(3.55,y,z),'dk',b,rot=(0,0,-90),seg=11)
    cyl(.17,.17,2.6,(2.35,.16,0),'gl',b,rot=X90,seg=10)
    for x,m in((1.6,'gm'),(2.35,'gm'),(3.1,'br'),(3.42,'gm')): torus(.4,.075,(x,.16,0),m,b,rot=X90,seg=28,ring=7)
    for s in(1,-1):
        cyl(.44,.44,.42,(.2,-.4,.42*s),'dk',b,rot=(90,0,0),seg=22); torus(.44,.06,(.2,-.4,.62*s),'br',b,rot=(90,0,0),seg=24,ring=6); cyl(.2,.2,.05,(.2,-.4,.65*s),'rd',b,rot=(90,0,0),seg=16); [spike((.2+.3*math.cos(q),-.4+.3*math.sin(q),.62*s),(0,0,s),.05,.2,'st',b) for q in(.5,1.75,3.0,4.3,5.5)]
        pts=[(.25,0,.62),(.5,.3,.66),(.85,.45,.55),(1.05,.3,.42)]
        for k in range(8): q=k/7; i=min(2,int(q*3)); u=q*3-i; p=[pts[i][j]+(pts[i+1][j]-pts[i][j])*u for j in range(3)]; box((.07,.12,.3),(p[0],p[1],p[2]*s),'br',b,rot=(0,0,-40+60*q))
        cable([(-.3,.3,.35*s),(-.5,.75,.4*s),(.2,.95,.36*s),(.95,.62,.3*s)],.06,b)
    # Schild vorn
    xs=[(-.62,.2),(-.5,.75),(.0,.98),(.5,.75),(.62,.2),(.36,-.05),(-.36,-.05)]; plate([(z*.95,y) for z,y in xs],.09,(1.36,.02,0),'ar',b,bow=.12); [spike((1.4,.9-.12*abs(k),k*.27),(.4,1,k*.25),.075,.42,'st',b) for k in(-2,-1,0,1,2)]
    for s in(1,-1): box((1.6,.12,.16),(2.2,.66,.0),'gm',b,inset=.1) if s>0 else spike((3.0,.68,0),(1,.1,0),.08,.55,'st',b)
    box((.5,.5,.4),(-.6,.12,0),'dk',b,inset=.12); nozzle((-.95,.3,.0),.17,.4,b); box((.2,.55,.2),(0,-.34,0),'cb',b,rot=(0,0,-14))
    tube([(.35,.8,0),(.4,1.12,0),(.95,1.12,0),(1.02,.75,0)],.065,'gm',b,seg=8,sub=5); cyl(.085,.085,.5,(.68,1.12,0),'cb',b,rot=X90,seg=10)
    bigskull((1.5,.3,0),.3,b,horns=False,jaw=False)
M={'rifle':rifle,'gat':gat,'blade':blade}
if __name__=='__main__':
    a=sys.argv[1:]
    if a[0]=='back':
        for f in M.values(): f()
        finish('aresw',{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in M}},size=1024,samples=8,groups=list(M),margin=.003)
    else:
        M[a[0]](); preview(a[1],{a[0]:[Matrix.Translation((0,1.9,0))]},cam=(3.4,5.6,12.5) if a[0]=='blade' else (3.2,5.2,9.5),tgt=(2.3 if a[0]=='blade' else 2.0 if a[0]=='rifle' else 1.3,1.8,0),lens=50,spp=14,res=(1000,520))
