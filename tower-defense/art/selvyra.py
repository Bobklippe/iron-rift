"""Matriarchin Sel'Vyra: Schicksalsweberin auf acht Stelzen, Porzellanmaske, Nadelkranz mit Netzen, Witwenleib.
python selvyra.py h|s|n bild.png [a|k|s]  |  python selvyra.py back
h Harfenbogen · s Schicksalsspindel (Doppelglaive) · n Netzwerfer"""
from arinf import *
from mathutils import Vector
SC=.5
def two(S_,W,l1,l2,pole):
    S_,W=V3(S_),V3(W); d=W-S_; D=min(np.linalg.norm(d),(l1+l2)*.985); d/=np.linalg.norm(d); p=V3(pole); p=p-d*np.dot(p,d); p/=np.linalg.norm(p); c=(l1*l1+D*D-l2*l2)/(2*l1*D); return S_+d*l1*c+p*l1*math.sqrt(max(0,1-c*c))
GR=V3((1.35,3.75,.8)); GL=V3((2.0,4.2,-.55)); D0=(GL-GR)/np.linalg.norm(GL-GR); LEN=np.linalg.norm(GL-GR)
E0=V3((1,0,0))-D0*D0[0]; E0/=np.linalg.norm(E0); N0=np.cross(D0,E0); X=lambda t,e=0,n=0:tuple(GR+D0*t+E0*e+N0*n)
SHR=(.55,4.85,.72); SHL=(.55,4.85,-.72); WRR=GR+V3((-.24,.02,.08)); WRL=GL+V3((-.24,-.06,-.1)); ER=two(SHR,WRR,.98,1.02,(-.5,-.8,.9)); EL_=two(SHL,WRL,.98,1.02,(-.4,-.9,-.9))
B={'root':(None,(0,0,0)),'hips':('root',(0,2.35,0)),'spine':('hips',(.62,2.95,0)),'chest':('spine',(.62,3.75,0)),'neck':('chest',(.6,5.0,0)),'head':('neck',(.66,5.4,0)),'chR':('head',(1.02,5.3,.14)),'chL':('head',(1.02,5.3,-.14)),'kra':('chest',(.25,4.85,0)),
 'tail1':('hips',(-.95,2.55,0)),'tail2':('tail1',(-2.5,3.05,0)),'ko':('tail2',(-3.55,2.35,0)),'veR':('hips',(-.1,2.5,.75)),'vfR':('veR',(-.35,1.75,1.05)),'veL':('hips',(-.1,2.5,-.75)),'vfL':('veL',(-.35,1.75,-1.05)),
 'armUR':('chest',SHR),'armLR':('armUR',tuple(ER)),'handR':('armLR',tuple(WRR)),'armUL':('chest',SHL),'armLL':('armUL',tuple(EL_)),'handL':('armLL',tuple(WRL)),'wpn':('chest',tuple(GR)),'sai':('wpn',tuple(GR))}
UP=1.24; UC=V3((.6,2.7,0)); UD=V3((.1,.12,0)); uf=lambda p:tuple(UC+(V3(p)-UC)*UP+UD)
_low={'root','hips','tail1','tail2','ko','veR','vfR','veL','vfL'}
B={k:(a,p if k in _low else uf(p)) for k,(a,p) in B.items()}
def up(f):
    n0=len(parts); f()
    for i in range(n0,len(parts)):
        o,sm,w=parts[i]
        for v in o.data.vertices: v.co=kit.C@Vector(uf(tuple(kit.C.inverted()@v.co)))
        if callable(w): parts[i]=(o,sm,lambda x,y,z,w=w:w(*((V3((x,y,z))-UC-UD)/UP+UC)))
AL=[30,66,110,148]; RK=[2.55,2.3,2.3,2.6]; RF=[4.75,4.3,4.3,4.9]; KY=[3.55,3.15,3.1,3.45]
def lq(i,s,r,y): a=math.radians(AL[i]); return (.1+r*math.cos(a),y,s*r*math.sin(a))
for i in range(4):
    for s,n in((1,'R'),(-1,'L')): B[f'la{n}{i}']=('hips',lq(i,s,.7,2.3)); B[f'lb{n}{i}']=(f'la{n}{i}',lq(i,s,RK[i],KY[i])); B[f'lc{n}{i}']=(f'lb{n}{i}',lq(i,s,RF[i]-.12,.55))
