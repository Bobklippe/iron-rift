"""Krieger der Skarr: drei Koerper auf einem Skelett, eine gemeinsame Textur.
python skinf.py r|s|k bild.png [a|k|s]   Vorschau   |   python skinf.py back
r Reisser: Krokodil mit Hackbeil und Fleischerhaken · s Speerjaeger: schlanke Echse mit Halskragen und Fluchspeer · k Laichtraeger: Kroete mit Eiern in Rueckenwaben und Dornenkeule"""
from sk import *
SC=.5
B={'root':(None,(0,0,0)),'hips':('root',(-.25,2.2,0)),'tail1':('hips',(-.75,2.15,0)),'tail2':('tail1',(-1.9,1.9,0)),'tail3':('tail2',(-3.0,1.5,0)),'spine':('hips',(-.1,2.6,0)),'chest':('spine',(.2,3.2,0)),'neck':('chest',(.65,3.85,0)),'head':('neck',(1.05,4.15,0)),'jaw':('head',(1.05,3.98,0))}
SH=(.35,3.6,.85); EL=(.1,2.7,1.3); WR=(1.0,2.3,1.25); HP=(-.2,2.15,.48); KN=(.7,1.5,.62); AN=(-.35,.78,.62); TO=(.2,.06,.66)
for s,n in((1,'R'),(-1,'L')):
    m=lambda p:(p[0],p[1],p[2]*s)
    B['armU'+n]=('chest',m(SH)); B['armL'+n]=('armU'+n,m(EL)); B['hand'+n]=('armL'+n,m(WR)); B['fri'+n]=('head',(.95,4.15,.3*s)); B['thigh'+n]=('hips',m(HP)); B['shin'+n]=('thigh'+n,m(KN)); B['foot'+n]=('shin'+n,m(AN))
TL=[(-.5,2.15,0),(-1.2,2.08,0),(-1.9,1.9,0),(-3.0,1.5,0),(-4.1,1.1,0),(-5.0,1.0,0)]
tw=chain([(-.3,2.2,0),(-.75,2.15,0),(-1.9,1.9,0),(-3.0,1.5,0),(-5.0,1.0,0)],['hips','tail1','tail2','tail3'])
bw=chain([(-.3,1.9,0),(-.1,2.6,0),(.2,3.2,0),(.65,3.85,0),(1.1,4.2,0)],['hips','spine','chest','neck'])
def legs(m,k=1.,cl='bo',plate_='sc'):
    for s,n in((1,'R'),(-1,'L')):
        H,K,A,T=[V3((p[0],p[1],p[2]*s)) for p in(HP,KN,AN,TO)]; th,sh,ft='thigh'+n,'shin'+n,'foot'+n; q=lambda a,b,t,o:tuple(a+(b-a)*t+V3(o))
        sph(.5*k,tuple(H),m,th,sc=(1.05,1.05,.8),u=16,v=11); loft([tuple(H+V3((-.08,.12,0))),q(H,K,.4,(-.02,-.02,.07*s)),q(H,K,.8,(0,0,.02*s)),tuple(K)],[(.5*k,.4*k),(.47*k,.38*k),(.29*k,.27*k),(.22*k,.22*k)],m,th,seg=14)
        sph(.235*k,tuple(K),m,sh,u=12,v=9); loft([tuple(K),q(K,A,.3,(-.1,-.08,0)),q(K,A,.65,(-.03,-.03,0)),tuple(A)],[.22*k,(.3*k,.25*k),(.18*k,.17*k),.135*k],m,sh,seg=12); spike(tuple(K+V3((.15*k,.08,0))),(1,.45,.1*s),.11*k,.34,cl,sh,seg=6)
        sph(.16*k,tuple(A),m,ft,u=10,v=8); loft([tuple(A),q(A,T,.5,(-.03,.0,0)),tuple(T+V3((-.02,.14,0)))],[.14*k,.13*k,.17*k],m,ft,seg=10); spike(tuple(A+V3((-.1,.02,0))),(-1,.15,0),.08*k,.3,cl,ft,seg=6)
        for a in(-32,0,32):
            d=V3((math.cos(math.radians(a)),0,math.sin(math.radians(a)))); b=T+V3((-.05,.12,0)); loft([tuple(b),tuple(b+d*.3+V3((0,.02,0))),tuple(b+d*.56+V3((0,-.05,0)))],[.12*k,.12*k,.075*k],m,ft,seg=8,sub=3); spike(tuple(b+d*.52+V3((0,-.02,0))),tuple(d+V3((0,-.25,0))),.075*k,.32,'dk' if cl=='bo' else cl,ft,seg=6)
        for i in range(3): p=q(H,K,.15+.28*i,(.0,.34*k,.2*s)); spike(p,(-.35,1,.6*s),.11*k,.24*k,plate_,th,seg=5)
