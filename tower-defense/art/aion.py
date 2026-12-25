"""Aion, der erste Funke: Seraph ohne Beine. Gesprungene Porzellanmaske im Strahlenkranz, offener Brustkorb mit gefangenem Stern, sechs Fluegel aus Knochenfedern und Licht.
python aion.py z|s|l bild.png [a|k|s]  |  python aion.py back
z Funkenzepter · s Sonnensense · l Singularitaetslinse"""
from luinf import *
import luinf as LI
SC=.5
def two(S_,W,l1,l2,pole):
    S_,W=V3(S_),V3(W); d=W-S_; D=min(np.linalg.norm(d),(l1+l2)*.985); d/=np.linalg.norm(d); p=V3(pole); p=p-d*np.dot(p,d); p/=np.linalg.norm(p); c=(l1*l1+D*D-l2*l2)/(2*l1*D); return S_+d*l1*c+p*l1*math.sqrt(max(0,1-c*c))
GR=V3((1.15,2.55,.85)); GL=V3((1.65,3.05,-.6)); D0=(GL-GR)/np.linalg.norm(GL-GR); LEN=np.linalg.norm(GL-GR)
E0=V3((1,0,0))-D0*D0[0]; E0/=np.linalg.norm(E0); N0=np.cross(D0,E0); X=lambda t,e=0,n=0:tuple(GR+D0*t+E0*e+N0*n)
SR,SL=(.05,3.4,.8),(.05,3.4,-.8); WR_=GR+V3((-.2,.02,.05)); WL_=GL+V3((-.2,-.04,-.06)); L1,L2=.98,1.0; ER=two(SR,WR_,L1,L2,(-.5,-.8,.9)); EL_=two(SL,WL_,L1,L2,(-.4,-.8,-.9))
B={k:v for k,v in LI.B.items() if not k.startswith(('wh','arm','hand'))}
B.update({'armUR':('chest',SR),'armLR':('armUR',tuple(ER)),'handR':('armLR',tuple(WR_)),'armUL':('chest',SL),'armLL':('armUL',tuple(EL_)),'handL':('armLL',tuple(WL_)),'wpn':('chest',tuple(GR)),'hal2':('halo',(-.5,4.35,0)),'manR':('chest',(-.3,3.4,.6)),'manL':('chest',(-.3,3.4,-.6))})
WGA=[(-.45,3.75,.4),(-.5,3.35,.42),(-.4,2.9,.36)]
for s,n in((1,'R'),(-1,'L')):
    for i,(x,y,z) in enumerate(WGA): B['fg%d'%i+n]=('chest',(x,y,z*s)); B['fh%d'%i+n]=('fg%d'%i+n,tuple(V3((x,y,z*s))+V3(((-.75,1.35,1.35),(-1.0,.35,1.75),(-.85,-.55,1.25))[i])*V3((1,1,s))))
def feder(p,d,l,w,b,k,nrm_=(1,0,0)):
    """Knochenfeder mit leuchtendem Kiel"""
    p,d=V3(p),V3(d)/np.linalg.norm(d); q=np.cross(V3(nrm_),d); q/=np.linalg.norm(q); m=p+d*l*.55; e=p+d*l
    fin([tuple(p+q*w*.35),tuple(m+q*w),tuple(e)],[tuple(p-q*w*.35),tuple(m-q*w*.8),tuple(e-q*.01)],.055,'bw' if k%4 else 'ma',b,nu=12,nv=5,edge=.15); tube([tuple(p),tuple(m+V3(nrm_)*.035),tuple(p+d*l*.93)],.026,'gl',b,seg=5,r2=.006,sub=3)
def fluegel():
    for s,n in((1,'R'),(-1,'L')):
        for i,(x,y,z) in enumerate(WGA):
            a,b='fg%d'%i+n,'fh%d'%i+n; A=V3((x,y,z*s)); H=V3(B[b][1]); d1=(H-A)/np.linalg.norm(H-A); tip=[V3((-.55,2.0,1.1)),V3((-.95,.1,2.0)),V3((-.8,-1.35,.95))][i]*V3((1,1,s)); T=H+tip
            sph(.15,tuple(A),'go',a,u=14,v=10); loft([tuple(A),tuple((A+H)/2+V3((-.12,.12,0))),tuple(H)],[.1,.13,.09],'bw',a,seg=9); sph(.12,tuple(H),'go',b,u=12,v=9); sph(.07,tuple(H+V3((.09,.02,0))),'gl',b,u=9,v=7); loft([tuple(H),tuple((H+T)/2+V3((-.1,.08,0))),tuple(T)],[.09,.08,.02],'bw',b,seg=8); tube([tuple(A+V3((.1,0,0))),tuple(H+V3((.1,.03,0))),tuple(H+(T-H)*.8+V3((.08,0,0)))],.025,'gl',b,seg=5,sub=4)
            dn=[V3((-.35,-.55,.85)),V3((-.35,-1,.35)),V3((-.4,-1,-.1))][i]*V3((1,1,s)); L_=[1.75,1.55,1.15][i]; nf=[4,4,3][i]
            for k in range(nf): t=(k+.7)/nf; p=A+(H-A)*t; feder(p,dn+d1*.25*t,L_*(.66+.32*t),.26,a,k)
            nh=[7,7,5][i]; d2=tip/np.linalg.norm(tip)
            for k in range(nh): t=(k+.3)/nh; p=H+(T-H)*t; feder(p,dn*(1-t*.75)+d2*(.2+1.2*t),L_*(1.08-.25*abs(t-.4)),.27-.08*t,b,k+1)