def tmats():
    amats(); material('po','#d8d0cc',0,.16,wear='#ffffff',wearAmt=.3,grime=.55,bump=.12,seed=21,dust='#2a1830'); material('vl','#241036',0,.55,wear='#6a4a9a',wearAmt=.3,grime=.4,bump=.5,seed=23,dust='#08040c'); material('rt','#4a0818',.1,.3,wear='#a83048',wearAmt=.35,grime=.4,bump=.4,seed=22,dust='#0c0206')
def stelzen():
    for i in range(4):
        for s,n in((1,'R'),(-1,'L')):
            a,b,c=f'la{n}{i}',f'lb{n}{i}',f'lc{n}{i}'; q=lambda r,y:lq(i,s,r,y); K,F,Y=RK[i],RF[i],KY[i]; f=1.12 if i in(0,3) else 1; side=V3((-math.sin(math.radians(AL[i])),0,s*math.cos(math.radians(AL[i]))))
            sph(.3*f,q(.7,2.3),'dk',a,u=16,v=11); torus(.27*f,.05,q(.84,2.52),'br',a,seg=18,ring=6)
            loft([q(.64,2.22),q(.95,2.3+(Y-2.3)*.32),q(1.6,2.3+(Y-2.3)*.74),q(K,Y)],[(.2*f,.2*f),(.34*f,.24*f),(.26*f,.19*f),(.14*f,.13*f)],'ch',a,seg=14)
            m1,m2=V3(q(1.02,2.35+(Y-2.3)*.4)),V3(q(1.72,2.35+(Y-2.3)*.84)); fin([tuple(m1+V3((0,.32,0))),tuple(m2+V3((0,.22,0))),q(K-.05,Y+.28)],[tuple(m1+side*.36),tuple(m2+side*.27),tuple(V3(q(K-.02,Y))+side*.2)],.08,'pl',a,nu=10,nv=4,edge=.25); fin([tuple(m1+V3((0,.32,0))),tuple(m2+V3((0,.22,0))),q(K-.05,Y+.28)],[tuple(m1-side*.36),tuple(m2-side*.27),tuple(V3(q(K-.02,Y))-side*.2)],.08,'pl',a,nu=10,nv=4,edge=.25)
            tube([tuple(m1+V3((0,.36,0))),tuple(m2+V3((0,.27,0))),q(K-.02,Y+.33)],.035,'gl',a,seg=6,sub=4)
            sph(.2*f,q(K,Y),'dk',b,u=16,v=11); [sph(.075*f,tuple(V3(q(K,Y))+side*.17*f*z),'gl',b,u=10,v=7) for z in(1,-1)]; spike(q(K,Y+.05),tuple(V3(q(1,0))*V3((.45,0,.45))+V3((0,1,0))),.11*f,.7*f,'st',b,seg=7)
            n1,n2=q(K+(F-K)*.24,Y-.55),q(K+(F-K)*.6,Y*.52)
            loft([q(K,Y),n1,n2,q(F-.12,.55)],[(.16*f,.14*f),(.25*f,.15*f),(.17*f,.11*f),(.075*f,.065*f)],'ch',b,seg=14); torus(.17*f,.04,n1,'br',b,seg=14,ring=5,rot=(0,0,0))
            o=V3(q(1,0)); o[1]=0; o/=np.linalg.norm(o); fin([q(K+.05,Y+.12),tuple(V3(n1)+o*.36+V3((0,.1,0))),tuple(V3(n2)+o*.24),q(F-.02,.75)],[q(K+.04,Y-.05),tuple(V3(n1)+o*.12),tuple(V3(n2)+o*.08),q(F-.1,.7)],.06,'st',b,nu=14,nv=3,edge=.08,tipth=.2)
            [spike(tuple(V3(n1)*(1-t)+V3(n2)*t+o*.3*(1-t*.5)),tuple(o+V3((0,-.6,0))),.045,.26,'st',b,seg=5) for t in(.15,.5,.85)]
            sph(.1*f,q(F-.12,.55),'br',c,u=12,v=9); spike(q(F-.12,.58),tuple(V3(q(F+.04,0))-V3(q(F-.12,.55))),.09*f,.62,'st',c,seg=9); spike(q(F-.14,.4),tuple(V3(q(F+.35,.05))-V3(q(F-.14,.4))),.04*f,.26,'st',c,seg=5)
