"""Vael-Jaeger: schneller Chitin-Raeuber auf vier Beinen"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *
reset(); kit.BEV=.02; kit.AOD=.3
material('ch','#2b1a3d',.25,.26,wear='#9a7fc0',wearAmt=.55,grime=.35,bump=.5,seed=1,dust='#0c0610')
material('ch2','#38204c',.2,.32,wear='#c9a8ea',wearAmt=.5,grime=.35,bump=.6,seed=2,dust='#0c0610')
material('fl','#7a4668',0,.42,wearAmt=0,grime=.3,bump=.9,organic=1,seed=3,cell=15,vein='#2a0e2c',dust='#12060f')
material('bn','#d8cbb0',0,.42,wearAmt=0,grime=.5,bump=.3,seed=4)
material('gl','#0a3038',0,.3,wearAmt=0,grime=0,emis=1)
B={'root':(None,(0,0,0)),'hips':('root',(-.6,1.08,0)),'spine':('hips',(-.15,1.14,0)),'chest':('spine',(.4,1.14,0)),'neck':('chest',(.95,1.24,0)),'head':('neck',(1.35,1.34,0)),'jaw':('head',(1.42,1.2,0)),'tail1':('hips',(-.98,1.14,0)),'tail2':('tail1',(-1.6,1.26,0)),'tail3':('tail2',(-2.15,1.5,0))}
for s,n in((1,'R'),(-1,'L')):
    B['armU'+n]=('chest',(.55,1.05,.34*s)); B['armL'+n]=('armU'+n,(.35,.6,.5*s)); B['hand'+n]=('armL'+n,(.62,.16,.54*s))
    B['thigh'+n]=('hips',(-.6,1.05,.3*s)); B['shin'+n]=('thigh'+n,(-.28,.62,.48*s)); B['foot'+n]=('shin'+n,(-.72,.26,.5*s))
def body(x,y,z):
    if x>.75: return('chest','neck',min(1,(x-.75)/.3))
    if x>.1: return('spine','chest',min(1,(x-.1)/.4))
    if x>-.45: return('hips','spine',min(1,(x+.45)/.4))
    if x>-.9: return('hips','hips',0)
    return('hips','tail1',min(1,(-.9-x)/.25))
# Rumpf: sehniger Koerper, tiefe Brust, schmale Taille
lathe([(.05,-1.25),(.2,-1.05),(.3,-.75),(.25,-.35),(.3,0),(.4,.4),(.36,.7),(.22,1.02),(.17,1.2)],(0,1.1,0),'fl','hips',rot=(0,0,-90),sc=(1.12,1,.86),seg=18,w=body)
# Rueckenplatten, ueberlappend
for i in range(7):
    x=.78-i*.27; r=[.33,.42,.4,.34,.32,.34,.26][i]; a=[24,20,16,12,14,18,24][i]
    surf(lambda u,v,x=x,r=r:(x+.2-u*.44+.05*math.sin(v*math.pi),1.12+(r*.98+.05+u*.06)*math.sin(.18+v*(math.pi-.36)),(r+.03+u*.05)*math.cos(.18+v*(math.pi-.36))),4,12,.045,'ch' if i%2 else 'ch2','hips',w=body)
    h=[.3,.42,.46,.4,.34,.26,.2][i]; tube([(x-.12,1.1+r,0),(x-.24,1.2+r+h*.5,0),(x-.46,1.2+r+h,0)],.06,'ch','hips',seg=7,r2=.006,sub=3,w=body); 
for i in range(4):
    for s in(1,-1): sph(.055,(.5-i*.34,1.06,(.4-.03*i)*s),'gl','hips',sc=(1.5,.7,.6),u=10,v=7,w=body)
# Bauchrippen
for i in range(4): torus(.3,.022,(.55-i*.18,1.0,0),'bn','chest',rot=(0,0,90),seg=16,ring=5,sc=(1,1,.9),w=body)
# Hals, Kopf: keilfoermig, Kiefer mit Zaehnen, Hoerner
cyl(.17,.21,.5,(1.12,1.28,0),'fl','neck',rot=(0,0,-68),seg=14); 
for s in(1,-1): tube([(.9,1.12,.12*s),(1.1,1.14,.15*s),(1.34,1.22,.12*s)],.035,'fl','neck',seg=6,sub=3)
surf(lambda u,v:(.95+u*.4,1.3+.22*math.sin(v*math.pi)+u*.06,.22*math.cos(v*math.pi)),3,10,.04,'ch','neck')
sph(.25,(1.5,1.38,0),'ch','head',sc=(1.35,.72,.85),u=18,v=12); lathe([(.2,0),(.17,.3),(.1,.58),(.03,.7)],(1.6,1.35,0),'ch2','head',rot=(0,0,-97),sc=(.55,1,1),seg=14)
plate([(-.13,-.18),(.13,-.18),(.09,.22),(-.09,.22)],.04,(1.62,1.52,0),'ch2','head',rot=(0,0,72),bow=.03)
lathe([(.15,0),(.13,.3),(.05,.62)],(1.45,1.18,0),'ch','jaw',rot=(0,0,-104),sc=(.4,1,1),seg=12); 
for i in range(5):
    for s in(1,-1): cyl(.02,.003,.12,(1.78+i*.1,1.24,(.13-i*.02)*s),'bn','head',rot=(180,0,0),seg=5); cyl(.018,.003,.1,(1.7+i*.09,1.14-i*.018,(.11-i*.017)*s),'bn','jaw',seg=5)
for s in(1,-1):
    sph(.055,(1.66,1.44,.17*s),'gl','head',sc=(1.5,.65,.6),u=10,v=7); sph(.03,(1.52,1.45,.2*s),'gl','head',u=8,v=6)
    tube([(1.4,1.46,.15*s),(1.15,1.64,.26*s),(.82,1.74,.3*s)],.06,'ch','head',seg=7,r2=.006,sub=4); tube([(1.42,1.3,.2*s),(1.2,1.28,.34*s),(1.0,1.36,.42*s)],.04,'bn','head',seg=6,r2=.004,sub=3)
    tube([(1.7,1.16,.15*s),(1.95,1.08,.24*s),(2.12,1.16,.12*s)],.035,'bn','jaw',seg=6,r2=.004,sub=4)
# Schwanz mit Leuchtstachel
def tl(x,y,z): return('tail1','tail2',max(0,min(1,(-1.45-x)/.3))) if x>-1.9 else ('tail2','tail3',max(0,min(1,(-2.0-x)/.3)))
tube([(-1.0,1.14,0),(-1.35,1.18,0),(-1.7,1.28,0),(-2.1,1.48,0),(-2.5,1.82,0)],.17,'fl','tail1',seg=10,r2=.05,sub=4,w=tl)
for i,(x,y,r,b,rz) in enumerate(((-1.2,1.2,.19,'tail1',12),(-1.48,1.27,.17,'tail1',18),(-1.76,1.36,.15,'tail2',26),(-2.0,1.47,.13,'tail2',34),(-2.24,1.63,.11,'tail3',42))): sph(r,(x,y,0),'ch' if i%2 else 'ch2',b,rot=(0,0,-rz),sc=(1.25,.85,1.05),half=-.15,u=12,v=8); cyl(.03,.004,.2,(x-.06,y+r+.03,0),'ch',b,rot=(0,0,45),seg=5)
sph(.09,(-2.48,1.84,0),'gl','tail3',sc=(1.3,1,1),u=10,v=8); tube([(-2.5,1.86,0),(-2.62,2.12,0),(-2.42,2.42,0)],.07,'bn','tail3',seg=7,r2=.004,sub=4)
for s in(1,-1): tube([(-2.5,1.84,.03*s),(-2.72,1.94,.14*s),(-2.76,2.14,.12*s)],.035,'ch','tail3',seg=6,r2=.004,sub=3)
# Beine
def limb(U,L,F,a,b,c,s,hind):
    A,B_,C_=map(Vector,(a,b,c)); 
    tube([A,(A*.45+B_*.55)+Vector((-.05 if hind else .05,.03,.05*s)),B_],.13 if hind else .11,'fl',U,seg=10,r2=.055,sub=4); sph(.17 if hind else .15,a,'ch2',U,sc=(1.1,1.15,.7),u=12,v=9)
    m=(A+B_)/2; surf(lambda u,v:(m.x+(.17-.05*u)*math.cos(v*math.pi)+(B_-A).x*(u-.5)*.95,m.y+(B_-A).y*(u-.5)*.95,m.z+s*(.05+.13*math.sin(v*math.pi)*(1-.35*u))+(B_-A).z*(u-.5)),4,8,.04,'ch',U)
    sph(.075,b,'ch2',L,u=10,v=8); tube([B_,(B_+C_)/2+Vector((-.03,0,.02*s)),C_],.06,'ch',L,seg=8,r2=.045,sub=3); tube([B_+Vector((-.02 if hind else .02,.02,0)),B_+Vector((.2 if hind else -.2,.12,.04*s))],.045,'ch',L,seg=6,r2=.004,sub=3)
    G=Vector((C_.x+(.22 if hind else .1),.05,C_.z)); sph(.06,c,'ch2',F,u=10,v=7); tube([C_,G],.045,'ch',F,seg=7,sub=1)
    for k in(-1,0,1): tube([G,G+Vector((.13,.05,.06*k)),G+Vector((.27,-.04,.1*k))],.035,'bn',F,seg=6,r2=.004,sub=3)
for s,n in((1,'R'),(-1,'L')):
    limb('armU'+n,'armL'+n,'hand'+n,B['armU'+n][1],B['armL'+n][1],B['hand'+n][1],s,0); limb('thigh'+n,'shin'+n,'foot'+n,B['thigh'+n][1],B['shin'+n][1],B['foot'+n][1],s,1)
if __name__=='__main__': finish('hunter',B,size=1024,samples=8,lod=.35)