def arm(s,m,k=1.,claw=1):
    n='R' if s>0 else 'L'; S_,E1,W=[V3((p[0],p[1],p[2]*s)) for p in(SH,EL,WR)]; U,L_,H_='armU'+n,'armL'+n,'hand'+n; q=lambda a,b,t,o:tuple(a+(b-a)*t+V3(o))
    sph(.4*k,tuple(S_),m,U,sc=(1,1.05,.95),u=16,v=11); loft([tuple(S_),q(S_,E1,.35,(.05,.0,.06*s)),q(S_,E1,.75,(-.02,0,0)),tuple(E1)],[(.33*k,.3*k),(.32*k,.29*k),(.22*k,.21*k),.18*k],m,U,seg=12)
    sph(.2*k,tuple(E1),m,L_,u=12,v=9); loft([tuple(E1),q(E1,W,.3,(-.02,.03,.02*s)),q(E1,W,.75,(0,0,0)),tuple(W)],[.18*k,(.25*k,.23*k),.16*k,.13*k],m,L_,seg=12); spike(tuple(E1+V3((-.1,-.05,.02*s))),(-1,-.1,.1*s),.09*k,.34*k,'bo',L_,seg=6)
    sph(.17*k,tuple(W),m,H_,sc=(1.1,1,.8),u=12,v=9)
    if claw: # Finger greifen um einen Schaft
        for a in range(3): z=(-.1+.1*a)*k; p=W+V3((.1*k,.0,z)); loft([tuple(p),tuple(p+V3((.16*k,.03,0))),tuple(p+V3((.2*k,-.14*k,0))),tuple(p+V3((.08*k,-.2*k,0)))],[.07*k,.065*k,.055*k,.04*k],m,H_,seg=7,sub=3); spike(tuple(p+V3((.1*k,-.18*k,0))),(-1,-.35,0),.04*k,.15*k,'dk',H_,seg=5)
    return n,tuple(W)
def rumpf(m,k=1.,belly='be',hump=0):
    """Rumpf vom Becken bis zum Hals, Bauch in heller Schuppenhaut"""
    loft([(-.5,2.05,0),(-.25,2.35,0),(-.02,2.8,0),(.2,3.3,0),(.4,3.7,0),(.72,4.0,0),(1.05,4.2,0)],[(.42*k,.42*k),(.55*k,.56*k),(.56*k,.55*k),(.68*k,.78*k),(.55*k,.72*k),(.42*k,.42*k),(.36*k,.36*k)],m,'chest',seg=22,sub=4,w=bw)
    loft([(-.05,1.85,0),(.2,2.3,0),(.42,2.8,0),(.72,3.25,0),(.92,3.65,0)],[(.2*k,.3*k),(.24*k,.42*k),(.22*k,.42*k),(.26*k,.55*k),(.14*k,.35*k)],belly,'chest',seg=16,w=bw)
def tail(m,k=1.,end='club',n=11):
    loft(TL,[(.44*k,.42*k),(.42*k,.38*k),(.33*k,.28*k),(.22*k,.17*k),(.12*k,.09*k),(.03,.03)],m,'tail1',seg=14,sub=5,w=tw)
    P=[(p[0],p[1]+r*k,0) for p,r in zip(TL,(.42,.4,.31,.2,.1,.03))]
    with W_(tw):
        for i in range(n):
            t=i/(n-1)*4.7; p=cr([V3(q) for q in P],t); h=(.5-.07*t)*k
            for s in((1,-1) if t<2.6 else (0,)): fin([(p[0]+.18,p[1]-.05,.17*s*k),(p[0]-.02,p[1]+h*.8,.24*s*k),(p[0]-.2,p[1]+h,.27*s*k)],[(p[0]-.2,p[1]-.08,.17*s*k),(p[0]-.22,p[1]+h*.45,.23*s*k),(p[0]-.22,p[1]+h*.98,.27*s*k)],.09,'sc','tail1',nu=5,nv=3,edge=.3)
