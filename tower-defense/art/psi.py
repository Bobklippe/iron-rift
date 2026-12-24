"""Psi-Waechter: schwebender Vael-Priester in Chitinrobe"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *
reset(); kit.BEV=.02; kit.AOD=.35
material('rb','#3f1c4a',0,.72,wear='#a07ab0',wearAmt=.25,grime=.55,bump=.5,seed=1,dust='#0d0610')
material('rb2','#57284c',0,.65,wear='#c090b8',wearAmt=.25,grime=.5,bump=.5,seed=2,dust='#0d0610')
material('ch','#281a36',.3,.25,wear='#a88ad0',wearAmt=.55,grime=.3,bump=.5,seed=3,dust='#0c0610')
material('sk','#8a5f86',0,.4,wearAmt=0,grime=.35,bump=.7,organic=1,seed=4,cell=13,vein='#3a1440',dust='#1a0a1a')
material('go','#a87a28',.85,.3,wear='#ffe0a0',wearAmt=.5,grime=.55,bump=.2,seed=5)
material('gl','#3a2804',0,.3,wearAmt=0,grime=0,emis=1)
B={'root':(None,(0,0,0)),'hips':('root',(0,1.6,0)),'spine':('hips',(0,1.85,0)),'chest':('spine',(0,2.2,0)),'neck':('chest',(.06,2.8,0)),'head':('neck',(.16,3.02,0)),'halo':('chest',(-.3,2.95,0)),
 'robe':('hips',(0,1.55,0)),'robe2':('robe',(-.04,.95,0)),'orb':('chest',(0,2.3,0))}
for s,n in((1,'R'),(-1,'L')): B['armU'+n]=('chest',(.02,2.62,.4*s)); B['armL'+n]=('armU'+n,(.02,2.12,.56*s)); B['hand'+n]=('armL'+n,(.02,1.62,.6*s))
rw=lambda x,y,z:('hips','robe',1) if y>1.35 else ('robe','robe2',max(0,min(1,(1.3-y)/.75)))
hw=lambda x,y,z:('hips','robe',max(0,min(1,(1.7-y)/.35))) if y>1.35 else ('robe','robe2',max(0,min(1,(1.3-y)/.75)))
# Robe: innere und aeussere Bahnen mit Falten, unten ausgefranst
def bell(r0,r1,y0,y1,fold,ph,sq=1):
    return lambda u,v:((r0+(r1-r0)*u**.8+fold*u*math.sin(v*2*math.pi*7+ph))*math.cos(v*2*math.pi)-.1*u*u,y0+(y1-y0)*u+.09*u*u*math.sin(v*2*math.pi*5+ph*2),(r0+(r1-r0)*u**.8+fold*u*math.sin(v*2*math.pi*7+ph))*math.sin(v*2*math.pi)*.9)
surf(bell(.2,.4,1.75,.32,.05,0),9,42,.025,'rb','robe',w=hw,smooth=60); surf(bell(.25,.6,1.72,.72,.055,2),7,42,.025,'rb2','robe',w=hw,smooth=60)
for a in(0,72,144,216,288): # lange Zierbahnen mit Goldsaum
    c,s=math.cos(math.radians(a)),math.sin(math.radians(a)); f=lambda u,v,c=c,s=s:((.29+.36*u)*c-(v-.5)*(.24+.06*u)*s-.1*u*u,1.72-1.5*u,(.29+.36*u)*s*.92+(v-.5)*(.24+.06*u)*c)
    surf(f,8,3,.03,'ch','robe',w=hw,smooth=50); [tube([f(u,e) for u in(0,.25,.5,.75,1)],.017,'go','robe',seg=5,sub=2,w=hw) for e in(0,1)]
    p=f(.5,.5); sph(.05,(p[0]+.03*c,p[1],p[2]+.03*s),'gl','robe',sc=(1,1.7,1),u=8,v=7,w=hw)
for i in range(5): a=i*1.257+.6; tube([(.12*math.cos(a),.9,.12*math.sin(a)),(.2*math.cos(a)-.08,.45,.2*math.sin(a)),(.1*math.cos(a)-.22,.08,.12*math.sin(a))],.05,'sk','robe2',seg=6,r2=.008,sub=4)
torus(.27,.045,(0,1.72,0),'go','hips',seg=24,ring=6,sc=(1,1.2,.92)); sph(.07,(.29,1.72,0),'gl','hips',u=10,v=8)
# Rumpf
lathe([(.18,1.7),(.2,1.95),(.3,2.3),(.33,2.58),(.2,2.76),(.09,2.82)],(0,0,0),'sk','chest',sc=(.8,1,1.05),seg=18,w=lambda x,y,z:('hips','chest',max(0,min(1,(y-1.75)/.4))))
for i in range(4):
    y=1.95+i*.17
    for s in(1,-1): surf(lambda u,v,y=y,s=s,i=i:((.2+.035*i)*math.cos(v*1.25)*.88+.03,y+.12*u-.05*v,s*(.215+.037*i)*math.sin(v*1.25)*1.05),2,6,.03,'ch','chest',w=lambda x,y,z:('hips','chest',max(0,min(1,(y-1.75)/.4))))
sph(.1,(.27,2.42,0),'gl','chest',sc=(.6,1.4,.9),u=12,v=9); torus(.13,.025,(.27,2.42,0),'go','chest',rot=(0,0,90),seg=16,ring=6,sc=(1.4,1,.95))
# Schultermantel: hochstehender Kragen
for s in(1,-1):
    for k in range(3): surf(lambda u,v,k=k,s=s:(-.28+.56*v+(-.06*u),2.72-.13*k-.24*u*u-.06*abs(v-.5),s*(.2+.13*k+.27*u)),4,6,.035,'ch' if k%2==0 else 'rb2','chest',smooth=50)
    tube([(-.15,2.68,.52*s),(-.3,2.95,.72*s),(-.2,3.3,.78*s)],.06,'ch','chest',seg=7,r2=.006,sub=4); tube([(.05,2.62,.6*s),(-.02,2.8,.82*s),(.1,3.02,.92*s)],.045,'go','chest',seg=6,r2=.005,sub=4)
surf(lambda u,v:(-.14-.24*u-.02*math.cos((v-.5)*3),2.68+.62*u-.2*u*(2*v-1)**2,(v-.5)*(.5+.55*u)),5,10,.035,'rb2','chest',smooth=60)
# Hals + Kopf: langgezogener Schaedel, drei Augen
cyl(.07,.09,.34,(.09,2.88,0),'sk','neck',seg=10,rot=(0,0,-20)); [torus(.095,.014,(.06+.03*i,2.8+i*.07,0),'go','neck',rot=(0,0,-20),seg=14,ring=5) for i in range(3)]
sph(.2,(.18,3.16,0),'sk','head',sc=(1.15,1,.85),u=18,v=13); lathe([(.19,0),(.2,.2),(.14,.48),(.05,.72)],(.1,3.2,0),'sk','head',rot=(0,0,62),sc=(.85,1,.95),seg=16)
surf(lambda u,v:(.26-.95*u,3.3+.34*u+.05*math.sin(v*math.pi)*(1-u)+.0*v,(v-.5)*(.24-.14*u)),6,5,.04,'ch','head',smooth=60)
box((.1,.2,.13),(.33,3.02,0),'sk','head',bot=(.5,.6)); 
for z in(-.09,0,.09): sph(.036,(.385,3.17+(.055 if z==0 else 0),z),'gl','head',sc=(.7,1,1.3),u=9,v=7)
for s in(1,-1): tube([(.3,3.0,.07*s),(.42,2.88,.09*s),(.38,2.72,.05*s)],.025,'sk','head',seg=6,r2=.004,sub=4); tube([(.05,3.14,.16*s),(-.2,3.1,.3*s),(-.5,3.22,.32*s)],.035,'ch','head',seg=6,r2=.004,sub=4)
# Heiligenschein: drehender Goldring mit Splittern
torus(.5,.025,(-.3,2.95,0),'go','halo',rot=(0,0,90),seg=40,ring=6); torus(.43,.014,(-.3,2.95,0),'gl','halo',rot=(0,0,90),seg=40,ring=5)
for i in range(8): a=i*math.pi/4; box((.035,.2 if i%2 else .3,.05),(-.3,2.95+.6*math.cos(a),.6*math.sin(a)),'go','halo',rot=(math.degrees(a),0,0),top=(1,.1))
# Arme: duenn, weite Aermel, lange Finger
for s,n in((1,'R'),(-1,'L')):
    U,L,H='armU'+n,'armL'+n,'hand'+n
    tube([(.02,2.62,.4*s),(.02,2.36,.5*s),(.02,2.12,.56*s)],.065,'sk',U,seg=8,r2=.05,sub=3); surf(lambda u,v:(.02+(.1+.05*u)*math.cos(v*6.283),2.64-.46*u,s*(.4+.13*u)+(.1+.05*u)*math.sin(v*6.283)),4,12,.025,'rb',U,smooth=60)
    tube([(.02,2.12,.56*s),(.02,1.62,.6*s)],.05,'sk',L,seg=8,r2=.035,sub=3); surf(lambda u,v:(.0-.12*u*u+(.075+.13*u*u)*math.cos(v*6.283),2.14-.46*u-.16*u*max(0,-math.cos(v*6.283)),s*(.56+.03*u)+(.075+.1*u*u)*math.sin(v*6.283)),6,14,.025,'rb2',L,smooth=60)
    torus(.055,.014,(.02,1.68,.595*s),'go',L,seg=12,ring=5); sph(.05,(.02,1.6,.6*s),'sk',H,u=10,v=7)
    for k in range(4): tube([(.02+(k-1.5)*.025,1.58,.6*s),(.03+(k-1.5)*.05,1.42,.61*s),(.07+(k-1.5)*.06,1.27,.6*s)],.016,'ch',H,seg=5,r2=.004,sub=3)
    sph(.075,(.06,1.32,.6*s),'gl',H,u=12,v=9)
# kreisende Splitter
for i in range(3): a=i*2.094; o=(1.0*math.cos(a),2.3+.15*math.sin(a*2),1.0*math.sin(a)); lathe([(.005,-.22),(.075,0),(.005,.22)],o,'gl','orb',seg=5,smooth=5); torus(.11,.012,o,'go','orb',seg=14,ring=5,rot=(20,0,30))
if __name__=='__main__': finish('psi',B,size=1024,samples=8,lod=.4)
