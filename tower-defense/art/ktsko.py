"""Brutkoloss: breiter Riesenskorpion, der Ruecken eine Traube aus Eiersaecken, rechte Schere uebergross, Stachelschwanz hoch ueber dem Kopf.
python ktsko.py v bild.png [a|k|s]   Vorschau   |   python ktsko.py back"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ktwar import *
import kit,shapes
from ktinf import chain,W_,lp_,egg
SC=.86
TL=[(-3.0,2.7,0),(-4.3,3.5,0),(-5.1,5.0,0),(-4.9,6.7,0),(-3.8,7.9,0),(-2.3,8.2,0),(-1.0,7.6,0)]
B={'root':(None,(0,0,0)),'hips':('root',(-1.0,2.3,0)),'spine':('hips',(.2,2.4,0)),'chest':('spine',(1.2,2.4,0)),'head':('chest',(2.3,2.2,0)),'jaw':('head',(2.7,1.8,0))}
for i in range(6): B['tail%d'%(i+1)]=('hips' if i==0 else 'tail%d'%i,TL[i])
SH=(1.7,2.25,1.45); EL=(2.9,3.2,2.95); WR=(4.5,2.7,2.85); CK={1:1.3,-1:.95}
H3=[((1.0,2.0,1.5),52),((-.4,2.0,1.65),92),((-1.8,2.0,1.45),132)]; KN,FT=(1.75,1.35),(3.1,-1.95)
fp=lambda s:(WR[0]+1.35*CK[s],WR[1]+.25*CK[s],(WR[2]+.5*CK[s])*s)
for s,n in((1,'R'),(-1,'L')):
    m=lambda p:(p[0],p[1],p[2]*s)
    B['armU'+n]=('chest',m(SH)); B['armL'+n]=('armU'+n,m(EL)); B['hand'+n]=('armL'+n,m(WR)); B['fin'+n]=('hand'+n,fp(s))
    for q,h in zip(('','2','3'),H3): B['thigh'+n+q]=('hips',m(h[0])); B['shin'+n+q]=('thigh'+n+q,lp_(h,KN,s)); B['foot'+n+q]=('shin'+n+q,lp_(h,FT,s))
def bw(x,y,z):
    if x<-2.6: return('hips','tail1',min(1,(-2.6-x)/.6))
    if x>.9: return('spine','chest',min(1,(x-.9)/.6))
    return('hips','spine',max(0,min(1,(x+.5)/.9)))
def legs():
    for s,n in((1,'R'),(-1,'L')):
        for q,((x,y,z),a) in zip(('','2','3'),H3):
            k0=len(parts); leg('L_',KN,FT,.42,barb=3); a=math.radians(a); co,si=math.cos(a),math.sin(a)
            for o,_,_ in parts[k0:]:
                for v in o.data.vertices: X,Z,Y=v.co.x,-v.co.y,v.co.z; v.co=(x+X*co-Z*si,-(z+X*si+Z*co)*s,y+Y)
                if s<0: o.data.flip_normals()
                o['bone']={'L_a':'thigh','L_s':'shin','L_f':'foot'}[o['bone']]+n+q
def leib():
    H=Hull([E(-3.3,2.5,.4,.4,.6),E(-2.5,2.5,.85,.75,1.45),E(-1.2,2.5,1.1,.95,2.05,.1),E(.3,2.5,1.1,.95,2.15,.14),E(1.5,2.4,.9,.85,1.75,.12),E(2.4,2.2,.5,.5,1.1)])
    with W_(bw):
        H.body('me','hips',sub=4)
        for i in range(6): u=.3+i*.72; H.plate(u,min(5,u+.68),1.35,3.5,'ch' if i%2 else 'c2','hips',th=.2,off=.06,flare=.4,nu=6,skew=.15); frill(H,u+.08,1.5,3.2,3,'hips',.62,off=.34,r=.13)
        for i in range(5): glowseam(H,.95+i*.72,3.4,4.3,'hips',w=.1,n=3,o=.06)
        # Eiertraube, von Haut und Rippenspangen gehalten
        L=[(-1.0,3.95,0,1.0),(.25,3.75,.62,.78),(.3,3.8,-.72,.72),(-2.1,3.55,.7,.76),(-2.15,3.6,-.62,.8),(-.7,3.6,1.45,.62),(-.8,3.6,-1.45,.66),(1.05,3.4,.05,.58),(-.35,4.75,.45,.56),(-1.5,4.7,-.4,.6),(-2.9,3.2,.05,.52),(.95,3.15,1.15,.44),(1.0,3.15,-1.2,.42),(-1.9,3.2,1.5,.42),(-1.4,4.75,.55,.42),(-.5,4.8,-.5,.44)]
        for k,(x,y,z,r) in enumerate(L): egg((x,y,z),r,1 if z>=0 else -1,bw,k)
        for s in S2:
            for k in range(5): x=1.25-.95*k; h=[.7,1.5,2.0,1.6,.8][k]; tube([(x,2.9,1.75*s),(x-.15,3.2+.45*h,1.95*s),(x-.35,3.3+.8*h,1.35*s),(x-.45,3.35+.98*h,.55*s)],.17,'bn','hips',seg=8,r2=.03,sub=6); tube([(x-.1,2.9,1.7*s),(x-.35,3.9,1.3*s),(x-.7,3.7,.5*s)],.08,'me','hips',seg=6,r2=.03,sub=5)
            for k in range(6): x=1.4-.8*k; tube([(x,1.6,1.1*s),(x+.1,1.05,1.35*s),(x-.25,.7,1.5*s)],.1,'me','hips',seg=6,r2=.015,sub=4)
            fin([(2.5,2.9,.4*s),(1.7,3.2,1.5*s),(.6,3.0,2.2*s)],[(3.1,2.4,.9*s),(2.0,2.4,2.2*s),(.4,2.4,2.7*s)],.26,'ch','chest',nu=14,nv=5,bulge=(0,.2,.1*s)); [spike((2.5-.65*k,2.75,(1.35+.45*k)*s),(.35-.35*k,.25,1*s),.17,.85,'bn','chest',seg=7) for k in range(4)]
    # Kopf: tief sitzendes Kreismaul mit Zahnreihen, Augenreihe, riesige Kieferklauen
    sph(.95,(2.75,2.3,0),'ch','head',sc=(1.05,.7,1.15),u=24,v=16); fin([(2.0,2.95,-1.0),(2.4,3.2,0),(2.0,2.95,1.0)],[(3.5,2.5,-.6),(3.95,2.45,0),(3.5,2.5,.6)],.22,'c2','head',nu=14,nv=6,bulge=(0,.14,0))
    torus(.55,.2,(3.45,1.85,0),'me','head',rot=(0,0,-78),seg=22,ring=8,sc=(1,1,1.15)); sph(.52,(3.3,1.85,0),'cb','head',sc=(.5,1,1.15),u=16,v=12); sph(.18,(3.42,1.85,0),'gl','head',u=10,v=8)
    for R_,N_,l,r in((.52,16,.46,.075),(.34,11,.34,.06)):
        for i in range(N_): a=2*math.pi*i/N_; c,q=math.cos(a),math.sin(a); spike((3.55-.25*(.52-R_),1.85+R_*c,R_*1.15*q),(.9,-.75*c,-.75*q),r,l,'th','head',seg=5)
    for s,n in((1,'R'),(-1,'L')):
        for k in range(4): sph(.17-.025*k,(3.45-.22*k,2.72+.04*k,(.2+.24*k)*s),'gl','head',u=10,v=8)
        mandible((3.2,1.7,.55),1.7,'jaw',s,r=.28,open_=.7); mandible((3.3,1.45,.25),.9,'jaw',s,r=.14,open_=.45); spike((2.6,2.95,.6*s),(-.3,1,.6*s),.22,1.1,'bn','head',bend=(-.3,.1,0))
        # Scheren
        k=CK[s]; U,L_,H_,F='armU'+n,'armL'+n,'hand'+n,'fin'+n; S,E1,W=[(p[0],p[1],p[2]*s) for p in(SH,EL,WR)]; r=.46*(.8+.2*k)
        sph(r*1.5,S,'ch',U,u=16,v=11); tube([S,(2.2,3.0,2.3*s),E1],r,'me',U,seg=12,r2=r*.85,sub=5); fin([(1.4,2.9,1.7*s),(2.1,3.65,2.5*s),(2.9,3.8,3.0*s)],[(2.2,2.3,2.0*s),(2.7,2.75,2.75*s),(3.2,3.2,3.35*s)],.22,'ch',U,nu=12,nv=5,bulge=(0,.12,.12*s))
        sph(r*1.2,E1,'c2',L_,u=14,v=10); tube([E1,(3.7,3.2,3.1*s),W],r*.95,'me',L_,seg=12,r2=r*.8,sub=5); fin([(2.8,3.65,2.6*s),(3.7,3.8,2.7*s),(4.5,3.3,2.5*s)],[(2.9,3.2,3.5*s),(3.8,3.1,3.75*s),(4.6,2.7,3.5*s)],.22,'ch',L_,nu=12,nv=5,bulge=(0,.15,.1*s)); [spike((3.1+.55*i,3.65-.1*i,3.15*s),(-.2,1,.6*s),.15,.75,'bn',L_,seg=7) for i in range(3)]
        X=lambda a,b,c:(W[0]+a*k,W[1]+b*k,W[2]+c*k*s); sph(r*1.05,W,'c2',H_,u=14,v=10)
        sph(.95*k,X(.95,.1,.05),'ch',H_,sc=(1.15,.72,.95),u=24,v=16); fin([X(.1,.75,-.55),X(1.0,.95,-.2),X(1.9,.6,-.35)],[X(.1,.35,.75),X(1.0,.5,1.05),X(1.8,.25,.75)],.16*k,'c2',H_,nu=14,nv=5,bulge=(0,.12,0)); [spike(X(.45+.5*i,.82,.1),(-.3,1,.15*s),.15*k,.75*k,'bn',H_,seg=7) for i in range(3)]
        tube([X(1.3,.1,.55),X(1.7,.0,.75)],.2*k,'me',H_,seg=8,r2=.12*k,sub=3)
        def finger(P,Q,b,sg):
            fin(P,Q,.3*k,'bn',b,nu=20,nv=6,edge=.12,tipth=.25); fin([(p[0],p[1]+.05,p[2]) for p in P[:3]],[((p[0]*2+q[0])/3,(p[1]*2+q[1])/3,(p[2]*2+q[2])/3) for p,q in zip(P[:3],Q)],.4*k,'ch',b,nu=12,nv=5,edge=.4,tipth=.4); Bc=[V3(q) for q in Q]
            for i in range(7): p=cr(Bc,.3+2.4*i/6); spike(tuple(p),(.25,0,sg*s),.09*k,(.42-.035*i)*k,'bn',b,seg=6)
        finger([X(1.4,.1,-.75),X(2.4,.15,-.95),X(3.4,.05,-.55),X(4.0,-.05,.05)],[X(1.5,.1,-.2),X(2.4,.1,-.42),X(3.2,.0,-.22),X(3.98,-.06,.07)],H_,1)
        finger([X(1.35,.25,.85),X(2.4,.3,1.2),X(3.4,.15,.9),X(4.05,.0,.3)],[X(1.45,.2,.42),X(2.4,.2,.68),X(3.2,.08,.52),X(4.03,-.01,.28)],F,-1)
def tail():
    T=[V3(p) for p in TL]; bs=['tail%d'%(i+1) for i in range(6)]; f=lambda t:cr(T,t)
    with W_(chain(TL,bs)): tube(TL,.62,'me','tail1',seg=14,r2=.3,sub=5)
    for i in range(6):
        a,b=f(i+.12),f(i+.98); d=b-a; d/=np.linalg.norm(d); m=(a+b)/2; nn=V3((-d[1],d[0],0)); r=.68-.055*i; bn=bs[i]
        for s in S2:
            z=V3((0,0,s)); fin([tuple(a+nn*r*.9),tuple(m+nn*r*1.18),tuple(b+nn*r*1.05)],[tuple(a-nn*r*.35+z*r*1.05),tuple(m-nn*r*.3+z*r*1.25),tuple(b-nn*r*.3+z*r*1.0)],.17,'ch' if i%2 else 'c2',bn,nu=11,nv=5,bulge=tuple(nn*.12+z*.15)); spike(tuple(b+nn*r*.8+z*r*.45),tuple(nn+z*.5+d*.2),.13,.75-.05*i,'bn',bn,seg=7)
            if i in(1,2,3): p=m-nn*r*.75+z*r*.35; egg(tuple(p),.3-.03*i,s,lambda x,y,z,q=bn:(q,q,0),i)
    # Giftblase und Stachel
    e=T[6]; sph(.72,(-1.15,7.7,0),'eg','tail6',sc=(1.2,.95,.95),u=20,v=14); [torus(.7,.075,(-1.15,7.7,0),'sk','tail6',rot=(0,0,90+30*k),seg=20,ring=6) for k in(-1,0,1)]; fin([(-2.2,8.6,-.4),(-1.2,8.7,0),(-2.2,8.6,.4)],[(-.6,8.1,-.3),(-.2,7.9,0),(-.6,8.1,.3)],.16,'ch','tail6',nu=10,nv=5,bulge=(0,.1,0))
    tube([(-.6,7.6,0),(.35,7.35,0),(1.0,6.5,0),(1.1,5.3,0)],.36,'bn','tail6',seg=12,r2=.015,sub=8); [tube([(-.5,7.5,.3*s),(.15,7.2,.6*s),(.45,6.6,.5*s)],.12,'ch','tail6',seg=8,r2=.015,sub=5) for s in S2]; tube([(.95,6.6,0),(1.06,5.9,0),(1.1,5.35,0)],.06,'gl','tail6',seg=6,r2=.01,sub=3)
def alles(): leib(); tail(); legs()
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.03; kit.AOD=.45; wmats(); material('eg','#8a9a22',0,.16,wearAmt=0,grime=.55,bump=.8,organic=1,seed=11,cell=3.2,vein='#3c1408',dust='#2a1204',emis=.3)
    alles()
    if a[0]=='back': finish('ktsko',B,size=2048,samples=6,margin=.002,lod=.16,full=.6,scale=SC); sys.exit()
    m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4); cam,tgt,ln={'a':((20,11,13),(.4,3.5,0),42),'k':((14,5,5),(2.8,2.6,0),46),'s':((-16,12,14),(-.8,3.6,0),42)}[m]; preview(a[1],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=10,res=(700,600),mood=1)