def schurz(k=1.,sk_=1):
    """Lendenschurz aus Leder, Kette, Schaedel"""
    torus(.6*k,.1,(-.18,2.25,0),'le','hips',seg=24,ring=7,sc=(1,1,1.0),rot=(0,0,-20)); fin([(.42*k,2.05,-.3),(.45*k,2.1,0),(.42*k,2.05,.3)],[(.5*k,1.15,-.16),(.6*k,.95,0),(.5*k,1.2,.18)],.06,'cl','hips',nu=10,nv=6,bulge=(.08,0,0)); fin([(-.75*k,2.2,-.3),(-.8*k,2.2,0),(-.75*k,2.2,.3)],[(-.9*k,1.5,-.22),(-.95*k,1.4,0),(-.9*k,1.5,.22)],.05,'le','hips',nu=8,nv=4)
    if sk_: skullbit((.5*k,2.12,0),.24,'hips',-10)
    for s in S2:
        for i in range(4): torus(.07,.022,(.32*k-.17*i,1.98-.05*math.sin(i*1.1),(.5+.04*i)*k*s),'ir','hips',rot=(90*(i%2),0,30),seg=10,ring=5,sc=(1.3,1,1))
def haft(a,b_,r,bone,mat='le'): tube([a,tuple((V3(a)+V3(b_))/2+V3((0,.02,.02))),b_],r,mat,bone,seg=8,r2=r*.9,sub=3)
def kroko(m,narbe=0):
    # Krokodilschaedel
    G=Hull([E(.7,4.2,.34,.36,.42),E(1.15,4.36,.38,.3,.56),E(1.6,4.3,.26,.24,.46),E(2.1,4.18,.17,.16,.33),E(2.75,4.14,.15,.14,.29),E(3.2,4.18,.22,.15,.36),E(3.5,4.12,.12,.11,.24)]); G.body(m,'head',sub=5)
    J=Hull([E(.85,3.92,.12,.24,.46),E(1.4,3.88,.08,.24,.46),E(2.1,3.86,.05,.17,.31),E(2.8,3.87,.05,.13,.25),E(3.4,3.9,.05,.1,.2)]); J.body('be','jaw',sub=5); loft([(1.1,3.97,0),(1.9,3.93,0),(2.7,3.95,0),(3.2,3.98,0)],[(.05,.3),(.07,.2),(.07,.15),(.03,.06)],'me','jaw',seg=10); G.plate(1.2,5.2,4.6,6,'me','head',th=.02,off=.0,nu=8)
    for s in S2:
        for i in range(12):
            u=1.7+.33*i; p=G.S(min(5.8,u),4.1,s); L_=.2+.16*(i%3==1)+.1*(i in(8,9)); spike((p[0],p[1]+.06,p[2]),(.05,-1,.22*s),.055+.02*(i%3==1),L_,'th','head',seg=6)
            u=1.35+.24*i; p=J.S(min(3.9,u),1.6,s); spike((p[0]+.05,p[1]-.05,p[2]),(.05,1,.25*s),.05+.02*(i%3==0),.17+.17*(i%3==0),'th','jaw',seg=6)
        sph(.2,(1.36,4.66,.34*s),m,'head',sc=(1.3,.95,.8),u=14,v=10); sph(.115,(1.46,4.68,.44*s),'gl','head',sc=(1.1,.9,.6),u=12,v=8); fin([(1.05,4.72,.2*s),(1.35,4.95,.3*s),(1.75,4.66,.3*s)],[(1.05,4.66,.5*s),(1.35,4.8,.58*s),(1.72,4.58,.46*s)],.1,'sc','head',nu=9,nv=3)
        for k in range(3): spike((.95-.15*k,4.55-.12*k,(.42+.05*k)*s),(-1,.5-.2*k,.5*s),.11-.02*k,.55-.1*k,'bo','head',bend=(-.1,.1,0),seg=7)
        sph(.07,(3.35,4.36,.13*s),'sc','head',u=8,v=6); [spike(tuple(G.S(2.4+.7*k,.9,s)),(-.3,1,.3*s),.07,.16,'sc','head',seg=5) for k in range(4)]
        for k in range(2): p=G.S(2.7+k*.8,2.4,s); torus(.09,.022,tuple(p+V3((0,-.02,.03*s))),'ir','head',rot=(80,0,0),seg=10,ring=5)
