"""Kriegshaeuptling Grath: uraltes Krokodil mit Behemothschaedel als Krone, Totem auf dem Ruecken, drei zweihaendige Waffen.
python grath.py x|f|m bild.png [a|k|s]  |  python grath.py back
x Knochenspalter (Axt) · f Drachenschlund (Flammenwerfer) · m Schaedelmoerser"""
from skinf import *
import skinf as K
SC=.5
def two(S_,W,l1,l2,pole):
    S_,W=V3(S_),V3(W); d=W-S_; D=min(np.linalg.norm(d),(l1+l2)*.985); d/=np.linalg.norm(d); p=V3(pole); p=p-d*np.dot(p,d); p/=np.linalg.norm(p); c=(l1*l1+D*D-l2*l2)/(2*l1*D); return S_+d*l1*c+p*l1*math.sqrt(max(0,1-c*c))
GR=V3((1.3,2.45,.95)); GL=V3((1.95,2.95,-.5)); D0=(GL-GR)/np.linalg.norm(GL-GR); LEN=np.linalg.norm(GL-GR)
E0=V3((1,0,0))-D0*D0[0]; E0/=np.linalg.norm(E0); N0=np.cross(D0,E0); X=lambda t,e=0,n=0:tuple(GR+D0*t+E0*e+N0*n)
SHR=(.3,3.75,1.12); SHL=(.3,3.75,-1.12); WRR=GR+V3((-.3,-.02,.1)); WRL=GL+V3((-.28,-.12,-.12)); ER=two(SHR,WRR,1.12,1.18,(-.6,-.7,1.0)); EL_=two(SHL,WRL,1.12,1.18,(-.5,-.8,-1.0))
B=dict(K.B); 
for n in'RL': [B.pop(b+n) for b in('armU','armL','hand','fri')]
B.update({'armUR':('chest',SHR),'armLR':('armUR',tuple(ER)),'handR':('armLR',tuple(WRR)),'armUL':('chest',SHL),'armLL':('armUL',tuple(EL_)),'handL':('armLL',tuple(WRL)),'wpn':('chest',tuple(GR)),'tot':('chest',(-.55,3.9,0)),'ket':('chest',(-1.0,5.6,0)),'schu':('hips',(.45,2.1,0))})
def hand(n,W,G,m):
    H_='hand'+n; u=V3(W)-G; u-=D0*np.dot(u,D0); u/=np.linalg.norm(u); v=np.cross(D0,u); R1=.2
    sph(.27,tuple((V3(W)+G)/2+u*.1),m,H_,sc=(1,.9,1.05),u=14,v=10)
    for k in range(4):
        c=G+D0*(-.24+.16*k); P=[tuple(c+(u*math.cos(a)+v*math.sin(a))*(R1+.05*math.sin(i*1.0))) for i,a in enumerate(math.radians(q) for q in(10,65,125,185,235))]; tube(P,.092,m,H_,seg=8,r2=.07,sub=4); q=V3(P[-1]); spike(tuple(q),tuple(u*.5-v*.9),.07,.3,'dk',H_,seg=6)
    P=[tuple(G-D0*.32+(u*math.cos(a)+v*math.sin(a))*R1) for a in(math.radians(q) for q in(-10,-70,-130))]; tube(P,.1,m,H_,seg=8,r2=.07,sub=4); spike(P[-1],tuple(-u*.4-v*.3-D0*.2),.07,.26,'dk',H_,seg=6)
