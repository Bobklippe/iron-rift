"""Versorgungsbauten des Stahlbunds: Panzerbeton, Rotstahl, Messingschaedel, Hydraulik"""
from bau import *; from sk import loft; from bau import P_,knolle,fangring,reif,run; from tmat import mats,skull,strip
S=math.sin; C_=math.cos; S2=(1,-1); ring=kit.ring
def sockel(b,R,seg=8,strp=1,y0=-.95):
    """achteckige Betonplattform mit Stahlkante, Warnstreifen und Bolzen"""
    lathe([(R*1.05,0),(R*1.02,.55),(R*.98,.8),(R*.93,.95),(R*.6,.97)],(0,y0,0),'co',b,seg=seg,smooth=20); lathe([(R*.995,.0),(R*1.0,.12),(R*.93,.16)],(0,y0+.72,0),'gm',b,seg=seg,smooth=20)
    for i in range(seg):
        a=(i+.5)*6.2832/seg; q=R*C_(3.1416/seg); box((.16,.5,.55),P_(a,q*1.0,y0+.5),'gm',b,rot=(0,-math.degrees(a),0),inset=.04); [sph(.05,P_(a+w,q*1.03,y0+.62),'st',b,u=7,v=5) for w in(-.05,.05)]
        if strp: strip((.05,.07,q*.42),P_(a+3.1416/seg*0,q*1.005+.09,y0+.5),b,rot=(0,-math.degrees(a),0))
def pfosten(p,h,b,w=.34,m='gm'):
    x,y,z=p; box((w*1.5,.25,w*1.5),(x,y+.12,z),'gm',b,inset=.05); box((w,h,w),(x,y+h/2,z),m,b,top=(.85,.85),inset=.05); box((w*1.25,.16,w*1.25),(x,y+h,z),'st',b,inset=.03)
def rohr(P,r,b,m='gm'): tube(P,r,m,b,seg=10,sub=5); [reif(P[i],V3(P[min(i+1,len(P)-1)])-V3(P[max(i-1,0)]),r*1.05,r*.35,'st',b,seg=14,rg=5) for i in(0,-1)]
def panzer(P2,th,pos,b,rot=(0,0,0),m='rd'):
    plate(P2,th,pos,m,b,rot=rot)
def art():
    b='art_b'; K=1.6; lathe([(1.5,.45),(1.55,.75),(1.25,.95),(1.15,1.3),(1.35,K-.08),(1.35,K)],(0,0,0),'gm',b,seg=12,smooth=25); [box((.35,.9,.5),P_(a,1.3,.95),'rd',b,rot=(0,-math.degrees(a),-14),top=(.8,.8),inset=.05) for a in[k*1.047 for k in range(6)]]; [piston(P_(a,1.75,.5),P_(a,1.15,1.45),.08,b) for a in[k*1.047+.52 for k in range(6)]]
    b='art_t'; y=K+.85; cyl(1.25,1.3,.22,(0,K+.08,0),'dk',b,seg=28); strip((.05,.08,1.4),(1.12,K+.35,0),b); d=V3((.87,.49,0)); d/=np.linalg.norm(d); rz=math.degrees(math.atan2(d[1],d[0])); u=V3((-d[1],d[0],0)); A=V3((-.35,y+.2,0)); at=lambda t,o=0,z=0:tuple(A+d*t+u*o+V3((0,0,z)))
    for s in S2:
        panzer([(-1.5,-.75),(.95,-.75),(.7,.35),(-.1,1.0),(-1.0,.95),(-1.6,.2)],.2,(0,y,.82*s),b); panzer([(-.9,-.45),(.4,-.45),(.2,.25),(-.6,.55)],.1,(0,y,.98*s),b,m='gm'); bolts([(-1.2+.45*k,y-.6,.95*s) for k in range(5)],.06,'st',b,'z'); skull((.0,y+.1,1.05*s),.42,b,ry=-90*s); box((1.7,.5,.4),(-.6,K+.35,1.15*s),'gm',b,inset=.06); piston((-.75,K+.6,.5*s),at(1.2,-.3,.38*s),.13,b); cable([(-1.3,y+.3,.6*s),(-1.75,y+.7,.5*s),at(-.9,.4,.25*s)],.06,b)
    box((1.9,1.05,1.05),at(-.1),'gm',b,rot=(0,0,rz),inset=.08); box((1.3,.3,1.15),at(.0,.6),'rd',b,rot=(0,0,rz),top=(.8,.8),inset=.04); cyl(.34,.42,1.3,at(1.35),'dk',b,rot=(0,0,rz-90),seg=20); cyl(.2,.24,3.4,at(3.2),'gm',b,rot=(0,0,rz-90),seg=18); [reif(at(t),d,r,.055,m,b,seg=22) for t,r,m in((1.95,.33,'st'),(2.4,.25,'br'),(2.7,.25,'br'),(3.9,.22,'st'))]
    for s in S2: cyl(.09,.09,2.2,at(1.7,.42,.22*s),'st',b,rot=(0,0,rz-90),seg=10); cyl(.13,.13,.9,at(1.0,.42,.22*s),'dk',b,rot=(0,0,rz-90),seg=12)
    box((.85,.62,.72),at(5.05),'dk',b,rot=(0,0,rz),inset=.08); [box((.1,.4,.84),at(4.85+.2*k),'gl',b,rot=(0,0,rz)) for k in range(3)]; reif(at(5.5),d,.24,.07,'st',b,seg=20); [cyl(.13,.13,.62,(-1.55+.32*k,K+.62,z),'br',b,rot=(90,0,0),seg=12) for k in range(3) for z in(.0,)]; box((.5,.5,1.3),(-1.6,K+.75,0),'gm',b,inset=.06); [strip((.05,.09,.4),(-1.87,K+.75,.35*s),b) for s in S2]