def reisser():
    m='hi'; rumpf(m,1.06); tail(m); legs(m,1.05); schurz()
    with W_(bw): scutes([(-.75,2.65,0),(-.5,3.0,0),(-.35,3.5,0),(-.1,4.0,0),(.45,4.38,0)],8,'chest',l=.42,r=.17,rows=(0,.75,1.4),wd=.62,lean=-.55,w=None); 
    kroko(m)
    for s in S2: arm(s,m,1.15)
    # Schulterpanzer aus halbem Schaedel, Runen, Knochenkette, Voodoo-Beutel
    bigskull((.25,4.0,1.12),.52,'armUR','bo',pitch=20,horns=True,jaw=False)
    fin([(-.2,3.95,-.75),(.3,4.22,-1.0),(.8,3.95,-.85)],[(-.2,3.35,-1.25),(.3,3.45,-1.42),(.75,3.4,-1.2)],.12,'ir','armUL',nu=10,nv=5,bulge=(0,.05,-.12)); [spike((-.05+.35*k,3.95-.05*k,-1.2),(-.1,.9,-.8),.09,.42,'ir','armUL',seg=6) for k in range(3)]
    for s,n in((1,'R'),(-1,'L')): [torus(.24-.012*i,.035,(.3+.17*i,2.63-.09*i,1.28*s),'ir' if i%2 else 'le','armL'+n,rot=(0,0,66),seg=14,ring=5) for i in range(4)]
    with W_(bw):
        for i in range(9): a=-1.2+.3*i; sph(.085 if i%2 else .1,(.78+.32*math.cos(a),3.62-.24*math.cos(a)+.06*abs(a),.6*math.sin(a)),'bo','chest',u=8,v=6)
        for i,(x,y,z) in enumerate([(.93,3.32,.0),(.86,3.08,.18),(.8,2.86,-.12),(.7,2.62,.1)]): fin([(x+.05,y+.1,z-.1),(x+.07,y+.03,z+.02)],[(x+.06,y-.02,z-.02),(x+.05,y-.1,z+.12)],.05,'gl','chest',nu=3,nv=2)
    for s,n in((1,'R'),(-1,'L')):
        for i in range(3): p=(.42-.1*i,3.35-.24*i,(1.27+.09*i)*s); fin([(p[0]+.1,p[1]+.08,p[2]),(p[0]-.12,p[1]+.02,p[2]+.03*s)],[(p[0]+.08,p[1]+.0,p[2]+.02*s),(p[0]-.12,p[1]-.08,p[2]+.03*s)],.05,'gl','armU'+n,nu=3,nv=2)
    # Hackbeil (rechts): rostige Platte mit eingesetzten Zaehnen
    W=V3((1.12,2.2,1.25)); haft((.95,1.75,1.25),(1.5,3.3,1.25),.075,'handR'); wrap((.98,1.85,1.25),(1.25,2.6,1.25),.085,7,'handR')
    fin([(1.32,2.85,1.25),(1.62,3.6,1.25),(1.75,4.35,1.25),(2.0,4.75,1.25)],[(1.85,2.6,1.25),(2.45,3.15,1.25),(2.75,3.85,1.25),(2.72,4.6,1.25)],.13,'ir','handR',nu=14,nv=6,edge=.15,tipth=.8)
    for i in range(6): t=i/5; p=cr([V3((1.95,2.65,1.25)),V3((2.45,3.15,1.25)),V3((2.75,3.85,1.25)),V3((2.72,4.5,1.25))],t*3); spike(tuple(p),(1,-.45+.5*t,0),.09,.3,'th','handR',seg=5)
    sph(.13,(.92,1.68,1.25),'bo','handR',u=10,v=8); cyl(.09,.09,.16,(2.05,4.0,1.25),'cb','handR',rot=(90,0,0),seg=12); fin([(1.75,3.4,1.33),(1.95,3.3,1.33)],[(2.05,3.75,1.33),(2.25,3.6,1.33)],.03,'gl','handR',nu=4,nv=2)
    # Fleischerhaken (links) mit Kette
    haft((.95,1.95,-1.25),(1.35,2.95,-1.25),.07,'handL'); tube([(1.32,2.9,-1.25),(1.75,3.4,-1.25),(2.4,3.35,-1.25),(2.55,2.75,-1.25),(2.15,2.45,-1.25),(1.95,2.7,-1.25)],.1,'ir','handL',seg=9,r2=.015,sub=6); spike((2.45,3.25,-1.25),(1,.5,0),.07,.35,'ir','handL')
    for i in range(6): torus(.08,.024,(.9-.05*i,1.85-.14*i,-1.25-.02*(i%2)),'ir','handL',rot=(90*(i%2),0,75),seg=10,ring=5,sc=(1.3,1,1))
