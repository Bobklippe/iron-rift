"""Schwarmflieger: Vael-Hornisse mit vier Klingenfluegeln, Dornenschwanz und Saeureblase"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *; from shapes import *
reset(); kit.BEV=.015; kit.AOD=.3
material('ch','#241636',.3,.22,wear='#a488d0',wearAmt=.55,grime=.3,bump=.5,seed=1,dust='#0c0610')
material('ch2','#4a2458',.2,.28,wear='#d8a8ea',wearAmt=.5,grime=.3,bump=.6,seed=2,dust='#0c0610')
material('fl','#8a4a58',0,.4,wearAmt=0,grime=.3,bump=.9,organic=1,seed=3,cell=15,vein='#3a1024',dust='#12060f')
material('wg','#5a3a6e',0,.25,wear='#c8a0e8',wearAmt=.6,grime=.1,bump=.6,organic=1,seed=4,cell=7,vein='#1c0c28')
material('bn','#d8cbb0',0,.4,wearAmt=0,grime=.5,bump=.3,seed=5); material('gl','#3a2804',0,.3,wearAmt=0,grime=0,emis=1)
B={'root':(None,(0,0,0)),'hips':('root',(0,0,0)),'chest':('hips',(.25,.05,0)),'neck':('chest',(.75,.12,0)),'head':('neck',(.95,.14,0)),'jaw':('head',(1.05,.02,0)),'tail1':('hips',(-.4,0,0)),'tail2':('tail1',(-.95,-.1,0)),'tail3':('tail2',(-1.45,-.32,0))}
for s,n in((1,'R'),(-1,'L')):
    B['wingA'+n]=('chest',(.42,.34,.2*s)); B['wingB'+n]=('chest',(.1,.34,.2*s)); B['armU'+n]=('chest',(.5,-.2,.18*s)); B['armL'+n]=('armU'+n,(.55,-.55,.34*s)); B['thigh'+n]=('hips',(0,-.2,.16*s)); B['shin'+n]=('thigh'+n,(-.1,-.62,.3*s))
def bw(x,y,z):
    if x>.2: return('hips','chest',min(1,(x-.2)/.3))
    if x>-.35: return('hips','hips',0)
    if x>-.9: return('hips','tail1',min(1,(-.35-x)/.3))
    if x>-1.4: return('tail1','tail2',min(1,(-.9-x)/.3))
    return('tail2','tail3',min(1,(-1.4-x)/.25))
lathe([(.05,-1.0),(.22,-.8),(.34,-.4),(.27,-.05),(.36,.3),(.38,.55),(.24,.8),(.14,.92)],(0,.04,0),'fl','hips',rot=(0,0,-90),sc=(1.05,1,.95),seg=18,w=bw)
for i in range(4): # Brustpanzer
    surf(lambda u,v,i=i:(.78-i*.2-.3*u,.06+(.38+.05*u+.02*math.sin(v*math.pi)*3)*math.sin(.1+v*(math.pi-.2)),(.39-.03*i+.05*u)*math.cos(.1+v*(math.pi-.2))),4,12,.04,'ch' if i%2 else 'ch2','chest',w=bw)
    tube([(.6-i*.22,.42,0),(.48-i*.22,.62,0),(.24-i*.22,.76-.03*i,0)],.05,'ch','chest',seg=6,r2=.005,sub=3,w=bw)
for i in range(7): # Hinterleib: Ringe, dazwischen Glut
    x=-.45-i*.19; y=-.0-.012*i*i; r=.33*(1-.09*i)
    surf(lambda u,v,x=x,y=y,r=r:(x-.24*u,y-.02*u+(r+.03*u)*math.sin(v*6.283),(r+.03*u)*math.cos(v*6.283)),2,16,.035,'ch2' if i%2 else 'ch','hips',w=bw); torus(r*.93,.03,(x-.01,y,0),'gl','hips',rot=(0,0,90),seg=16,ring=5,w=bw)
tube([(-1.65,-.42,0),(-1.95,-.72,0),(-2.05,-1.1,0),(-1.85,-1.45,0)],.13,'ch','tail3',seg=9,r2=.008,sub=5); sph(.2,(-1.7,-.44,0),'gl','tail3',sc=(1.1,.9,.9),u=12,v=9); [tube([(-1.75,-.5,.1*s),(-2.05,-.6,.28*s),(-2.2,-.95,.24*s)],.045,'bn','tail3',seg=6,r2=.004,sub=3) for s in(1,-1)]
# Kopf: Fangzangen, Facettenaugen
sph(.24,(1.12,.16,0),'ch','head',sc=(1.25,.8,.95),u=16,v=11); surf(lambda u,v:(1.0-.55*u,.3+.24*u,(v-.5)*(.4-.25*u)),5,5,.05,'ch2','head',smooth=60); [sph(.12,(1.2,.22,.17*s),'gl','head',sc=(1.1,.8,.6),u=12,v=9) for s in(1,-1)]
for s in(1,-1): tube([(1.25,.06,.13*s),(1.58,.02,.27*s),(1.82,-.06,.05*s)],.055,'bn','jaw',seg=7,r2=.005,sub=5); tube([(1.1,.3,.1*s),(1.35,.62,.22*s),(1.2,.9,.34*s)],.03,'ch','head',seg=5,r2=.004,sub=4); tube([(.95,.28,.14*s),(.6,.55,.3*s),(.25,.62,.34*s)],.05,'ch','head',seg=6,r2=.005,sub=4)
for k in range(4): cyl(.018,.002,.12,(1.32+k*.05,.0,(-.06+k*.04)),'bn','jaw',rot=(0,0,-150),seg=5)
# Fluegel: Klinge mit Holm und Adern
for s,n in((1,'R'),(-1,'L')):
    for b,x0,L_,sw,c in(('wingA',.42,2.35,-.35,.62),('wingB',.1,1.75,-.75,.5)):
        W_=lambda u,v,x0=x0,L_=L_,sw=sw,c=c,s=s:(x0+sw*u*u+.1*math.sin(u*3.1)-(c*(math.sin(min(1,u*1.25+.12)*math.pi*.62))*(1-u**5)+.03)*v,.34+.16*math.sin(u*2.2)-.05*v*u,s*(.2+L_*u))
        surf(W_,14,5,.022,'wg',b+n,smooth=60); tube([W_(u,0) for u in(0,.2,.45,.7,.9,1)],.05,'ch',b+n,seg=7,r2=.01,sub=3)
        for v in(.35,.7): tube([W_(u,v*u**.3) for u in(.04,.3,.6,.88)],.016,'ch',b+n,seg=5,r2=.005,sub=3)
        sph(.045,W_(.5,.42),'gl',b+n,sc=(1.6,.6,1.8),u=8,v=6)
    # Klauenbeine
    tube([(.5,-.2,.18*s),(.6,-.42,.34*s),(.55,-.55,.34*s)],.06,'ch','armU'+n,seg=7,sub=3); tube([(.55,-.55,.34*s),(.78,-.8,.3*s),(.95,-1.02,.16*s)],.05,'ch2','armL'+n,seg=6,r2=.006,sub=4)
    tube([(0,-.2,.16*s),(-.02,-.45,.32*s),(-.1,-.62,.3*s)],.065,'ch','thigh'+n,seg=7,sub=3); tube([(-.1,-.62,.3*s),(.1,-.95,.28*s),(.3,-1.2,.14*s)],.05,'ch2','shin'+n,seg=6,r2=.006,sub=4)
if len(sys.argv)>1: preview(sys.argv[1],{b:[Matrix.Translation(Vector((0,1.6,0)))] for b in B},cam=(5,4.6,5),tgt=(-.1,1.5,0),lens=60)
else: finish('fly',B,size=1024,samples=8,lod=.4)