def rumpf():
    G=Hull([E(-1.05,2.45,.25,.3,.42),E(-.6,2.5,.48,.5,.78),E(0,2.52,.55,.55,.95),E(.6,2.5,.5,.5,.85),E(1.05,2.4,.32,.38,.55),E(1.3,2.32,.12,.16,.22)]); G.body('ch','hips',sub=6); G.plate(.5,2.2,.15,1.7,'pl','hips',th=.11,off=.06,nu=10); G.plate(2.5,3.8,.25,1.6,'pl','hips',th=.1,off=.06,nu=8); G.trim(2.35,0,2.6,'hips',w=.09,th=.1,o=.08,mat='br'); runes(G,[(1.0,2.0),(2.9,1.9)],'hips',.045)
    for s in S2:
        for k in range(3): spike(tuple(G.S(.7+1.3*k,1.0,s)),(-.4,1,.5*s),.07,.42-.06*k,'st','hips',seg=6)
        # Fresszangen vorn am Spinnenleib
        tube([(1.15,2.3,.26*s),(1.6,2.2,.4*s),(1.85,1.75,.32*s),(1.7,1.3,.12*s)],.12,'fa','hips',seg=10,r2=.014,sub=6); sph(.06,(1.55,2.27,.42*s),'gl','hips',u=9,v=7)
def brust():
    # Rumpf: schmale Taille, Harnisch aus Porzellan ueber dunklem Chitin
    def wt(x,y,z):
        return ('hips','spine',cl_((y-2.7)/.45)) if y<3.35 else ('spine','chest',cl_((y-3.45)/.5))
    with W_(wt): loft([(.5,2.35,0),(.62,2.8,0),(.66,3.25,0),(.6,3.85,0),(.52,4.5,0),(.55,4.9,0),(.62,5.15,0)],[(.42,.5),(.27,.31),(.26,.33),(.4,.52),(.42,.66),(.27,.36),(.15,.16)],'ch','spine',seg=20,sub=5)
    for k in range(5): y=2.72+.17*k; torus(.335+.012*k,.045,(.64,y,0),'br' if k%2 else 'rt','spine',seg=24,ring=6,sc=(.86,1,1.02))
    fin([(1.02,4.62,-.42),(1.1,4.72,0),(1.02,4.62,.42)],[(.93,3.5,-.16),(1.0,3.35,0),(.93,3.5,.16)],.09,'po','chest',nu=14,nv=9,bulge=(.13,0,0)); fin([(1.14,4.45,-.05),(1.14,4.45,.05)],[(1.12,3.55,-.03),(1.12,3.55,.03)],.05,'gl','chest',nu=3,nv=8,bulge=(.13,0,0))
    for s in S2:
        for k in range(3): fin([(.98-.05*k,4.3-.28*k,.34*s),(.72,4.25-.28*k,(.66-.05*k)*s),(.3,4.2-.28*k,(.6-.05*k)*s)],[(1.0-.05*k,4.05-.28*k,.28*s),(.72,3.98-.28*k,(.62-.06*k)*s),(.28,3.95-.28*k,(.55-.06*k)*s)],.07,'po' if k==0 else 'pl','chest',nu=10,nv=3,edge=.2)
        # Schulterplatten in Schuppen, Nadeln nach oben
        for k in range(4): fin([(.05,5.05-.2*k,(.72+.13*k)*s),(.55,5.2-.2*k,(.86+.15*k)*s),(1.05,5.02-.2*k,(.72+.13*k)*s)],[(.0,4.78-.2*k,(.95+.13*k)*s),(.55,4.86-.2*k,(1.14+.14*k)*s),(1.1,4.76-.2*k,(.95+.13*k)*s)],.075,('po','pl','rt','pl')[k],'chest',nu=12,nv=4,edge=.25)
        [spike((.25+.28*k,5.12,(.82+.03*k)*s),(-.25+.1*k,1,.75*s),.05,.62-.1*abs(k-1),'st','chest',seg=6) for k in range(3)]; sph(.075,(.62,5.0,1.08*s),'gl','chest',u=10,v=7)
