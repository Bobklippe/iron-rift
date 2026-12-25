"""Bauwerke der Skarr: Totems, Opferkessel und Palisaden aus Sumpfholz, Stein und den Knochen besiegter Drachen"""
from bau import *; from skveh import *; from bau import P_,knolle,fangring,reif,run,TA,TB
S=math.sin; C_=math.cos
def mats():
    smats(); material('wo','#3b2613',0,.62,wear='#94703f',wearAmt=.55,grime=.75,bump=1.1,seed=21,dust='#0e0703'); material('sn','#4b4a3c',0,.75,wear='#8e8a70',wearAmt=.5,grime=.85,bump=1.3,seed=22,dust='#0c0d06'); material('gb','#1c2408',0,.2,wearAmt=0,grime=.2,bump=.9,organic=1,seed=23,cell=3,vein='#5a7a10',dust='#0a0d02',emis=.25)
def stamm(p,q,r,b,r2=None,tip=0,seil=0):
    """Baumstamm mit Astansatz, wahlweise angespitzt und mit Seil umwickelt"""
    p,q=V3(p),V3(q); d=q-p; L=np.linalg.norm(d); d/=L; r2=r2 or r*.85; k=V3((.03*S(p[0]*9+q[2]),0,.03*C_(p[2]*7))); loft([tuple(p),tuple(p+d*L*.35+k),tuple(p+d*L*.7-k),tuple(q)],[r*1.08,r,r*.93,r2],'wo',b,seg=11,sub=3)
    if tip: spike(tuple(q-d*.02),tuple(d),r2*.98,r2*3.2,'th' if tip==2 else 'wo',b,seg=9)
    for i in range(seil): t=(i+1)/(seil+1); [reif(p+d*(L*t+r*.34*j),d,r*1.08,r*.17,'ro',b,seg=14,rg=5) for j in(-1,0,1)]
def drache(P,sc,b,m='be',horn=1,sq=(1,1,1)):
    """Drachenkopf (Kopf und Kiefer) als Bauteil, Blick +X"""
    k0=len(parts); kopf('A',P,sc,m,horn,sq)
    for o,_,_ in parts[k0:]: o['bone']=b
def flamme(p,s,b):
    x,y,z=p
    for i in range(5): a=i*1.2566; fin([(x+.32*s*C_(a),y,z+.32*s*S(a)),(x+.36*s*C_(a+.4),y+.5*s,z+.36*s*S(a+.4)),(x+.05*s*C_(a),y+(1.15+.2*(i%2))*s,z+.05*s*S(a))],[(x+.32*s*C_(a+1.1),y,z+.32*s*S(a+1.1)),(x+.3*s*C_(a+1.2),y+.45*s,z+.3*s*S(a+1.2)),(x+.03*s,y+1.1*s,z)],.09*s,'gl',b,nu=7,nv=2,edge=.5)
def schale(p,s,b,fuss=1):
    """Feuerschale"""
    x,y,z=p; lathe([(.12*s,-.35*s),(.45*s,-.12*s),(.56*s,.1*s),(.5*s,.12*s),(.35*s,-.02*s)],p,'ir',b,seg=16); [spike((x+.52*s*C_(a),y+.08*s,z+.52*s*S(a)),(C_(a),1,S(a)),.05*s,.32*s,'th',b,seg=6) for a in[k*1.047 for k in range(6)]]; flamme((x,y+.02*s,z),.75*s,b)
def fahne(p,h,w,b,s=1,mat='cl'):
    """zerrissenes Banner an einer Querstange (haengt in der z-Ebene)"""
    x,y,z=p; stamm((x,y,z-w*.62*s),(x,y,z+w*.62*s),.06,b); f=lambda u,v:(x+.12*S(u*5+v*3),y-h*u*(1-.22*abs(S(v*9))*u),z+(v-.5)*w*(1-.15*u)); surf(f,9,9,.035,mat,b,smooth=50); rune((x+.17,y-h*.42,z),(0,0,1),(0,1,0),w*.24,b,k=int(abs(z)*3)%3,r=.035)
def kette(P,n,b,s=.13):
    """Schnur mit Schaedelchen und Zaehnen"""
    tube(P,.03,'ro',b,seg=5,sub=5); Q=[V3(p) for p in P]
    for i in range(n): p=cr(Q,(i+.5)/n*(len(Q)-1)); (sph(s*.75,tuple(p-V3((0,s*.8,0))),'bo',b,sc=(.9,1.1,.8),u=9,v=7) if i%2 else spike(tuple(p),(.1,-1,0),s*.35,s*2,'th',b,seg=6))
def steinring(b,R,y,n,h=.7,w=.75,sd=0):
    for i in range(n): a=i*6.2832/n+sd; k=1+.18*S(i*3.7+sd); box((.75,h*k,w*6.2832*R/n/ .82),P_(a,R,y),'sn',b,rot=(4*S(i*2.1),-math.degrees(a),5*C_(i*1.7)),top=(.78,.86),inset=.05)
