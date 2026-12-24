"""Brecher-Cyborg: wandelnde Belagerungsmaschine mit zwei Rammkanonen"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *
reset(); kit.BEV=.035; kit.AOD=.55
material('ar','#4a4d52',.8,.42,wear='#b4b9c0',wearAmt=.75,grime=.85,panel=1.7,bump=.4,seed=1)
material('ye','#a06a16',.3,.55,wear='#8f9298',wearAmt=.85,grime=.9,bump=.4,seed=2)
material('dk','#24262b',.65,.45,wear='#7d828a',wearAmt=.6,grime=.6,bump=.3,seed=3)
material('st','#8d939c',.9,.3,wear='#d0d4da',wearAmt=.4,grime=.75,seed=4)
material('ru','#6e3519',.35,.78,wear='#9a9da2',wearAmt=.4,grime=.8,bump=.7,seed=5)
material('fl','#8e3a30',0,.38,wearAmt=0,grime=.4,bump=.9,organic=1,seed=6,cell=4)
material('cb','#15161a',.1,.6,wearAmt=.15,grime=.4,seed=7)
material('gl','#300828',0,.4,wearAmt=0,grime=0,emis=1)
B={'root':(None,(0,0,0)),'hips':('root',(0,1.62,0)),'spine':('hips',(0,1.85,0)),'chest':('spine',(0,2.15,0)),'head':('chest',(.55,3.2,0))}
for s,n in((1,'R'),(-1,'L')):
    B['armU'+n]=('chest',(0,3.0,1.12*s)); B['armL'+n]=('armU'+n,(-.08,2.25,1.3*s)); B['hand'+n]=('armL'+n,(1.2,2.0,1.3*s))
    B['thigh'+n]=('hips',(0,1.55,.5*s)); B['shin'+n]=('thigh'+n,(.12,.92,.56*s)); B['foot'+n]=('shin'+n,(-.02,.3,.6*s))
# Huefte
box((.8,.45,1.1),(0,1.6,0),'dk','hips',bot=(.7,.7),inset=.1); box((.3,.6,.5),(.4,1.45,0),'ar','hips',bot=(.6,.5),rot=(0,0,10),inset=.08); cyl(.42,.5,.35,(0,1.95,0),'cb','spine',seg=20)
for i in range(3): torus(.47-.02*i,.05,(0,1.84+i*.12,0),'st','spine',seg=22,ring=6)
# Oberkoerper: Kesselbrust mit Ofen
lathe([(.45,2.0),(.85,2.18),(1.08,2.65),(1.0,3.1),(.7,3.38),(.3,3.42)],(-.05,0,0),'ar','chest',sc=(.86,1,1.06),seg=26,sq=2.8)
box((.22,.75,.95),(.84,2.62,0),'dk','chest',inset=.14,rot=(0,0,-4)); 
for k in range(5): box((.06,.05,.78),(.94,2.36+k*.13,0),'st','chest',rot=(0,0,-25))
box((.05,.6,.7),(.89,2.62,0),'gl','chest',rot=(0,0,-4))
for s in(1,-1):
    plate([(-.24,-.42),(.2,-.34),(.24,.3),(-.02,.46),(-.26,.38)],.09,(.86,2.72,.66*s),'ye','chest',rot=(0,-30*s,-6),bow=.05); bolts([(.98,2.45,.6*s),(.98,3.0,.62*s)],.035,'st','chest')
    cyl(.17,.21,.75,(-.72,3.5,.42*s),'dk','chest',seg=14,rot=(0,0,8)); torus(.19,.035,(-.76,3.84,.42*s),'ru','chest',rot=(0,0,8),seg=16,ring=6); cyl(.14,.14,.05,(-.765,3.86,.42*s),'gl','chest',rot=(0,0,8),seg=12)
    cyl(.24,.24,1.0,(-.82,2.75,.42*s),'ru','chest',seg=16); [torus(.25,.03,(-.82,y,.42*s),'st','chest',seg=16,ring=5) for y in(2.4,2.75,3.1)]
    tube([(-.8,2.2,.42*s),(-.6,1.9,.6*s),(-.1,1.95,.62*s),(.3,2.15,.6*s)],.06,'cb','chest',seg=8,sub=4); tube([(-.4,3.3,.7*s),(-.5,3.55,.9*s),(-.1,3.45,1.05*s)],.045,'cb','chest',seg=7,sub=4)
box((.9,.22,1.7),(-.05,3.3,0),'dk','chest',top=(.8,.85),inset=.08); box((.5,.14,1.0),(-.15,3.45,0),'ye','chest',top=(.8,.9))
sph(.3,(.62,2.15,.0),'fl','chest',sc=(.8,.7,1.3),u=14,v=10)
# Kopf: tief sitzend, Schweissermaske
cyl(.2,.24,.3,(.5,3.15,0),'cb','head',seg=12,rot=(0,0,-20)); sph(.3,(.62,3.35,0),'ar','head',sc=(1.1,.95,.95),u=18,v=12)
plate([(-.2,-.26),(-.08,-.34),(.08,-.34),(.2,-.26),(.24,.12),(.14,.24),(-.14,.24),(-.24,.12)],.08,(.88,3.3,0),'ye','head',rot=(0,0,-6),bow=.07); box((.07,.07,.32),(.97,3.37,0),'gl','head'); box((.12,.05,.4),(.96,3.44,0),'dk','head')
for k in range(-2,3): box((.05,.13,.028),(.955,3.14,k*.055),'dk','head')
for s in(1,-1): cyl(.1,.1,.09,(.6,3.35,.29*s),'st','head',rot=(90,0,0),seg=12); tube([(.6,3.35,.32*s),(.75,3.62,.34*s),(1.0,3.75,.26*s)],.06,'st','head',seg=7,r2=.008,sub=4)
# Arme: Schulterschilde + Rammkanonen
for s,n in((1,'R'),(-1,'L')):
    U,L='armU'+n,'armL'+n
    sph(.3,(0,3.0,1.1*s),'dk',U,u=16,v=12); sph(.62,(-.02,3.08,1.22*s),'ar',U,sc=(1.05,.85,.8),half=-.12,u=22,v=12); torus(.56,.05,(-.02,3.0,1.22*s),'ye',U,seg=26,ring=6,sc=(1.06,1,.8))
    for k in range(3): cyl(.09,.01,.42,(-.32+k*.3,3.66-abs(k-1)*.05,1.3*s),'st',U,rot=(16*s,0,12-k*12),seg=8)
    box((.4,.75,.36),(-.05,2.62,1.27*s),'dk',U,top=(1.1,1.1),inset=.1); cyl(.07,.07,.65,(.2,2.62,1.27*s),'st',U,seg=10,rot=(0,0,6)); tube([(-.2,2.95,1.35*s),(-.42,2.6,1.4*s),(-.3,2.2,1.38*s)],.055,'cb',U,seg=7,sub=4)
    cyl(.3,.3,.52,(-.08,2.25,1.3*s),'st',L,rot=(90,0,0),seg=18); cyl(.34,.34,.3,(-.08,2.25,1.3*s),'ar',L,rot=(90,0,0),seg=18)
    box((1.15,.62,.6),(.5,2.1,1.3*s),'ar',L,rot=(0,0,-4),top=(.85,.8),inset=.1); box((.7,.16,.4),(.45,2.45,1.3*s),'ye',L,rot=(0,0,-4),top=(.9,.8)); 
    cyl(.27,.27,.3,(1.12,2.06,1.3*s),'dk',L,rot=(0,0,-94),seg=18); cyl(.19,.19,.75,(1.5,2.03,1.3*s),'st',L,rot=(0,0,-94),seg=16); [torus(.24,.045,(1.32+k*.2,2.045-k*.013,1.3*s),'gl' if k==1 else 'dk',L,rot=(0,0,-94),seg=18,ring=6) for k in range(3)]
    cyl(.25,.21,.2,(1.86,2.0,1.3*s),'dk',L,rot=(0,0,86),seg=16); cyl(.13,.13,.03,(1.97,1.995,1.3*s),'gl',L,rot=(0,0,86),seg=12)
    for k in range(3): a=math.radians(-90+(k-1)*45); tube([(1.0,2.0+.3*math.sin(a),1.3*s+.34*math.cos(a)),(1.5,1.95+.42*math.sin(a),1.3*s+.44*math.cos(a)),(2.05,1.95+.24*math.sin(a),1.3*s+.26*math.cos(a))],.07,'st',L,seg=7,r2=.012,sub=4)
    box((.4,.4,.22),(.1,2.0,1.68*s),'ru',L,inset=.1); tube([(.0,1.85,1.66*s),(.5,1.68,1.6*s),(1.0,1.82,1.5*s)],.05,'cb',L,seg=7,sub=4)
# Beine: Saeulen mit Kolben
for s,n in((1,'R'),(-1,'L')):
    T,S,F='thigh'+n,'shin'+n,'foot'+n; z=.5*s
    sph(.27,(0,1.55,z),'dk',T,u=16,v=10); box((.55,.7,.5),(.08,1.24,.56*s),'ar',T,bot=(.8,.85),inset=.1); plate([(-.2,-.26),(.2,-.26),(.24,.24),(-.24,.24)],.08,(.38,1.27,.57*s),'ye',T,rot=(0,0,4),bow=.05); cyl(.06,.06,.62,(-.22,1.2,.58*s),'st',T,seg=8,rot=(0,0,-12))
    cyl(.22,.22,.6,(.12,.92,.56*s),'st',S,rot=(90,0,0),seg=16); box((.18,.34,.42),(.36,.94,.57*s),'dk',S,rot=(0,0,-6),top=(.7,.8),inset=.12)
    box((.55,.62,.52),(.04,.56,.59*s),'ar',S,top=(.75,.8),inset=.09); box((.05,.3,.1),(.32,.55,.59*s),'gl',S,rot=(0,0,-6)); cyl(.055,.055,.55,(-.28,.62,.45*s),'st',S,seg=8); cyl(.055,.055,.55,(-.28,.62,.73*s),'st',S,seg=8)
    sph(.2,(-.02,.3,.6*s),'dk',F,u=14,v=8); box((.95,.26,.72),(.14,.14,.6*s),'dk',F,top=(.7,.75),inset=.06)
    for dz in(-.22,0,.22): box((.36,.18,.18),(.62,.1,.6*s+dz),'st',F,top=(.55,.8),rot=(0,0,-4))
    box((.3,.18,.4),(-.38,.1,.6*s),'st',F,top=(.7,.8))
if __name__=='__main__': finish('brecher',B,size=1024,samples=8,lod=.35)