def cl_(x): return max(0,min(1,x))
def kopf():
    loft([(.6,5.05,0),(.64,5.3,0),(.68,5.45,0)],[(.15,.15),(.13,.13),(.15,.16)],'dk','neck',seg=12); [torus(.15,.025,(.62,5.12+.1*k,0),'br','neck',seg=16,ring=5) for k in range(3)]
    H=Hull([E(.22,5.82,.12,.14,.14),E(.42,5.8,.34,.3,.3),E(.72,5.74,.38,.36,.36),E(.98,5.64,.28,.34,.29),E(1.12,5.56,.12,.2,.16)]); H.body('ch','head',sub=6)
    fin([(.8,6.2,-.33),(.98,6.27,0),(.8,6.2,.33)],[(1.1,5.12,-.07),(1.17,5.02,0),(1.1,5.12,.07)],.06,'po','head',nu=16,nv=14,bulge=(.2,0,0)); 
    for s in S2:
        for (y,z,r) in((5.78,.13,.07),(5.93,.2,.05),(5.64,.2,.045)): sph(r*1.35,(1.13-.25*z,y,z*s),'gz','head',u=14,v=10,sc=(.7,.8,1.2)); sph(r*.85,(1.19-.25*z,y,z*s),'gl','head',u=12,v=8,sc=(.6,.7,1.15))
        tube([(1.17,5.7,.12*s),(1.2,5.5,.13*s),(1.17,5.33,.1*s)],.012,'rt','head',seg=5,sub=4)
        tube([(1.02,5.32,.13*s),(1.2,5.22,.24*s),(1.3,5.02,.2*s),(1.22,4.86,.06*s)],.055,'fa','ch'+('R' if s>0 else 'L'),seg=8,r2=.01,sub=6)
        # Hoerner: vier Spinnenbeine als Krone
        tube([(.62,6.05,.24*s),(.5,6.45,.6*s),(.75,6.95,.72*s),(1.05,7.15,.5*s)],.075,'st','head',seg=8,r2=.012,sub=6); tube([(.42,6.0,.26*s),(.15,6.35,.75*s),(.2,6.85,1.05*s),(.45,7.1,1.0*s)],.065,'st','head',seg=8,r2=.012,sub=6)
        [tube([(.35-.05*k,5.95-.12*k,(.2+.05*k)*s),(.0-.05*k,5.7-.15*k,(.4+.06*k)*s),(-.2-.05*k,5.1-.15*k,(.45+.05*k)*s),(-.15,4.6-.12*k,(.4+.06*k)*s)],.045,'si','head',seg=6,r2=.015,sub=5) for k in range(3)]
    sph(.09,(1.02,6.1,0),'gl','head',u=12,v=8); torus(.1,.025,(1.02,6.1,0),'br','head',rot=(0,0,75),seg=16,ring=5)
def kranz():
    c=V3((.12,4.75,0)); n=13; P=[]
    for i in range(n):
        a=math.radians(-78+156*i/(n-1)); r=2.35+.35*(1 if i%2==0 else -.35)-.25*abs(i-6)/6; d=V3((-.42,math.cos(a),math.sin(a))); d/=np.linalg.norm(d); P.append((d,r)); spike(tuple(c+d*.35),tuple(d),.06 if i%2 else .075,r-.35,'st' if i%2 else 'br','kra',seg=7); 
        if i%2==0: sph(.07,tuple(c+d*(r*.62)),'gl','kra',u=9,v=7)
    for f in(.42,.6,.78,.93): # gespannte Netzbahnen, haengen zwischen den Nadeln durch
        for (d,r),(e,q) in zip(P,P[1:]): m=(d*r+e*q)/2*f*.93; tube([tuple(c+d*r*f),tuple(c+m),tuple(c+e*q*f)],.02,'si','kra',seg=5,sub=3)
    torus(.42,.07,tuple(c+V3((.02,.05,0))),'br','kra',rot=(0,0,68),seg=22,ring=7)