def pl():
    b='pl'; knolle([(2.4,-.95),(2.4,-.4),(2.05,.1),(1.7,.38),(1.2,.46)],(0,0,0),'sn',b,lob=((7,.05,0),(4,.04,1),(13,.02,2)),sm=40); steinring(b,1.95,.02,9,.75)
    lathe([(1.55,.35),(1.5,.55),(1.2,.6)],(0,0,0),'wo',b,seg=12); [box((.05,.06,2.5-abs(i)*.42),(i*.36,.6,0),'wo',b) for i in range(-3,4)]
    for i in range(4):
        a=i*1.5708+.785; stamm(P_(a,1.95,-.6),P_(a,2.2,1.0),.13,b,tip=1,seil=1)
        if i in(0,3): skullbit(P_(a,2.18,1.35),.2,b)
    kette([P_(.785,2.15,.95),P_(0,2.3,.55),P_(-.785,2.15,.95)],7,b)
def l2():
    b='l2'
    for i in range(3): a=i*2.094+1.05; stamm(P_(a,1.8,.3),P_(a,2.0,1.35),.09,b); schale(P_(a,2.02,1.55),.5,b)
def l3():
    b='l3'
    for i in range(6): a=i*1.047+.4; tube([P_(a,1.9,-.2),P_(a,2.65,.7),P_(a,2.6,1.7),P_(a,1.95,2.4)],.15,'th',b,seg=9,r2=.02,sub=5); reif(P_(a,2.45,.42),(C_(a)*.6,1),.17,.045,'br',b,seg=14)
def bock(b,h,r=1.0,n=4,seil=1):
    """Dreibein/Vierbein aus gekreuzten Staemmen"""
    for i in range(n): a=i*6.2832/n+.785; stamm(P_(a,r*1.25,.5),P_(a+.12,r*.45,h),.17,b,seil=seil); stamm(P_(a,r*1.05,1.0),P_(a+6.2832/n,r*1.05,1.05),.07,b)
def gat():
    b='gat_b'; G=2.4; bock(b,G,1.0); stamm((0,.5,0),(0,G-.1,0),.34,b,seil=2); skullbit((.52,1.45,0),.42,b); [feather((-.1,1.6,.35*s),(-.3,-.8,1*s),.8,b) for s in S2]
    b='gat_t'; y=G+.62; lathe([(.7,G-.12),(.78,G+.02),(.66,G+.12)],(0,0,0),'ir',b,seg=14); 
    for s in S2: # Rippenbogen als Lafette
        tube([(-.9,G+.15,.3*s),(-.4,G+.35,.62*s),(.4,y,.72*s),(1.1,y+.15,.5*s)],.12,'bo',b,seg=9,r2=.07); fin([(-1.0,y-.2,.45*s),(-.3,y+.55,.68*s),(.75,y+.4,.62*s)],[(-1.0,y-.55,.5*s),(-.2,y-.35,.78*s),(.75,y-.2,.66*s)],.12,'sc',b,nu=9,nv=4); [spike((-.7+.4*k,y+.38-.02*k,.66*s),(-.4,.9,.6*s),.1,.62,'th',b,seg=7) for k in range(4)]; [tube([(.5+.12*k,y+.25,.64*s),(.52+.12*k,y-.1,.72*s)],.025,'ro',b,seg=5) for k in range(3)]
    skullbit((-.35,y+.75,0),.55,b,pitch=6,horns=True); cyl(.44,.44,.95,(-.6,y-.05,0),'wo',b,rot=(0,0,90),seg=14); [reif((-.95+.35*k,y-.05,0),(1,0),.46,.05,'ir',b,seg=20) for k in range(3)]; stamm((-1.1,y-.1,0),(-1.7,y+.1,0),.07,b); [feather((-1.65,y+.1,0),(-.8,.5,.7*s),.75,b) for s in S2]
    b='gat_s'; lathe([(.4,0),(.46,.1),(.46,.5),(.36,.6)],(.55,y,0),'ir',b,rot=(0,0,-90),seg=18); ring(6,lambda a,c,s,d:(tube([(.9,y+.27*c,.27*s),(2.1,y+.27*c,.27*s)],.1,'wo',b,seg=9,sub=1),reif((1.25,y+.27*c,.27*s),(1,0),.105,.025,'ro',b,seg=10,rg=5),reif((2.05,y+.27*c,.27*s),(1,0),.11,.035,'ir',b,seg=12,rg=5),spike((2.05,y+.27*c,.27*s),(1,0,0),.07,.62,'th',b,seg=7))); reif((1.55,y,0),(1,0),.4,.06,'br',b,seg=22)