def arme(m,k=1.42):
    for n,S_,E1,W,G,s in(('R',SHR,ER,WRR,GR,1),('L',SHL,EL_,WRL,GL,-1)):
        S_,E1,W=V3(S_),V3(E1),V3(W); U,L_='armU'+n,'armL'+n; q=lambda a,b,t,o=(0,0,0):tuple(a+(b-a)*t+V3(o))
        sph(.42*k,tuple(S_),m,U,sc=(1,1.02,.95),u=18,v=12); loft([tuple(S_),q(S_,E1,.35,(.05,.02,.05*s)),q(S_,E1,.75),tuple(E1)],[(.34*k,.31*k),(.33*k,.3*k),(.23*k,.22*k),.19*k],m,U,seg=14)
        sph(.21*k,tuple(E1),m,L_,u=14,v=10); loft([tuple(E1),q(E1,W,.3,(-.02,.02,.03*s)),q(E1,W,.75),tuple(W)],[.19*k,(.27*k,.25*k),.18*k,.15*k],m,L_,seg=14); d=(E1-S_)/np.linalg.norm(E1-S_); f=(W-E1)/np.linalg.norm(W-E1); spike(tuple(E1),tuple(d-f*.5),.13*k,.45*k,'bo',L_,seg=7)
        for t in(.28,.45,.62): # Armschiene aus Knochenplatten mit Lederband
            c=E1+(W-E1)*t; rz=math.degrees(math.atan2(f[1],f[0]))-90; ry=0; 
            o=np.cross(f,V3((0,1,0))); o/=np.linalg.norm(o); up=np.cross(o,f); fin([tuple(c+o*.3+up*.12-f*.12),tuple(c+up*.42-f*.14),tuple(c-o*.3+up*.12-f*.12)],[tuple(c+o*.33+up*.12+f*.12),tuple(c+up*.47+f*.16),tuple(c-o*.33+up*.12+f*.12)],.08,'ir' if t!=.45 else 'bo',L_,nu=9,nv=3,edge=.3); spike(tuple(c+up*.42),tuple(up-f*.3),.07,.26,'th',L_,seg=6)
        for i in range(4): c=S_+(E1-S_)*(.3+.16*i); a=1.1; o=np.cross(d,V3((1,0,0))); o/=np.linalg.norm(o); w=o*s if np.dot(o*s,V3((0,0,s)))>0 else -o*s; r=(.45-.05*i)*k*.72; p=c+w*r; fin([tuple(p+V3((.12,.05,0))),tuple(p+V3((-.13,.02,0)))],[tuple(p+V3((.1,-.03,0))),tuple(p+V3((-.13,-.07,0)))],.06,'gl',U,nu=3,nv=2)
        hand(n,W,G,m)