def leib():
    A=Hull([E(-.8,2.5,.2,.22,.25),E(-1.2,2.7,.6,.55,.68),E(-1.9,3.1,1.15,1.05,1.22),E(-2.75,3.3,1.38,1.28,1.45),E(-3.55,3.1,1.12,1.08,1.2),E(-4.15,2.75,.55,.6,.62),E(-4.4,2.6,.16,.2,.2)]); wt=lambda x,y,z:('tail1','tail2',cl_((-1.7-x)/1.1))
    with W_(wt):
        A.body('ch','tail1',sub=7); [A.plate(u,u+.55,0,1.55,'pl','tail1',th=.11,off=.07,nu=6) for u in(.9,3.75,4.5)]; [A.trim(u,0,3.2,'tail1',w=.07,th=.09,o=.06,mat='br') for u in(1.55,3.65)]; runes(A,[(1.9,1.5),(2.7,1.45),(3.4,1.5)],'tail1',.06)
        top=lambda x:3.24+1.4*math.sqrt(max(0,1-((x+2.72)/1.75)**2))
        for q in(1,-1): fin([(-2.72+.04*q,top(-2.72)+.05,.07),(-2.72+.04*q,top(-2.72)+.07,-.07)],[(-2.72+.95*q,top(-2.72+.95*q)+.03,.5),(-2.72+.95*q,top(-2.72+.95*q)+.05,-.5)],.09,'gl','tail1',nu=6,nv=8,bulge=(0,.12,0)); fin([(-2.72+.0*q,top(-2.72)+.02,.16),(-2.72,top(-2.72)+.04,-.16)],[(-2.72+1.08*q,top(-2.72+1.08*q)-.03,.64),(-2.72+1.08*q,top(-2.72+1.08*q)-.01,-.64)],.08,'rt','tail1',nu=6,nv=8,bulge=(0,.11,0))
        for s in S2:
            for k in range(5): p=A.S(1.75+.42*k,1.05,s); N=A.N(1.75+.42*k,1.05,s); spike(tuple(p),tuple(N+V3((-.5,.3,0))),.08,.6-.08*abs(k-2),'st','tail1',seg=7)
            for k in range(4): p=A.S(1.9+.45*k,2.35,s); N=A.N(1.9+.45*k,2.35,s); sph(.16-.02*k,tuple(p+N*.03),'bl','tail1',u=14,v=10); torus(.17-.02*k,.03,tuple(p+N*.06),'br','tail1',rot=(90-30*s,0,0),seg=16,ring=5)
        for a in range(4): c,q=math.cos(a*1.57+.78),math.sin(a*1.57+.78); tube([(-4.2,2.65+.14*c,.14*q),(-4.6,2.5+.22*c,.22*q),(-4.9,2.4+.1*c,.1*q)],.1,'pl','tail2',seg=9,r2=.03,sub=4)
        sph(.09,(-4.85,2.42,0),'gl','tail2',u=10,v=7)
    # Kokons der Beute, haengen am Hinterleib
    for z,x,l in((.5,-3.5,1.15),(-.55,-3.25,.95),(.05,-4.0,.8)):
        tube([(x,2.4,z*.8),(x-.03,2.1,z)],.022,'si','ko',seg=5,sub=3); loft([(x-.03,2.12,z),(x,1.95,z),(x+.02,1.7,z),(x,2.0-l,z),(x-.02,1.9-l,z)],[.05,(.17,.17),(.21,.2),(.13,.13),.03],'si','ko',seg=10); bigskull((x+.13,1.82,z),.13,'ko','bo' if 0 else 'po',pitch=-20,horns=False,jaw=False); [torus(.2-.03*abs(k-1),.018,(x+.01,1.78-.2*k,z),'si','ko',rot=(12*(-1)**k,0,8),seg=14,ring=4) for k in range(3)]
    # zerrissene Seidenschleier an den Flanken
    for s,n in((1,'R'),(-1,'L')):
        with W_(lambda x,y,z:('ve'+n,'vf'+n,cl_((2.1-y)/.7))):
            for k in range(3): x=.35-.55*k; fin([(x+.24,2.45,.8*s),(x-.26,2.45,.82*s)],[(x+.1-.25*k,.95+.2*k,(1.35+.05*k)*s),(x-.45-.2*k,.75+.25*k,(1.32+.05*k)*s)],.02,'vl' if k!=1 else 'rt','ve'+n,nu=5,nv=10,bulge=(-.08,0,.1*s)); [tube([(x+.2-.2*j,1.1,1.28*s),(x+.0-.25*j,.7,1.36*s),(x-.1-.25*j,.35+.1*j,1.38*s)],.014,'si','ve'+n,seg=5,sub=3) for j in range(3)]