def koerper():
    unterleib(1.12,'cl',n=11,len_=1.15); leib(1.06,'bw'); maske(1.12,crack=1,crown=9)
    # Stern im Brustkorb, Goldfassung
    sph(.27,(.27,2.95,0),'gl','chest',u=22,v=16); torus(.36,.035,(.3,2.95,0),'go','chest',rot=(0,0,82),seg=28,ring=6); torus(.42,.022,(.28,2.95,0),'go','chest',rot=(35,0,60),seg=28,ring=5)
    for k in range(8): a=k*math.pi/4; d=V3((.15,math.cos(a),math.sin(a))); zack(tuple(V3((.28,2.95,0))+d*.26),tuple(V3((.28,2.95,0))+d*.6),.018,'chest',n=3,j=.8,seed=k)
    with W_(bw): lathe([(.44,3.25),(.6,3.42),(.52,3.72),(.36,3.86)],(.05,0,0),'go','chest',sc=(.95,1,1.2),seg=22); lathe([(.42,3.3),(.52,3.45),(.44,3.68)],(.09,0,0),'ma','chest',sc=(.95,1,1.2),seg=22)
    for i in range(7): a=-1.15+.383*i; spike((.05+.5*math.cos(a),3.62,.6*math.sin(a)),(.5*math.cos(a),.9,.7*math.sin(a)),.055,.42,'go','chest',seg=6)
    # Strahlenkranz: zwei Ringe, Strahlen verschieden lang, Runensteine
    c=V3((-.5,4.35,0)); ring_=lambda R,r,m,b:torus(R,r,tuple(c),m,b,rot=(0,0,90),seg=48,ring=7); ring_(.95,.055,'go','halo'); ring_(.8,.028,'gl','halo'); ring_(1.3,.035,'go','hal2')
    for i in range(24):
        a=2*math.pi*i/24; d=V3((0,math.cos(a),math.sin(a))); l=(1.0,.34,.62,.34)[i%4]; spike(tuple(c+d*.98),tuple(d),.055 if l>.5 else .035,l,'go' if i%2 else 'ma','halo',seg=6)
        if i%4==0: sph(.075,tuple(c+d*.96+V3((.05,0,0))),'gl','halo',u=9,v=7)
        if i%3==0: q=c+d*1.3; fin([tuple(q+d*.16),tuple(q+V3((0,-d[2],d[1]))*.1)],[tuple(q-V3((0,-d[2],d[1]))*.1),tuple(q-d*.16)],.07,'gl' if i%2 else 'ma','hal2',nu=3,nv=3,edge=.3)
    # Arme mit Goldmanschetten, zerrissene Aermelbahnen
    sv=(LI.SH,LI.EL,LI.WR)
    for s,n,S_,E1,W in((1,'R',SR,ER,WR_),(-1,'L',SL,EL_,WL_)):
        m=V3((1,1,s)); LI.SH,LI.EL,LI.WR=tuple(V3(S_)*m),tuple(V3(E1)*m),tuple(V3(W)*m); armteil(s,1.12,'bw')
        E1,W,S_=V3(E1),V3(W),V3(S_); fin([tuple(S_+V3((-.45,.3,-.05*s))),tuple(S_+V3((.02,.5,.1*s))),tuple(S_+V3((.42,.25,0)))],[tuple(S_+V3((-.5,-.2,.42*s))),tuple(S_+V3((0,-.12,.62*s))),tuple(S_+V3((.4,-.1,.45*s)))],.09,'ma','armU'+n,nu=12,nv=6,bulge=(0,.1,.08*s)); fin([tuple(S_+V3((-.4,.02,.4*s))),tuple(S_+V3((0,-.02,.6*s))),tuple(S_+V3((.36,.0,.43*s)))],[tuple(S_+V3((-.42,-.25,.46*s))),tuple(S_+V3((0,-.32,.7*s))),tuple(S_+V3((.36,-.22,.5*s)))],.06,'go','armU'+n,nu=10,nv=4)
        for k in range(3): spike(tuple(S_+V3((-.25+.25*k,.38,.25*s))),(-.3,1,.7*s),.05,.42-.08*abs(k-1),'go','armU'+n,seg=6)
        f=(W-E1)/np.linalg.norm(W-E1); [torus(.16-.012*k,.03,tuple(E1+f*(.3+.17*k)),'go','armL'+n,rot=(0,-math.degrees(math.atan2(f[2],f[0])),rz_(f)),seg=16,ring=5) for k in range(3)]
        for k in range(3): p=E1+f*(.15+.25*k); fin([tuple(p),tuple(p+f*.2)],[tuple(p+V3((-.35,-1.05-.2*(k%2),.12*s))),tuple(p+f*.12+V3((-.4,-.95,.15*s)))],.025,'cw' if k%2 else 'cl','armL'+n,nu=5,nv=9,bulge=(-.08,0,.06*s))
        # Mantelbahnen hinten
        b='man'+n
        for k in range(3): z=(.18+.3*k)*s; fin([(-.35,3.5-.08*k,z-.17),(-.38,3.5-.08*k,z+.17)],[(-1.0-.1*k,1.35+.25*k,z*1.35-.12),(-1.1-.1*k,1.15+.25*k,z*1.35+.16)],.03,'cl' if k%2 else 'cw',b,nu=6,nv=12,bulge=(-.18,0,0)); tube([(-.42,3.45-.08*k,z),(-.78,2.5,z*1.18),(-1.02-.1*k,1.45+.25*k,z*1.35)],.018,'gl',b,seg=5,sub=5)
    LI.SH,LI.EL,LI.WR=sv; fluegel()
