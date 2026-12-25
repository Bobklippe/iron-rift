"""Skarr: gemeinsame Werkstoffe und Bauteile (Sumpfechsen mit Voodoo-Zeug aus Knochen, Leder und rostigem Eisen)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ktveh import *
import kit,shapes
from ktinf import chain,W_
shapes.PGLOW=(.55,.08,1,1)
def smats():
    kit.GLP=('gl',)
    material('hi','#3b4a22',0,.42,wear='#8c9460',wearAmt=.25,grime=.6,bump=.9,scaly=1,seed=1,cell=8.5,alt='#1a2412',vein='#5d6428',dust='#0b0d05')
    material('h2','#4a3a1c',0,.45,wear='#a08c58',wearAmt=.25,grime=.6,bump=.9,scaly=1,seed=2,cell=10,alt='#241a0e',vein='#73502a',dust='#0c0804')
    material('h3','#43503c',0,.24,wear='#8a9068',wearAmt=.1,grime=.7,bump=1.2,organic=2,seed=3,cell=5,vein='#2a1430',dust='#10100a',alt='#5e4a34')
    material('be','#9a8a58',0,.4,wear='#cfc292',wearAmt=.2,grime=.8,bump=.7,scaly=.8,seed=4,cell=6,alt='#7c6a42',vein='#a89a6a',dust='#2a1c0c')
    material('sc','#23250f',.05,.4,wear='#b0a26c',wearAmt=.75,grime=.6,bump=.8,seed=5,dust='#080803')
    material('bo','#c4b184',0,.5,wear='#f2e8cc',wearAmt=.4,grime=.95,bump=.7,seed=6,dust='#2a1608')
    material('th','#dccba0',0,.25,wear='#fff6da',wearAmt=.25,grime=.85,bump=.2,seed=7,dust='#43210a')
    material('le','#2c180c',0,.6,wear='#7a5634',wearAmt=.5,grime=.6,bump=.8,seed=8,dust='#080402')
    material('ir','#4a423a',.85,.42,wear='#c0b6a6',wearAmt=.75,grime=.85,bump=.6,seed=9,dust='#3a1606')
    material('ro','#7a6238',0,.8,wear='#a48c58',wearAmt=.4,grime=.8,bump=1.2,seed=10,dust='#1c1006')
    material('cl','#3a0f2c',0,.8,wear='#6a2a50',wearAmt=.3,grime=.7,bump=.9,seed=11,dust='#0e0408')
    material('me','#7a1a18',0,.16,wearAmt=0,grime=.55,bump=1.2,organic=2,seed=12,cell=4.5,vein='#22040c',dust='#1a0405',alt='#b8604c')
    material('cb','#080504',0,.55,wearAmt=0,grime=.2,seed=13); material('dk','#0e0b08',.3,.4,wear='#4a4030',wearAmt=.2,grime=.3,seed=14); material('br','#6a4a1c',.7,.4,wear='#d8b060',wearAmt=.6,grime=.7,seed=15)
    material('gl','#2a0838',0,.3,wearAmt=0,grime=0,emis=1); material('eg','#7a4a8a',0,.14,wearAmt=0,grime=.5,bump=.6,organic=1,seed=16,cell=3.2,vein='#2a0820',dust='#1c0612',emis=.3)
def loft(P,Q,mat,bone,seg=14,sub=4,w=None,sm=60):
    """Koerperschlauch mit Radius je Stuetzpunkt: Q = r oder (r hoch, r seitlich)"""
    P=[V3(p) for p in P]; Q=[V3(q if isinstance(q,tuple) else (q,q)) for q in Q]; n=(len(P)-1)*sub; bm=bmesh.new(); rows=[]; z0=V3((0,0,1))
    for i in range(n+1):
        t=i/sub; p=cr(P,min(t,len(P)-1)); d=cr(P,min(t+.05,len(P)-1))-cr(P,max(t-.05,0)); d/=np.linalg.norm(d); a=np.cross(z0,d); a=a/np.linalg.norm(a) if np.linalg.norm(a)>1e-3 else V3((0,1,0)); b=np.cross(d,a); r=np.maximum(cr(Q,min(t,len(Q)-1)),.012)
        rows.append([bm.verts.new(p+a*math.cos(k)*r[0]+b*math.sin(k)*r[1]) for k in (2*math.pi*j/seg for j in range(seg))])
    for A,B_ in zip(rows,rows[1:]):
        for j in range(seg): bm.faces.new((A[j],A[(j+1)%seg],B_[(j+1)%seg],B_[j]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return kit._add(kit._xf(bm,(0,0,0),(0,0,0)),mat,bone,smooth=sm,w=w)
def scutes(P,n,b,l=.3,r=.12,rows=(0,),lean=-.7,wd=.3,up=.0,mat='sc',w=None):
    """Kielplatten entlang einer Rueckenlinie, rows = seitliche Versaetze in Winkeln"""
    P=[V3(p) for p in P]
    for i in range(n):
        t=i/(n-1)*(len(P)-1); p=cr(P,t); d=cr(P,min(t+.05,len(P)-1))-cr(P,max(0,t-.05)); d/=np.linalg.norm(d); up_=np.cross(V3((0,0,1)),d); up_=up_ if up_[1]>0 or abs(d[1])>.7 and up_[0]<0 else -up_; k=.55+.6*math.sin(math.pi*(i+.6)/(n+.2))
        for a in rows:
            for s in ((1,-1) if a else (1,)): q=p+up_*(up+0)*math.cos(a)+V3((0,0,1))*math.sin(a)*wd*s-up_*(1-math.cos(a))*wd*.7; e=up_*math.cos(a)+V3((0,0,1))*math.sin(a)*s; o=spike(tuple(q),tuple(e*1.0+d*(-lean)),r*k*(1 if not a else .8),l*k*(1 if not a else .7),mat,b,bend=tuple(d*l*.25*(-lean)),seg=6)
def wrap(a,b_,r,n,bone,mat='le'):
    """Lederwicklung um einen Schaft"""
    a,b_=V3(a),V3(b_); d=b_-a; L_=np.linalg.norm(d); rz=math.degrees(math.atan2(d[1],d[0]))-90
    for i in range(n): torus(r,r*.32,tuple(a+d*(i+.5)/n),mat,bone,rot=(0,0,rz+8*(-1)**i),seg=12,ring=5)
def skullbit(p,s,b,pitch=0,horns=False): bigskull(p,s,b,'bo',pitch=pitch,horns=horns,jaw=False)
def rune(p,u,v,s,b,k=0,r=.03):
    """Eingeritzte Glut-Rune aus duennen Strichen; u,v = Achsen der Flaeche"""
    p,u,v=V3(p),V3(u),V3(v)
    for Q in (((( -.3,-1),(-.3,1),(.35,.45),(-.3,.05)),((-.3,-.2),(.4,-1))),(((0,-1),(0,1)),((-.5,.35),(0,.9),(.5,.35)),((-.45,-.35),(0,.1),(.45,-.35))),(((-.45,1),(.4,.3),(-.4,-.3),(.45,-1)),))[k%3]:
        for a,c in zip(Q,Q[1:]): tube([tuple(p+u*a[0]*s+v*a[1]*s),tuple(p+u*c[0]*s+v*c[1]*s)],r,'gl',b,seg=5,r2=r*.6,sub=1)
def feather(p,d,l,b,mat='cl'):
    p,d=V3(p),V3(d)/np.linalg.norm(d); n=np.cross(d,V3((0,0,1))); n=n/np.linalg.norm(n) if np.linalg.norm(n)>.1 else V3((0,1,0)); fin([tuple(p+n*.02),tuple(p+d*l*.5+n*l*.14),tuple(p+d*l)],[tuple(p-n*.02),tuple(p+d*l*.5-n*l*.12),tuple(p+d*l*.98)],.03,mat,b,nu=8,nv=2,edge=.4)