def hand(n,W,G):
    H_='hand'+n; u=V3(W)-G; u-=D0*np.dot(u,D0); u/=np.linalg.norm(u); v=np.cross(D0,u); R1=.13
    sph(.15,tuple((V3(W)+G)/2+u*.05),'ch',H_,sc=(1,.85,1.05),u=12,v=9)
    for k in range(4):
        c=G+D0*(-.17+.11*k); P=[tuple(c+(u*math.cos(a)+v*math.sin(a))*(R1+.03*math.sin(i))) for i,a in enumerate(math.radians(q) for q in(10,65,125,185,235))]; tube(P,.045,'ch',H_,seg=7,r2=.034,sub=4); q=V3(P[-1]); spike(tuple(q),tuple(u*.5-v*.9),.034,.3,'st',H_,seg=6)
    P=[tuple(G-D0*.22+(u*math.cos(a)+v*math.sin(a))*R1) for a in(math.radians(q) for q in(-10,-70,-130))]; tube(P,.05,'ch',H_,seg=7,r2=.035,sub=4); spike(P[-1],tuple(-u*.4-v*.3-D0*.2),.034,.24,'st',H_,seg=6)
def arme():
    for n,S_,E1,W,G,s in(('R',SHR,ER,WRR,GR,1),('L',SHL,EL_,WRL,GL,-1)):
        S_,E1,W=V3(S_),V3(E1),V3(W); U,L_='armU'+n,'armL'+n; q=lambda a,b,t:tuple(a+(b-a)*t)
        sph(.23,tuple(S_),'dk',U,u=14,v=10); loft([tuple(S_),q(S_,E1,.35),q(S_,E1,.8),tuple(E1)],[(.19,.18),(.18,.17),(.12,.12),.11],'ch',U,seg=12); sph(.13,tuple(E1),'dk',L_,u=12,v=9); f=(W-E1)/np.linalg.norm(W-E1); d=(E1-S_)/np.linalg.norm(E1-S_)
        loft([tuple(E1),q(E1,W,.3),q(E1,W,.75),tuple(W)],[.11,(.16,.15),.11,.085],'ch',L_,seg=12); spike(tuple(E1),tuple(d-f*.6),.08,.55,'st',L_,seg=7)
        o=np.cross(f,V3((0,1,0))); o/=np.linalg.norm(o); up=np.cross(o,f)
        for k,t in enumerate((.2,.42,.64)): c=E1+(W-E1)*t; r=.21-.025*k; fin([tuple(c+o*r+up*.05-f*.12),tuple(c+up*(r+.1)-f*.13),tuple(c-o*r+up*.05-f*.12)],[tuple(c+o*(r+.03)+up*.05+f*.13),tuple(c+up*(r+.16)+f*.17),tuple(c-o*(r+.03)+up*.05+f*.13)],.05,('po','pl','po')[k],L_,nu=9,nv=3,edge=.25)
        sph(.05,tuple(E1+(W-E1)*.85+up*.13),'gl',L_,u=9,v=7); [torus(.2-.015*k,.03,q(S_,E1,.3+.22*k),'br',U,seg=14,ring=5) for k in range(3)]; hand(n,W,G)
        # lange Aermel aus Netzseide
        for k in range(3): c=E1+(W-E1)*(.05+.18*k); fin([tuple(c+o*.08),tuple(c-o*.08)],[tuple(c+o*.05-up*(.75-.12*k)-f*.25),tuple(c-o*.05-up*(.7-.1*k)-f*.3)],.015,'si',L_,nu=3,nv=6)
