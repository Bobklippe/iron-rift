"""Libelle der Kh'tar (Flieger): langer Gliederschwanz mit Saeurestachel, vier zerfetzte Fluegel, Fangkorb aus Beinen.
python ktlib.py v bild.png [a|k|s]   Vorschau   |   python ktlib.py back"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ktwar import *
import kit,shapes
from ktinf import chain,W_
SC=.5
TL=[(-.75,.1,0),(-1.75,.22,0),(-2.8,.25,0),(-3.85,.1,0),(-4.8,-.25,0),(-5.7,-.75,0)]
B={'root':(None,(0,0,0)),'hips':('root',(0,0,0)),'chest':('hips',(.35,.1,0)),'neck':('chest',(1.0,.25,0)),'head':('neck',(1.3,.25,0)),'jaw':('head',(1.75,-.05,0))}
for i in range(5): B['tail%d'%(i+1)]=('hips' if i==0 else 'tail%d'%i,TL[i])
WF,WB=(.55,.62,.3),(-.15,.62,.32)
for s,n in((1,'R'),(-1,'L')):
    m=lambda p:(p[0],p[1],p[2]*s)
    B['wingA'+n]=('chest',m(WF)); B['wingB'+n]=('hips',m(WB)); B['wingC'+n]=('wingA'+n,m((.75,.75,2.4))); B['wingD'+n]=('wingB'+n,m((-.75,.75,2.2)))
    for q,(x,z) in(('U',(.75,.35)),('M',(.35,.42)),('H',(-.1,.38))):
        a,b=('armU','armL') if q=='U' else ('thigh','shin') if q=='M' else('thighB','shinB'); B[a+n]=('chest' if q!='H' else 'hips',m((x,-.35,z))); B[b+n]=(a+n,m((x+.45,-1.05,z+.55)))
def wing(s,n,P0,front):
    b,b2=('wingA'+n,'wingC'+n) if front else('wingB'+n,'wingD'+n); x0,y0,z0=P0
    A=[(x0,y0,z0),(x0+(.45 if front else -.1),y0+.12,1.6),(x0+(.5 if front else -.45),y0+.15,3.4),(x0+(.05 if front else -1.0),y0+.1,5.2 if front else 4.6)]
    C=[(x0-.3,y0,z0),(x0-(.75 if front else 1.05),y0+.1,1.7),(x0-(.75 if front else 1.55),y0+.12,3.3),(x0-(.3 if front else 1.3),y0+.08,5.0 if front else 4.4)]
    A=[(p[0],p[1],p[2]*s) for p in A]; C=[(p[0],p[1],p[2]*s) for p in C]
    w=chain([A[0],B[b2][1],A[-1]],[b,b2],.35)
    with W_(w):
        # Haut in zerrissenen Streifen, Adern leuchten schwach
        for q in range(4):
            f=lambda t,k:tuple(cr([V3(p) for p in A],t)*(1-k)+cr([V3(p) for p in C],t)*k); e=[2.95,2.35,2.8,2.0][q]; k0,k1=q/4,(q+1)/4-.03
            fin([f(t,k0) for t in(.15,e*.35,e*.7,e)],[f(t,k1) for t in(.15,e*.33,e*.66,e*.93)],.03,'sk' if q%2 else 'me',b,nu=14,nv=3,edge=.5,tipth=.5)
        tube(A,.1,'bn',b,seg=8,r2=.02,sub=7)
        for q in(1,2,3): f=lambda t:tuple(cr([V3(p) for p in A],t)*(1-q/4)+cr([V3(p) for p in C],t)*(q/4)); tube([f(.1),f(1),f(2),f(2.7)],.045,'bn',b,seg=6,r2=.012,sub=5)
        for q in range(5): p=V3(cr([V3(x) for x in A],.5+.5*q)); spike(tuple(p),(1 if front else .4,.25,.5*s),.045,.3,'bn',b,seg=5)
def alles():
    H=Hull([E(-1.0,.1,.3,.3,.32),E(-.45,.15,.55,.5,.55),E(.2,.2,.72,.62,.68),E(.85,.22,.5,.5,.5),E(1.15,.22,.25,.25,.26)])
    w=lambda x,y,z:('hips','chest',max(0,min(1,(x+.1)/.6)))
    with W_(w):
        H.body('me','chest',sub=4)
        for i in range(4): u=.35+i*.82; H.plate(u,min(4,u+.75),.15,2.5,'ch' if i%2 else 'c2','chest',th=.13,off=.05,flare=.3,nu=6,skew=.2)
        frill(H,.8,.3,1.6,4,'chest',.42,off=.2,r=.07); glowseam(H,1.6,2.6,3.5,'chest',w=.08,n=3,o=.05)
        for i in range(4): spike((.75-.5*i,.85-.05*i,0),(-.6,1,0),.1,.75-.1*i,'bn','chest',bend=(-.15,.05,0),seg=7)
    # Kopf: fast nur Augen, dazwischen gespaltener Schaedel und offener Schlund
    sph(.42,(1.5,.25,0),'ch','head',sc=(1,.95,1.0),u=18,v=13); sph(.24,(1.8,-.05,0),'cb','head',u=12,v=9); tube([(1.45,.68,0),(1.85,.45,0),(1.98,.1,0)],.06,'me','head',seg=7,r2=.03,sub=4)
    for s in S2:
        e=(1.62,.38,.42*s); sph(.43,e,'cb','head',sc=(1,1.1,.85),u=18,v=13); fin([(1.2,.7,.15*s),(1.55,.93,.45*s),(1.95,.72,.5*s)],[(1.2,.45,.6*s),(1.5,.6,.85*s),(1.85,.5,.75*s)],.07,'ch','head',nu=10,nv=4,bulge=(0,.05,.03*s))
        for k in range(14): r=.055*math.sqrt(k); a=k*2.4; q=V3((.8,.12+4.6*r*math.cos(a),(.55+4.4*r*math.sin(a))*s)); q/=np.linalg.norm(q); sph(.065-.0024*k,(e[0]+.42*q[0],e[1]+.46*q[1],e[2]+.36*q[2]),'gl','head',u=7,v=5)
        mandible((1.78,-.1,.17),.75,'jaw',s,r=.1,open_=.7); mandible((1.75,-.2,.08),.45,'jaw',s,r=.06,open_=.4)
        for k in range(4): spike((1.98,.1-.12*k,.1*s),(1,-.2,-.3*s),.028,.17,'th','head',seg=5)
    # Schwanz: duenne Glieder, an den Gelenken aufgeplatzt, Rippenstacheln, am Ende Giftblase und Stachel
    bs=['tail%d'%(i+1) for i in range(5)]; T=[V3(p) for p in TL]
    with W_(chain(TL,bs)): tube(TL,.3,'me','tail1',seg=12,r2=.13,sub=5)
    for i in range(5):
        for j in range(2):
            t=i+.5*j; a,b=cr(T,t+.05),cr(T,t+.46); d=b-a; d/=np.linalg.norm(d); nn=V3((-d[1],d[0],0)); m=(a+b)/2; r=.38-.032*t; bn=bs[i]
            for s in S2: z=V3((0,0,s)); fin([tuple(a+nn*r*.85),tuple(m+nn*r*1.1),tuple(b+nn*r*1.0)],[tuple(a-nn*r*.4+z*r*.95),tuple(m-nn*r*.35+z*r*1.12),tuple(b-nn*r*.35+z*r*.95)],.08,'ch' if j else 'c2',bn,nu=8,nv=4,bulge=tuple(nn*.05+z*.07)); spike(tuple(m-nn*r*.3+z*r*.9),tuple(-nn*.7+z-d*.4),.045,.34-.03*i,'bn',bn,seg=5)
            if j: sph(.085,tuple(b+nn*r*.9),'gl',bn,u=8,v=6)
    e=T[5]; sph(.36,(-5.75,-.85,0),'eg','tail5',sc=(1.15,1,1),u=16,v=12); [torus(.35,.04,(-5.75,-.85,0),'sk','tail5',rot=(0,0,60+40*k),seg=16,ring=5) for k in(0,1)]; tube([(-5.95,-1.0,0),(-6.4,-1.35,0),(-6.5,-1.9,0),(-6.2,-2.35,0)],.16,'bn','tail5',seg=9,r2=.01,sub=6)
    for s in S2: tube([(-5.7,-.65,.2*s),(-6.2,-.6,.45*s),(-6.7,-.85,.4*s)],.06,'ch','tail5',seg=7,r2=.01,sub=4)
    for s,n in((1,'R'),(-1,'L')):
        wing(s,n,WF,True); wing(s,n,WB,False)
        for a,b in(('armU','armL'),('thigh','shin'),('thighB','shinB')):
            P,K=B[a+n][1],B[b+n][1]; tube([P,((P[0]+K[0])/2+.1,(P[1]+K[1])/2,(P[2]+K[2])/2+.12*s),K],.12,'ch',a+n,seg=8,r2=.08,sub=4); sph(.1,K,'c2',b+n,u=9,v=7); F=(K[0]+.55,K[1]-.95,K[2]-.65*s); tube([K,(K[0]+.4,K[1]-.35,K[2]-.05*s),F],.085,'ch',b+n,seg=7,r2=.03,sub=4); spike(F,(.4,-.6,-.7*s),.045,.38,'bn',b+n,bend=(.05,0,-.08*s),seg=5)
            for k in range(3): spike((K[0]+.16*k+.08,K[1]-.12-.2*k,K[2]-.06*s*k),(.5,-.2,-1*s),.03,.24,'bn',b+n,seg=5)
        for k in range(3): x=.6-.55*k; tube([(x,-.35,.15*s),(x-.1,-.9,.28*s),(x-.35,-1.35-.2*(k%2),.2*s)],.04,'me','chest',seg=6,r2=.01,sub=4)
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.018; kit.AOD=.35; wmats(); material('eg','#8a9a22',0,.16,wearAmt=0,grime=.55,bump=.8,organic=1,seed=11,cell=3.2,vein='#3c1408',dust='#2a1204',emis=.3)
    alles()
    if a[0]=='back': finish('ktlib',B,size=1024,samples=6,margin=.002,lod=.18,full=.6,scale=SC); sys.exit()
    m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4); cam,tgt,ln={'a':((9,6.5,9),(-1.0,-.2,0),44),'k':((7.5,2.2,3.0),(1.0,.0,0),60),'s':((-9,6,8),(-1.6,-.2,0),44)}[m]; preview(a[1],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=10,res=(620,520),mood=1)
