"""Behemoth: Brutkoloss der Vael - Gorillagang, Rueckenpanzer mit gluehenden Brutsaecken, Rammhoerner"""
import sys,os,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *; from shapes import *
reset(); kit.BEV=.05; kit.AOD=.8
material('ch','#1d1428',.3,.3,wear='#8a74b0',wearAmt=.6,grime=.45,bump=.8,seed=1,dust='#0c0610')
material('ch2','#34203f',.2,.36,wear='#b898c8',wearAmt=.55,grime=.45,bump=.8,seed=2,dust='#0c0610')
material('fl','#6e3840',0,.45,wearAmt=0,grime=.4,bump=1,organic=1,seed=3,cell=5,vein='#2a0a14',dust='#12060a')
material('bn','#c4b08a',0,.45,wear='#efe2c4',wearAmt=.4,grime=.7,bump=.6,seed=4); material('gl','#3a0830',0,.3,wearAmt=0,grime=0,emis=1); material('sc','#8a2c58',0,.2,wear='#f090c0',wearAmt=.5,grime=.2,bump=.5,organic=1,seed=6,cell=4,vein='#ff80c0')
B={'root':(None,(0,0,0)),'hips':('root',(-1.7,2.7,0)),'spine':('hips',(-.7,3.2,0)),'chest':('spine',(.6,3.7,0)),'neck':('chest',(1.9,3.7,0)),'head':('neck',(2.5,3.5,0)),'jaw':('head',(2.7,3.0,0)),'tail1':('hips',(-2.4,2.6,0)),'tail2':('tail1',(-3.4,2.2,0)),'tail3':('tail2',(-4.4,2.1,0))}
for s,n in((1,'R'),(-1,'L')):
    B['armU'+n]=('chest',(.95,3.7,1.75*s)); B['armL'+n]=('armU'+n,(.7,2.0,2.45*s)); B['hand'+n]=('armL'+n,(1.35,.5,2.3*s)); B['thigh'+n]=('hips',(-1.7,2.5,1.05*s)); B['shin'+n]=('thigh'+n,(-1.15,1.4,1.4*s)); B['foot'+n]=('shin'+n,(-1.75,.38,1.4*s))
def bw(x,y,z):
    if x>1.6: return('chest','neck',min(1,(x-1.6)/.6))
    if x>-.3: return('spine','chest',min(1,(x+.3)/.9))
    if x>-1.5: return('hips','spine',min(1,(x+1.5)/1.1))
    return('hips','tail1',min(1,max(0,(-2.1-x)/.7)))
lathe([(.3,-3.0),(.95,-2.5),(1.35,-1.7),(1.4,-.8),(1.7,.2),(1.85,1.1),(1.45,1.9),(.9,2.5)],(0,3.2,0),'fl','hips',rot=(0,0,-82),sc=(1,1,1.08),seg=26,w=bw)
for i in range(6): # Rueckenplatten, dazwischen Brutsaecke
    x=1.9-i*.82; r=[1.55,1.95,1.95,1.75,1.55,1.2][i]; y0=[3.35,3.4,3.3,3.1,2.85,2.65][i]
    surf(lambda u,v,x=x,r=r,y0=y0:(x+.35-1.05*u+.18*math.sin(v*math.pi)-.1*abs(math.sin(v*math.pi*3)),y0+(r+.1+.22*u)*math.sin(.12+v*(math.pi-.24))*1.02,(r+.12+.22*u)*1.08*math.cos(.12+v*(math.pi-.24))),5,20,.13,'ch' if i%2 else 'ch2','hips',w=bw)
    for a in(-.75,-.28,.28,.75):
        if i<5: ca=math.cos(math.pi/2+a); sa=math.sin(math.pi/2+a); sph(.36-.03*abs(i-2),(x-.62,y0+(r+.16)*sa,(r+.18)*1.08*ca),'gl' if (i+int(a*4))%2 else 'sc','hips',sc=(1,1.15,1),u=12,v=9,w=bw)
    for a in(-.5,0,.5):
        ca=math.cos(math.pi/2+a); sa=math.sin(math.pi/2+a); h=(1.5-.12*abs(i-1))*(1 if a==0 else .72); p=(x-.2,y0+(r+.12)*sa,(r+.16)*1.08*ca); tube([p,(p[0]-.25,p[1]+sa*h*.55,p[2]+ca*h*.55),(p[0]-.85,p[1]+sa*h,p[2]+ca*h)],.21,'bn' if a else 'ch','hips',seg=9,r2=.012,sub=4,w=bw)