def bogen():
    b='wpn'; T=LEN; g=T+.02 # Pfeil laeuft entlang D0, Bogenarme entlang N0 (steht im Spiel aufrecht)
    lathe([(0,-.3),(.1,-.28),(.12,0),(.1,.28),(0,.3)],X(g),'rt',b,seg=14,rot=(0,0,0)); sph(.17,X(g+.12),'br',b,u=14,v=10); sph(.09,X(g+.27),'gl',b,u=12,v=8)
    for s in S2:
        P=[X(g+.05,0,.12*s),X(g+.4,0,.75*s),X(g+.35,0,1.55*s),X(g-.2,0,2.25*s),X(g-.75,0,2.6*s),X(g-.7,0,2.95*s)]; tube(P,.15,'ch',b,seg=12,r2=.03,sub=7)
        fin([X(g+.2,0,.3*s),X(g+.62,0,.85*s),X(g+.58,0,1.6*s),X(g+.02,0,2.35*s)],[X(g+.12,0,.3*s),X(g+.42,0,.85*s),X(g+.36,0,1.55*s),X(g-.18,0,2.24*s)],.09,'po',b,nu=18,nv=3,edge=.12,tipth=.3); [spike(X(g+.55-.1*k,0,(.7+.42*k)*s),tuple(D0+N0*.5*s),.055,.42-.05*k,'st',b,seg=6) for k in range(4)]; [torus(.16-.02*k,.035,X(g+.36-.02*k,0,(.6+.5*k)*s),'br',b,seg=14,ring=5) for k in range(3)]
        for k in range(3): tube([X(g+.3-.06*k,0,(.55+.42*k)*s),X(g-.35-.08*k,0,(.4+.42*k)*s)],.012,'gl' if k==1 else 'si',b,seg=5,sub=2) # Harfensaiten
        tube([X(g-.35,0,.4*s),X(g-.43,0,.82*s),X(g-.51,0,1.24*s),X(g-.72,0,2.6*s)],.018,'si',b,seg=5,sub=3)
        wt=lambda x,y,z,s=s:('wpn','sai',cl_(1-abs(float(np.dot(V3((x,y,z))-GR,N0)))/2.6))
        with W_(wt): tube([X(g-.74,0,2.62*s),X((g-.74)*.5,0,1.31*s),X(0,0,.03*s)],.022,'gl',b,seg=6,sub=6)
    # Giftnadel auf der Sehne
    lathe([(0,-.12),(.05,-.1),(.045,0),(.05,.5),(.075,1.55),(.06,2.1),(0,2.75)],X(0),'st','sai',rot=ROT,seg=10); [torus(.075,.02,X(1.5+.14*k),'gl','sai',rot=ROT,seg=12,ring=5) for k in range(4)]
    for k in range(3): a=2.094*k; w=E0*math.cos(a)+N0*math.sin(a); fin([tuple(GR+D0*.05+w*.05),tuple(GR+D0*.45+w*.05)],[tuple(GR-D0*.12+w*.2),tuple(GR+D0*.2+w*.2)],.015,'rt','sai',nu=3,nv=3)
from mathutils import Vector as VV
ROT=tuple(math.degrees(a) for a in VV((0,1,0)).rotation_difference(VV(tuple(D0))).to_euler())
def spindel():
    b='wpn'; T=LEN; c=T/2; tube([X(c-2.9),X(c),X(c+2.9)],.085,'rt',b,seg=12,sub=6); [torus(.1,.03,X(c-2.4+.4*k),'br',b,rot=ROT,seg=14,ring=5) for k in range(13)]
    # Spindelkern mit aufgewickeltem Schicksalsfaden
    for s in S2: lathe([(0,0),(.3,.02),(.33,.08),(.12,.14),(0,.16)],X(c+.38*s-.08),'br',b,rot=ROT,seg=22)
    lathe([(.1,-.3),(.24,-.24),(.28,0),(.24,.24),(.1,.3)],X(c),'si',b,rot=ROT,seg=22); [torus(.27-.05*abs(k)/2,.018,X(c+.08*k),'gl',b,rot=ROT,seg=20,ring=4) for k in(-2,-1,0,1,2)]
    for s in S2: # Sichelklinge an jedem Ende, gegenlaeufig
        L=[X(c+s*2.35,-.05*s),X(c+s*2.9,.05*s),X(c+s*3.6,.12*s),X(c+s*4.3,.5*s),X(c+s*4.75,1.15*s)]; C_=[X(c+s*2.25,.55*s),X(c+s*2.9,.85*s),X(c+s*3.55,.95*s),X(c+s*4.15,1.05*s),X(c+s*4.72,1.25*s)]
        fin(L,C_,.12,'st',b,nu=26,nv=8,edge=.08,tipth=.2); tube([X(c+s*2.3,.6*s),X(c+s*2.9,.9*s),X(c+s*3.55,1.0*s),X(c+s*4.15,1.09*s),X(c+s*4.72,1.27*s)],.035,'gl',b,seg=7,sub=6,r2=.012); fin([X(c+s*2.3,-.12*s),X(c+s*2.9,-.02*s),X(c+s*3.6,.05*s)],[X(c+s*2.3,.2*s),X(c+s*2.9,.3*s),X(c+s*3.6,.32*s)],.18,'pl',b,nu=12,nv=3,edge=.2)
        [spike(X(c+s*(2.5+.4*k),-.04*s),tuple(-E0*s+D0*.4*s),.06,.42-.08*k,'st',b,seg=6) for k in range(3)]; sph(.13,X(c+s*2.3),'po',b,u=14,v=10); sph(.075,X(c+s*2.3,.0,.1),'gl',b,u=9,v=7); [tube([X(c+s*2.2,0,.05*j),X(c+s*2.15,-.5*s,.2*j),X(c+s*2.3,-1.0*s,.15*j)],.018,'si',b,seg=5,sub=4) for j in(1,-1)]