def roc():
    b='roc_b'; K=1.8; bock(b,K,1.15,5,1); knolle([(.75,.5),(.85,1.0),(.8,1.5),(.9,K)],(0,0,0),'sn',b,lob=((5,.05,0),)); [rune(P_(a,.9,1.15),(-S(a),0,C_(a)),(0,1,0),.24,b,k=i,r=.035) for i,a in enumerate((0,1.57,-1.57))]
    b='roc_t'; y=K+.9; lathe([(.85,K-.1),(.95,K+.08),(.7,K+.2)],(0,0,0),'br',b,seg=16); loft([(-1.2,y-.35,0),(-.6,y,0),(0,y+.1,0),(.55,y+.15,0)],[(.3,.3),(.55,.55),(.58,.6),(.45,.5)],'be',b,seg=16); drache((.55,y+.35,0),1.15,b,'be',1); sph(.34,(1.35,y+.2,0),'gl',b,sc=(1.3,.6,.9))
    scutes([(-1.2,y-.05,0),(-.5,y+.5,0),(.2,y+.68,0)],5,b,l=.55,r=.16)
    for s in S2:
        for k in range(2): A=V3((-.75+.05*k,y+.55+.42*k,(.72+.05*k)*s)); d=V3((.86,.5,0)); d/=np.linalg.norm(d); stamm(tuple(A-d*.5),tuple(A+d*1.0),.19,b,seil=2); reif(A+d*1.0,d,.21,.06,'br',b,seg=16); sph(.15,tuple(A+d*.98),'gl',b,u=12,v=9); spike(tuple(A-d*.5),tuple(-d+V3((0,.3,0))),.12,.5,'th',b)
        tube([(-.9,y-.4,.35*s),(-.8,y+.3,.85*s),(-.4,y+1.1,.8*s)],.1,'bo',b,seg=8,r2=.05)
def las():
    b='las_b'; G=2.7; stamm((0,.45,0),(0,G-.1,0),.42,b,seil=2); [skullbit(P_(a,.42,.95+.55*i),.3,b) if a==0 else tube([P_(a,.35,1.0+.4*i),P_(a,1.0,1.5+.4*i),P_(a,1.05,2.2+.3*i)],.1,'th',b,seg=8,r2=.015) for i in range(3) for a in((0,) if i<2 else (1.9,-1.9,3.14))]; [tube([P_(a,1.35,.5),P_(a,.9,1.1),P_(a,.4,1.5)],.14,'wo',b,seg=8,r2=.08) for a in(.8,2.35,-.8,-2.35)]; kette([P_(1.5,.55,2.3),P_(0,.95,1.9),P_(-1.5,.55,2.3)],7,b)
    b='las_t'; y=G+.65; lathe([(.55,G-.1),(.6,G+.05),(.4,G+.18)],(0,0,0),'br',b,seg=14); bigskull((.1,y,0),.95,b,'bo',horns=False,jaw=True)
    for s in S2:
        tube([(-.2,y+.55,.5*s),(-.25,y+1.2,1.15*s),(.15,y+1.9,1.25*s),(.75,y+2.1,.75*s)],.2,'th',b,seg=11,r2=.02,sub=6); [reif((-.24+.02*k,y+.85+.3*k,(.85+.18*k)*s),(0,1,.5*s),.21-.03*k,.045,'br',b,seg=14) for k in range(3)]; tube([(-.3,y,.6*s),(-.7,y+.3,1.2*s),(-.6,y+.9,1.65*s)],.13,'th',b,seg=9,r2=.02); [feather((-.45,y+.5,.35*s),(-.7,.5+.35*k,(.9-.3*k)*s),1.1,b,mat=('cl','le')[k%2]) for k in range(3)]
    sph(.32,(.62,y+2.0,0),'gl',b,u=20,v=14); reif((.62,y+2.0,0),(1,.1),.48,.06,'br',b,seg=26); [spike((.62,y+2.0+.5*C_(a),.5*S(a)),(0,C_(a),S(a)),.05,.3,'th',b,seg=6) for a in[k*.785 for k in range(8)]]; [rune((.3,y+1.05,.0),(0,0,1),(0,1,0),.2,b,k=1)]