for i in range(5): torus(1.45,.1,(1.2-i*.6,2.85-.05*i,0),'fl','hips',rot=(0,0,90),seg=26,ring=6,sc=(1,1,1.05),w=bw)
# Kopf: Rammschild, Maul voller Zaehne
lathe([(1.0,0),(1.1,.4),(.85,1.1),(.45,1.7),(.15,1.85)],(2.2,3.55,0),'fl','head',rot=(0,0,-100),sc=(.8,1,1),seg=18)
surf(lambda u,v:(3.3-1.7*u+.45*math.sin(v*math.pi)*(1-u),3.55+1.25*u**.8+.25*math.sin(v*math.pi)-.1*u,(v-.5)*(1.7+1.5*u)),7,12,.16,'ch','head',smooth=50); [surf(lambda u,v,k=k:(3.2-1.3*u+.45*math.sin(v*math.pi)*(1-u)-k*.42,3.78+.9*u+.25*math.sin(v*math.pi)+k*.32,(v-.5)*(1.2+1.0*u)),4,8,.12,'ch2','head',smooth=50) for k in(0,1)]
for s in(1,-1):
    tube([(2.6,4.0,.95*s),(2.9,4.5,1.9*s),(3.9,4.6,2.3*s),(4.9,4.1,1.8*s)],.38,'bn','head',seg=12,r2=.02,sub=6); tube([(3.1,3.2,.7*s),(3.7,2.9,1.2*s),(4.4,3.0,1.1*s)],.2,'bn','head',seg=9,r2=.012,sub=4); [sph(.13-.02*k,(3.35-k*.28,3.7+k*.13,(.55+k*.15)*s),'gl','head',sc=(1.2,.8,.9),u=10,v=8) for k in range(3)]
lathe([(.8,0),(.75,.7),(.5,1.25),(.2,1.45)],(2.4,2.95,0),'ch2','jaw',rot=(0,0,-104),sc=(.42,1,1),seg=16); sph(.42,(2.9,3.05,0),'gl','head',sc=(1.3,.5,1),u=12,v=8)
for i in range(7):
    z=-.6+i*.2; spike((3.65-.5*abs(z)**1.5,3.0,z),(.25,-1,0),.075,.5+.15*(i%2),'bn','head'); spike((3.5-.5*abs(z)**1.5,2.72,z),(.35,1,0),.07,.42+.14*((i+1)%2),'bn','jaw')
