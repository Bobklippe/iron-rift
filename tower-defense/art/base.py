"""Hauptbasis (Zitadelle der ARES-Legion) und Aussenposten"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *; from tmat import *
reset(); kit.BEV=.06; kit.AOD=1.1; mats()
B={'root':(None,(0,0,0)),'hq':('root',(0,0,0)),'hq_r':('root',(0,9.2,0)),'hq_s':('root',(0,4.6,0)),'hq_2':('root',(0,0,0)),'hq_3':('root',(0,0,0)),'op':('root',(0,0,0)),'op_t':('root',(0,3.1,0)),'op_r':('root',(0,0,0)),'op_s':('root',(0,0,0))}
b='hq'
lathe([(8.0,-1.2),(7.9,-.4),(7.5,.35),(7.1,.5)],(0,0,0),'co',b,seg=12); lathe([(6.7,.45),(6.7,.8),(6.4,.95),(5.2,1.0)],(0,0,0),'gm',b,seg=36); torus(6.5,.09,(0,.97,0),'gl',b,seg=72,ring=5); lathe([(4.7,.95),(4.6,1.5),(4.1,1.75),(3.0,1.8)],(0,0,0),'dk',b,seg=12)
# sechs Wehrpfeiler mit Schaedeln, nach innen geneigt
def f(a,c,s,d):
    T=lambda r,y,t=0:(r*c-t*s,y,r*s+t*c)
    box((2.0,1.3,2.1),T(5.7,1.3),'gm',b,rot=(0,d,0),top=(.75,.8),inset=.07); box((1.25,6.6,1.15),T(5.15,4.6),'gm',b,rot=(0,d,7),top=(.62,.72),inset=.09); box((.5,5.4,.62),T(5.72,4.1),'bo',b,rot=(0,d,7),top=(.6,.7),inset=.12)
    for y in(2.6,4.6,6.4): box((1.42-.06*y,.32,1.32-.05*y),T(5.62-.122*y,y),'dk',b,rot=(0,d,7))
    box((.14,1.5,.2),T(6.0,3.6),'rd',b,rot=(0,d,7)); box((.12,1.0,.16),T(5.68,5.6),'gl',b,rot=(0,d,7)); box((.95,.35,.95),T(4.72,7.95),'bo',b,rot=(0,d,7),top=(.75,.75)); skull(T(4.7,8.5),.85,b,d)
    for t in(.42,-.42): cyl(.09,.005,1.0,T(4.55,8.75,t),'st',b,rot=(0,d,0),seg=6)
    tube([T(4.75,6.6),T(3.6,7.3),T(2.4,6.6),T(1.5,5.9)],.13,'cb',b,seg=7,sub=5)
ring(6,f)
# Mauern + Tore zwischen den Pfeilern
def f(a,c,s,d):
    T=lambda r,y,t=0:(r*c-t*s,y,r*s+t*c)
    box((.8,1.5,3.6),T(5.6,1.6),'co',b,rot=(0,d,0),top=(.7,.96),inset=.05); box((.5,.3,3.4),T(5.55,2.45),'gm',b,rot=(0,d,0)); box((.3,1.25,1.7),T(5.98,1.45),'dk',b,rot=(0,d,6),inset=.08); box((.1,.14,1.5),T(6.12,2.15),'gl',b,rot=(0,d,6)); [box((.32,.4,.4),T(5.5,2.75,t),'bo',b,rot=(0,d,0),top=(.8,.8)) for t in(-1.3,-.65,.65,1.3)]; box((1.4,.12,1.4),T(6.75,.95),'dk',b,rot=(0,d,-10),inset=.02)
ring(6,f,math.pi/6)
# Zentralturm mit Reaktor
lathe([(3.0,1.75),(2.9,2.3),(2.2,2.7),(1.95,3.2)],(0,0,0),'gm',b,seg=24); ring(6,lambda a,c,s,d:(box((.9,2.2,.5),(2.2*c,2.6,2.2*s),'bo',b,rot=(0,d,10),top=(.5,.8),inset=.1),cyl(.16,.16,2.8,(1.75*c,4.6,1.75*s),'st',b,seg=10)),math.pi/6)
cyl(1.15,1.15,2.9,(0,4.6,0),'gs',b,seg=28); [cyl(1.95,1.95,.32,(0,y,0),'dk',b,seg=28) for y in(3.3,5.95)]; [torus(1.95,.07,(0,y,0),'gl',b,seg=40,ring=5) for y in(3.46,5.8)]
lathe([(2.0,6.1),(2.1,6.4),(1.75,7.6),(1.5,8.0),(1.5,8.4),(1.1,8.9),(1.0,9.2)],(0,0,0),'gm',b,seg=8); ring(8,lambda a,c,s,d:(box((.12,.26,.85),(1.93*c,7.0,1.93*s),'gl',b,rot=(0,d,16)),box((.26,.7,.24),(1.72*c,7.8,1.72*s),'bo',b,rot=(0,d,14))),math.pi/8); ring(4,lambda a,c,s,d:box((.16,1.2,.6),(2.16*c,6.45,2.16*s),'rd',b,rot=(0,d,14),bot=(1,.4)),math.pi/8)
rr=__import__('random').Random(3)
for i in range(14): a=rr.uniform(0,6.28); r_=rr.uniform(4.0,4.4); q=rr.uniform(.3,.6); box((q,q*.8,q*1.1),(r_*math.cos(a),1.75+q*.3,r_*math.sin(a)),rr.choice(('rd','dk','gm')),b,rot=(0,rr.uniform(0,90),0),inset=.1)
b='hq_r'
cyl(.95,.95,.25,(0,9.3,0),'dk',b,seg=24); box((1.3,.7,1.1),(0,9.75,0),'gm',b,top=(.8,.75),inset=.1); [cyl(.1,.09,2.2,(1.5,9.85,z),'st',b,rot=(0,0,-90),seg=10) for z in(-.25,.25)]; [cyl(.16,.16,.35,(2.5,9.85,z),'dk',b,rot=(0,0,-90),seg=10) for z in(-.25,.25)]; cyl(.07,.07,1.0,(-.45,10.5,0),'st',b,seg=8); lathe([(.05,0),(.5,.1),(.95,.42),(.9,.45),(.48,.18),(.04,.08)],(-.45,10.95,0),'bo',b,rot=(0,0,62),seg=24); sph(.1,(-1.1,11.3,0),'gl',b,u=10,v=7); cyl(.04,.02,2.2,(.35,11.0,.35),'st',b,seg=6); box((.4,.08,.5),(.1,10.13,0),'rd',b)
b='hq_s'
[torus(1.5,.06,(0,4.6+k*.62,0),'br',b,seg=40,ring=6) for k in(-1,1)]; torus(1.5,.09,(0,4.6,0),'dk',b,seg=40,ring=6); ring(6,lambda a,c,s,d:(box((.14,.5,.3),(1.5*c,4.6,1.5*s),'gm',b,rot=(0,d,0)),box((.18,.3,.1),(1.52*c,4.6,1.52*s),'gl',b,rot=(0,d,0))))
b='hq_2'
def f(a,c,s,d): cyl(.75,.85,.9,(4.1*c,2.2,4.1*s),'dk',b,seg=16); box((1.1,.55,.9),(4.1*c,2.95,4.1*s),'gm',b,rot=(0,d,0),top=(.8,.8),inset=.1); [cyl(.09,.08,1.8,(5.2*c-s*z,3.1,5.2*s+c*z),'st',b,rot=(0,d,-82),seg=9) for z in(-.22,.22)]; box((.4,.06,.5),(4.05*c,3.25,4.05*s),'gl',b,rot=(0,d,0))
ring(3,f,math.pi/6)
b='hq_3'
def f(a,c,s,d): lathe([(.7,0),(.85,.5),(.75,2.0),(.3,2.7),(.05,2.8)],(4.1*c,1.7,4.1*s),'bo',b,seg=10); torus(.84,.05,(4.1*c,2.6,4.1*s),'gl',b,seg=24,ring=5); torus(.8,.09,(4.1*c,3.3,4.1*s),'rd',b,seg=24,ring=6); ring(4,lambda a2,c2,s2,d2:box((.5,.7,.1),(4.1*c+.85*c2,2.0,4.1*s+.85*s2),'dk',b,rot=(0,d2,0),top=(.5,1),shift=(-.1,0)))
ring(3,f,math.pi/2); torus(2.3,.12,(0,8.1,0),'bo',b,seg=40,ring=7); torus(2.3,.05,(0,8.24,0),'gl',b,seg=40,ring=5); ring(4,lambda a,c,s,d:box((.9,.12,.14),(1.85*c,8.1,1.85*s),'dk',b,rot=(0,d,0)))
# ---- Aussenposten
b='op'
lathe([(5.5,-.9),(5.4,-.2),(5.1,.3),(4.8,.42)],(0,0,0),'co',b,seg=10); lathe([(2.6,.35),(2.55,1.4),(2.1,1.8),(1.9,2.5),(1.6,2.9),(1.5,3.1)],(0,0,0),'gm',b,seg=8); torus(2.05,.07,(0,2.1,0),'gl',b,seg=40,ring=5)
ring(4,lambda a,c,s,d:(box((.7,1.8,1.0),(2.3*c,1.3,2.3*s),'bo',b,rot=(0,d,12),top=(.5,.75),inset=.09),box((.12,.9,.18),(2.66*c,1.3,2.66*s),'rd',b,rot=(0,d,12))),math.pi/4)
def f(a,c,s,d):
    T=lambda r,y,t=0:(r*c-t*s,y,r*s+t*c)
    box((.6,1.25,3.0),T(4.4,.85),'co',b,rot=(0,d,6),top=(.6,.94),inset=.05); box((.12,.12,1.8),T(4.72,1.05),'gl',b,rot=(0,d,6)); [box((.45,.32,.5),T(4.3,1.6,t),'gm',b,rot=(0,d,0),top=(.8,.8)) for t in(-1,0,1)]
ring(4,f,math.pi/4)
def f(a,c,s,d): cyl(.45,.5,2.2,(4.35*c,1.2,4.35*s),'gm',b,seg=12); lathe([(.55,0),(.55,.2),(.3,.55),(.04,.7)],(4.35*c,2.3,4.35*s),'bo',b,seg=12); torus(.5,.05,(4.35*c,1.9,4.35*s),'gl',b,seg=20,ring=5)
ring(4,f); skull((2.2,2.75,0),.6,b); skull((-2.2,2.75,0),.6,b,180)
cyl(.09,.13,5.2,(-2.6,3.0,2.6),'dk',b,seg=8); [box((.8,.05,.05),(-2.6,4.2+k*.4,2.6),'st',b,rot=(0,k*40,0)) for k in range(3)]; sph(.16,(-2.6,5.7,2.6),'gl',b,u=10,v=8); surf(lambda u,v:(-2.6+.1+.9*v,5.2-1.3*u,2.6+.08*math.sin(u*5+v*3)),7,4,.04,'rd',b,smooth=60)
for(x,z,q,m)in((3.0,-1.9,.6,'rd'),(3.4,-1.3,.45,'dk'),(2.9,-1.7,.4,'gm')): box((q*1.2,q,q),(x,.42+q/2+(.55 if q==.4 else 0),z),m,b,rot=(0,q*70,0),inset=.1)
b='op_t'
cyl(1.15,1.15,.2,(0,3.2,0),'dk',b,seg=24); box((1.7,.8,1.4),(-.1,3.7,0),'gm',b,top=(.75,.75),inset=.09); [plate([(-.6,-.35),(.5,-.35),(.6,.1),(-.45,.4)],.12,(.05,3.7,.78*s),'bo',b,rot=(0,90,0)) for s in(1,-1)]
for s in(1,-1): cyl(.13,.11,1.9,(1.5,3.75,.3*s),'st',b,rot=(0,0,-90),seg=12); cyl(.2,.2,.4,(2.35,3.75,.3*s),'dk',b,rot=(0,0,-90),seg=12); cyl(.2,.2,.5,(.85,3.75,.3*s),'dk',b,rot=(0,0,-90),seg=12); torus(.16,.03,(1.6,3.75,.3*s),'gl',b,rot=(0,0,90),seg=16,ring=5)
box((.5,.08,.6),(-.15,4.14,0),'rd',b); cyl(.15,.17,.25,(-.45,4.25,.25),'dk',b,seg=10); sph(.15,(-.4,4.42,.25),'gl',b,u=10,v=7)
b='op_r'
lathe([(5.5,-.9),(5.4,-.2),(5.1,.25),(4.6,.3)],(0,0,0),'co',b,seg=10); rr=__import__('random').Random(9)
for i in range(4): a=i*1.571+.785; c,s=math.cos(a),math.sin(a); box((.6,rr.uniform(.5,1.2),2.4),(4.4*c,.6,4.4*s),'co',b,rot=(rr.uniform(-8,8),-math.degrees(a),rr.uniform(0,22)),top=(.55,.7))
lathe([(2.6,.25),(2.5,.9),(2.0,1.1),(1.7,.8)],(0,0,0),'dk',b,seg=8,rot=(4,0,5)); 
for i in range(34):
    a=rr.uniform(0,6.28); d=rr.uniform(.4,4.6); q=rr.uniform(.25,1.0); m=rr.choice(('co','co','gm','dk','rd','bo')); box((q*1.4,q*.4 if i%2 else q*.8,q),(d*math.cos(a),.35+max(0,(2-d))*.4*rr.random(),d*math.sin(a)),m,b,rot=[rr.uniform(-40,40) for _ in range(3)],top=(.8,.8))
for i in range(7): a=rr.uniform(0,6.28); d=rr.uniform(.8,3); x,z=d*math.cos(a),d*math.sin(a); tube([(x,.2,z),(x+.2,1.4,z+.1),(x+rr.uniform(-.8,.8),rr.uniform(1.8,3),z+rr.uniform(-.8,.8))],.07,'st',b,seg=6,sub=3)
b='op_s'
lathe([(5.5,-.9),(5.4,-.2),(5.1,.2),(4.7,.28)],(0,0,0),'co',b,seg=10); lathe([(3.0,.25),(3.0,.4),(2.8,.45)],(0,0,0),'dk',b,seg=8); torus(2.6,.06,(0,.47,0),'gl',b,seg=44,ring=5)
def f(a,c,s,d): cyl(.14,.18,3.0,(3.6*c,1.6,3.6*s),'dk',b,seg=8,rot=(-6*s,0,6*c)); [box((.09,.09,4.6),((3.55-.1*k)*math.cos(a+.785)*.71,.9+k*1.1,(3.55-.1*k)*math.sin(a+.785)*.71),'st',b,rot=(0,d-45,0)) for k in range(2)]; sph(.14,(3.45*c,3.15,3.45*s),'gl',b,u=10,v=7)
ring(4,f); box((1.6,.9,1.2),(0,.9,0),'gm',b,rot=(0,24,0),inset=.08); box((1.0,.6,.8),(.2,1.6,.1),'rd',b,rot=(0,50,0),inset=.1); box((1.3,.7,.9),(1.4,.8,1.3),'dk',b,rot=(0,-20,0),inset=.1); cyl(.35,.35,1.5,(-1.4,.8,-1.2),'gm',b,rot=(90,30,0),seg=14); cyl(.35,.35,1.5,(-1.9,.8,-.6),'rd',b,rot=(90,30,0),seg=14)
NM=[k for k in B if k!='root']
if __name__=='__main__': finish('base',B,size=1536,samples=6,groups=NM,margin=.0022)