def speer():
    m='h2'; rumpf(m,.82); tail(m,.82,n=9); legs(m,.86); schurz(.82,0)
    with W_(bw): loft([(.55,3.8,0),(.85,4.15,0),(1.0,4.45,0),(1.3,4.62,0)],[.33,.27,.25,.24],m,'neck',seg=14)
    G=Hull([E(.95,4.55,.24,.22,.28),E(1.35,4.68,.27,.2,.36),E(1.8,4.64,.2,.14,.29),E(2.35,4.55,.13,.1,.2),E(2.75,4.5,.07,.07,.11)]); G.body(m,'head',sub=5); J=Hull([E(1.1,4.42,.06,.13,.27),E(1.6,4.4,.04,.13,.27),E(2.2,4.38,.03,.09,.17),E(2.65,4.4,.03,.05,.08)]); J.body('be','jaw',sub=5)
    tube([(1.6,4.42,0),(2.4,4.4,.03),(3.0,4.3,-.05),(3.3,4.42,.0)],.05,'me','jaw',seg=6,r2=.015,sub=4); [tube([(3.0,4.3,-.04),(3.25,4.3,.12*s),(3.45,4.42,.2*s)],.025,'me','jaw',seg=5,r2=.008,sub=3) for s in S2]
    for s,n in((1,'R'),(-1,'L')):
        for i in range(8): p=G.S(1.6+.28*i,4.2,s); spike((p[0],p[1]+.03,p[2]),(0,-1,.2*s),.032,.15,'th','head',seg=5); p=J.S(1.0+.24*i,1.6,s); spike((p[0],p[1]-.03,p[2]),(0,1,.2*s),.03,.13,'th','jaw',seg=5)
        sph(.14,(1.5,4.82,.3*s),'sc','head',sc=(1.2,.9,.7),u=12,v=9); sph(.1,(1.56,4.82,.38*s),'gl','head',sc=(1.1,.9,.55),u=10,v=8); spike((1.25,4.92,.2*s),(-1,.9,.3*s),.1,.8,'bo','head',bend=(-.15,.25,0),seg=7); spike((1.45,4.95,.18*s),(-.5,1,.25*s),.07,.4,'bo','head',seg=6)
        # Halskragen: Haut zwischen Knochenspangen, klappt im Angriff auf
        A=[];C_=[]; R_=[]
        for k in range(6): a=math.radians(78-34*k); y,z=math.sin(a),math.cos(a); A.append((1.0,4.55+.2*y,(.12+.18*abs(z))*s)); r=1.35-.12*abs(k-2); C_.append((.35-.05*k,4.5+r*y,(.15+r*max(.12,z))*s)); R_.append((A[-1],C_[-1]))
        fin(A,C_,.05,'me','fri'+n,nu=20,nv=5,bulge=(-.12,0,0),edge=.6,tipth=1)
        for a_,c_ in R_: tube([a_,tuple((V3(a_)+V3(c_))/2+V3((-.1,0,0))),tuple(V3(c_)+(V3(c_)-V3(a_))*.12)],.055,'bo','fri'+n,seg=6,r2=.015,sub=3)
        arm(s,m,.84)
        for i in range(3): torus(.17,.03,(.45+.14*i,2.55-.065*i,1.27*s),'br' if i==1 else 'le','armL'+n,rot=(0,0,66),seg=12,ring=5)
        for i in range(2): feather((.2,3.55-.25*i,(1.12+.1*i)*s),(-.6,-1,.5*s),.75,'armU'+n,'cl' if i else 'ro')
    with W_(bw): scutes([(-.6,2.6,0),(-.38,3.0,0),(-.22,3.5,0),(.1,3.95,0),(.6,4.4,0),(.95,4.75,0)],11,'chest',l=.5,r=.09,lean=-.9,w=None)
    with W_(bw): # Speerbuendel im Koecher
        lathe([(.2,-.55),(.24,-.4),(.22,.4),(.26,.5)],(-.6,3.45,.1),'le','chest',rot=(25,0,20),seg=14); 
        for k in range(4): a=V3((-.3,2.4,-.25+.12*k)); d=V3((-.36+.05*k,1,.35-.12*k)); d/=np.linalg.norm(d); tube([tuple(a),tuple(a+d*1.7),tuple(a+d*3.1)],.045,'ro','chest',seg=6,sub=2); spike(tuple(a+d*3.05),tuple(d),.1,.5,'bo' if k%2 else 'ir','chest',seg=4)
        tube([(-.5,3.9,.5),(.2,3.95,.62),(.75,3.4,.2),(.6,2.7,-.4),(-.2,2.55,-.5)],.055,'le','chest',seg=6,sub=4)
        for i in range(3): fin([(.78-.04*i,3.4-.25*i,-.12),(.8-.04*i,3.33-.25*i,.12)],[(.78-.04*i,3.32-.25*i,-.12),(.79-.04*i,3.26-.25*i,.12)],.04,'gl','chest',nu=3,nv=2)
    # Fluchspeer (rechte Hand): Knochenklinge, Schaedel, Federn, gluehender Kern
    z=1.25; X=lambda t,o=0:(1.1+t*.985-o*.17,2.25+t*.17+o*.985,z); tube([X(-2.3),X(0),X(2.4)],.065,'ro','handR',seg=8,sub=3); [torus(.08,.028,X(-.35+.12*i),'le','handR',rot=(0,0,-80),seg=10,ring=5) for i in range(7)]
    fin([X(2.3,.05),X(2.8,.28),X(3.4,.2),X(4.1,.0)],[X(2.3,-.05),X(2.8,-.28),X(3.4,-.18),X(4.08,-.02)],.12,'bo','handR',nu=14,nv=4,edge=.1); [spike(X(2.55+.3*i,.2*q),( -.9,.8*q,0),.05,.34,'bo','handR',seg=5) for i in range(3) for q in(1,-1)]
    fin([X(2.45,.07),X(3.5,.03)],[X(2.45,-.07),X(3.5,-.03)],.16,'gl','handR',nu=6,nv=2,edge=.8); skullbit(X(2.2,.12),.2,'handR',10); [feather(X(2.05-.12*i,-.05),(-.5,-1,.25*(i-1)),.7,'handR','cl' if i%2 else 'ro') for i in range(3)]; spike(X(-2.25),(-1,-.17,0),.07,.4,'ir','handR')
    # linke Hand: Knochenschild am Unterarm
    fin([(.2,3.05,-1.45),(.62,3.3,-1.6),(1.1,2.9,-1.5)],[(.3,1.95,-1.5),(.68,1.6,-1.62),(1.1,1.95,-1.5)],.09,'bo','armLL',nu=12,nv=7,bulge=(0,0,-.18)); bigskull((.72,2.55,-1.78),.2,'armLL','bo',horns=False,jaw=False); [spike((.25+.22*i,3.12-.1*abs(i-2)+.08,-1.55),(-.3+.15*i,1,-.4),.055,.3,'th','armLL',seg=5) for i in range(5)]