def leib():
    m='hi'; K.rumpf(m,1.36); K.tail(m,1.3,n=12); K.legs(m,1.55); 
    with W_(K.bw):
        scutes([(-.9,2.6,0),(-.75,3.1,0),(-.65,3.7,0),(-.35,4.3,0),(.35,4.62,0)],9,'chest',l=.6,r=.24,rows=(0,.7,1.25),wd=.85,lean=-.5)
        # Brustpanzer aus Rippen eines Riesentiers, Halsschmuck
        for s in S2: [tube([(-.1,3.75-.27*i,1.02*s-.05*i*s),(.72,3.78-.3*i,.88*s-.04*i*s),(1.16-.05*i,3.55-.3*i,.42*s),(1.22-.06*i,3.42-.3*i,.06*s)],.085-.008*i,'bo','chest',seg=8,sub=5,r2=.05) for i in range(4)]
        fin([(1.16,3.72,-.16),(1.24,3.72,0),(1.16,3.72,.16)],[(1.04,2.5,-.05),(1.1,2.42,0),(1.04,2.5,.05)],.09,'ir','chest',nu=6,nv=6); bigskull((1.22,3.35,0),.3,'chest','bo',pitch=-8,horns=False,jaw=False)
        for i in range(11): a=-1.35+.27*i; p=(.66+.55*math.cos(a),3.98-.24*math.cos(a)+.07*abs(a),.86*math.sin(a)); spike(p,(.5*math.cos(a),-1,.5*math.sin(a)),.07,.42+.1*(i%2),'th','chest',seg=6)
        for s in S2: # Schulterpanzer: Schaedelhaelften mit Eisen
            n='R' if s>0 else 'L'; fin([(-.5,4.25,.6*s),(.25,4.6,.75*s),(.95,4.15,.65*s)],[(-.65,3.55,1.62*s),(.25,3.5,1.92*s),(1.0,3.55,1.55*s)],.16,'ir','chest',nu=14,nv=8,bulge=(0,.18,.16*s)); [fin([(-.45+.0*k,4.28-.24*k,(.82+.27*k)*s),(.25,4.6-.25*k,(.95+.28*k)*s),(.9,4.18-.2*k,(.82+.25*k)*s)],[(-.5,4.16-.24*k,(.92+.27*k)*s),(.25,4.46-.25*k,(1.08+.28*k)*s),(.95,4.06-.2*k,(.92+.25*k)*s)],.09,'bo','chest',nu=12,nv=2) for k in range(1,3)]
            [tube([(.1-.35*k,4.42-.05*k,1.25*s),(-.05-.5*k,4.95-.05*k,1.7*s),(.25-.55*k,5.45-.2*k,1.75*s)],.15-.03*k,'th','chest',seg=9,r2=.012,sub=6) for k in range(3)]
    # Kopf mit Behemothkrone: Oberschaedel als Helm, vier Hoerner
    kroko(m)
    fin([(.75,4.95,-.5),(1.05,5.3,0),(.75,4.95,.5)],[(1.55,4.75,-.42),(1.95,4.95,0),(1.55,4.75,.42)],.16,'bo','head',nu=12,nv=8,bulge=(0,.12,0)); fin([(.5,4.9,-.45),(.72,5.3,0),(.5,4.9,.45)],[(.2,4.2,-.6),(.05,4.4,0),(.2,4.2,.6)],.14,'bo','head',nu=12,nv=5,bulge=(-.12,.05,0))
    for s in S2:
        sph(.13,(1.6,4.93,.22*s),'cb','head',sc=(1.2,.7,1),u=12,v=8); sph(.055,(1.68,4.96,.22*s),'gl','head',u=8,v=6)
        tube([(.75,5.02,.42*s),(.4,5.35,.95*s),(.75,5.85,1.35*s),(1.45,6.05,1.25*s),(1.95,5.95,1.05*s)],.19,'th','head',seg=11,r2=.015,sub=6); [torus(.2-.02*k,.035,cr([V3((.75,5.02,.42*s)),V3((.4,5.35,.95*s)),V3((.75,5.85,1.35*s))],.25+.35*k),'br','head',rot=(40*s,0,20),seg=14,ring=5) for k in range(3)]
        tube([(.45,4.75,.55*s),(.0,4.8,1.0*s),(-.15,4.45,1.35*s),(.15,4.05,1.45*s)],.13,'th','head',seg=9,r2=.012,sub=6)
        for k in range(5): feather((.35-.05*k,5.1-.13*k,(.12+.1*k)*s),(-1,.75-.22*k,.35*s),1.0-.06*k,'head','cl' if k%2 else 'le')
    [spike((2.0+.3*k,4.52-.02*k,0),(-.4,1,0),.08,.24,'bo','head',seg=6) for k in range(4)]; torus(.17,.035,(3.35,4.12,0),'br','head',rot=(0,0,90),seg=16,ring=6)
    arme(m)
    # Totem auf dem Ruecken: Pfahl, Querholz, Schaedel, brennende Augen
    tube([(-.75,3.2,0),(-1.0,4.6,0),(-1.2,6.3,.02)],.12,'le','tot',seg=9,sub=4); wrap((-.95,4.4,0),(-1.05,5.0,0),.14,6,'tot','ro'); tube([(-1.15,5.75,-1.05),(-1.15,5.85,0),(-1.15,5.75,1.05)],.085,'le','tot',seg=8,sub=4); bigskull((-1.05,6.35,0),.52,'tot','bo',pitch=-5); 
    for s in S2:
        for k in range(4): feather((-1.2,5.85+.05*k,(.25+.24*k)*s),(-.25,1,.35*s),.75-.07*k,'tot','cl')
        [torus(.075,.022,(-1.12,5.62-.14*i,.92*s),'ir','ket',rot=(90*(i%2),0,0),seg=9,ring=5,sc=(1,1.3,1)) for i in range(4)]; bigskull((-1.08,4.85,.92*s),.24,'ket','bo',horns=False); sph(.09,(-1.1,4.98,.92*s),'gl','ket',u=8,v=6)
        tube([(-1.12,5.7,.55*s),(-1.15,5.2,.56*s),(-1.1,4.8,.52*s)],.03,'ro','ket',seg=6,sub=4); [sph(.07,(-1.13,5.4-.2*i,.56*s),'bo','ket',u=8,v=6) for i in range(3)]
    fin([(-1.22,5.65,-.36),(-1.24,5.65,.36)],[(-1.45,4.0,-.28),(-1.45,3.8,.3)],.035,'cl','ket',nu=10,nv=10,bulge=(-.12,0,0)); fin([(-1.3,5.2,-.14),(-1.32,5.2,.14)],[(-1.36,4.75,-.05),(-1.36,4.75,.05)],.05,'gl','ket',nu=4,nv=4)
    # Guertel und Schurz
    torus(.82,.13,(-.18,2.25,0),'le','hips',seg=28,ring=8,rot=(0,0,-20)); bigskull((.62,2.05,0),.38,'hips','bo',pitch=-15); fin([(.55,1.95,-.42),(.62,1.98,0),(.55,1.95,.42)],[(.7,.75,-.3),(.8,.55,0),(.7,.8,.32)],.06,'cl','schu',nu=12,nv=8,bulge=(.1,0,0)); [fin([(.62,1.9,z-.09),(.63,1.9,z+.09)],[(.78,1.0+.1*abs(z),z-.07),(.78,.95+.1*abs(z),z+.07)],.07,'le','schu',nu=4,nv=6) for z in(-.32,0,.32)]
    for s in S2:
        for i in range(5): bigskull((.35-.24*i,1.95-.05*math.sin(i*1.3),(.72+.06*math.sin(i))*s),.17,'hips','bo',horns=False,jaw=False) if i%2==0 else [torus(.08,.024,(.35-.24*i,2.02-.12*j,.78*s),'ir','hips',rot=(90*(j%2),0,0),seg=9,ring=5,sc=(1,1.3,1)) for j in range(4)]