C0=(GR+GL)/2; Y=lambda x,y=0,z=0:(C0[0]+x,C0[1]+y,C0[2]+z)
def netzer():
    b='wpn'; tube([X(-.3),X(0),X(LEN),X(LEN+.3)],.08,'rt',b,seg=10,sub=3); [sph(.12,X(t),'br',b,u=10,v=8) for t in(-.32,LEN+.32)]
    lathe([(0,-1.2),(.18,-1.18),(.3,-1.0),(.34,-.5),(.3,.1),(.24,.5),(.3,.9),(.34,1.0),(.28,1.02),(.2,.8)],Y(0),'pl',b,rot=(0,0,-90),seg=26); [torus(.33-.02*k,.045,Y(-.85+.45*k),'br',b,rot=(0,0,90),seg=24,ring=6) for k in range(4)]
    # Spule quer im Schaft, Faden laeuft nach vorn
    for s in S2: lathe([(0,0),(.5,.01),(.52,.06),(.2,.1),(0,.11)],Y(-.45,.42,.26*s-.05),'st',b,rot=(90,0,0),seg=26); sph(.1,Y(-.45,.42,.36*s),'gl',b,u=12,v=8); tube([Y(-.2,.65,.12*s),Y(.3,.5,.1*s),Y(.95,.12,.05*s)],.016,'si',b,seg=5,sub=4)
    lathe([(.2,-.22),(.4,-.18),(.43,0),(.4,.18),(.2,.22)],Y(-.45,.42,0),'si',b,rot=(90,0,0),seg=24)
    for i in range(8): # Spinnenfinger spannen das Netz an der Muendung
        a=2*math.pi*(i+.5)/8; c,q=math.cos(a),math.sin(a); tube([Y(.9,.3*c,.3*q),Y(1.25,.62*c,.62*q),Y(1.75,.82*c,.82*q),Y(2.1,.6*c,.6*q)],.07,'ch',b,seg=8,r2=.014,sub=6); sph(.055,Y(1.72,.82*c,.82*q),'gl',b,u=8,v=6); tube([Y(.95,.34*c,.34*q),Y(1.28,.7*c,.7*q),Y(1.72,.9*c,.9*q)],.035,'st',b,seg=6,sub=4,r2=.02)
        e=2*math.pi*(i+1.5)/8
        for r,x in((.25,1.45),(.5,1.55),(.74,1.68)): m=(a+e)/2; tube([Y(x,r*c,r*q),Y(x-.03,r*.88*math.cos(m),r*.88*math.sin(m)),Y(x,r*math.cos(e),r*math.sin(e))],.014,'si' if r!=.5 else 'gl',b,seg=5,sub=3)
        tube([Y(1.4,0,0),Y(1.55,.5*c,.5*q),Y(1.72,.8*c,.8*q)],.014,'si',b,seg=5,sub=3)
    sph(.15,Y(1.38),'gl',b,u=14,v=10); bigskull(Y(-1.25,.02),.24,b,'po',pitch=180,horns=False,jaw=False)
def koerper():
    stelzen(); rumpf(); leib()
    for f in(brust,kopf,kranz,arme): up(f)
P_={'h':bogen,'s':spindel,'n':netzer}
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.02; kit.AOD=.35; tmats()
    if a[0]=='back':
        for k,f in(('b',koerper),('h',bogen),('s',spindel),('n',netzer)):
            n0=len(parts); (f if k=='b' else lambda:up(f))()
            for o,_,_ in parts[n0:]: o['var']=k
        finish('selvyra',B,size=2048,samples=6,margin=.002,lod=.18,full=.62,variants='bhsn',scale=SC); sys.exit()
    koerper(); up(P_[a[0]]); m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4)
    cam,tgt,ln={'a':((15,9,10),(-.4,3.3,0),54),'k':((8.5,7,4.5),(.8,5.0,0),66),'s':((-12,10,11),(-1,3.4,0),52)}[m]; preview(a[1],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=10,res=(640,640),mood=1)
