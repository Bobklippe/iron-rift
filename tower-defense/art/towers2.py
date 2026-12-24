"""Tuerme 2: Laser, Kryo, Exo-Kaserne"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *; from tmat import *
reset(); kit.BEV=.035; kit.AOD=.55; mats()
G=2.45; X=.95; Y=G+1.25
B={'root':(None,(0,0,0)),'las_b':('root',(0,0,0)),'las_t':('root',(0,G,0)),'las_s':('root',(X,Y,0)),'las_2':('root',(0,G,0)),'las_3':('root',(0,G,0)),'las_x':('root',(0,G,0)),'las_y':('root',(0,G,0)),
 'cry_b':('root',(0,0,0)),'cry_s':('root',(0,3.55,0)),'cry_2':('root',(0,0,0)),'cry_3':('root',(0,0,0)),'cry_x':('root',(0,0,0)),'cry_y':('root',(0,0,0)),'bar_b':('root',(0,0,0)),'bar_2':('root',(0,0,0)),'bar_3':('root',(0,0,0)),'bar_x':('root',(0,0,0)),'bar_y':('root',(0,0,0))}
# ---- Laser: schlanker Obelisk mit Ringspulen
b='las_b'
lathe([(1.3,.5),(1.15,.8),(.75,1.0),(.6,1.5),(.62,G-.25),(.85,G-.1),(.85,G)],(0,0,0),'gm',b,seg=6); 
def f(a,c,s,d): tube([(1.45*c,.5,1.45*s),(1.3*c,1.1,1.3*s),(.95*c,1.7,.95*s),(.8*c,G-.1,.8*s)],.13,'bo',b,seg=8,r2=.1,sub=4); box((.5,.24,.4),(1.42*c,.58,1.42*s),'dk',b,rot=(0,d,0),top=(.7,.8)); sph(.1,(1.18*c,1.38,1.18*s),'gl',b,u=10,v=7)
ring(3,f,math.pi/3); [torus(.74-.03*i,.06,(0,1.12+i*.28,0),'br' if i%2 else 'gl',b,seg=30,ring=6) for i in range(5)]
ring(3,lambda a,c,s,d:(cyl(.2,.2,.75,(1.05*c,.9,1.05*s),'gm',b,seg=14),cyl(.14,.14,.06,(1.05*c,1.3,1.05*s),'gl',b,seg=12),box((.05,.4,.14),(1.25*c,.95,1.25*s),'rd',b,rot=(0,d,0))),0)
b='las_t'
cyl(.85,.85,.16,(0,G+.08,0),'dk',b,seg=26); sph(.72,(-.1,G+.15,0),'gm',b,sc=(1.1,1.05,1),half=0,u=26,v=14); torus(.7,.045,(-.1,G+.22,0),'gl',b,seg=30,ring=5,sc=(1.1,1,1))
box((.95,.7,.7),(-.5,Y-.1,0),'gm',b,top=(.75,.75),inset=.09); box((.4,.12,.5),(-.55,Y+.27,0),'rd',b,top=(.8,.8)); cyl(.3,.38,.4,(.05,Y,0),'dk',b,rot=(0,0,-90),seg=20); cyl(.24,.24,.05,(.27,Y,0),'gl',b,rot=(0,0,-90),seg=18)
for k in range(4): box((.09,.62,.86),(-1.0-k*.13,Y-.05,0),'st',b,top=(1,.7),bot=(1,.7))
def f(a,c,s,d): tube([(-.1,Y+.33*c,.33*s),(.35,Y+.62*c,.62*s),(.95,Y+.62*c,.62*s),(1.5,Y+.3*c,.3*s)],.1,'bo',b,seg=8,r2=.045,sub=5); sph(.075,(.95,Y+.64*c,.64*s),'gl',b,u=9,v=7); sph(.06,(1.52,Y+.28*c,.28*s),'br',b,u=9,v=7)
ring(3,f,0); torus(.3,.04,(1.5,Y,0),'br',b,rot=(0,0,90),seg=24,ring=6); torus(.23,.02,(1.52,Y,0),'gl',b,rot=(0,0,90),seg=22,ring=5)
b='las_s'
lathe([(.01,-.44),(.26,-.05),(.26,.05),(.01,.44)],(X,Y,0),'gl',b,rot=(0,0,-90),seg=6,smooth=5); torus(.4,.025,(X,Y,0),'br',b,rot=(0,0,90),seg=26,ring=5); ring(3,lambda a,c,s,d:sph(.055,(X,Y+.4*c,.4*s),'st',b,u=8,v=6))
b='las_2'
for s in(1,-1): cyl(.2,.2,.85,(-.45,Y-.05,.56*s),'gm',b,rot=(0,0,90),seg=16); [torus(.21,.03,(-.7+k*.25,Y-.05,.56*s),'gl',b,rot=(0,0,90),seg=18,ring=5) for k in range(3)]; tube([(0,Y-.05,.56*s),(.4,Y-.3,.75*s),(.9,Y-.35,.6*s)],.04,'cb',b,seg=7,sub=4)
b='las_3'
ring(3,lambda a,c,s,d:(tube([(-.6,Y+.4*c,.4*s),(-.2,Y+.95*c,.95*s),(.7,Y+.98*c,.98*s),(1.35,Y+.7*c,.7*s)],.075,'dk',b,seg=7,r2=.02,sub=5),box((.35,.05,.1),(.3,Y+1.0*c,1.0*s),'gl',b,rot=(-d if False else math.degrees(a),0,0))),math.pi/3); skull((-.42,Y+.55,0),.4,b)
b='las_x'
ring(3,lambda a,c,s,d:(lathe([(.01,-.3),(.15,0),(.01,.3)],(1.2,Y+.95*c,.95*s),'gl',b,rot=(0,0,-90),seg=6,smooth=5),torus(.21,.025,(1.2,Y+.95*c,.95*s),'br',b,rot=(0,0,90),seg=18,ring=5),tube([(.7,Y+.6*c,.6*s),(.95,Y+.85*c,.85*s),(1.2,Y+.75*c,.75*s)],.035,'st',b,seg=6,sub=3)),math.pi/6)
b='las_y'
ring(4,lambda a,c,s,d:box((1.6,.1,.1),(2.1,Y+.22*c,.22*s),'st',b,rot=(math.degrees(a),0,0)),.785); [torus(.33,.045,(1.7+k*.42,Y,0),'dk',b,rot=(0,0,90),seg=22,ring=6) for k in range(3)]; [torus(.27,.022,(1.78+k*.42,Y,0),'gl',b,rot=(0,0,90),seg=22,ring=5) for k in range(3)]
# ---- Kryo: Kuehlturm mit Kuppel und schwebenden Ringen
b='cry_b'
lathe([(1.4,.5),(1.4,.7),(1.0,.9),(.85,1.3),(.95,1.75),(1.35,2.05),(1.42,2.2)],(0,0,0),'gm',b,seg=28); lathe([(1.45,2.18),(1.45,2.32),(1.25,2.62),(.8,2.9),(.35,3.02),(.3,3.05)],(0,0,0),'bo',b,seg=28); torus(1.45,.06,(0,2.24,0),'gl',b,seg=40,ring=6)
def f(a,c,s,d): cyl(.23,.23,1.15,(1.22*c,1.2,1.22*s),'st',b,seg=16); sph(.23,(1.22*c,1.78,1.22*s),'st',b,half=0,u=14,v=9); box((.06,.62,.14),(1.45*c,1.2,1.45*s),'gl',b,rot=(0,d,0)); [torus(.24,.03,(1.22*c,y,1.22*s),'dk',b,seg=16,ring=5) for y in(.75,1.65)]; tube([(1.22*c,1.98,1.22*s),(1.35*c,2.15,1.35*s),(1.15*c,2.55,1.15*s)],.05,'cb',b,seg=6,sub=3)
ring(4,f,math.pi/4)
def f(a,c,s,d): box((.5,.16,.3),(1.2*c,2.55,1.2*s),'rd',b,rot=(0,d,-52)); box((.24,.1,.5),(1.35*c,2.38,1.35*s),'dk',b,rot=(0,d,-60)); [cyl(.045,.004,.35+.12*k,((1.42)*c-s*(k-1)*.2,1.98-.06*k,(1.42)*s+c*(k-1)*.2),'ic',b,rot=(180,0,0),seg=6) for k in range(3)]
ring(4,f); cyl(.28,.36,.3,(0,3.12,0),'dk',b,seg=18); cyl(.1,.16,.5,(0,3.4,0),'st',b,seg=12); 
b='cry_s'
lathe([(.01,-.42),(.24,-.08),(.24,.1),(.01,.62)],(0,4.0,0),'gl',b,seg=6,smooth=5); torus(.72,.05,(0,3.72,0),'st',b,seg=36,ring=7,rot=(16,0,0)); torus(.72,.022,(0,3.78,0),'gl',b,seg=36,ring=5,rot=(16,0,0)); torus(1.0,.045,(0,3.95,0),'st',b,seg=40,ring=7,rot=(-22,0,14)); ring(4,lambda a,c,s,d:box((.16,.16,.16),(1.0*c,3.95+.3*s*0,1.0*s),'br',b,rot=(-22,d,14)))
b='cry_2'
ring(4,lambda a,c,s,d:(tube([(1.5*c,2.2,1.5*s),(1.85*c,2.5,1.85*s),(1.7*c,3.1,1.7*s)],.08,'st',b,seg=8,r2=.03,sub=4),sph(.1,(1.68*c,3.15,1.68*s),'gl',b,u=10,v=7)),math.pi/4)
b='cry_3'
torus(1.72,.07,(0,2.9,0),'gm',b,seg=44,ring=7); torus(1.72,.03,(0,2.98,0),'gl',b,seg=44,ring=5); ring(4,lambda a,c,s,d:(box((.5,.08,.1),(1.52*c,2.75,1.52*s),'dk',b,rot=(0,d,20)),cyl(.1,.02,.5,(1.72*c,3.2,1.72*s),'ic',b,seg=6)),0)
b='cry_x'
def f(a,c,s,d): cyl(.08,.12,1.5,(1.05*c,3.2,1.05*s),'dk',b,seg=10); [torus(.15,.035,(1.05*c,2.85+k*.22,1.05*s),'br',b,seg=16,ring=6) for k in range(5)]; sph(.15,(1.05*c,4.05,1.05*s),'gl',b,u=12,v=9)
ring(3,f,.5)
b='cry_y'
rr=random=__import__('random').Random(5)
for i in range(16): a=i*.3927+rr.uniform(-.1,.1); r_=1.75+rr.uniform(-.15,.35); h=rr.uniform(.6,1.7); tl=rr.uniform(8,28); lathe([(.12+h*.07,0),(.1+h*.07,h*.7),(.005,h)],(r_*math.cos(a),.15,r_*math.sin(a)),'ic',b,rot=(tl*math.sin(a),0,-tl*math.cos(a)),seg=6,smooth=5)
# ---- Exo-Kaserne: Bunker, Tor nach +X
b='bar_b'
box((3.5,.5,3.3),(0,.1,0),'co',b,bot=(1.12,1.12)); box((3.8,3.0,3.6),(0,-1.6,0),'co',b,top=(.98,.98),bot=(1.15,1.15)); box((3.0,1.5,2.9),(-.1,1.05,0),'gm',b,top=(.86,.86),inset=.05); box((2.75,.22,2.65),(-.1,1.88,0),'dk',b,top=(.94,.94)); box((2.3,.2,2.2),(-.1,2.05,0),'gm',b,top=(.88,.88),inset=.12)
box((.35,1.35,1.75),(1.38,.98,0),'bo',b,top=(.8,.9)); box((.14,1.08,1.25),(1.52,.92,0),'cb',b); [box((.06,.9,.09),(1.6,.9,z),'st',b) for z in(-.42,-.14,.14,.42)]; box((.12,.1,1.3),(1.6,1.52,0),'gl',b); [box((.12,.95,.07),(1.6,.95,.7*z),'gl',b) for z in(1,-1)]; box((1.15,.12,1.5),(2.05,.3,0),'dk',b,rot=(0,0,-13),inset=.02); [box((.12,.06,1.35),(1.75+k*.24,.44-k*.055,0),'br',b,rot=(0,0,-13)) for k in range(4)]
skull((1.62,1.95,0),.55,b)
for s in(1,-1):
    for x in(-.95,-.1,.75): box((.42,1.2,.2),(x,1.0,1.42*s),'bo',b,rot=(-7*s,0,0),top=(.8,1),inset=.1)
    for x in(-.52,.32): box((.36,.12,.1),(x,1.35,1.4*s),'gl',b,rot=(-7*s,0,0))
    for k in range(5): sph(.2,(1.75+.12*math.sin(k*2),.42+(.2 if k%2 else 0),(.95+.17*k)*s),'co',b,sc=(1,.6,1.25),u=10,v=7)
    cyl(.07,.09,1.7,(-1.35,2.8,1.05*s),'dk',b,seg=8); surf(lambda u,v,s=s:(-1.35-.03+.05*math.sin(u*5),3.55-1.1*u,1.05*s-s*(.06+.62*v)),7,4,.03,'rd',b,smooth=60); sph(.09,(-1.35,3.7,1.05*s),'gl',b,u=9,v=7)
cyl(.35,.4,.35,(.35,2.3,-.5),'dk',b,seg=16); lathe([(.05,0),(.3,.07),(.5,.24),(.46,.25),(.28,.12),(.04,.05)],(.35,2.55,-.5),'st',b,rot=(20,0,-38),seg=20); [box((.4,.16,.5),(-.75,2.2,z),'dk',b,inset=.14) for z in(-.5,.1,.7)]
b='bar_2'
for s in(1,-1): box((1.5,.9,.7),(-.35,.75,1.75*s),'gm',b,top=(.88,.8),inset=.07); box((.7,.6,.08),(-.35,.68,2.09*s),'cb',b); box((.75,.07,.1),(-.35,1.02,2.08*s),'gl',b); box((.5,.42,.42),(.75,.45,1.85*s),'rd',b,inset=.09); box((.36,.3,.36),(.78,.8,1.83*s),'gm',b,inset=.1)
b='bar_3'
box((1.0,1.3,1.0),(-.75,2.7,.55),'gm',b,top=(.8,.8),inset=.08); box((1.05,.2,1.05),(-.75,3.4,.55),'bo',b,top=(.85,.85)); [box((.5,.14,.06),(-.75,3.05,.55+.42*s),'gl',b) for s in(1,-1)]; box((.06,.14,.5),(-.32,3.05,.55),'gl',b)
box((.5,.26,.4),(-.6,3.62,.55),'dk',b); [cyl(.045,.045,.9,(-.05,3.64,.55+z),'st',b,rot=(0,0,-90),seg=8) for z in(-.1,.1)]
b='bar_x'
for s in(1,-1): lathe([(.24,.3),(.2,1.0),(.13,2.6),(.02,3.3)],(1.6,0,1.45*s),'dk',b,seg=6); skull((1.72,2.2,1.45*s),.38,b); [box((.32,.05,.32),(1.6,.8+k*.45,1.45*s),'gl',b) for k in range(2)]
b='bar_y'
cyl(.95,.95,.1,(.55,2.2,.55),'dk',b,seg=28); torus(.85,.035,(.55,2.27,.55),'gl',b,seg=34,ring=5); lathe([(.45,0),(.55,.25),(.5,.95),(.25,1.35),(.05,1.42)],(.55,2.3,.55),'bo',b,seg=8); ring(4,lambda a,c,s,d:box((.4,.5,.07),(.55+.6*c,2.55,.55+.6*s),'rd',b,rot=(0,d,0),top=(.4,1),shift=(-.1,0)),.785); torus(.54,.03,(.55,2.85,.55),'gl',b,seg=24,ring=5)
NM=[k for k in B if k!='root']
if __name__=='__main__': finish('towers2',B,size=1536,samples=6,groups=NM,margin=.0022)