def cry():
    b='cry_b'; [stamm(P_(a,1.5,.5),P_(a+.5,.55,2.9),.14,b,seil=1) for a in(.5,2.6,4.7)]; lathe([(.35,.95),(1.0,1.1),(1.32,1.6),(1.28,2.1),(1.12,2.25),(1.2,2.4),(1.05,2.42),(.95,2.2)],(0,0,0),'ir',b,seg=26); cyl(1.0,1.0,.1,(0,2.24,0),'gb',b,seg=26); [sph(.16+.1*(i%3),P_(i*1.7,.25+.13*i,2.28),'gl',b,sc=(1,.7,1),u=12,v=8) for i in range(6)]; [rune(P_(a,1.36,1.65),(-S(a),0,C_(a)),(0,1,0),.27,b,k=i,r=.04) for i,a in enumerate((0,1.257,2.513,3.77,5.027))]
    ring(8,lambda a,c,s,d:spike((1.2*c,2.35,1.2*s),(c,.9,s),.09,.45,'th',b,seg=7)); [schale(P_(a,1.35,.78),.35,b) for a in(1.55,3.65,5.75)]; [tube([P_(a,1.1,2.4),P_(a,1.55,2.1),P_(a,1.5,1.2)],.07,'gl',b,seg=6,r2=.03) for a in(.9,3.4)]
    b='cry_s'; [skullbit(P_(a,.95,3.35+.12*(i%2)),.27,b) for i,a in enumerate([k*1.2566 for k in range(5)])]; torus(.95,.05,(0,3.2,0),'ro',b,seg=30); [spike(P_(a+.6,.95,3.2),(0,-1,0),.05,.35,'th',b,seg=6) for a in[k*1.2566 for k in range(5)]]; flamme((0,2.75,0),.8,b)
def art():
    b='art_b'; K=1.7; bock(b,K,1.3,6,1); lathe([(1.2,.5),(1.15,1.0),(1.3,1.5),(1.3,K)],(0,0,0),'sn',b,seg=12); [skullbit(P_(a,1.25,1.1),.34,b) if a==0 else rune(P_(a,1.24,1.1),(-S(a),0,C_(a)),(0,1,0),.25,b,k=1,r=.035) for a in(0,1.57,3.14,4.71)]
    b='art_t'; y=K+.8; lathe([(1.15,K-.1),(1.2,K+.1),(.9,K+.25)],(0,0,0),'br',b,seg=18); d=V3((.85,.53,0)); d/=np.linalg.norm(d); A=V3((-.6,y,0)); loft([tuple(A-d*.9),tuple(A-d*.4),tuple(A+d*.9),tuple(A+d*2.4),tuple(A+d*3.9),tuple(A+d*4.2)],[.42,.72,.68,.52,.46,.55],'wo',b,seg=18); [reif(A+d*t,d,r,.09,m,b,seg=24) for t,r,m in((-.4,.74,'ir'),(.35,.74,'ro'),(.5,.74,'ro'),(1.1,.68,'ir'),(1.9,.6,'ro'),(2.05,.59,'ro'),(2.7,.53,'ir'),(3.5,.5,'ro'))]
    rz_=math.degrees(math.atan2(d[1],d[0])); fangring(A+d*4.15,d,.52,10,.6,.1,'th',b,inn=-.25); reif(A+d*4.2,d,.53,.12,'br',b,seg=24); sph(.42,tuple(A+d*4.0),'gl',b,u=16,v=11); bigskull(tuple(A+d*3.0+V3((-.38,.62,0))),.6,b,'bo',pitch=rz_,horns=True,jaw=False)
    for s in S2:
        tube([(-1.0,K+.15,.95*s),(-.2,y+.7,.95*s),(.9,y+1.0,.85*s),(1.6,y+1.25,.6*s)],.2,'bo',b,seg=11,r2=.1); lathe([(.9,-.1),(.95,.0),(.9,.1)],(-.1,y-.05,1.0*s),'wo',b,rot=(90,0,0),seg=20); torus(.92,.09,(-.1,y-.05,1.0*s),'ir',b,rot=(90,0,0),seg=26); sph(.2,(-.1,y-.05,1.15*s),'br',b); [spike((-.1+.95*C_(a),y-.05+.95*S(a),1.0*s),(C_(a),S(a),.2*s),.07,.35,'th',b,seg=6) for a in[k*.785 for k in range(8)]]
        [skullbit((-1.55+.05*k,K+.35+.3*k,(.35-.12*k)*s),.24,b) for k in range(2)]
    scutes([tuple(A-d*.7+V3((-.35,.55,0))),tuple(A+d*.6+V3((-.35,.58,0))),tuple(A+d*2.0+V3((-.28,.46,0)))],7,b,l=.55,r=.13)
def dach(b,x0,x1,y0,h,w,n=7,mat='le'):
    """Rippendach aus Drachenknochen, mit Haut bespannt (First entlang x)"""
    for i in range(n): x=x0+(x1-x0)*i/(n-1); [tube([(x,y0-.5,w*s),(x,y0+h*.45,w*1.08*s),(x-.05,y0+h*.9,w*.5*s),(x-.1,y0+h*1.12,-.12*s)],.12,'bo',b,seg=8,r2=.06,sub=5) for s in S2]; spike((x-.08,y0+h*1.05,0),(-.3,1,0),.12,.65,'th',b)
    for s in S2: f=lambda u,v:(x0+(x1-x0)*u+.06*S(v*11),y0-.2+h*1.15*S(v*1.45)-.1*abs(S(u*(n-1)*math.pi)),w*s*(1.05*C_(v*1.45)+.02)-.0); surf(f,(n-1)*4,8,.06,mat,b,smooth=60)