rz_=lambda d:math.degrees(math.asin(max(-1,min(1,d[1]))))-90
def schaft(a,b_,r=.055,m='bw'):
    b='wpn'; tube([X(a),X((a+b_)/2),X(b_)],r,m,b,seg=10,sub=4); n=int((b_-a)/.32)
    for k in range(n): t=a+.2+k*.32; p,d=V3(X(t)),D0; q=[V3(X(t+.1)),]; tube([X(t,r*1.0),X(t+.1,0,r*1.05),X(t+.2,-r*1.0),X(t+.3,0,-r*1.05)],.016,'go',b,seg=5,sub=3)
    for t in(a,0,LEN,b_): sph(r*1.7,X(t),'go',b,u=12,v=9)
def zepter():
    b='wpn'; schaft(-1.7,2.25,.06); c=V3(X(3.0)); sph(.3,tuple(c),'gl',b,u=22,v=16)
    for k in range(4):
        a=k*math.pi/2+.4; u=lambda t,r:X(t,r*math.cos(a),r*math.sin(a)); tube([u(2.2,.05),u(2.45,.42),u(3.0,.62),u(3.5,.42),u(3.95,.1)],.075,'go',b,seg=8,r2=.012,sub=6); tube([u(2.35,.4),u(2.2,.75),u(2.5,1.05)],.055,'ma',b,seg=7,r2=.01,sub=5); zack(u(3.0,.28),u(3.0,.6),.022,b,n=3,j=.7,seed=k)
    M=Vector(tuple(D0)); q=M.to_track_quat('Y','X').to_euler() if 0 else None
    for R,ph in((.46,0),(.52,1.0),(.58,2.1)): P=[tuple(c+(D0*math.sin(ph)+E0*math.cos(ph))*R*math.cos(t)+(N0)*R*math.sin(t)) for t in [2*math.pi*j/18 for j in range(19)]]; tube(P,.024,'go' if ph!=1.0 else 'gl',b,seg=5,sub=1)
    spike(X(-1.65),tuple(-D0),.09,.75,'go',b,seg=7); sph(.1,X(-1.55),'gl',b,u=10,v=7); [spike(X(-1.45,.05*w),tuple(-D0*.4+E0*w),.045,.34,'ma',b,seg=5) for w in(-1,1)]