def axt():
    b='wpn'; T=LEN; tube([X(-1.15),X(0),X(T),X(T+2.5)],.11,'le',b,seg=10,sub=4); wrap(X(-.5),X(.35),.12,9,b,'ro'); wrap(X(T-.35),X(T+.35),.12,7,b,'ro'); bigskull(X(-1.3),.24,b,'bo',horns=False,jaw=False); spike(X(-1.35),tuple(-D0),.1,.4,'ir',b)
    h=T+1.85
    # Blatt: Kieferplatte eines Behemoths, Eisen genietet, gezackte Schneide
    A=[X(h-.95,.95),X(h-.55,.42),X(h,.2),X(h+.55,.42),X(h+1.0,1.0)]; C_=[X(h-1.3,1.55),X(h-.75,1.95),X(h,2.12),X(h+.8,1.98),X(h+1.45,1.6)]
    fin(A,C_,.2,'ir',b,nu=22,nv=8,edge=.12,tipth=.25)
    for i in range(9): t=i/8*4; p=cr([V3(q) for q in C_],t); spike(tuple(p-E0*.1),tuple(E0+D0*(-.5+.125*i)),.13,.3+.1*(i%2),'th',b,seg=5)
    for s in S2: [tube([X(h-.55+.5*k,.55,.14*s),X(h-.4+.42*k,1.0,.13*s),X(h-.5+.52*k,1.45,.1*s)],.05,'gl',b,seg=6,sub=4,r2=.02) for k in range(3)]; [sph(.06,X(h-.6+.3*k,.42+.05*abs(k-2),.13*s),'br',b,u=8,v=6) for k in range(5)]
    # Gegenseite: Dornen und Schaedel, Bindung
    [spike(X(h-.35+.35*k,-.1),tuple(-E0+D0*(-.4+.4*k)),.13,.75-.12*abs(k-1),'ir',b,seg=7) for k in range(3)]; bigskull(X(h+.02,.32,0),.34,b,'bo',pitch=0,horns=True,jaw=False); [torus(.17,.05,X(h-.6+.4*k),'ro',b,rot=(0,math.degrees(math.atan2(-D0[2],D0[0])),math.degrees(math.asin(D0[1]))-90),seg=14,ring=6) for k in range(4)]
    spike(X(T+2.45),tuple(D0),.13,.6,'ir',b); [feather(X(h-1.15,-.05,.1*s),tuple(-D0*.6-E0*.7+N0*.35*s),.7,b,'cl') for s in S2]