def bar():
    b='bar_b'; knolle([(2.65,-.9),(2.65,-.2),(2.3,.2),(1.8,.35)],(0,0,0),'sn',b,lob=((6,.04,0),(9,.03,1)),sm=40); steinring(b,2.3,-.05,10,.6); dach(b,-1.7,1.1,.7,1.75,1.45,6); box((.25,1.9,2.4),(-1.75,1.1,0),'wo',b)
    bigskull((1.35,1.75,0),1.05,b,'bo',horns=True,jaw=False); [stamm((1.3,.2,1.0*s),(1.45,2.0,1.15*s),.2,b,tip=2,seil=2) for s in S2]; box((.1,1.35,1.3),(1.12,.9,0),'gl',b); [spike((1.35,1.35,z),(.15,-1,0),.08,.4,'th',b) for z in(-.45,-.15,.15,.45)]; [schale((2.0,.75,1.25*s),.5,b) for s in S2]; [stamm((2.0,.1,1.25*s),(2.0,.6,1.25*s),.09,b) for s in S2]; fahne((-1.95,3.2,0),1.6,1.1,b); stamm((-2.0,.2,0),(-2.0,3.9,0),.1,b,tip=2)
def wal():
    b='wal_b'
    for k in range(-7,8):
        z=k*.54; x=-.055*k*k*.23+.35; h=2.35+.4*S(k*2.3); r=.23+.03*C_(k*1.9); stamm((x-.1,-.9,z),(x+.12+.06*S(k),h,z+.03*S(k*3)),r,b,tip=1); 
        if k%2==0: stamm((x+.15,.35,z+.2),(x+1.15,1.35+.15*(k%4),z+.05),.12,b,tip=2,seil=1)
    for y in(.75,1.75): [tube([(-.055*q*q*.23+.35+.27,y,q*.54) for q in(-7,-4,-1,2,5,7)],.075,m,b,seg=7,sub=5) for m in('ro',)]; tube([(-.055*q*q*.23+.35-.27,y,q*.54) for q in(-7,-4,-1,2,5,7)],.12,'wo',b,seg=8,sub=4)
    for k in(-5,-1,3,6): skullbit((.72-.055*k*k*.23,1.75+.1*(k%2),k*.54),.36,b,horns=k==-1)
    knolle([(.9,-1),(.8,-.3),(.4,.05)],(.1,0,0),'sn',b,lob=((9,.08,0),),sc=(1,1,4.4),seg=44,sm=40); kette([(.75,2.2,-2.6),(.95,1.75,-1.5),(.8,2.2,-.6)],7,b); kette([(.8,2.2,.6),(.95,1.75,1.6),(.6,2.2,2.6)],7,b)
def gen():
    b='gen_b'; knolle([(2.5,-.9),(2.4,-.2),(2.0,.3),(1.5,.5)],(0,0,0),'sn',b,lob=((6,.04,0),(9,.03,1)),sm=40); steinring(b,2.05,.0,9,.8)
    for i in range(3): r=.95-.12*i; lathe([(r,0),(r*1.08,.12),(r,.75),(r*.9,.85)],(0,.5+.85*i,0),'sn' if i%2==0 else 'wo',b,seg=9); [rune(P_(a,r*1.03,.93+.85*i),(-S(a),0,C_(a)),(0,1,0),.25,b,k=i,r=.04) for a in(0,2.094,4.189)]
    bigskull((.25,3.35,0),.7,b,'bo',horns=True,jaw=True)
    for i in range(4): a=i*1.5708+.785; tube([P_(a,1.9,-.2),P_(a,2.5,1.4),P_(a,2.2,3.0),P_(a,1.5,4.1)],.24,'th',b,seg=11,r2=.03,sub=6); [reif(P_(a,2.38-.02*k,.95+.55*k),(C_(a)*(.4-.3*k),1),.26-.03*k,.06,'br',b,seg=16) for k in range(3)]; schale(P_(a+.785,2.0,.95),.5,b); stamm(P_(a+.785,2.0,.2),P_(a+.785,2.0,.75),.1,b)
    b='gen_s'
    for i in range(5): a=i*1.2566; box((.24,.95,.55),P_(a,1.25,4.0+.15*(i%2)),'sn',b,rot=(8*S(i*3),-math.degrees(a),6),top=(.8,.8),inset=.08); rune(P_(a,1.41,4.0+.15*(i%2)),(-S(a),0,C_(a)),(0,1,0),.25,b,k=i,r=.045)
    sph(.4,(0,4.35,0),'gl',b,u=18,v=12); torus(.75,.05,(0,4.35,0),'br',b,rot=(20,0,0),seg=30)