def sense():
    b='wpn'; schaft(-1.9,3.25,.065,'dk'); H=lambda t,e,n=0:X(3.15+t,e,n)
    sph(.2,H(0,0),'go',b,u=16,v=11); sph(.12,H(0,0,.14),'gl',b,u=10,v=8); sph(.12,H(0,0,-.14),'gl',b,u=10,v=8)
    # Klinge: Knochenruecken, breite Lichtschneide, Zacken
    fin([H(.18,-.1),H(.62,.9),H(.6,2.1),H(-.05,3.25),H(-1.15,3.95)],[H(-.28,.0),H(-.05,1.0),H(-.15,1.95),H(-.62,2.9),H(-1.17,3.93)],.1,'gl',b,nu=30,nv=6,edge=.1); tube([H(.2,-.35),H(.55,.6),H(.76,1.35),H(.62,2.2),H(.0,3.22),H(-1.12,3.97)],.1,'bw',b,seg=9,r2=.02,sub=7)
    for k,(t,e) in enumerate(((.6,.55),(.8,1.2),(.74,1.9),(.42,2.65))): spike(H(t,e),tuple(D0*1+E0*(.55-.25*k)),.07,.5-.05*k,'bw',b,seg=6)
    for k in range(5): e=.4+.55*k; t=.42-.02*k*k*.6; torus(.12,.028,H(t+.08,e),'go',b,rot=(0,0,30),seg=12,ring=5)
    fin([H(.1,-.1),H(.5,-.65),H(.25,-1.35)],[H(-.18,-.1),H(.0,-.6),H(.2,-1.33)],.09,'ma',b,nu=12,nv=5,edge=.12); spike(H(.1,0),tuple(D0),.1,.85,'go',b,seg=7)
    spike(X(-1.85),tuple(-D0),.08,.6,'ma',b,seg=6); [tube([H(-.35,0),H(-.8,-.12-.1*k,.1*(k-1)),H(-1.3-.2*k,-.1,.2*(k-1))],.025,'cl',b,seg=5,r2=.008,sub=5) for k in range(3)]
def linse():
    b='wpn'; m=(GR+GL)/2; Y=lambda x,y=0,z=0:tuple(m+V3((x,y,z))); c=V3(Y(1.05,.1,0))
    sph(.36,tuple(c),'cb',b,u=26,v=18); torus(.5,.05,tuple(c),'gl',b,rot=(0,0,90),seg=44,ring=7); torus(.62,.035,tuple(c),'gl',b,rot=(0,0,68),seg=44,ring=6,sc=(1,.3,1)); torus(.95,.085,tuple(c),'go',b,rot=(0,0,90),seg=52,ring=8); torus(.82,.03,tuple(c),'ma',b,rot=(0,0,90),seg=48,ring=6); torus(1.08,.03,tuple(c+V3((-.1,0,0))),'ma',b,rot=(0,0,90),seg=48,ring=6)
    for k in range(8):
        a=k*math.pi/4+.39; d=V3((0,math.cos(a),math.sin(a))); o=c+d*.95; tube([tuple(o+V3((-.15,0,0))+d*.05),tuple(o+V3((.35,0,0))+d*.16),tuple(o+V3((.8,0,0))-d*.12)],.075,'go' if k%2 else 'bw',b,seg=8,r2=.01,sub=5); zack(tuple(c+d*.5),tuple(o-d*.08),.018,b,n=3,j=.8,seed=k)
        if k%2: spike(tuple(o),tuple(d+V3((-.3,0,0))),.06,.45,'ma',b,seg=6)
    # Tragbuegel von Hand zu Hand
    tube([tuple(GR+V3((-.1,-.25,.05))),tuple(GR),tuple(GR+V3((.35,.12,.1))),tuple(c+V3((-.05,-.25,.9)))],.06,'bw',b,seg=8,sub=5); tube([tuple(GL+V3((-.1,.25,-.05))),tuple(GL),tuple(GL+V3((.2,.05,-.15))),tuple(c+V3((-.05,.25,-.9)))],.06,'bw',b,seg=8,sub=5); tube([tuple(GR),tuple(m+V3((-.35,-.1,0))),tuple(GL)],.05,'go',b,seg=8,sub=5)
    lathe([(0,-.3),(.12,-.25),(.2,0),(.14,.25),(0,.3)],Y(-.35,.0,0),'ma',b,rot=(0,0,-90),seg=14); sph(.12,Y(-.62,.0,0),'gl',b,u=10,v=8); [tube([Y(-.3,.1*w,.05*w),Y(.2,.45*w,.3*w),tuple(c+V3((-.1,.6*w,.7*w)))],.04,'li',b,seg=6,sub=5) for w in(-1,1)]
P_={'z':zepter,'s':sense,'l':linse}
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.018; kit.AOD=.3; lmats()
    if a[0]=='back':
        for k,f in(('b',koerper),('z',zepter),('s',sense),('l',linse)):
            n0=len(parts); f()
            for o,_,_ in parts[n0:]: o['var']=k
        finish('aion',B,size=2048,samples=6,margin=.002,lod=.18,full=.62,variants='bzsl',scale=SC); sys.exit()
    koerper(); P_[a[0]](); m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4)
    cam,tgt,ln={'a':((13,7,8.5),(.0,3.1,0),52),'k':((9,5.4,4),(.4,3.7,0),76),'s':((-11,8,9),(-.4,3.2,0),50)}[m]; preview(a[1],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=10,res=(640,660),mood=1)
