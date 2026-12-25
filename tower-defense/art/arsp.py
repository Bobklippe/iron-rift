"""Sondertruppen der Arachnae.
arsko Skorpion-Mech mit Laserstachel · arfl Flug-Spinnendrohne · arkra Reparatur-Krabbler (Heilerin) · artit Brutmutter: Festung auf Weberknecht-Stelzen
python arsp.py name v bild.png [a|k|s]   |   python arsp.py name   (backen; art/bake.sh name arsp name)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import arinf as AI
from arinf import *
import ktsko as KS
from ktinf import lp_,chain
rz=lambda d:math.degrees(math.atan2(d[1],d[0]))-90
def nrm(v): v=V3(v); return v/np.linalg.norm(v)
def ring(p,d,R,r,mat,b,seg=16,sc=(1,1,1)): return torus(R,r,tuple(p),mat,b,rot=(0,0,rz(d)),seg=seg,ring=6,sc=sc)
def bolzen(P,b,r=.05,mat='br'): [sph(r,tuple(p),mat,b,u=8,v=6) for p in P]
def sanduhr(p,l,w,b,mat='gl'):
    x,y,z=p; fin([(x+l,y,w),(x+l,y+.02,-w)],[(x+.02,y+.02,w*.16),(x+.02,y+.02,-w*.16)],.06,mat,b); fin([(x-.02,y+.02,w*.16),(x-.02,y+.02,-w*.16)],[(x-l,y,w),(x-l,y,-w)],.06,mat,b)
# ---------------------------------------------------------------- Skorpion-Mech
SB=dict(KS.B)
CKN=(1.05,.12,.42)
for s,n in((1,'R'),(-1,'L')): SB['fin'+n]=('hand'+n,(KS.WR[0]+CKN[0],KS.WR[1]+CKN[1],(KS.WR[2]+CKN[2])*s))
def skorpion():
    bw=KS.bw
    H=Hull([E(-3.2,2.45,.3,.35,.5),E(-2.5,2.5,.62,.6,1.05),E(-1.2,2.55,.8,.72,1.5,.1),E(.3,2.55,.82,.72,1.6,.14),E(1.5,2.45,.68,.66,1.35,.12),E(2.4,2.25,.4,.42,.85)])
    with W_(bw):
        H.body('ch','hips',sub=4)
        for i in range(6): u=.25+i*.74; H.plate(u,min(5,u+.66),0,2.5,'pl' if i%2 else 'ch','hips',th=.16,off=.1,flare=.25,nu=7); H.trim(u+.02,0,2.4,'hips',w=.05,th=.09,o=.13,mat='br' if i%2 else 'st')
        for i in range(5):
            for s in S2: p,q=H.S(.95+i*.74,2.75,s),H.S(1.15+i*.74,3.5,s); tube([tuple(p+H.N(.95+i*.74,2.75,s)*.06),tuple(q+H.N(1.15+i*.74,3.5,s)*.06)],.06,'gl','hips',seg=6,sub=3)
        for s in S2:
            tube([(1.4,2.95,1.0*s),(.2,3.25,1.25*s),(-1.4,3.2,1.2*s),(-2.7,2.8,.7*s)],.1,'cb','hips',seg=8,sub=6); [torus(.13,.035,(1.1-.8*k,3.08+.09*math.sin(k*.9),(1.1+.08*math.sin(k))*s),'st','hips',rot=(0,0,90),seg=12,ring=5) for k in range(5)]
            for k in range(3): cyl(.13,.1,.5,(-.2-.62*k,3.42,.62*s),'st','hips',rot=(18*s,0,18),seg=12); torus(.12,.03,(-.28-.62*k,3.66,.7*s),'gl','hips',rot=(18*s,0,18),seg=14,ring=5)
            for k in range(5): p=H.S(.7+k*.8,2.45,s); spike(tuple(p),(-.55,.35,1*s),.11,.75-.06*abs(k-1),'st','hips',seg=6)
    sanduhr((-.1,3.52,0),.55,.36,'spine')
    # Kopfpanzer mit acht Augen, Kieferzangen
    G=Hull([E(1.9,2.4,.3,.35,.8),E(2.5,2.5,.45,.4,.95),E(3.05,2.4,.36,.34,.72),E(3.45,2.25,.18,.2,.4)]); G.body('dk','head',sub=5); G.plate(.2,2.5,0,1.9,'pl','head',th=.12,off=.07,nu=9); G.trim(2.5,0,1.9,'head',w=.05,th=.09,o=.1,mat='br')
    for s,n in((1,'R'),(-1,'L')):
        for x,y,z,r in((3.42,2.42,.13,.13),(3.32,2.52,.36,.1),(3.1,2.68,.24,.085),(3.0,2.62,.55,.075)): sph(r,(x,y,z*s),'gl','head',u=12,v=8); torus(r*1.1,.03,(x-.03,y,z*s),'st','head',rot=(0,25*s,-75),seg=14,ring=5)
        tube([(3.1,2.1,.4*s),(3.6,2.0,.62*s),(4.0,1.8,.45*s),(4.15,1.6,.12*s)],.15,'st','jaw',seg=9,r2=.02,sub=6); [spike((3.5+.17*i,1.98-.09*i,(.52-.06*i)*s),(.35,-.2,-.9*s),.045,.2,'st','jaw',seg=5) for i in range(4)]
        spike((2.6,2.85,.55*s),(-.45,1,.35*s),.13,.95,'st','head',bend=(-.25,.1,0)); fin([(2.7,2.95,.1*s),(2.2,3.1,.55*s),(1.6,2.95,.95*s)],[(2.4,3.3,.12*s),(1.8,3.5,.7*s),(1.2,3.2,1.15*s)],.09,'pl','head',nu=9,nv=4,edge=.2)
    # Laufbeine: Kolbenschenkel, Klingenschienbein
    for s,n in((1,'R'),(-1,'L')):
        for q,h in zip(('','2','3'),KS.H3):
            a,b,c='thigh'+n+q,'shin'+n+q,'foot'+n+q; A,K,F=V3(h[0])*V3((1,1,s)),V3(lp_(h,KS.KN,s)),V3(lp_(h,KS.FT,s)); m=(A+K)/2; up=V3((0,1,0)); d=nrm(K-A); o=nrm(np.cross(d,V3((0,1,0))))
            sph(.36,tuple(A),'dk',a,u=16,v=11); torus(.36,.06,tuple(A+d*.12),'br',a,rot=(0,-math.degrees(math.atan2(d[2],d[0])),rz((1,d[1]))),seg=16,ring=6)
            loft([tuple(A),tuple(m+up*.1),tuple(K)],[(.2,.18),(.27,.22),(.17,.16)],'ch',a,seg=10); fin([tuple(A+up*.38+d*.1),tuple(m+up*.5),tuple(K+up*.3)],[tuple(A+up*.05+d*.1+V3((0,0,.3*s))),tuple(m+up*.12+V3((0,0,.34*s))),tuple(K+V3((0,0,.24*s)))],.12,'pl',a,nu=10,nv=5,bulge=(0,.06,.06*s))
            for w in(-1,1): tube([tuple(A-up*.16+o*.13*w+d*.2),tuple(K-up*.28+o*.11*w-d*.2)],.055,'st',a,seg=7,sub=2)
            sph(.27,tuple(K),'dk',b,u=14,v=10); sph(.12,tuple(K+up*.2+V3((0,0,.1*s))),'gl',b,u=10,v=7); M=(K*.55+F*.45); out=nrm(V3((K[0]-A[0],0,K[2]-A[2])))
            loft([tuple(K),tuple(K*.75+F*.25+out*.12),tuple(M+out*.05),tuple(F)],[(.17,.15),(.25,.17),(.16,.12),(.07,.07)],'ch',b,seg=10); fin([tuple(K+out*.24+up*.1),tuple(K*.7+F*.3+out*.42),tuple(M+out*.26),tuple(F+out*.06+up*.3)],[tuple(K+out*.02),tuple(K*.7+F*.3+out*.08),tuple(M),tuple(F+up*.35)],.1,'st',b,nu=14,nv=4,edge=.15)
            sph(.12,tuple(F),'dk',c,u=10,v=7); spike(tuple(F+up*.02),tuple(out*.18+V3((0,-1,0))),.12,.5,'st',c,seg=7); [spike(tuple(F+up*.05),tuple(out*.7*w+V3((0,-.75,0))+o*.4*w),.055,.42,'st',c,seg=5) for w in(-1,1)]
        # Scherenarme: Schwertklingen mit Saegezahnung
        U,L_,H_,FB='armU'+n,'armL'+n,'hand'+n,'fin'+n; S,E1,W=[V3((p[0],p[1],p[2]*s)) for p in(KS.SH,KS.EL,KS.WR)]
        sph(.5,tuple(S),'dk',U,u=16,v=11); loft([tuple(S),(2.2,2.95,2.3*s),tuple(E1)],[.27,.33,.24],'ch',U,seg=12); fin([(1.35,2.9,1.55*s),(2.1,3.55,2.35*s),(2.9,3.65,2.95*s)],[(2.0,2.35,2.0*s),(2.6,2.75,2.7*s),(3.2,3.1,3.3*s)],.16,'pl',U,nu=12,nv=5,bulge=(0,.12,.1*s)); spike((2.1,3.4,2.4*s),(-.4,1,.5*s),.13,.85,'st',U,seg=7); torus(.5,.07,tuple(S+V3((.15,.12,.2*s))),'br',U,rot=(35*s,0,-60),seg=20,ring=6)
        sph(.36,tuple(E1),'dk',L_,u=14,v=10); sph(.14,tuple(E1+V3((-.1,.3,0))),'gl',L_,u=10,v=7); loft([tuple(E1),(3.7,3.15,3.05*s),tuple(W)],[.24,.32,.22],'ch',L_,seg=12); fin([(2.85,3.55,2.65*s),(3.7,3.65,2.75*s),(4.4,3.2,2.6*s)],[(2.95,3.15,3.35*s),(3.8,3.05,3.5*s),(4.5,2.7,3.25*s)],.15,'pl',L_,nu=12,nv=5,bulge=(0,.12,.08*s))
        for w in(-.2,.2): tube([(3.1,2.9,(2.95+w)*s),(4.35,2.5,(2.85+w)*s)],.06,'st',L_,seg=7,sub=2)
        X=lambda a,b,c:(W[0]+a,W[1]+b,W[2]+c*s); sph(.33,tuple(W),'dk',H_,u=14,v=10); sph(.55,X(.62,.08,.1),'ch',H_,sc=(1.3,.62,.9),u=22,v=14); fin([X(.0,.42,-.4),X(.7,.55,-.1),X(1.3,.36,-.25)],[X(.1,.22,.55),X(.7,.3,.75),X(1.3,.16,.6)],.12,'pl',H_,nu=11,nv=5,bulge=(0,.08,0)); torus(.2,.04,X(.62,.5,.12),'gl',H_,rot=(0,0,8),seg=18,ring=6); bolzen([X(.3,.48,-.1),X(1.0,.42,.3)],H_)
        def klinge(P,Q,b,sg):
            fin(P,Q,.17,'st',b,nu=22,nv=6,edge=.08,tipth=.2); fin([(p[0],p[1]+.03,p[2]) for p in P[:3]],[((p[0]*2.2+q[0])/3.2,(p[1]*2.2+q[1])/3.2,(p[2]*2.2+q[2])/3.2) for p,q in zip(P[:3],Q)],.28,'ch',b,nu=11,nv=4,edge=.4,tipth=.5); C_=[V3(q) for q in Q]; [spike(tuple(cr(C_,.3+2.5*i/7)),(.35,0,sg*s),.05,.24-.015*i,'st',b,seg=5) for i in range(8)]
        klinge([X(.85,.08,-.5),X(1.9,.12,-.78),X(3.0,.04,-.5),X(3.85,-.03,.06)],[X(.95,.08,-.12),X(1.9,.08,-.32),X(2.85,.0,-.18),X(3.83,-.04,.08)],H_,1)
        klinge([X(1.0,.16,.62),X(1.9,.2,.98),X(3.0,.1,.78),X(3.88,.0,.24)],[X(1.05,.14,.3),X(1.9,.14,.55),X(2.85,.05,.44),X(3.86,-.01,.22)],FB,-1)
    # Schwanz: Wirbel aus Stahl, Kabel, Laserstachel
    T=[V3(p) for p in KS.TL]; bs=['tail%d'%(i+1) for i in range(6)]; f=lambda t:cr(T,t)
    with W_(chain(KS.TL,bs)):
        tube(KS.TL,.3,'cb','tail1',seg=12,r2=.18,sub=6)
        for s in S2: tube([tuple(f(t)+V3((0,0,.33*s*(1-.06*t)))+nrm(f(min(t+.05,6))-f(max(t-.05,0)))[[1,0,2]]*V3((-.1,.1,0))) for t in(0,.8,1.6,2.4,3.2,4,4.8,5.4)],.065,'bl','tail1',seg=7,sub=4)
    for i in range(6):
        r=.62-.05*i; bn=bs[i]
        for k in range(2):
            t=i+.2+.45*k; p=f(t); d=nrm(f(min(t+.1,6))-f(t-.1)); nn=V3((-d[1],d[0],0)); ring(p,d,r*.72,.11,'st',bn); ring(p+d*.13,d,r*.62,.05,'br' if k else 'gl',bn)
            fin([tuple(p-d*.2+nn*r*.75+V3((0,0,-r*.75))),tuple(p-d*.22+nn*r*1.2),tuple(p-d*.2+nn*r*.75+V3((0,0,r*.75)))],[tuple(p+d*.24+nn*r*.85+V3((0,0,-r*.7))),tuple(p+d*.3+nn*r*1.32),tuple(p+d*.24+nn*r*.85+V3((0,0,r*.7)))],.12,'pl' if k else 'ch',bn,nu=12,nv=4,bulge=tuple(nn*.05)); spike(tuple(p+nn*r*1.2+d*.12),tuple(nn+d*.55),.075,.46,'st',bn,seg=6)
    # Laserkopf: Prisma in vier Krallen, Laufrohr nach unten vorn
    b='tail6'; p0=V3((-1.2,7.7,0)); sph(.62,tuple(p0),'ch',b,sc=(1.25,.95,1.0),u=22,v=15); fin([(-2.1,8.35,-.42),(-1.2,8.6,0),(-2.1,8.35,.42)],[(-.5,8.05,-.34),(-.1,7.95,0),(-.5,8.05,.34)],.13,'pl',b,nu=11,nv=5,bulge=(0,.1,0)); ax=nrm((.62,-1,0))
    for t,R,m in((.35,.42,'st'),(.6,.36,'br'),(.85,.34,'st'),(1.1,.3,'gl')): ring(p0+ax*t+V3((.45,.0,0)),ax,R,.08,m,b,seg=20)
    q=p0+V3((.45,0,0)); tube([tuple(q),tuple(q+ax*1.35)],.24,'dk',b,seg=14,sub=2); sph(.3,tuple(q+ax*1.5),'gl',b,sc=(1,1.25,1),u=16,v=12)
    for k in range(4): a=k*math.pi/2+.78; o=V3((-ax[1]*math.cos(a),ax[0]*math.cos(a),math.sin(a))); tube([tuple(q+ax*.95+o*.3),tuple(q+ax*1.45+o*.52),tuple(q+ax*2.05+o*.34),tuple(q+ax*2.55+o*.05)],.1,'st',b,seg=8,r2=.015,sub=6)
    for s in S2: tube([(-1.5,8.0,.45*s),(-.8,7.9,.75*s),(-.35,7.2,.5*s)],.06,'bl',b,seg=7,sub=5); sph(.12,(-1.15,7.85,.6*s),'gl',b,u=10,v=7)
# ---------------------------------------------------------------- Flug-Spinnendrohne
RO=[(1.55,3.55,1.95),(-1.35,3.65,2.1)]
FB_={'root':(None,(0,0,0)),'hips':('root',(0,3,0)),'chest':('hips',(.3,3.05,0)),'head':('chest',(1.0,3.05,0)),'jaw':('head',(1.35,2.8,0)),'tail1':('hips',(-.65,3.05,0)),'gun':('chest',(.7,2.55,0))}
FLG=[30,68,112,150]
for s,n in((1,'R'),(-1,'L')):
    for i,(x,y,z) in enumerate(RO): FB_['arm%d'%i+n]=('hips',(x*.35,3.15,.45*s)); FB_['ro%d'%i+n]=('arm%d'%i+n,(x,y+.02,z*s))
    for i,a in enumerate(FLG): c,q=math.cos(math.radians(a)),math.sin(math.radians(a)); FB_['th%d'%i+n]=('hips',(.05+.5*c,2.75,.5*q*s)); FB_['sh%d'%i+n]=('th%d'%i+n,(.05+1.25*c,2.75,1.15*q*s))
def drohne():
    G=Hull([E(-.7,3.05,.22,.25,.34),E(-.3,3.12,.42,.42,.6),E(.25,3.15,.5,.46,.7),E(.8,3.1,.42,.4,.6),E(1.2,3.02,.3,.32,.42),E(1.42,2.98,.14,.18,.22)]); G.body('ch','chest',sub=5); G.plate(.4,2.4,0,1.7,'pl','chest',th=.09,off=.06,nu=9); G.plate(2.5,3.8,0,1.5,'pl','head',th=.08,off=.05,nu=7); G.trim(2.45,0,2.6,'chest',w=.05,th=.08,o=.05,mat='br'); G.trim(.45,0,2.6,'chest',w=.04,th=.07,o=.05,mat='st')
    # ein grosses Linsenauge, sechs kleine
    sph(.3,(1.42,3.02,0),'gz','head',u=22,v=15); torus(.31,.06,(1.36,3.02,0),'br','head',rot=(0,0,-90),seg=24,ring=7); sph(.13,(1.63,3.04,0),'gl','head',u=12,v=9)
    for s,n in((1,'R'),(-1,'L')):
        [sph(r,(x,y,z*s),'gl','head',u=10,v=7) for x,y,z,r in((1.32,3.28,.24,.085),(1.12,3.42,.34,.07),(1.28,3.05,.42,.075))]
        tube([(1.25,2.8,.2*s),(1.6,2.62,.3*s),(1.75,2.35,.16*s),(1.7,2.15,.05*s)],.09,'fa','jaw',seg=8,r2=.012,sub=5)
        for i,(x,y,z) in enumerate(RO):
            b,r='arm%d'%i+n,'ro%d'%i+n; P=V3((x,y,z*s)); A=V3((x*.35,3.2,.5*s)); m=(A+P)/2+V3((0,.28,0)); loft([tuple(A),tuple(m),tuple(P-V3((0,.05,0))-nrm(P-A)*.2)],[(.17,.2),(.13,.18),(.08,.12)],'ch',b,seg=10); fin([tuple(A+V3((.18,.16,0))),tuple(m+V3((.16,.14,0))),tuple(P+V3((.1,.1,-.75*s)))],[tuple(A+V3((-.18,.16,0))),tuple(m+V3((-.16,.14,0))),tuple(P+V3((-.1,.1,-.75*s)))],.07,'pl',b,nu=9,nv=3); tube([tuple(A-V3((0,.12,0))),tuple(m-V3((0,.2,0))),tuple(P-V3((0,.12,0)))],.05,'bl',b,seg=6,sub=4)
            R=.98 if i==0 else 1.08; lathe([(R,-.16),(R+.1,-.1),(R+.13,.05),(R+.05,.17),(R-.05,.14),(R-.07,-.1),(R,-.16)],tuple(P),'dk',b,seg=36); torus(R+.1,.035,tuple(P+V3((0,.1,0))),'br',b,seg=36,ring=5); torus(R-.02,.03,tuple(P-V3((0,.17,0))),'gl',b,seg=36,ring=5)
            for k in range(3): a=k*2.094+.5; tube([tuple(P-V3((0,.1,0))),tuple(P+V3((R*math.cos(a),-.1,R*math.sin(a))))],.045,'st',b,seg=6,sub=2)
            for k in range(6): a=k*math.pi/3; spike(tuple(P+V3(((R+.12)*math.cos(a),.03,(R+.12)*math.sin(a)))),(math.cos(a),.25,math.sin(a)),.05,.26,'st',b,seg=5)
            lathe([(0,.2),(.1,.17),(.17,.05),(.17,-.06),(0,-.08)],tuple(P),'st',r,seg=16); sph(.06,tuple(P+V3((0,.2,0))),'gl',r,u=8,v=6)
            for k in range(5): a=k*2*math.pi/5; c,q=math.cos(a),math.sin(a); L=R-.12; fin([(P[0]+.12*c-.05*q,P[1]+.06,P[2]+.12*q+.05*c),(P[0]+L*.6*c-.2*q,P[1]+.09,P[2]+L*.6*q+.2*c),(P[0]+L*c-.1*q,P[1]+.05,P[2]+L*q+.1*c)],[(P[0]+.12*c+.05*q,P[1]-.02,P[2]+.12*q-.05*c),(P[0]+L*.6*c+.12*q,P[1]-.05,P[2]+L*.6*q-.12*c),(P[0]+L*c+.02*q,P[1]-.02,P[2]+L*q-.02*c)],.03,'st',r,nu=8,nv=3,edge=.2)
        for i,a in enumerate(FLG): # eingezogene Greifbeine
            t,h='th%d'%i+n,'sh%d'%i+n; c,q=math.cos(math.radians(a)),math.sin(math.radians(a))*s; A,K=V3((.05+.5*c,2.75,.5*q)),V3((.05+1.25*c,2.75,1.15*q)); F=V3((.05+1.0*c,1.7,.85*q)); sph(.12,tuple(A),'dk',t,u=10,v=7); loft([tuple(A),tuple((A+K)/2+V3((0,.12,0))),tuple(K)],[.09,.12,.075],'ch',t,seg=8); sph(.1,tuple(K),'dk',h,u=10,v=7); sph(.045,tuple(K+V3((0,.09,0))),'gl',h,u=8,v=6); loft([tuple(K),tuple(K*.6+F*.4+V3((.12*c,0,.12*q))),tuple(F)],[.075,.09,.035],'ch',h,seg=8); spike(tuple(F+V3((0,.05,0))),(-.35*c,-1,-.35*q),.045,.42,'st',h,seg=6)
    # Hinterleib = Energiezelle mit Sanduhr
    A=Hull([E(-.6,3.08,.12,.14,.18),E(-.95,3.2,.36,.34,.42),E(-1.5,3.32,.55,.5,.62),E(-2.1,3.28,.46,.44,.52),E(-2.5,3.15,.2,.2,.24),E(-2.65,3.1,.06,.06,.08)]); A.body('ch','tail1',sub=5); [A.plate(u,u+.7,0,1.35,'pl','tail1',th=.07,off=.05,nu=6) for u in(1.0,1.85,2.7)]; [A.trim(u,0,5.2,'tail1',w=.045,th=.08,o=.04,mat='st') for u in(1.75,2.6,3.45)]; runes(A,[(1.2,1.7),(2.05,1.7),(2.9,1.7)],'tail1',.04); sanduhr((-1.45,3.98,0),.34,.22,'tail1')
    for s in S2: tube([(-2.4,3.2,.18*s),(-2.8,3.35,.3*s),(-3.2,3.3,.2*s)],.06,'st','tail1',seg=7,r2=.012,sub=4)
    # Bauchkanone
    sph(.22,(.7,2.55,0),'dk','gun',u=14,v=10); tube([(.7,2.55,0),(1.5,2.45,0)],.13,'st','gun',seg=12,sub=2); [torus(.15,.035,(.95+.2*k,2.52-.02*k,0),'br' if k%2 else 'dk','gun',rot=(0,0,-97),seg=16,ring=5) for k in range(3)]; sph(.12,(1.56,2.44,0),'gl','gun',u=12,v=8); [tube([(1.35,2.47+.13*w,.0),(1.65,2.44+.17*w,0),(1.85,2.42+.05*w,0)],.04,'st','gun',seg=6,r2=.01,sub=3) for w in(-1,1)]
# ---------------------------------------------------------------- Reparatur-Krabbler
KB=dict(AI.B); KB['lam']=('chest',(.1,2.45,0)); KB['lat']=('lam',(.95,3.9,0))
def krabbler():
    n0=len(parts); beine(.92,'pl',tip='st',band='si',claw=1); zangen(.8,.4)
    G=Hull([E(-.8,1.6,.24,.24,.4),E(-.4,1.72,.42,.36,.7),E(.2,1.78,.5,.4,.8),E(.75,1.75,.44,.36,.7),E(1.1,1.68,.3,.28,.5),E(1.25,1.62,.14,.16,.28)]); G.body('dk','chest',sub=5); G.plate(.35,2.0,0,2.2,'si','chest',th=.1,off=.06,nu=9); G.plate(2.1,3.5,0,1.9,'si','head',th=.09,off=.06,nu=8); G.trim(2.05,0,2.6,'chest',w=.05,th=.09,o=.07,mat='br'); G.trim(.38,0,2.5,'chest',w=.05,th=.09,o=.06,mat='pl')
    for s in S2: [sph(r,(x,y,z*s),'gl','head',u=11,v=8) for x,y,z,r in((1.22,1.86,.14,.1),(1.12,1.95,.36,.08),(.95,2.08,.22,.065),(.9,2.02,.5,.06))]
    # Heiltank im Hinterleib: leuchtender Kern hinter Glasrippen
    A=Hull([E(-.6,1.7,.12,.12,.16),E(-.9,1.95,.44,.4,.5),E(-1.5,2.2,.78,.72,.86),E(-2.15,2.2,.78,.74,.86),E(-2.75,1.95,.46,.44,.52),E(-3.0,1.75,.14,.14,.16)]); wt=lambda x,y,z:('tail1','tail2',max(0,min(1,(-1.4-x)/.9)))
    with W_(wt):
        A.body('pl','tail1',sub=5); [A.plate(u,u+.62,.55,1.75,'si','tail1',th=.09,off=.06,nu=6) for u in(1.0,1.75,2.5,3.2)]; [A.trim(u,0,5.2,'tail1',w=.05,th=.1,o=.05,mat='br') for u in(1.65,2.42,3.15)]
        sph(.42,(-1.82,2.78,0),'gl','tail1',sc=(1.5,.55,.8),u=22,v=14); [tube([(-1.82+.6*math.cos(a),2.75,.4*math.sin(a)),(-1.82+.35*math.cos(a),3.12,.22*math.sin(a)),(-1.82,3.2,0)],.045,'st','tail1',seg=6,sub=4) for a in [k*math.pi/4 for k in range(8)]]; lathe([(0,.1),(.12,.08),(.14,0),(0,-.04)],(-1.82,3.2,0),'br','tail1',seg=14); torus(.62,.06,(-1.82,2.74,0),'dk','tail1',seg=28,ring=6,sc=(1.05,1,.72))
        for s in S2:
            p=V3((-1.1,2.45,.82*s)); lathe([(0,-.24),(.24,-.24),(.24,-.19),(.15,-.16),(.15,.16),(.24,.19),(.24,.24),(0,.24)],tuple(p),'st','tail1',rot=(90,0,0),seg=20); lathe([(.15,-.15),(.21,-.08),(.21,.08),(.15,.15)],tuple(p),'si','tail1',rot=(90,0,0),seg=20); tube([tuple(p+V3((.1,.15,0))),(-.4,2.4,.7*s),(.4,2.35,.62*s),(1.0,2.0,.7*s)],.02,'si','chest',seg=5,sub=5)
            tube([(-2.0,2.5,.6*s),(-1.0,2.75,.45*s),(-.3,2.5,.35*s),(.1,2.35,.15*s)],.07,'bl','tail1',seg=8,sub=5)
        for a in range(4): c,q=math.cos(a*1.57+.78),math.sin(a*1.57+.78); tube([(-2.9,1.78+.08*c,.08*q),(-3.2,1.68+.13*c,.13*q),(-3.4,1.6+.06*c,.06*q)],.055,'st','tail2',seg=7,r2=.02,sub=3)
    # Kranmast mit Heillampe
    sph(.24,(.1,2.42,0),'dk','lam',u=14,v=10); tube([(.1,2.45,0),(-.25,3.1,0),(.05,3.75,0),(.55,4.02,0),(.95,3.95,0)],.085,'st','lam',seg=9,sub=5); tube([(.0,2.5,.12),(-.4,3.15,.1),(-.05,3.9,.08),(.6,4.14,.04)],.04,'bl','lam',seg=6,sub=5); [torus(.12,.035,tuple(cr([V3((.1,2.45,0)),V3((-.25,3.1,0)),V3((.05,3.75,0)),V3((.55,4.02,0))],t)),'br','lam',rot=(0,0,r),seg=12,ring=5) for t,r in((.6,20),(1.3,0),(2.2,-40))]
    lathe([(.05,.12),(.3,.0),(.38,-.16),(.33,-.18),(.2,-.06),(0,-.02)],(.95,3.9,0),'si','lat',seg=24); torus(.37,.035,(.95,3.74,0),'br','lat',seg=26,ring=5); sph(.2,(.95,3.72,0),'gl','lat',u=16,v=11)
    # Werkzeuge an den Vorderbeinen: Naehnadel mit Faden rechts, Schweissbrenner links
    p=V3(lp(0,1,2.35,1.55)); b='armLR'; cyl(.12,.1,.5,tuple(p),'br',b,rot=(20,0,-30),seg=12); spike(tuple(p+V3((.1,.2,.05))),(.75,.7,.1),.05,.95,'st',b,seg=7); torus(.07,.02,tuple(p+V3((.72,.78,.13))),'st',b,rot=(90,0,0),seg=12,ring=5); tube([tuple(p+V3((.72,.78,.13))),tuple(p+V3((.3,.95,.0))),tuple(p+V3((-.4,.8,-.2)))],.016,'si',b,seg=5,sub=5)
    p=V3(lp(0,-1,2.35,1.55)); b='armLL'; cyl(.15,.12,.45,tuple(p),'dk',b,rot=(-20,0,-30),seg=12); tube([tuple(p),tuple(p+V3((.4,.35,-.05))),tuple(p+V3((.75,.3,-.05)))],.07,'st',b,seg=8,sub=4,r2=.05); sph(.08,tuple(p+V3((.8,.29,-.05))),'gl',b,u=10,v=7); tube([tuple(p+V3((-.1,.1,0))),tuple(p+V3((-.5,.5,.2))),tuple(p+V3((-.9,.4,.5)))],.045,'bl',b,seg=6,sub=5)
# ---------------------------------------------------------------- Brutmutter: Festung auf Stelzen
TA=[34,72,108,146]; TK=[3.7,3.3,3.3,3.8]; TF=[6.6,5.8,5.8,6.8]
def tp(i,s,r,y): a=math.radians(TA[i]); return (.3+r*math.cos(a),y,s*r*math.sin(a))
TB={'root':(None,(0,0,0)),'hips':('root',(0,6.2,0)),'chest':('hips',(.3,6.3,0)),'head':('chest',(2.1,6.2,0)),'jaw':('head',(2.8,5.8,0)),'chR':('head',(2.9,5.9,.4)),'chL':('head',(2.9,5.9,-.4)),'tail1':('hips',(-1.6,6.5,0)),'tail2':('tail1',(-4.2,7.0,0)),'tuR':('chest',(.9,7.9,1.35)),'tuL':('chest',(.9,7.9,-1.35))}
for i in range(4):
    for s,n in((1,'R'),(-1,'L')): a,b,c,x=NM[i]; TB[a+n+x]=('hips',tp(i,s,1.35,6.0)); TB[b+n+x]=(a+n+x,tp(i,s,TK[i],10.2)); TB[c+n+x]=(b+n+x,tp(i,s,TF[i]-.25,.95))
def brutmutter():
    for i in range(4):
        for s,n in((1,'R'),(-1,'L')):
            a,b,c,x=NM[i]; a,b,c=a+n+x,b+n+x,c+n+x; H,K,F=V3(tp(i,s,1.35,6.0)),V3(tp(i,s,TK[i],10.2)),V3(tp(i,s,TF[i]-.25,.95)); o=V3((math.cos(math.radians(TA[i])),0,s*math.sin(math.radians(TA[i])))); sd=V3((-o[2],0,o[0])); up=V3((0,1,0))
            sph(.62,tuple(H),'dk',a,u=18,v=12); fin([tuple(H+up*.7+sd*.55),tuple(H+up*.95+o*.5),tuple(H+up*.7-sd*.55)],[tuple(H+o*.75+sd*.6),tuple(H+o*1.05+up*.25),tuple(H+o*.75-sd*.6)],.16,'pl',a,nu=12,nv=5,bulge=tuple(o*.15+up*.1))
            loft([tuple(H),tuple(H*.7+K*.3+o*.1),tuple(H*.35+K*.65+o*.08),tuple(K)],[.3,.36,.25,.2],'ch',a,seg=12); fin([tuple(H*.8+K*.2+o*.42),tuple(H*.5+K*.5+o*.5),tuple(H*.15+K*.85+o*.3)],[tuple(H*.8+K*.2+sd*.3),tuple(H*.5+K*.5+sd*.3),tuple(H*.15+K*.85+sd*.2)],.11,'pl',a,nu=12,nv=4); fin([tuple(H*.8+K*.2+o*.42),tuple(H*.5+K*.5+o*.5),tuple(H*.15+K*.85+o*.3)],[tuple(H*.8+K*.2-sd*.3),tuple(H*.5+K*.5-sd*.3),tuple(H*.15+K*.85-sd*.2)],.11,'pl',a,nu=12,nv=4)
            for w in(-1,1): tube([tuple(H+sd*.3*w+up*.3-o*.1),tuple(K*.8+H*.2-o*.32+sd*.12*w)],.075,'st',a,seg=7,sub=2)
            sph(.38,tuple(K),'dk',b,u=16,v=11); [torus(.33,.06,tuple(K+sd*.2*w),'br',b,rot=(90,-math.degrees(math.atan2(sd[2],sd[0]))+90,0),seg=18,ring=6) for w in(-1,1)]; sph(.2,tuple(K+up*.3+o*.12),'gl',b,u=12,v=8); spike(tuple(K+up*.2),tuple(up+o*.6),.16,1.1,'st',b,seg=7)
            m1,m2=K*.75+F*.25+o*.4,K*.42+F*.58+o*.3; loft([tuple(K),tuple(m1),tuple(m2),tuple(F)],[(.22,.2),(.27,.2),(.17,.14),(.1,.1)],'ch',b,seg=11); fin([tuple(K+o*.3+up*.05),tuple(m1+o*.36),tuple(m2+o*.26),tuple(F+o*.1+up*.8)],[tuple(K+o*.05-up*.2),tuple(m1+o*.05),tuple(m2),tuple(F+up*.85)],.12,'st',b,nu=18,nv=4,edge=.12); [spike(tuple(cr([K,m1,m2,F],.6+.35*k)+o*.3),tuple(o-up*.35),.075,.5-.04*k,'st',b,seg=5) for k in range(5)]
            tube([tuple(K-o*.15),tuple(m1-o*.3),tuple(m2-o*.22),tuple(F-o*.05+up*.6)],.05,'gl' if i%3==0 else 'bl',b,seg=6,sub=5)
            sph(.2,tuple(F),'dk',c,u=12,v=9); torus(.2,.05,tuple(F+up*.12),'br',c,seg=16,ring=5); spike(tuple(F),tuple(o*.12-up),.18,1.0,'st',c,seg=8); [spike(tuple(F-up*.15),tuple(V3((math.cos(q),-.75,math.sin(q)))),.07,.7,'st',c,seg=5) for q in(.5,2.6,4.7)]
    # Festungsleib
    G=Hull([E(-1.9,6.4,.4,.45,.8),E(-1.1,6.6,.95,.8,1.55,.1),E(.1,6.7,1.2,.95,1.95,.12),E(1.3,6.55,1.0,.85,1.65,.12),E(2.2,6.3,.7,.65,1.15),E(2.9,6.1,.35,.4,.65)]); G.body('ch','chest',sub=5)
    for k in range(4): u=.35+k*.85; G.plate(u,u+.78,0,2.6,'pl' if k%2 else 'ch','chest',th=.18,off=.12,flare=.25,nu=9); G.trim(u+.03,0,2.55,'chest',w=.07,th=.12,o=.16,mat='br')
    for s in S2:
        for k in range(7): p=G.S(.6+.55*k,2.55,s); spike(tuple(p),(-.2,-.15,1*s),.12,.7,'st','chest',seg=6)
        for k in range(5): p=G.S(.9+.6*k,2.95,s); N=G.N(.9+.6*k,2.95,s); sph(.13,tuple(p+N*.05),'gl','chest',sc=(.8,1.4,.8),u=10,v=8)
    # Burgturm mit Spitzbogenfenstern, darin die Mutter als Silhouette
    lathe([(1.0,0),(.95,.25),(.72,.5),(.66,1.5),(.8,1.65),(.86,1.85),(.6,1.95),(0,2.0)],(-.15,7.45,0),'ch','chest',seg=8,sq=2); [torus(.72-.0*k,.06,(-.15,7.98+.92*k,0),'br','chest',seg=24,ring=6) for k in range(2)]
    for k in range(6):
        a=k*math.pi/3+.52; c,q=math.cos(a),math.sin(a); fin([(-.15+.7*c-.14*q,8.15,.7*q+.14*c),(-.15+.7*c-.12*q,8.6,.7*q+.12*c),(-.15+.7*c,8.9,.7*q)],[(-.15+.7*c+.14*q,8.15,.7*q-.14*c),(-.15+.7*c+.12*q,8.6,.7*q-.12*c),(-.15+.7*c+.01*q,8.88,.7*q)],.07,'gl','chest',nu=9,nv=3); tube([(-.15+.95*c,7.6,.95*q),(-.15+1.15*c,8.4,1.15*q),(-.15+.95*c,9.3,.95*q),(-.15+1.1*c,10.1+.3*(k%2),1.1*q)],.13,'st','chest',seg=8,r2=.015,sub=6)
    lathe([(0,2.3),(.05,1.7),(.2,1.1),(.42,.45),(.62,0),(0,0)],(-.15,9.35,0),'pl','chest',seg=8); sph(.17,(-.15,11.1,0),'gl','chest',u=12,v=9); torus(.5,.05,(-.15,10.3,0),'br','chest',rot=(0,0,14),seg=28,ring=6); torus(.62,.045,(-.15,10.75,0),'st','chest',rot=(12,0,-12),seg=28,ring=6)
    for s,n in((1,'R'),(-1,'L')): # Geschuetztuerme und Kiefer
        t='tu'+n; z=1.35*s; lathe([(.55,0),(.52,.2),(.38,.3),(0,.32)],(.9,7.45,z),'dk','chest',seg=16); sph(.48,(.9,7.95,z),'ch',t,sc=(1.15,.8,1),u=18,v=12); fin([(.35,8.2,z-.35),(.95,8.45,z),(1.45,8.2,z-.25)],[(.35,8.05,z+.4),(.95,8.2,z+.45),(1.45,8.05,z+.3)],.11,'pl',t,nu=10,nv=5,bulge=(0,.06,0))
        for w in(-.17,.17): tube([(1.2,7.95,z+w),(2.35,7.98,z+w)],.1,'st',t,seg=10,sub=2); [torus(.115,.03,(1.5+.28*k,7.96,z+w),'br' if k==1 else 'dk',t,rot=(0,0,-90),seg=14,ring=5) for k in range(3)]; sph(.095,(2.38,7.98,z+w),'gl',t,u=10,v=7)
        b='ch'+n; loft([(2.6,6.1,.45*s),(3.2,5.95,.55*s),(3.5,5.4,.5*s),(3.45,4.9,.42*s)],[.3,(.4,.34),(.3,.26),.18],'pl',b,seg=12); tube([(3.45,5.0,.42*s),(3.75,4.6,.45*s),(3.7,3.9,.3*s),(3.35,3.4,.12*s)],.17,'fa',b,seg=10,r2=.02,sub=6); sph(.1,(3.7,5.1,.5*s),'gl',b,u=9,v=7); [spike((3.5,5.7-.22*i,(.3+.02*i)*s),(.6,-.2,-.8*s),.06,.26,'st',b,seg=5) for i in range(4)]
        for x,y,z_,r in((3.15,6.3,.2,.2),(2.95,6.5,.55,.15),(2.6,6.85,.32,.13),(2.4,6.75,.82,.12)): sph(r,(x,y,z_*s),'gl','head',u=14,v=10); torus(r*1.08,.045,(x-.05,y,z_*s),'st','head',rot=(0,22*s,-70),seg=16,ring=5)
        tube([(2.6,6.0,.9*s),(3.3,6.4,1.5*s),(4.0,5.7,1.35*s),(4.3,4.8,1.05*s)],.17,'ch','head',seg=10,r2=.08,sub=5); spike((4.3,4.85,1.05*s),(.3,-1,-.1*s),.09,.6,'st','head',seg=6)
    # Riesiger Brutleib: rote Saecke zwischen Panzerspangen
    A=Hull([E(-1.5,6.5,.3,.3,.4),E(-2.1,7.0,1.1,1.0,1.3),E(-3.3,7.7,1.95,1.75,2.2),E(-4.7,7.8,2.05,1.85,2.3),E(-6.0,7.3,1.4,1.35,1.6),E(-6.8,6.7,.4,.42,.5)]); wt=lambda x,y,z:('tail1','tail2',max(0,min(1,(-3.4-x)/1.6)))
    with W_(wt):
        A.body('bl','tail1',sub=6); [A.trim(u,0,5.6,'tail1',w=.12,th=.18,o=.1,mat='dk') for u in(1.0,1.65,2.3,2.95,3.6)]; [A.plate(u,u+.58,0,1.05,'ch' if k%2 else 'pl','tail1',th=.17,off=.15,flare=.2,nu=8) for k,u in enumerate((.75,1.38,2.02,2.68,3.32))]
        for k,u in enumerate((1.05,1.7,2.35,3.0,3.62)): p=A.S(u,0,1)+V3((0,.3,0)); spike(tuple(p),(-.45,1,0),.17,1.1-.1*abs(k-2),'st','tail1',bend=(-.15,0,0),seg=7)
        for s in S2:
            for k,(u,v,r) in enumerate(((1.35,1.85,.42),(2.0,1.7,.5),(2.0,2.65,.46),(2.65,1.9,.54),(2.65,2.95,.42),(3.3,1.8,.46),(3.3,2.75,.38),(1.4,2.8,.36))): p=A.S(u,v,s); N=A.N(u,v,s); sph(r,tuple(p+N*r*.3),'bl','tail1',u=18,v=13); torus(r*.98,.07,tuple(p+N*r*.18),'dk','tail1',rot=(math.degrees(math.atan2(N[2],N[1])),0,0),seg=22,ring=6); sph(r*.3,tuple(p+N*r*1.12),'gl','tail1',u=10,v=8)
            tube([(-1.8,7.5,.8*s),(-3.0,9.2,1.3*s),(-4.8,9.4,1.4*s),(-6.2,8.2,.9*s)],.1,'cb','tail1',seg=8,sub=6)
        sanduhr((-4.05,9.85,0),.8,.5,'tail1')
        for a in range(6): c,q=math.cos(a*1.047),math.sin(a*1.047); tube([(-6.6,6.7+.2*c,.2*q),(-7.2,6.4+.32*c,.32*q),(-7.7,6.1+.14*c,.14*q)],.13,'pl','tail2',seg=8,r2=.03,sub=4)
        for k in range(4): z=-.5+.33*k; tube([(-7.6,6.1,.1*z),(-7.9,5.0,z*.4),(-7.7+.1*k,3.6-.4*(k%2),z*.6)],.025,'si','tail2',seg=5,sub=5)
M_={'arsko':(skorpion,SB,.6,dict(lod=.15,full=.55),{'a':((19,12,14),(.2,3.8,0),44),'k':((13,7,8),(2.6,2.6,0),46),'s':((-15,12,14),(-1.5,4.4,0),44)}),
 'arfl':(drohne,FB_,.5,dict(lod=.14,full=.5),{'a':((11,8.5,9),(-.2,3.0,0),56),'k':((8.5,4.6,3.5),(.7,3.0,0),70),'s':((-10,8,8),(-.4,3.0,0),56)}),
 'arkra':(krabbler,KB,.5,dict(lod=.14,full=.5),{'a':((9.5,7.4,7),(-.4,2.0,0),58),'k':((8,4.6,3.6),(.8,2.1,0),72),'s':((-9,7.8,6.6),(-.7,2.0,0),56)}),
 'artit':(brutmutter,TB,.5,dict(lod=.16,full=.6),{'a':((25,16,19),(-.8,5.6,0),42),'k':((20,11,11),(1.2,7.0,0),58),'s':((-24,19,18),(-1.5,6.0,0),44)})}
if __name__=='__main__':
    a=sys.argv[1:]; f,B,SC,kw,C_=M_[a[0]]; reset(); kit.BEV=.022; kit.AOD=.4; amats(); f()
    if len(a)<2: finish(a[0],B,size=2048,samples=6,margin=.002,scale=SC,**kw); sys.exit()
    m=a[3] if len(a)>3 else 'a'; I=Matrix.Identity(4); cam,tgt,ln=C_[m]; preview(a[2],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=10,res=(700,600),mood=1)