C0=(GR+GL)/2; Y=lambda x,y=0,z=0:(C0[0]+x,C0[1]+y,C0[2]+z)
def quer(): 
    tube([X(-.42),X(0),X(LEN),X(LEN+.42)],.105,'le','wpn',seg=10,sub=3); wrap(X(-.3),X(.3),.115,6,'wpn','ro'); wrap(X(LEN-.3),X(LEN+.3),.115,6,'wpn','ro'); [sph(.15,X(t),'ir','wpn',u=10,v=8) for t in(-.45,LEN+.45)]
def drache():
    b='wpn'; quer(); lathe([(0,-1.1),(.24,-1.08),(.34,-.95),(.38,-.4),(.36,.2),(.3,.5),(.2,.6),(.17,1.5),(.2,1.55),(.2,1.75)],Y(0),'ir',b,rot=(0,0,-90),seg=24); [torus(.38-.02*k,.05,Y(-.8+.42*k),'br' if k%2 else 'dk',b,rot=(0,0,90),seg=22,ring=6) for k in range(4)]
    # Gasblasen in Knochenkaefigen
    for s in S2: sph(.33,Y(-.45,.34,.36*s),'gl' if 0 else 'me',b,sc=(1.35,1,1),u=18,v=12); [torus(.35,.035,Y(-.45+.22*k,.34,.36*s),'bo',b,rot=(0,0,90),seg=16,ring=5) for k in(-1,0,1)]; tube([Y(-.05,.42,.36*s),Y(.5,.5,.3*s),Y(.95,.28,.14*s)],.06,'cb',b,seg=8,sub=5); sph(.09,Y(-.95,.3,.3*s),'gl',b,u=10,v=8)
    # Drachenschaedel als Muendung, Maul weit offen
    H=Hull([E(C0[0]+1.35,C0[1]+.2,.22,.12,.3),E(C0[0]+1.7,C0[1]+.34,.32,.14,.46),E(C0[0]+2.15,C0[1]+.4,.24,.1,.38),E(C0[0]+2.7,C0[1]+.42,.17,.08,.28),E(C0[0]+3.05,C0[1]+.36,.1,.08,.16)]); U_=Hull([E(C0[0]+1.35,C0[1]-.18,.1,.16,.26),E(C0[0]+1.8,C0[1]-.4,.09,.14,.33),E(C0[0]+2.3,C0[1]-.55,.07,.11,.26),E(C0[0]+2.75,C0[1]-.62,.05,.08,.15)])
    for h in(H,U_):
        h.S0=h.S
    H.body('bo',b,sub=5); U_.body('bo',b,sub=5)
    for q in(H,U_): pass
    for s in S2:
        for h,v,d,n in((H,4.1,-1,8),(U_,1.7,1,6)):
            for i in range(n): p=h.S(1.2+.36*i if h is H else .9+.36*i,v,s); spike((p[0],p[1]+C0[2]*0-.03*d,p[2]+C0[2]),(.1,d,.15*s),.05,.24+.1*(i%3==0),'th',b,seg=5)
        sph(.11,Y(1.75,.42,.36*s),'cb',b,u=12,v=8); sph(.06,Y(1.8,.44,.42*s),'gl',b,u=8,v=6); tube([Y(1.5,.5,.28*s),Y(1.1,.85,.55*s),Y(.5,1.05,.7*s)],.12,'th',b,seg=9,r2=.012,sub=5); tube([Y(1.45,.3,.38*s),Y(1.1,.35,.7*s),Y(.75,.2,.85*s)],.09,'th',b,seg=8,r2=.012,sub=5)
    lathe([(.2,0),(.26,.1),(.27,.3),(.21,.34),(.13,.2)],Y(1.7,0),'dk',b,rot=(0,0,-90),seg=20); sph(.12,Y(1.95,-.02),'gl',b,u=12,v=8); nozzle(Y(1.75,-.24),.06,.3,b)