# Arme: riesige Panzerfaeuste
for s,n in((1,'R'),(-1,'L')):
    U,L,H='armU'+n,'armL'+n,'hand'+n
    sph(.95,(.95,3.65,1.8*s),'fl',U,sc=(1,1,.85),u=18,v=13); tube([(.95,3.7,1.8*s),(.8,2.9,2.35*s),(.7,2.0,2.45*s)],.72,'fl',U,seg=14,r2=.52,sub=5)
    for k in range(3): surf(lambda u,v,k=k,s=s:(.95+(.95+.1*u)*math.cos(v*3.6-.25+(0 if s>0 else 0))*.95,4.25-.5*k-.62*u,s*(1.95+.22*k+(.72+.16*u)*math.sin(v*3.6-.25))),4,12,.12,'ch' if k%2==0 else 'ch2',U)
    for k in range(3): spike((.95-.35*k+.1,4.25-.2*k,(2.3+.12*k)*s),(-.25,.8,.75*s),.17,1.15-.2*k,'bn',U)
    tube([(.7,2.0,2.45*s),(1.0,1.3,2.5*s),(1.35,.5,2.3*s)],.6,'fl',L,seg=14,r2=.62,sub=4); sph(.5,(.62,1.95,2.5*s),'ch',L,sc=(1,1,1),u=14,v=10); spike((.35,1.9,2.55*s),(-1,.25,.2*s),.2,.9,'bn',L)
    for k in range(3): surf(lambda u,v,k=k,s=s:(.8+.24*k+.16*u+(.72+.07*k)*math.cos(v*4.2-.55),1.85-.42*k-.5*u,s*(2.42-.03*k)+s*(.72+.07*k)*math.sin(v*4.2-.55)),3,12,.11,'ch2' if k%2 else 'ch',L)
    sph(.72,(1.5,.55,2.3*s),'ch',H,sc=(1.05,.75,1),u=16,v=11)
    for k in range(4): z=(2.3+(-.5+k*.33))*s; tube([(1.9,.75,z),(2.35,.55,z),(2.45,.12,z),(2.15,.04,z)],.2,'ch2',H,seg=9,r2=.1,sub=3); spike((2.3,.5,z),(.9,.15,0),.1,.4,'bn',H)
    sph(.2,(1.2,1.2,(2.42+.62)*s),'gl',L,sc=(1,1.6,.5),u=10,v=8)
    # Hinterbeine
    T,S_,F='thigh'+n,'shin'+n,'foot'+n
    sph(.8,(-1.65,2.4,1.1*s),'fl',T,sc=(1.05,1.15,.8),u=16,v=12); tube([(-1.65,2.4,1.15*s),(-1.3,1.9,1.4*s),(-1.15,1.4,1.4*s)],.6,'fl',T,seg=13,r2=.42,sub=3); surf(lambda u,v,s=s:(-1.55+.35*u+.75*math.cos(v*3.4-.2),2.95-1.2*u,s*(1.25+.12*u+.62*math.sin(v*3.4-.2))),5,10,.11,'ch',T)
    tube([(-1.15,1.4,1.4*s),(-1.5,.95,1.42*s),(-1.75,.38,1.4*s)],.42,'fl',S_,seg=12,r2=.34,sub=3); surf(lambda u,v,s=s:(-1.2-.45*u+.5*math.cos(v*4-.4),1.5-1.0*u,s*(1.4+.5*math.sin(v*4-.4))),4,10,.09,'ch2',S_); spike((-1.0,1.4,1.45*s),(.7,.4,.2*s),.16,.6,'bn',S_)
    sph(.45,(-1.65,.32,1.4*s),'ch',F,sc=(1.3,.7,1.05),u=14,v=9); [tube([(-1.35,.35,1.4*s+z),(-.95,.28,1.4*s+z*1.5),(-.7,.04,1.4*s+z*1.7)],.15,'bn',F,seg=8,r2=.02,sub=3) for z in(-.28,0,.28)]
tube([(-2.4,2.6,0),(-3.4,2.2,0),(-4.4,2.1,0),(-5.3,2.5,0)],.75,'fl','tail1',seg=14,r2=.18,sub=6,w=lambda x,y,z:('tail1','tail2',min(1,max(0,(-2.9-x)/.8))) if x>-3.9 else ('tail2','tail3',min(1,(-3.9-x)/.7)))
for i in range(6): x=-2.7-i*.46; y=2.6-.12*i+(.05*i*i-.05 if i>2 else 0)*.35; r=.78-.09*i; b='tail1' if x>-3.3 else 'tail2' if x>-4.3 else 'tail3'; surf(lambda u,v,x=x,y=y,r=r:(x-.5*u,y+(r+.08*u)*math.sin(v*math.pi),(r+.08*u)*math.cos(v*math.pi)),2,10,.08,'ch' if i%2 else 'ch2',b); spike((x-.2,y+r,0),(-.5,1,0),.12,.8-.07*i,'bn',b)
sph(.42,(-5.35,2.5,0),'ch','tail3',u=14,v=10); [spike((-5.4,2.5,0),d,.16,1.1,'bn','tail3') for d in((-1,.3,0),(-.4,.2,1),(-.4,.2,-1),(-.3,1,0),(-.5,-.8,0))]
if len(sys.argv)>1: preview(sys.argv[1],{b:[Matrix()] for b in B},cam=(13,9,13),tgt=(0,2.6,0),lens=50)
else: finish('jugg',B,size=2048,samples=6,lod=.35)