def wal():
    b='wal_b'
    for k in range(-2,3):
        z=k*1.5; x=-.055*(k*1.4)**2*.8+.35; r=(0,-5*k,0); prof=[(-.75,-.9),(.95,-.9),(.75,.2),(.42,1.1),(.42,2.15),(.15,2.5),(-.3,2.5),(-.5,1.9),(-.5,.4)]; plate(prof,1.42,(x,0,z),'co',b,rot=r); plate([(.0,-.4),(.18,-.4),(.18,1.5),(.0,1.75)],1.0,(x+.66,.3,z),'rd' if k%2 else 'gm',b,rot=(0,-5*k,17)); bolts([(x+.72,.35+.55*j,z+.38*s) for j in range(2) for s in S2],.07,'st',b)
        strip((.05,.09,.7),(x+.47,2.0,z),b,rot=r); [spike((x+.3,2.45,z+.45*j),(.6,1,0),.08,.55,'st',b,seg=6) for j in(-1,0,1)]
        if k<2: pfosten((x+.25,-.8,z+.75),3.35,b,.3); sph(.12,(x+.42,2.75,z+.75),'gl',b,u=9,v=7)
        if k%2==0: skull((x+.8,1.35,z),.62,b)
    for s in S2: tube([(.6,2.75,-2.9),(.95,2.6,-1.5),(1.0,2.75,0),(.95,2.6,1.5),(.6,2.75,2.9)],.035,'st',b,seg=5)
def gen():
    b='gen_b'; sockel(b,2.45); lathe([(1.7,0),(1.75,.35),(1.4,.6),(1.2,1.1),(1.45,1.3),(1.45,1.45)],(0,0,0),'gm',b,seg=16,smooth=25); torus(1.3,.07,(0,.85,0),'gl',b,seg=40,ring=6)
    for i in range(4):
        a=i*1.5708+.785; R=lambda r,y:P_(a,r,y); tube([R(1.9,0),R(2.25,1.4),R(1.95,2.9),R(1.25,3.75)],.2,'dk',b,seg=9,r2=.12,sub=6); box((.42,1.7,.75),R(2.3,1.5),'rd',b,rot=(0,-math.degrees(a),4),top=(.8,.75),bot=(1,.8),inset=.07); strip((.05,.9,.1),R(2.55,1.55),b,rot=(0,-math.degrees(a),4)); sph(.2,R(1.2,3.8),'gl',b); reif(R(1.35,3.65),(C_(a)*-.7,.7),.24,.06,'st',b,seg=16); piston(R(1.55,.5),R(1.95,1.9),.09,b); cable([P_(a+.4,1.4,1.2),P_(a+.5,2.0,.6),P_(a+.6,2.15,.0)],.07,b); skull(P_(a+.785,1.72,.45),.4,b,ry=-math.degrees(a+.785))
    b='gen_s'; Y=2.75; sph(.62,(0,Y,0),'gl',b,u=24,v=16); [torus(.95+.17*k,.075,(0,Y,0),('st','br')[k%2],b,rot=(k*60,0,k*35),seg=40,ring=7) for k in range(3)]; [box((.22,.35,.3),P_(a,.98,Y),'dk',b,rot=(0,-math.degrees(a),0),inset=.04) for a in[k*1.5708 for k in range(4)]]; cyl(.16,.3,1.0,(0,1.75,0),'st',b,seg=14)