def kroete():
    m='h3'; legs(m,1.3,plate_='sc'); schurz(1.25)
    with W_(bw):
        loft([(-.75,2.0,0),(-.45,2.45,0),(-.1,2.95,0),(.25,3.4,0),(.7,3.75,0),(1.15,3.95,0)],[(.5,.6),(.85,.98),(1.0,1.15),(.95,1.12),(.75,.98),(.5,.75)],m,'chest',seg=26,sub=5); sph(.95,(.42,2.7,0),'be','spine',sc=(.85,1.05,1.05),u=24,v=16)
    with W_(tw): loft([(-.6,2.1,0),(-1.2,1.95,0),(-1.7,1.7,0)],[(.5,.5),(.3,.28),(.05,.05)],m,'tail1',seg=12)
    # Waben im Ruecken: dicke Hautringe, darin Eier; aus einigen draengen Junge
    C0=V3((.05,2.95,0)); k=0
    for i,(el,n_) in enumerate([(18,5),(44,5),(70,4),(96,3)]):
        for j in range(n_):
            a=math.radians((j-(n_-1)/2)*(34 if i<2 else 38)); e=math.radians(180-el); d=V3((math.cos(e)*math.cos(a),math.sin(e),math.cos(e)*math.sin(a)*-1)); d/=np.linalg.norm(d); p=C0+d*V3((1.02,1.12,1.18)); r=.25+.05*((k*7)%3)/2; rx=math.degrees(math.atan2(d[2],d[1])); rz=-math.degrees(math.asin(max(-1,min(1,d[0]))))
            with W_(bw):
                M=Vector((0,1,0)).rotation_difference(Vector(d)).to_euler(); rt=tuple(math.degrees(q) for q in M); torus(r*1.08,r*.36,tuple(p),m,'chest',rot=rt,seg=16,ring=7); cyl(r,r,.1,tuple(p-d*.05),'cb','chest',rot=rt,seg=14)
                if k%4==1: # Junges: Kopf und zwei Haendchen
                    u_=np.cross(d,V3((0,0,1))); u_/=np.linalg.norm(u_); v_=np.cross(d,u_); sph(r*.72,tuple(p+d*r*.75),'be','chest',u=12,v=9); [sph(r*.2,tuple(p+d*r*1.2+v_*r*.42*s-u_*r*.2),'gl','chest',u=8,v=6) for s in S2]; [tube([tuple(p+v_*r*.8*s),tuple(p+d*r*.7+v_*r*1.15*s),tuple(p+d*r*.35+v_*r*1.7*s)],r*.17,'be','chest',seg=6,r2=r*.08,sub=3) for s in S2]
                else: sph(r*.95,tuple(p+d*r*.12),'eg','chest',u=14,v=10); sph(r*.3,tuple(p+d*r*.95),'cb','chest',u=8,v=6)
            k+=1
    # Kopf: riesiges Maul ohne Hals, Kehlsack
    G=Hull([E(.7,4.0,.3,.25,.75),E(1.2,4.2,.36,.25,.98),E(1.75,4.15,.3,.22,.92),E(2.2,4.02,.2,.17,.66),E(2.45,3.95,.1,.1,.36)]); G.body(m,'head',sub=5); J=Hull([E(.8,3.75,.14,.3,.78),E(1.3,3.72,.1,.5,.95),E(1.85,3.75,.08,.4,.86),E(2.3,3.8,.06,.18,.58),E(2.5,3.82,.05,.08,.3)]); J.body('be','jaw',sub=5)
    loft([(1.2,3.84,0),(1.7,3.86,0),(2.2,3.86,.05),(2.5,3.72,.1),(2.55,3.35,.15)],[(.08,.5),(.1,.42),(.08,.28),(.07,.2),(.04,.1)],'me','jaw',seg=12)
    for s in S2:
        for i in range(9): p=G.S(1.0+.34*i,4.2,s); spike((p[0],p[1]+.06,p[2]),(.1,-1,.2*s),.06,.2+.12*(i%2),'th','head',seg=5); p=J.S(.9+.33*i,1.2,s); spike((p[0],p[1]-.06,p[2]),(.05,1,.15*s),.06,.2+.14*((i+1)%2),'th','jaw',seg=5)
        spike((2.0,3.8,.55*s),(.5,1,.4*s),.13,.75,'bo','jaw',bend=(.05,.1,0),seg=7); sph(.27,(1.35,4.55,.55*s),m,'head',u=16,v=11); sph(.2,(1.46,4.6,.62*s),'gl','head',sc=(1,.85,.8),u=14,v=10); sph(.09,(1.6,4.6,.68*s),'cb','head',sc=(.5,1,1),u=8,v=6)
        for i in range(7): a=i*2.4; p=G.S(.4+.45*i,1.2+.5*(i%3),s); sph(.07+.03*(i%3),tuple(p),m if i%2 else 'eg','head',u=8,v=6)
        n,_=arm(s,m,1.4); 
        with W_(bw):
            for i in range(8): a=i*1.9; x,y,z=.55+.3*math.cos(a),3.4+.35*math.sin(a),(.98+.03*i)*s; sph(.09+.03*(i%3),(x,y,z*.98),m if i%3 else 'eg','chest',u=8,v=6)
        for i in range(3): torus(.3,.045,(.35+.16*i,2.6-.075*i,1.28*s),'ro','armL'+n,rot=(0,0,66),seg=14,ring=6)
    with W_(bw):
        for i in range(11): a=-1.5+.3*i; p=(.62+.62*math.cos(a),3.35-.22*math.cos(a),1.02*math.sin(a)); (skullbit((p[0]+.08,p[1]-.12,p[2]),.17,'chest',-10) if i in(3,5,7) else sph(.09,p,'bo','chest',u=8,v=6))
    # Dornenkeule: Wurzelstamm mit Schaedel und Eisendornen
    z=1.25; X=lambda t,o=0,q=0:(1.05+t*.62-o*.78,2.2+t*.78+o*.62,z+q); tube([X(-.9),X(0),X(1.2,.05),X(2.2)],.11,'ro','handR',seg=9,r2=.2,sub=4); wrap(X(-.7),X(.5),.13,8,'handR'); loft([X(1.5),X(2.0,.04),X(2.7,-.03),X(3.25)],[.2,.42,.46,.2],'ro','handR',seg=14)
    for i in range(16): a=i*2.4; t=1.75+.09*i; c,s_=math.cos(a),math.sin(a); r=.38; spike(X(t,r*c,r*s_),(-.78*c+.15,.62*c+.2,s_),.1,.42,'ir' if i%3 else 'th','handR',seg=6)
    torus(.43,.06,X(2.05),'ir','handR',rot=(0,0,-38),seg=18,ring=6); bigskull(X(3.05,-.15),.36,'handR','bo',pitch=15,horns=False,jaw=False); [torus(.09,.025,X(-.95-.13*i),'ir','handR',rot=(90*(i%2),0,50),seg=10,ring=5,sc=(1.3,1,1)) for i in range(4)]
    # linke Hand: Schaedel-Raeuchertopf
    bigskull((1.15,1.45,-1.25),.36,'handL','bo',horns=False); tube([(1.1,2.2,-1.25),(1.12,1.9,-1.22),(1.12,1.7,-1.25)],.04,'ro','handL',seg=6,sub=3); sph(.17,(1.12,1.72,-1.25),'gl','handL',u=10,v=8)
V_={'r':reisser,'s':speer,'k':kroete}
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.03; kit.AOD=.35; smats()
    if a[0]=='back':
        for k in'rsk':
            n0=len(parts); V_[k]()
            for o,_,_ in parts[n0:]: o['var']=k
        finish('skinf',B,size=2048,samples=6,margin=.002,lod=.125,full=.5,variants='rsk',scale=SC); sys.exit()
    V_[a[0]](); m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4); inst={b:[I] for b in B}
    cam,tgt,ln={'a':((13.4,5.4,8.0),(.4,2.7,0),84),'k':((10,5.6,4.5),(1.5,4.0,0),95),'s':((-9.5,8,10),(-.5,2.7,0),74)}[m]; preview(a[1],inst,cam=cam,tgt=tgt,lens=ln,spp=12,res=(640,560),mood=1)