def rep():
    b='rep_b'; knolle([(2.4,-.9),(2.3,-.2),(1.8,.3),(1.2,.45)],(0,0,0),'sn',b,lob=((5,.05,0),(8,.03,1)),sm=40)
    loft([(0,.2,0),(.15,1.0,.1),(-.1,1.9,-.05),(.1,2.8,0),(0,3.3,0)],[.55,.4,.34,.3,.22],'wo',b,seg=13); [tube([P_(a,1.7,-.2),P_(a+.2,1.0,.35),P_(a+.3,.35,.8)],.17,'wo',b,seg=8,r2=.12) for a in[k*1.047 for k in range(6)]]
    for i in range(5): a=i*1.2566+.3; h=2.2+.25*i; P=[P_(a,.2,h),P_(a+.1,.95,h+.75),P_(a+.05,1.6,h+.7),P_(a,1.95,h+.95)]; tube(P,.13,'wo',b,seg=8,r2=.03,sub=5); q=V3(P[2]); tube([tuple(q),tuple(q-V3((0,.5,0)))],.02,'ro',b,seg=5); c=q-V3((0,.8,0)); sph(.2,tuple(c),'gl',b,sc=(1,1.2,1),u=12,v=9); [tube([tuple(c+V3((0,.3,0))),tuple(c+V3((.26*C_(t),0,.26*S(t)))),tuple(c-V3((0,.32,0)))],.03,'bo',b,seg=5) for t in[k*1.2566 for k in range(5)]]; feather(P[3],P_(a,1,-.4),.6,b)
    lathe([(.3,.4),(.75,.55),(.85,.85),(.7,.87),(.6,.7)],(1.35,0,.0),'ir',b,seg=18); cyl(.66,.66,.06,(1.35,.8,0),'gb',b,seg=18); sph(.18,(1.4,.84,.15),'gl',b,sc=(1,.6,1)); skullbit((0,3.75,0),.4,b,horns=True); [skullbit(P_(a,1.75,.45),.24,b) for a in(1.4,-1.4,2.6)]
    b='rep_s'; [feather(P_(a,.6,3.3),P_(a,1,.35),.75,b,mat=('cl','le')[i%2]) for i,a in enumerate([k*.785 for k in range(8)])]; torus(.58,.07,(0,3.3,0),'br',b,seg=24)
def cmp():
    b='cmp_b'; knolle([(3.5,-1),(3.5,-.3),(3.1,.15),(2.5,.3)],(0,0,0),'sn',b,lob=((7,.03,0),(11,.02,1)),seg=56,sm=40); steinring(b,3.15,-.05,14,.7); dach(b,-2.6,1.6,1.0,2.6,2.1,8,'hi'); [box((.12,1.8,4.0),(x,1.1,0),'wo',b) for x in(-2.65,1.5)]
    drache((1.8,3.0,0),1.75,b,'bo',1); [stamm((1.9,.1,1.35*s),(2.1,2.7,1.55*s),.27,b,tip=2,seil=3) for s in S2]; box((.1,1.75,1.7),(1.63,1.05,0),'gl',b); [spike((1.95,2.0,z),(.1,-1,0),.11,.55,'th',b) for z in(-.75,-.45,-.15,.15,.45,.75)]
    [(stamm((2.75,.0,1.7*s),(2.75,.95,1.7*s),.12,b),schale((2.75,1.2,1.7*s),.7,b)) for s in S2]; [(stamm((x,.1,2.6*s),(x,4.2,2.75*s),.12,b,tip=2),fahne((x+.14,3.9,2.75*s),1.9,.95,b,mat='cl' if x<0 else 'le')) for s in S2 for x in(-1.6,.7)]
    kette([(2.1,2.6,-1.5),(2.5,2.0,0),(2.1,2.6,1.5)],9,b,.17); [skullbit((2.35,.55,z),.34,b) for z in(-1.0,1.0)]
def rec():
    b='rec_b'; knolle([(2.9,-1),(2.9,-.3),(2.5,.2),(2.0,.3)],(0,0,0),'sn',b,lob=((7,.03,0),(10,.02,1)),sm=40); lathe([(2.0,.2),(2.05,.9),(1.75,1.0),(1.6,.6),(.6,.5)],(0,0,0),'sn',b,seg=14); steinring(b,2.45,.0,11,.7); [rune(P_(a,2.08,.62),(-S(a),0,C_(a)),(0,1,0),.22,b,k=i) for i,a in enumerate([k*.8976 for k in range(7)])]
    [stamm(P_(a,2.4,-.2),P_(a+.3,.35,4.0),.18,b,seil=2) for a in(.6,2.7,4.8)]; drache((-2.5,1.2,0),1.0,b,'bo',1) if 0 else None; bigskull((2.5,.95,0),.8,b,'bo',horns=True,jaw=True)
    for i in range(16): a=i*2.4; r=.35+.075*i; tube([P_(a,r,.65),P_(a+.4,r+.35,.8)],.07,'bo',b,seg=6,sub=1) if i%2 else box((.35,.2,.28),P_(a,r,.7),'ir',b,rot=(20*S(i),i*40,15))
    b='rec_s'; stamm((0,.4,0),(0,3.7,0),.2,b,seil=1); 
    for s in S2: lathe([(.78,-.22),(.85,-.12),(.85,.12),(.78,.22),(.2,.24)],(0,1.35,1.05*s),'sn',b,rot=(90,0,0),seg=20); cyl(.2,.2,.62,(0,1.35,1.05*s),'br',b,rot=(90,0,0),seg=12); [spike((.84*C_(a),1.35+.84*S(a),1.05*s),(C_(a),S(a),0),.12,.24,'th',b,seg=6) for a in[k*.628 for k in range(10)]]; stamm((0,1.35,0),(0,1.35,1.6*s),.1,b)
    stamm((-1.6,2.5,0),(1.6,2.5,0),.11,b,seil=2); [skullbit((1.65*s,2.5,0),.26,b) for s in S2]