def rep():
    b='rep_b'; sockel(b,2.45); box((2.3,.9,2.0),(-.45,.45,0),'gm',b,inset=.08); box((1.5,.8,1.5),(-.55,1.25,0),'rd',b,top=(.85,.85),inset=.08); strip((.05,.12,1.1),(.72,.55,0),b); skull((.28,1.2,0),.5,b); [rohr([(-1.5,.6,.8*s),(-1.9,1.1,.8*s),(-1.6,1.7,.6*s)],.13,b) for s in S2]; [cyl(.26,.26,1.0,(-1.55,.5,z),'or',b,seg=16) for z in(-1.4,1.4)]; [box((.7,.45,.55),(1.35,.22,1.15*s),'dk',b,inset=.05) for s in S2]; [box((.5,.14,.4),(1.35,.5,1.15*s),'st',b) for s in S2]
    pfosten((-.55,1.6,0),1.5,b,.5,'dk')
    b='rep_s'; cyl(.5,.55,.3,(-.0,3.25,0),'st',b,seg=20) # Kran mit zwei Greifarmen
    for s in S2:
        A=(0,3.4,.25*s); B=(1.35*s,4.35,.55*s); C=(2.3*s,3.35,.75*s); D=(2.35*s,2.35,.75*s)
        for p,q,w in((A,B,.24),(B,C,.18)): loft([p,q],[(w,w*.8),(w*.8,w*.65)],'rd',b,seg=8,sub=1); 
        [cyl(.24,.24,.5,p,'dk',b,rot=(90,0,0),seg=14) for p in(A,B,C)]; piston((.4*s,3.35,.32*s),(1.15*s,4.05,.5*s),.07,b); tube([C,D],.07,'st',b,seg=8,sub=1); [tube([D,(D[0]+.22*C_(a),2.1,D[2]+.22*S(a)),(D[0]+.08*C_(a),1.8,D[2]+.08*S(a))],.05,'st',b,seg=6,r2=.02) for a in(0,2.1,4.2)]; sph(.12,(D[0],2.25,D[2]),'gl',b)
    skull((.42,3.75,0),.4,b); sph(.16,(0,4.0,0),'gl',b)
def cmp():
    b='cmp_b'; sockel(b,3.55,10); box((4.6,1.7,3.6),(-.35,.85,0),'co',b,top=(.94,.88),inset=.05); box((3.8,1.1,2.7),(-.55,2.2,0),'gm',b,top=(.85,.7),inset=.08); [box((.5,.5,2.9),(-2.0+1.15*k,2.55,0),'rd',b,top=(.8,.85),inset=.06) for k in range(3)]; strip((.05,.1,2.4),(1.42,2.25,0),b)
    box((.35,1.45,1.5),(1.95,.72,0),'dk',b,top=(1,.85),inset=.05); box((.1,1.15,1.05),(2.12,.62,0),'gl',b); [panzer([(-.35,0),(.45,0),(.2,1.9),(-.35,2.2)],.35,(2.05,0,1.0*s),b) for s in S2]; skull((2.2,1.95,0),.85,b); [strip((.05,.1,.55),(1.98,1.15,1.45*s),b) for s in S2]
    for s in S2:
        pfosten((2.45,.0,1.95*s),1.5,b,.4); box((.55,.5,.55),(2.45,1.8,1.95*s),'dk',b,inset=.06); cyl(.07,.07,.8,(2.95,1.85,1.95*s),'st',b,rot=(0,0,90),seg=9); [box((1.0,1.0,.3),(-1.9+1.35*k,.6,1.85*s),'gm',b,top=(.85,1),inset=.05) for k in range(3)]; [strip((.6,.09,.05),(-1.9+1.35*k,.85,2.0*s),b) for k in range(3)]
        cyl(.06,.06,3.0,(-2.3,3.3,1.15*s),'st',b,seg=8); f=lambda u,v:(-2.2+1.6*v,4.65-1.1*u+.08*S(v*6),(1.15+.12*S(v*7+u*2))*s); surf(f,5,12,.035,'rd',b,smooth=50); skull((-2.3,4.9,1.15*s),.22,b); cyl(.22,.26,1.3,(-2.35,2.4,.6*s),'dk',b,seg=14); reif((-2.35,3.05,.6*s),(0,1),.24,.05,'st',b,seg=16)
    tube([(-1.4,2.7,0),(-1.4,3.6,0)],.06,'st',b,seg=7,sub=1); lathe([(.05,0),(.5,.14),(.62,.32),(.58,.33)],(-1.4,3.55,0),'st',b,rot=(0,0,-35),seg=20)
