"""Cyborg-Drohne: schlanke Kampfmaschine mit Fleischkern"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *
reset(); kit.BEV=.018; kit.AOD=.3
material('cyb','#6a6f77',.75,.42,wear='#b9bec6',wearAmt=.7,grime=.8,panel=3.2,bump=.35,seed=1)
material('dk','#26292f',.65,.45,wear='#7d828a',wearAmt=.6,grime=.5,bump=.25,seed=2)
material('st','#8d939c',.9,.3,wear='#d0d4da',wearAmt=.4,grime=.7,seed=3)
material('fl','#8e3a30',0,.38,wearAmt=0,grime=.35,bump=.9,organic=1,seed=4)
material('sk','#a8695a',0,.5,wearAmt=0,grime=.6,bump=.6,organic=1,seed=5)
material('cb','#15161a',.1,.6,wearAmt=.15,grime=.4,seed=6)
material('ru','#7a3b1e',.35,.75,wear='#9a9da2',wearAmt=.45,grime=.8,paint=1,bump=.6,seed=7)
material('gl','#401008',0,.4,wearAmt=0,grime=0,emis=1)
B={'root':(None,(0,0,0)),'hips':('root',(0,1.2,0)),'spine':('hips',(0,1.34,0)),'chest':('spine',(0,1.62,0)),'head':('chest',(.06,2.32,0))}
for s,n in ((1,'R'),(-1,'L')):
    B['armU'+n]=('chest',(-.02,2.12,.47*s)); B['armL'+n]=('armU'+n,(-.02,1.68,.53*s))
    B['thigh'+n]=('hips',(0,1.15,.21*s)); B['shin'+n]=('thigh'+n,(.03,.64,.23*s)); B['foot'+n]=('shin'+n,(-.02,.13,.24*s))
# Becken + Bauch
box((.34,.2,.42),(0,1.2,0),'dk','hips',bot=(.7,.6),inset=.12); box((.14,.26,.2),(.17,1.12,0),'cyb','hips',bot=(.8,.5),rot=(0,0,8))
for i in range(4):
    y=1.3+i*.085; f=i/3; torus(.135-.01*abs(i-1.5),.035,(0,y,0),'st' if i%2 else 'dk','spine',seg=14,ring=6,w=lambda x,yy,z,f=f:('hips','chest',f))
sph(.15,(.03,1.42,0),'fl','spine',sc=(1,1.5,1.1),u=14,v=10,w=lambda x,y,z:('hips','chest',max(0,min(1,(y-1.25)/.35))))
for s in(1,-1): tube([(-.1,1.22,.09*s),(-.2,1.4,.13*s),(-.17,1.62,.12*s)],.025,'cb','spine',seg=6,sub=4,w=lambda x,y,z:('hips','chest',max(0,min(1,(y-1.22)/.4))))
# Brustkorb: Fleischkern hinter Stahlrippen
sph(.26,(.02,1.92,0),'fl','chest',sc=(.95,1.2,1.15),u=16,v=12)
lathe([(.12,1.55),(.27,1.66),(.38,1.95),(.36,2.14),(.2,2.26),(.1,2.27)],(-.07,0,0),'cyb','chest',sc=(.62,1,1.05),seg=18,sq=2.6)
for i in range(4):
    y=1.68+i*.125; R=.29+.055*math.sin(i*.9+.3)
    for s in(1,-1): torus(R,.03,(-.02,y,0),'st','chest',rot=(s*6,(-8 if s>0 else 98),0),arc=62,seg=7,ring=6,sc=(1.02,1.3,1.12))
box((.09,.56,.1),(.3,1.93,0),'dk','chest',rot=(0,0,-6),inset=.2); box((.03,.4,.045),(.352,1.93,0),'gl','chest',rot=(0,0,-6))
box((.2,.4,.5),(-.3,2.0,0),'dk','chest',top=(.8,.8),inset=.12); 
for s in(1,-1):
    cyl(.055,.055,.4,(-.42,2.02,.14*s),'st','chest',seg=10); cyl(.07,.07,.07,(-.42,1.86,.14*s),'dk','chest',seg=10); sph(.035,(-.42,2.24,.14*s),'gl','chest',u=8,v=6)
    tube([(-.36,1.8,.2*s),(-.3,1.62,.3*s),(-.1,1.6,.3*s),(.06,1.7,.29*s)],.022,'cb','chest',seg=6,sub=4)
    plate([(-.13,-.1),(.13,-.14),(.16,.06),(.05,.15),(-.12,.13)],.05,(.24,2.12,.19*s),'ru','chest',rot=(0,-22*s,-18),bow=.03)
box((.3,.1,.62),(-.03,2.2,0),'dk','chest',top=(.7,.75))
# Kopf: glatter Helm, Visier, offener Kiefer
cyl(.075,.085,.2,(.03,2.3,0),'cb','head',seg=10); 
for s in(1,-1): tube([(-.06,2.2,.08*s),(-.12,2.33,.1*s),(-.08,2.45,.12*s)],.018,'cb','head',seg=5,sub=3)
sph(.2,(.08,2.55,0),'dk','head',sc=(1.22,1.02,.92),u=20,v=14); plate([(-.1,-.03),(.1,-.03),(.08,.09),(-.08,.09)],.05,(.1,2.72,0),'ru','head',rot=(0,0,80),bow=.02)
box((.12,.075,.31),(.255,2.57,0),'gl','head',top=(.9,.95)); box((.1,.035,.36),(.27,2.625,0),'cyb','head'); box((.1,.03,.33),(.27,2.52,0),'cyb','head')
sph(.12,(.16,2.42,0),'sk','head',sc=(1.1,.75,.95),u=12,v=8); box((.1,.035,.17),(.25,2.405,0),'st','head',inset=.1); 
for i in range(-2,3): box((.02,.045,.02),(.3,2.43,i*.032),'st','head')
for s in(1,-1): cyl(.075,.06,.06,(.05,2.55,.19*s),'st','head',rot=(90*s,0,0),seg=12); cyl(.03,.03,.02,(.05,2.55,.225*s),'gl','head',rot=(90,0,0),seg=8)
cyl(.01,.006,.4,(-.08,2.85,.12),'st','head',seg=5,rot=(0,0,12))
# Arme
for s,n in ((1,'R'),(-1,'L')):
    U,F='armU'+n,'armL'+n
    sph(.12,(-.02,2.12,.47*s),'dk',U,u=14,v=10); sph(.19,(-.02,2.17,.5*s),'cyb',U,sc=(1.05,.9,.85),half=-.1,u=16,v=10); torus(.155,.02,(-.02,2.155,.5*s),'ru',U,seg=16,ring=6,sc=(1.1,1,.9))
    cyl(.06,.055,.36,(-.02,1.92,.51*s),'st',U,seg=10); box((.15,.24,.13),(-.02,1.9,.535*s),'cyb',U,bot=(.75,.8),inset=.1); tube([(-.09,2.05,.5*s),(-.13,1.86,.52*s),(-.07,1.68,.53*s)],.018,'cb',U,seg=5,sub=3)
    sph(.075,(-.02,1.68,.53*s),'dk',F,u=12,v=8); cyl(.045,.045,.17,(-.02,1.68,.53*s),'st',F,rot=(90,0,0),seg=10)
# rechter Unterarm = Gewehrarm
box((.2,.44,.2),(-.02,1.42,.53),'cyb','armLR',bot=(1.1,1.1),inset=.12); box((.13,.3,.15),(.1,1.36,.53),'dk','armLR',inset=.1)
for dx,dz in((-.05,0),(.05,.04),(.05,-.04)): cyl(.028,.028,.46,(-.02+dx,1.0,.53+dz),'st','armLR',seg=8)
cyl(.085,.085,.07,(-.01,1.14,.53),'dk','armLR',seg=12); cyl(.075,.075,.05,(-.01,.94,.53),'dk','armLR',seg=12); torus(.055,.014,(-.01,.79,.53),'gl','armLR',seg=12,ring=5)
tube([(-.1,1.5,.6),(-.2,1.35,.6),(-.14,1.15,.56)],.022,'cb','armLR',seg=5,sub=3); box((.1,.2,.06),(-.02,1.4,.66),'ru','armLR',inset=.1)
# linker Unterarm = Fleisch mit Klingenklaue
cyl(.06,.08,.24,(-.02,1.54,-.53),'sk','armLL',seg=12); torus(.082,.018,(-.02,1.42,-.53),'st','armLL',seg=14,ring=6); box((.15,.2,.15),(-.02,1.34,-.53),'cyb','armLL',top=(1.1,1.1),inset=.1)
for k,z in enumerate((-.6,-.53,-.46)): tube([(.0,1.27,z),(.08,1.1,z*1.02),(.05,.88,z)],.026,'st','armLL',seg=6,r2=.004,sub=4)
# Beine
for s,n in ((1,'R'),(-1,'L')):
    T,S,F='thigh'+n,'shin'+n,'foot'+n; z=.21*s
    sph(.115,(0,1.15,z),'dk',T,u=14,v=10); cyl(.065,.055,.44,(.01,.9,.22*s),'st',T,seg=10); box((.2,.36,.19),(.03,.93,.235*s),'cyb',T,bot=(.78,.8),inset=.1); plate([(-.07,-.13),(.07,-.13),(.085,.12),(-.085,.12)],.04,(.14,.94,.235*s),'ru',T,rot=(0,0,4),bow=.02)
    cyl(.022,.022,.34,(-.1,.86,.22*s),'st',T,seg=6,rot=(0,0,-8))
    sph(.085,(.03,.64,.23*s),'dk',S,u=12,v=8); box((.1,.15,.15),(.11,.65,.23*s),'cyb',S,rot=(0,0,-8),top=(.7,.7),inset=.12)
    cyl(.05,.045,.42,(.0,.4,.235*s),'st',S,seg=10); box((.17,.36,.17),(.02,.38,.235*s),'cyb',S,bot=(.7,.75),inset=.1); cyl(.03,.03,.24,(-.1,.42,.235*s),'st',S,seg=8); cyl(.045,.045,.14,(-.1,.5,.235*s),'dk',S,seg=8)
    box((.02,.18,.03),(.108,.42,.235*s),'gl',S,rot=(0,0,3))
    sph(.06,(-.02,.13,.24*s),'dk',F,u=10,v=8); box((.2,.1,.18),(.02,.07,.24*s),'dk',F,top=(.7,.8)); 
    for dz in(-.055,.055): box((.24,.07,.075),(.2,.045,.24*s+dz),'cyb',F,top=(.8,.8),bot=(1,1),rot=(0,0,-3))
    box((.13,.06,.09),(-.14,.04,.24*s),'st',F)
if __name__=='__main__': finish('drone',B,size=1024,samples=10,lod=.38)
