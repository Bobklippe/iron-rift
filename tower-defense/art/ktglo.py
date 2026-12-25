"""Leuchtkaefer der Kh'tar (Heiler): kleiner Kaefer, darunter haengt eine riesige Leuchtblase mit Brut und Naehrfaeden.
python ktglo.py v bild.png [a|k|s]   Vorschau   |   python ktglo.py back"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ktwar import *
import kit,shapes
from ktinf import chain,W_,egg
SC=.5
B={'root':(None,(0,0,0)),'hips':('root',(0,1.6,0)),'chest':('hips',(.4,1.75,0)),'neck':('chest',(1.05,1.75,0)),'head':('neck',(1.3,1.7,0)),'jaw':('head',(1.65,1.5,0)),'tail1':('hips',(-.45,1.35,0)),'tail2':('tail1',(-.95,.1,0))}
TS=[(-.55,-1.35,.55),(-1.35,-1.35,.45),(-.2,-1.15,.95),(-1.7,-1.0,.85)]
for s,n in((1,'R'),(-1,'L')):
    m=lambda p:(p[0],p[1],p[2]*s)
    B['wa'+n]=('chest',m((.35,2.25,.25))); B['wingA'+n]=('chest',m((.1,2.2,.35))); B['ten'+n]=('head',m((1.55,2.0,.18))); B['tex'+n]=('ten'+n,m((2.2,2.7,.8)))
    B['armU'+n]=('chest',m((.8,1.35,.4))); B['armL'+n]=('armU'+n,m((1.3,.75,.95))); B['thigh'+n]=('chest',m((.25,1.25,.5))); B['shin'+n]=('thigh'+n,m((.45,.55,1.2)))
    for k,p in enumerate(TS): B['tex%d'%(k+2)+n]=('tail2',m(p)); B['tey%d'%(k+2)+n]=('tex%d'%(k+2)+n,m((p[0]-.1,p[1]-1.2,p[2]*1.1)))
def alles():
    H=Hull([E(-.75,1.6,.35,.35,.45),E(-.2,1.7,.55,.5,.75),E(.45,1.75,.6,.52,.75),E(1.0,1.72,.4,.4,.5),E(1.25,1.7,.2,.2,.25)])
    with W_(lambda x,y,z:('hips','chest',max(0,min(1,(x+.2)/.6)))):
        H.body('me','chest',sub=4)
        for i in range(4): u=.3+i*.85; H.plate(u,min(4,u+.78),1.6,3.4,'ch' if i%2 else 'c2','chest',th=.12,off=.05,flare=.3,nu=6,skew=.2)
        fin([(1.0,2.2,-.55),(1.3,2.35,0),(1.0,2.2,.55)],[(.2,2.45,-.8),(.35,2.75,0),(.2,2.45,.8)],.14,'ch','chest',nu=14,nv=5,bulge=(0,.15,0)); frill(H,3.0,.5,1.8,3,'chest',.4,off=.2,r=.07)
        for i in range(3): spike((.9-.35*i,2.45+.06*i,0),(-.3,1,0),.09,.55,'bn','chest',seg=6)
    # Laterne: Leuchtblase, von Rippenspangen und Haut gehalten; darin schwimmt Brut
    C=V3((-.95,.15,0)); R_=1.32
    with W_(lambda x,y,z:('tail1','tail2',max(0,min(1,(1.2-y)/1.0)))):
        sph(R_,tuple(C),'eg','tail2',sc=(1.05,1.15,1.0),u=30,v=22); tube([(-.3,1.55,0),(-.6,1.35,0),(-.85,1.1,0)],.55,'me','tail1',seg=14,r2=.85,sub=4)
        for k in range(9):
            a=2*math.pi*k/9; c,q=math.cos(a),math.sin(a); f=lambda t,r:(C[0]+r*R_*1.05*math.sin(t)*c,C[1]+r*R_*1.15*math.cos(t),C[2]+r*R_*math.sin(t)*q)
            tube([f(.35,1.03),f(.8,1.07),f(1.35,1.07),f(1.9+.25*(k%3),1.06),f(2.3+.25*(k%3),1.16)],.12,'bn' if k%3 else 'ch','tail2',seg=8,r2=.02,sub=6)
            if k%3==0: fin([f(.3,1.05),f(.7,1.1),f(1.15,1.14)],[tuple(V3(f(.45,1.05))+V3((-.25*q,0,.25*c))),tuple(V3(f(.8,1.08))+V3((-.45*q,0,.45*c))),tuple(V3(f(1.2,1.12))+V3((-.15*q,0,.15*c)))],.1,'ch','tail2',nu=10,nv=4)
        for y,r in((.95,.75),(-.75,.8)): torus(R_*r,.06,(C[0],C[1]+y,0),'sk','tail2',rot=(0,0,0),seg=26,ring=6)
        for k in range(5): a=k*2.51; q=V3((math.cos(a)*.8,-.25+.22*k,math.sin(a))); q/=np.linalg.norm(q); p=C+q*R_*1.02; tube([tuple(p+V3((.18,.12,0))),tuple(p+V3((0,.26,.1))),tuple(p+V3((-.2,.05,.05))),tuple(p+V3((-.05,-.18,0))),tuple(p+V3((.1,-.05,.02)))],.075,'me','tail2',seg=6,r2=.02,sub=4)
        sph(.4,(-.95,-1.35,0),'me','tail2',sc=(1.4,.6,1.2),u=16,v=10)
    # Kopf: klein, gesenkt, ein Kranz aus Augen
    sph(.36,(1.45,1.68,0),'ch','head',sc=(1.1,.9,1.0),u=16,v=12); sph(.18,(1.68,1.5,0),'cb','head',u=10,v=8)
    for s,n in((1,'R'),(-1,'L')):
        for k in range(3): sph(.1-.02*k,(1.72-.14*k,1.82+.03*k,(.13+.14*k)*s),'gl','head',u=8,v=6)
        mandible((1.66,1.45,.12),.5,'jaw',s,r=.07,open_=.7)
        P=[(1.55,2.0,.18*s),(2.2,2.7,.8*s),(3.1,2.6,1.5*s)]
        with W_(chain(P,['ten'+n,'tex'+n])): tube([P[0],(1.75,2.45,.4*s),P[1],(2.75,2.8,1.2*s),P[2]],.045,'c2','ten'+n,seg=6,r2=.015,sub=5); sph(.11,P[2],'gl','tex'+n,u=8,v=6)
        # aufgeklappte Fluegeldecken + kurze Schwirrfluegel
        A=[(.45,2.3,.2*s),(.1,3.3,.7*s),(-.7,4.0,1.35*s),(-1.7,4.1,1.8*s)]; Q=[(.2,2.15,.55*s),(-.35,2.7,1.4*s),(-1.05,3.2,2.0*s),(-1.7,3.95,1.95*s)]
        fin(A,Q,.12,'ch','wa'+n,nu=18,nv=6,bulge=(-.1,.12,.22*s),edge=.25,tipth=.3); fin([(p[0]-.05,p[1]-.05,p[2]-.06*s) for p in A[:3]],[(p[0]-.02,p[1]-.05,p[2]-.1*s) for p in Q[:3]],.05,'me','wa'+n,nu=12,nv=4,bulge=(-.1,.08,.16*s)); [spike(tuple(cr([V3(p) for p in A],.7+.7*k)),(-.2,1,.2*s),.06,.4,'bn','wa'+n,seg=5) for k in range(3)]; [sph(.12-.02*k,tuple(cr([V3(p) for p in A],.8+.7*k)*.5+cr([V3(p) for p in Q],.8+.7*k)*.5+V3((-.05,.2,.28*s))),'gl','wa'+n,u=8,v=6) for k in range(3)]
        fin([(.1,2.2,.35*s),(-.3,2.6,1.5*s),(-.9,2.7,2.9*s)],[(-.2,2.1,.4*s),(-1.1,2.35,1.5*s),(-1.5,2.45,2.6*s)],.03,'sk','wingA'+n,nu=14,nv=4,edge=.5,tipth=.5); tube([(.1,2.2,.35*s),(-.3,2.62,1.5*s),(-.9,2.72,2.9*s)],.05,'bn','wingA'+n,seg=6,r2=.012,sub=5)
        for a,b in(('armU','armL'),('thigh','shin')):
            P,K=B[a+n][1],B[b+n][1]; tube([P,((P[0]+K[0])/2,(P[1]+K[1])/2+.12,(P[2]+K[2])/2+.1*s),K],.1,'ch',a+n,seg=8,r2=.07,sub=4); sph(.085,K,'c2',b+n,u=8,v=6); F=(K[0]+.3,K[1]-.75,K[2]-.3*s); tube([K,(K[0]+.28,K[1]-.3,K[2]),F],.07,'ch',b+n,seg=7,r2=.02,sub=4); spike(F,(.3,-1,-.4*s),.035,.25,'bn',b+n,seg=5)
        # Naehrfaeden mit leuchtenden Tropfen
        for k,p in enumerate(TS):
            P0=(p[0],p[1]+.5,p[2]*.7*s); P1=(p[0],p[1],p[2]*s); P2=B['tey%d'%(k+2)+n][1]; P3=(p[0]-.3+.2*(k%2),p[1]-2.3-.35*(k%2),p[2]*.85*s)
            with W_(chain([P1,P2,P3],['tex%d'%(k+2)+n,'tey%d'%(k+2)+n],.4)): tube([P0,P1,P2,P3],.085,'me','tail2',seg=7,r2=.018,sub=7); sph(.12,P3,'gl','tail2',sc=(.8,1.3,.8),u=8,v=7); sph(.075,tuple((V3(P1)+V3(P2))/2),'gl','tail2',u=7,v=5)
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.018; kit.AOD=.35; wmats(); material('eg','#a8c022',0,.14,wearAmt=0,grime=.4,bump=.8,organic=1,seed=11,cell=3.2,vein='#5c2408',dust='#3a2004',emis=.9)
    alles()
    if a[0]=='back': finish('ktglo',B,size=1024,samples=6,margin=.002,lod=.18,full=.6,scale=SC); sys.exit()
    m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4); cam,tgt,ln={'a':((9,4.5,7),(-.2,.4,0),44),'k':((7,3.0,2.5),(.4,1.3,0),60),'s':((-9,5,7),(-.6,.4,0),44)}[m]; preview(a[1],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=10,res=(620,520),mood=1)