def dri():
    b='dri_b'; knolle([(2.9,-1),(2.8,-.4),(2.2,.0),(1.2,.1)],(0,0,0),'sn',b,lob=((7,.04,0),),sm=40); [stamm(P_(a,2.6,-.7),P_(a,.55,5.0),.2,b,seil=3) for a in[k*1.5708+.785 for k in range(4)]]; [stamm(P_(a,1.85-.62*j,1.1+1.45*j),P_(a+1.5708,1.85-.62*j,1.1+1.45*j),.09,b) for j in range(3) for a in[k*1.5708+.785 for k in range(4)]]; bigskull((.15,5.35,0),.85,b,'bo',horns=True,jaw=True); [schale(P_(a,2.55,.45),.5,b) for a in(0,3.14)]; fahne((.95,3.7,0),1.5,.95,b)
    b='dri_s'; stamm((0,4.6,0),(0,1.4,0),.2,b,seil=2); loft([(0,1.6,0),(0,.8,0),(0,-.5,0)],[.55,.4,.05],'th',b,seg=14); tube([P_(t*.9,.55-.036*t,1.6-.16*t) for t in range(13)],.1,'ir',b,seg=7,r2=.04); torus(.6,.1,(0,1.65,0),'br',b,seg=22); torus(.42,.07,(0,2.2,0),'gl',b,seg=20)
def op():
    b='op_b'; knolle([(5.4,-1.3),(5.3,-.4),(4.8,.1),(3.6,.3),(2.6,.35)],(0,0,0),'sn',b,lob=((8,.03,0),(13,.015,1)),seg=64,sm=40); steinring(b,4.7,-.05,18,.8)
    for i in range(18):
        if i%6==0: continue
        a=i*.349; stamm(P_(a,4.3,-.4),P_(a,4.55,2.1+.35*S(i*2.7)),.24,b,tip=1,seil=1)
    for i in range(3): a=i*2.094; [stamm(P_(a+w,4.35,-.2),P_(a+w,4.4,2.9),.27,b,tip=2,seil=2) for w in(-.21,.21)]; stamm(P_(a-.24,4.4,2.6),P_(a+.24,4.4,2.6),.16,b); skullbit(P_(a,4.55,2.85),.42,b,horns=True); schale(P_(a+1.05,3.7,1.3),.7,b); stamm(P_(a+1.05,3.7,.1),P_(a+1.05,3.7,1.0),.12,b)
    for i in range(4): a=i*1.5708+.785; stamm(P_(a,1.9,.1),P_(a,1.25,2.9),.2,b,seil=2); stamm(P_(a,1.65,1.2),P_(a+1.5708,1.65,1.25),.09,b)
    lathe([(1.7,2.7),(1.8,2.8),(1.8,2.95),(1.6,3.0)],(0,0,0),'wo',b,seg=12); [box((.1,1.1,.75),P_(a,1.75,2.4),'sc',b,rot=(0,-math.degrees(a),-10),top=(1,.9),bot=(1,.5)) for a in[k*.785 for k in range(8)]]
    b='op_t'; y=3.75; lathe([(.8,2.95),(.85,3.1),(.5,3.25)],(0,0,0),'ir',b,seg=16); stamm((-1.2,y,0),(1.5,y,0),.2,b,seil=2); [tube([(1.2,y,.15*s),(1.0,y+.1,.95*s),(.35,y+.15,1.6*s)],.13,'th',b,seg=9,r2=.03) for s in S2]; [tube([(.35,y+.15,1.6*s),(-.6,y+.12,0)],.025,'ro',b,seg=5) for s in S2]; stamm((-.6,y+.2,0),(2.0,y+.25,0),.07,b); spike((1.9,y+.25,0),(1,0,0),.16,.75,'th',b); skullbit((-.7,y+.55,0),.45,b,horns=True)