def rec():
    b='rec_b'; sockel(b,2.9,10); lathe([(2.2,0),(2.3,1.0),(2.15,1.15),(1.8,1.12),(1.35,.45),(.6,.35)],(0,0,0),'gm',b,seg=10,smooth=22); [box((.18,.8,1.0),P_(a,2.16,.55),'rd',b,rot=(0,-math.degrees(a),4),top=(1,.85),inset=.06) for a in[k*1.2566+.314 for k in range(5)]]; torus(2.2,.05,(0,1.13,0),'or',b,seg=44,ring=5); skull((2.45,.75,0),.7,b)
    for i in range(18): a=i*2.4; r=.35+.075*i; box((.42,.12,.3),P_(a,r,.75+.02*i),('gm','rd','st','dk')[i%4],b,rot=(35*S(i),i*47,28*C_(i)))
    pfosten((-2.3,-.1,0),3.3,b,.42,'dk'); loft([(-2.3,3.1,0),(-.3,3.6,0)],[(.22,.18),(.15,.12)],'rd',b,seg=8,sub=1); tube([(-.35,3.55,0),(-.35,2.9,0)],.05,'st',b,seg=6,sub=1); cyl(.42,.5,.25,(-.35,2.85,0),'dk',b,seg=20); torus(.4,.06,(-.35,2.72,0),'gl',b,seg=26); piston((-2.1,2.2,0),(-1.2,3.25,0),.09,b)
    b='rec_s'
    for s in S2: # zwei Brecherwalzen
        z=.62*s; cyl(.42,.42,2.5,(0,1.0,z),'dk',b,rot=(0,0,90),seg=18); [box((.2,.32,.24),(-1.05+.35*j,1.0+.5*C_(q+j*.5),z+.5*S(q+j*.5)),'st',b,rot=(math.degrees(q+j*.5),0,0),top=(.6,.6)) for j in range(7) for q in[k*1.2566 for k in range(5)]]
def dri():
    b='dri_b'; sockel(b,2.8)
    for i in range(4):
        a=i*1.5708+.785; Q=[P_(a,2.2,-.1),P_(a,1.35,2.6),P_(a,.6,5.2)]; tube(Q,.17,'rd',b,seg=4,sub=1); [tube([P_(a,2.2-.33*j,.9+1.08*j),P_(a+1.5708,2.2-.33*(j+1),.9+1.08*(j+1))],.055,'st',b,seg=6,sub=1) for j in range(4)]; [tube([P_(a,2.2-.33*j,.2+1.0*j),P_(a+1.5708,2.2-.33*j,.2+1.0*j)],.07,'gm',b,seg=6,sub=1) for j in range(1,5)]; box((.6,.4,.6),P_(a,2.2,.1),'gm',b,rot=(0,-math.degrees(a),0),inset=.06)
    box((1.5,.8,1.5),(0,5.4,0),'gm',b,inset=.09); skull((.8,5.4,0),.6,b); strip((1.0,.1,.05),(0,5.55,.76),b); strip((1.0,.1,.05),(0,5.55,-.76),b); sph(.14,(0,6.1,0),'gl',b); cyl(.05,.05,.5,(0,5.95,0),'st',b,seg=6); [cyl(.32,.32,1.2,(-1.9,.6,z),'or',b,seg=16) for z in(-.4,.4)]; rohr([(-1.6,.9,0),(-1.2,1.6,0),(-.5,1.5,0)],.11,b)
    b='dri_s'; cyl(.16,.16,3.8,(0,3.3,0),'st',b,seg=12); lathe([(.05,-.5),(.35,.3),(.55,.9),(.5,1.25),(.2,1.35)],(0,0,0),'dk',b,seg=16); tube([P_(t*.9,.1+.042*min(t,11),-.4+.13*t) for t in range(14)],.09,'st',b,seg=6); [cyl(.38,.38,.3,(0,y,0),'gm',b,seg=16) for y in(4.6,2.5)]; torus(.4,.05,(0,2.5,0),'gl',b,seg=22)
F={k:v for k,v in globals().items() if k in('art','wal','gen','rep','cmp','rec','dri')}
if __name__=='__main__': run(mats,F,'st',(1,.45,.12,1),extra=['art','wal','gen','rep','cmp','rec','dri'])