def moerser():
    b='wpn'; quer(); lathe([(0,-1.35),(.2,-1.33),(.5,-1.15),(.56,-.9),(.52,-.5),(.44,.0),(.42,1.0),(.46,1.45),(.6,1.7),(.62,1.85),(.5,1.86),(.4,1.6),(.36,.6),(0,.5)],Y(0,.12),'ir',b,rot=(0,0,-90),seg=30)
    for k in range(4): torus(.5-.02*k,.07,Y(-.75+.55*k,.12),'bo' if k%2 else 'br',b,rot=(0,0,90),seg=26,ring=7)
    for i in range(10): a=2*math.pi*i/10; c,q=math.cos(a),math.sin(a); tube([Y(1.45,.12+.52*c,.52*q),Y(1.95,.12+.76*c,.76*q),Y(2.35,.12+.6*c,.6*q)],.085,'th',b,seg=8,r2=.012,sub=5)
    sph(.3,Y(1.15,.12),'gl',b,u=16,v=10); bigskull(Y(-1.35,.15),.42,b,'bo',pitch=180,horns=False,jaw=False)
    # Schaedelmagazin oben, Knochenrinne, Zuendlunte
    for s in S2: tube([Y(-1.0,.72,.3*s),Y(-.2,.95,.34*s),Y(.7,.8,.3*s)],.06,'bo',b,seg=8,sub=5); [tube([Y(-.8+.45*k,.55,.25*s),Y(-.8+.45*k,.85,.36*s),Y(-.78+.45*k,1.15,.3*s)],.04,'ir',b,seg=6,sub=4) for k in range(4)]
    for k in range(3): bigskull(Y(-.65+.52*k,.92,0),.27,b,'bo',pitch=8*k,horns=False)
    for s in S2:
        for k in range(3): fin([Y(-.35+.45*k,.38,.45*s),Y(-.12+.45*k,.36,.45*s)],[Y(-.42+.45*k,-.1,.5*s),Y(-.18+.45*k,-.12,.5*s)],.06,'gl' if k==1 else 'ir',b,nu=4,nv=5)
        [torus(.075,.022,Y(1.0,-.4-.13*i,.25*s),'ir',b,rot=(90*(i%2),0,0),seg=9,ring=5,sc=(1,1.3,1)) for i in range(4)]
P_={'x':axt,'f':drache,'m':moerser}
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.026; kit.AOD=.35; smats()
    if a[0]=='back':
        for k,f in(('b',leib),('x',axt),('f',drache),('m',moerser)):
            n0=len(parts); f()
            for o,_,_ in parts[n0:]: o['var']=k
        finish('grath',B,size=2048,samples=6,margin=.002,lod=.18,full=.62,variants='bxfm',scale=SC); sys.exit()
    leib(); P_[a[0]](); m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4)
    cam,tgt,ln={'a':((15,6.6,9),(.4,3.4,0),58),'k':((9.5,6.4,4.5),(1.3,4.4,0),68),'s':((-12,9,11),(-.6,3.4,0),56)}[m]; preview(a[1],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=10,res=(600,600),mood=1)