def hq():
    b='hq_b'; knolle([(7.8,-2.2),(7.7,-.8),(6.9,-.05),(6.2,.1)],(0,0,0),'sn',b,lob=((9,.025,0),(14,.012,1)),seg=90,sm=40); steinring(b,6.7,.1,26,1.0)
    for i,(R,y,h) in enumerate(((5.6,.1,1.6),(4.5,1.7,1.6),(3.4,3.3,1.6),(2.4,4.9,1.4))): # Stufentempel
        lathe([(R,0),(R*.95,h*.9),(R*1.02,h*.92),(R*1.0,h),(R*.8,h)],(0,y,0),'sn',b,seg=36,sq=5); n=12-2*i; [rune(P_(a,R*.99*(abs(C_(a))**5+abs(S(a))**5)**-.2,y+h*.5),(-S(a),0,C_(a)),(0,1,0),.42-.04*i,b,k=j+i,r=.055) for j,a in enumerate([(k+.5)*6.2832/n for k in range(n)]) if abs(math.atan2(S(a),C_(a)))>.42]; [(spike((R*.93*x*1.06,y+h,R*.93*z*1.06),(x*.5,1,z*.5),.24-.03*i,1.5-.2*i,'th',b,seg=9)) for x in S2 for z in S2]
    [box((.62,.42,2.2-.06*k),(6.2-.42*k,.3+.4*k,0),'sn',b,inset=.03) for k in range(11)]; [stamm((6.3,.4,1.35*s),(1.9,5.0,1.0*s),.2,b,seil=5) for s in S2]
    drache((1.9,7.3,0),3.1,b,'bo',1); sph(.85,(2.6,7.1,0),'gl',b,sc=(1.4,.6,1)); loft([(-1.4,5.6,0),(-.9,7.2,0),(.3,7.9,0),(1.7,7.5,0)],[1.3,1.25,1.15,.9],'be',b,seg=20); scutes([(-2.6,6.2,0),(-1.6,8.0,0),(.2,9.0,0),(1.6,8.6,0)],8,b,l=1.3,r=.36,rows=(0,.5),wd=.7)
    for s in S2:
        for i in range(4): x=-2.6+1.5*i; tube([(x,5.0-.0*i,3.0*s),(x-.1,6.8,3.4*s),(x+.1,8.4,2.4*s),(x+.3,9.3,1.0*s)],.27,'th',b,seg=11,r2=.04,sub=6); reif((x-.08,6.0,3.3*s),(0,1),.3,.07,'br',b,seg=16)
        for x,z in((6.4,2.4),(4.3,5.3)): stamm((x,-.4,z*s),(x,2.6,z*s),.3,b,seil=3); schale((x,3.1,z*s),1.25,b)
        stamm((-3.9,.0,5.4*s),(-3.9,6.6,5.4*s),.2,b,tip=2,seil=2); fahne((-3.7,6.1,5.4*s),3.4,1.7,b); stamm((1.0,.0,6.2*s),(1.0,5.2,6.2*s),.17,b,tip=2,seil=2); fahne((1.18,4.8,6.2*s),2.7,1.4,b,mat='le'); [skullbit((6.9-.2*k,.75,(1.75+.62*k)*s),.42,b) for k in range(2)]
    kette([(6.4,2.5,-2.4),(7.0,1.5,0),(6.4,2.5,2.4)],13,b,.24)
    b='hq_s'; [skullbit(P_(a,2.4,10.2+.25*(i%2)),.52,b) for i,a in enumerate([k*1.047 for k in range(6)])]; torus(2.4,.07,(0,9.95,0),'ro',b,seg=40); flamme((0,9.6,0),1.9,b)
    b='hq_2'
    for i in range(4): a=i*1.5708+.785; x,_,z=P_(a,6.6,0); [lathe([(.75-.08*k,0),(.82-.08*k,.15),(.75-.08*k,1.0),(.62-.08*k,1.1)],(x,-.3+1.1*k,z),'sn' if k%2 else 'wo',b,seg=9) for k in range(4)]; bigskull((x,4.7,z),.85,b,'bo',horns=True,jaw=True); [rune((x+.72*C_(q),1.3+1.1*k,z+.72*S(q)),(-S(q),0,C_(q)),(0,1,0),.28,b,k=k,r=.045) for k in range(2) for q in(a-.7,a+.7)]
    b='hq_3'
    for i in range(8): a=i*.7854+.39; tube([P_(a,7.0,-.6),P_(a,8.6,1.6),P_(a,8.4,4.6),P_(a,6.9,6.9)],.42,'th',b,seg=12,r2=.04,sub=6); [reif(P_(a,8.2+.12*k,1.2+.75*k),(C_(a)*(.5-.25*k),1),.44-.04*k,.09,'br',b,seg=18) for k in range(3)]; stamm(P_(a+.39,7.2,-.6),P_(a+.39,7.7,1.9),.24,b,tip=1,seil=1)
F={k:v for k,v in globals().items() if k in TA+TB+['pl','l2','l3']}
if __name__=='__main__': run(mats,F,'sk',(1,.42,.06,1),alias=(('gm','ir'),('st','br')))
