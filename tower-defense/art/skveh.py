"""Kriegstiere der Skarr: python skveh.py 1..5 bild.png [a|t|f]  |  python skveh.py back a|b
1 Sumpfraptor · 2 Panzerkroko · 3 Kriegswaran mit Hakenwerfer-Saenfte · 4 Dornenruecken mit Voodoo-Turm · 5 Gor'Moth mit Kampfturm"""
from skinf import *
import skhyd as HY
from ktveh import legs as legM
nrm=lambda v:(lambda q:q/np.linalg.norm(q))(V3(v))
def kopf(q,P,sc,m,horn=0,sq=(1,1,1)):
    """Krokodilkopf an Punkt P; sq verzerrt ihn zu Raptor, Waran oder Koloss"""
    k0=len(parts); HY.NK[q]=[(0,0,0)]*3+[tuple(P)]; HY.kopf(q,sc,m,horn); x,y,z=P
    for o,_,_ in parts[k0:]:
        for v in o.data.vertices: v.co=(x+(v.co.x-x)*sq[0],-z+(v.co.y+z)*sq[2],y+(v.co.z-y)*sq[1])
def bein(k,K,F,ank,r,m,n=3,hock=None,sp=1.,pl='sc',cl=1.):
    """Bein in der Ebene: Schenkel, Unterschenkel (mit Sprunggelenk), Fuss mit Krallen"""
    a,s,f=k+'a',k+'s',k+'f'; O,K,F=V3((0,0,0)),V3((*K,0)),V3((*F,0)); d=K/np.linalg.norm(K); nn=V3((-d[1],d[0],0)); nn=nn if nn[1]>0 or nn[0]<0 else -nn
    sph(r*1.25,(0,0,0),m,a,sc=(1.05,1.1,.8),u=18,v=12); loft([(0,r*.2,0),tuple(K*.4+nn*r*.18),tuple(K)],[(r*1.15,r*.95),(r*1.08,r*.9),(r*.68,r*.6)],m,a,seg=16)
    for i in range(5):
        for w in S2: q=K*(.12+.17*i); spike(tuple(q+nn*r*(.55-.05*i)+V3((0,0,r*.55*w))),tuple(nn*.9+d*.5+V3((0,0,.7*w))),r*.2,r*(.62-.06*i),pl,a,seg=6)
    for w in S2: fin([tuple(nn*r*1.0-d*r*.1),tuple(K*.5+nn*r*1.0)],[tuple(V3((0,0,r*1.0*w))-d*r*.1),tuple(K*.55+V3((0,0,r*.85*w)))],r*.16,'le',a,nu=8,nv=5,bulge=tuple(nn*r*.2+V3((0,0,r*.25*w))))
    J=V3((*hock,0)) if hock else (K+F)/2; sph(r*.66,tuple(K),m,s,u=14,v=10); loft([tuple(K),tuple(K*.6+J*.4),tuple(J),tuple(F)],[(r*.64,r*.58),(r*.66,r*.56),(r*.42,r*.4),(r*.4,r*.42)],m,s,seg=14); spike(tuple(K+d*r*.3),tuple(d+nn*.3),r*.24,r*.9*sp,'bo',s,seg=7)
    if hock: spike(tuple(J),tuple(nrm(J-(K+F)/2)+V3((0,.4,0))),r*.2,r*.8,'bo',s,seg=6)
    e=nrm(F-J); [torus(r*.47,r*.09,tuple(J+(F-J)*(.25+.28*i)),('le','ro','ir')[i],s,rot=(0,0,math.degrees(math.atan2(e[1],e[0]))-90),seg=16,ring=6) for i in range(3)]
    loft([tuple(F+V3((0,r*.1,0))),tuple(F+V3((r*.12,-ank*.5,0))),tuple(F+V3((r*.2,-ank*.85,0)))],[r*.42,r*.52,r*.5],m,f,seg=14)
    A=[-34,0,34] if n==3 else [-46,-15,15,46]
    for g in A:
        t=V3((math.cos(math.radians(g)),0,math.sin(math.radians(g)))); b=F+V3((r*.15,-ank*.72,0)); loft([tuple(b+t*r*.2),tuple(b+t*r*.75+V3((0,r*.1,0))),tuple(b+t*r*1.25+V3((0,-r*.05,0)))],[r*.3,r*.27,r*.17],m,f,seg=9,sub=3); spike(tuple(b+t*r*1.15),tuple(t+V3((0,-.22,0))),r*.2,r*.85*cl,'dk',f,bend=(0,-r*.12,0),seg=7)
    spike(tuple(F+V3((-r*.2,-ank*.6,0))),(-1,-.25,0),r*.16,r*.6,'dk',f,seg=6)
def schwanz(nm,P,R,m,n=8,h=.5,end=0):
    """Schwanz aus Teilen nm[0..]: jeder Abschnitt ein eigener Drehpunkt"""
    for i,b in enumerate(nm):
        Q=[V3(p) for p in P[i]]; loft(P[i],R[i],m,b,seg=16,sub=5); r=lambda t:cr([V3((q if not isinstance(q,tuple) else q[0],0,0)) for q in R[i]],t)[0]
        for k in range(n):
            t=(k+.3)/n*(len(Q)-1); p=cr(Q,t); rr=max(.02,r(t)); hh=h*(1-.45*i/len(nm)-.35*k/n); [fin([(p[0]+rr*.35,p[1]+rr*.8,.35*rr*s),(p[0]-rr*.1,p[1]+rr+hh*.8,.55*rr*s),(p[0]-rr*.45,p[1]+rr+hh,.6*rr*s)],[(p[0]-rr*.4,p[1]+rr*.8,.35*rr*s),(p[0]-rr*.5,p[1]+rr+hh*.4,.55*rr*s),(p[0]-rr*.5,p[1]+rr+hh*.95,.6*rr*s)],.1,'sc',b,nu=5,nv=3,edge=.3) for s in S2]
def gurt(x,y,r,b,w=1.,mat='ro',th=.08): torus(r,th,(x,y,0),mat,b,rot=(0,0,90),seg=34,ring=7,sc=(1,1,w))
def talis(p,b,k=0,l=.5):
    """Anhaenger am Seil: Schaedelchen, Feder oder Glasperle"""
    x,y,z=p; tube([p,(x,y-l*.5,z*1.02)],.022,'ro',b,seg=5,sub=1)
    if k%3==0: bigskull((x,y-l*.75,z*1.03),l*.42,b,'bo',horns=False,jaw=False)
    elif k%3==1: [feather((x,y-l*.45,z*1.02),(.15*w,-1,.05*w),l*.95,b,'cl') for w in(-1,1)]
    else: sph(l*.2,(x,y-l*.6,z*1.02),'gl',b,u=10,v=8); torus(l*.2,.02,(x,y-l*.6,z*1.02),'br',b,seg=12,ring=5)
def sattel(x,y,b,w=.62):
    fin([(x-.75,y+.05,-w),(x-.8,y+.12,0),(x-.75,y+.05,w)],[(x+.7,y+.0,-w*.85),(x+.75,y+.08,0),(x+.7,y+.0,w*.85)],.16,'le',b,nu=14,nv=8,bulge=(0,.12,0)); fin([(x-.7,y+.1,-w*.8),(x-.98,y+.75,-w*.45),(x-1.02,y+.9,0)],[(x-.7,y+.1,w*.8),(x-.98,y+.75,w*.45),(x-1.02,y+.9,.01)],.12,'bo',b,nu=10,nv=6); bigskull((x+.85,y+.25,0),.26,b,'bo',pitch=.2)
    for s in S2: tube([(x+.1,y,w*s),(x+.15,y-.7,(w+.3)*s)],.045,'le',b,seg=6,sub=3); torus(.2,.045,(x+.17,y-.92,(w+.32)*s),'ir',b,rot=(90,0,0),seg=16,ring=6)
# ---------------------------------------------------------------- 1 Sumpfraptor
def raptor():
    b='s1'; m='hi'
    H=Hull([E(-1.75,3.0,.35,.4,.36),E(-1.2,3.1,.66,.72,.66),E(-.2,3.15,.78,.88,.78,.06),E(.8,3.2,.72,.85,.7,.05),E(1.5,3.4,.5,.55,.48),E(1.85,3.55,.25,.3,.26)]); H.body(m,b,sub=5); loft([(-1.3,2.62,0),(-.2,2.5,0),(.8,2.6,0),(1.6,3.1,0)],[(.2,.4),(.24,.55),(.26,.52),(.22,.36)],'be',b,seg=14)
    scutes([(-1.6,3.45,0),(-.9,3.85,0)],4,b,l=.6,r=.15,rows=(0,.6),wd=.55,lean=-.6); scutes([(.9,3.95,0),(1.6,3.9,0)],3,b,l=.55,r=.14,rows=(0,.6),wd=.5,lean=-.5); sattel(-.1,4.0,b,.55); gurt(-.65,3.12,.86,b,.98); gurt(.55,3.15,.86,b,.94,'le')
    for s in S2:
        for i in range(4): talis((-.55+.38*i,3.1-.1*(i%2),.92*s),b,i,.45)
        rune((.95,3.35,.74*s),(1,.05,0),(0,1,-.3*s),.22,b,1,r=.035); fin([(1.1,3.7,.42*s),(.4,3.75,.72*s),(-.3,3.6,.8*s)],[(1.2,3.1,.72*s),(.4,2.85,.95*s),(-.3,2.95,.98*s)],.1,'bo',b,nu=12,nv=5,bulge=(0,.05,.12*s))
        # Greifarme mit Sichelkrallen
        S,El,W=V3((1.3,2.85,.5*s)),V3((1.15,2.15,.82*s)),V3((1.85,2.0,.62*s)); sph(.24,tuple(S),m,b,u=12,v=9); loft([tuple(S),tuple(El)],[.2,.13],m,b,seg=10); loft([tuple(El),tuple(W)],[.14,.1],m,b,seg=10); wrap(tuple(El+(W-El)*.3),tuple(W),.13,4,b)
        for k in(-1,0,1): tube([tuple(W),tuple(W+V3((.25,.05,.1*k))),tuple(W+V3((.42,-.22,.14*k)))],.055,'dk',b,seg=7,r2=.01,sub=4)
        for k in range(3): feather(tuple(El+V3((-.05,-.02+.1*k,.04*s))),(-1,-.35+.2*k,.35*s),.75-.1*k,b)
    # Hals, Kopf, Federkamm
    b='headA'; N=[(1.3,3.35,0),(2.0,3.8,0),(2.35,4.5,0),(2.75,5.0,0)]; loft(N,[(.5,.44),(.4,.35),(.33,.3),(.34,.32)],m,b,seg=15,sub=6); loft([tuple(V3(p)+V3((.2,-.14,0))) for p in N],[(.26,.3),(.22,.26),(.18,.2),(.14,.2)],'be',b,seg=11); kopf('A',(2.85,5.05,0),.78,m,0,(1.0,1.0,.78))
    for i in range(7): p=cr([V3(q) for q in N],.35+.4*i); feather((p[0]-.28,p[1]+.18,.05*(-1)**i),(-.9+.12*i,.5+.12*i,.16*(-1)**i),.7+.06*i,b,'cl' if i%2 else 'ro')
    for i in range(3): p=cr([V3(q) for q in N],.7+.6*i); torus(.4-.04*i,.05,tuple(p),('ro','le','ro')[i],b,rot=(0,0,-35+12*i),seg=18,ring=6)
    [talis((2.05,3.55,.36*s),b,0 if s>0 else 2,.45) for s in S2]
    schwanz(['s1t','s1u'],[[(-1.5,3.05,0),(-2.4,3.1,0),(-3.4,3.2,0)],[(-3.3,3.2,0),(-4.4,3.35,0),(-5.6,3.6,0)]],[[(.5,.46),(.36,.32),(.24,.2)],[(.25,.21),(.15,.12),(.03,.03)]],m,7,.32)
    [feather((-5.2+.12*i,3.52,0),(-1,.25+.1*i,.4*(-1)**i),.9,'s1u') for i in range(5)]; torus(.26,.05,(-3.0,3.17,0),'br','s1t',rot=(0,0,90),seg=16,ring=6)
    bein('s1l',(.62,-1.0),(.0,-2.5),.36,.5,m,3,hock=(-.42,-1.75),cl=1.35)
# ---------------------------------------------------------------- 2 Panzerkroko
def kroko2():
    b='s2'; m='h2'
    H=Hull([E(-2.7,1.85,.45,.5,.7),E(-1.9,2.0,.78,.75,1.2,.05),E(-.4,2.1,.92,.88,1.55,.08),E(1.0,2.1,.86,.85,1.45,.06),E(2.0,2.05,.65,.65,1.05),E(2.5,2.0,.4,.45,.75)]); H.body(m,b,sub=5); loft([(-2.4,1.45,0),(-.4,1.35,0),(1.2,1.4,0),(2.3,1.65,0)],[(.2,.6),(.3,1.2),(.3,1.1),(.25,.7)],'be',b,seg=14)
    # Schuppenpanzer: Eisen- und Knochenplatten im Wechsel, Dornenreihen
    for i in range(6): u=.45+i*.72; H.plate(u,min(4.9,u+.66),.0 if i not in(2,3) else 1.0,2.9,('ir','sc','bo')[i%3],b,th=.13,off=.05,flare=.2,nu=6); H.trim(u+.03,1.0,2.8,b,w=.07,th=.09,o=.19,mat='br' if i%2 else 'ro'); H.rivets(u+.3,u+.31,1.4,1,b,r=.07,o=.2,mat='br')
    frill(H,.9,1.2,3.0,4,b,.8,off=.15,r=.16,mat='bo'); frill(H,3.9,1.0,3.0,4,b,.8,off=.15,r=.16,mat='bo')
    for s in S2:
        for i in range(8): p=H.S(.6+i*.55,2.75,s); spike(tuple(p),(-.35,.35,1*s),.13,.72-.04*abs(i-4),'th',b,seg=7)
        for i in range(5): talis(tuple(H.S(1.0+i*.75,3.0,s)*V3((1,1,1.1))),b,i,.5)
        rune(tuple(H.S(1.5,1.7,s)+H.N(1.5,1.7,s)*.2),(1,0,0),(0,.6,-.8*s),.24,b,0,r=.04)
    sattel(-.35,3.1,b,.72); gurt(-1.3,2.05,1.2,b,1.22,'ro',.09); gurt(.75,2.1,1.25,b,1.22,'ro',.09)
    # Raeucherschalen (Schildrauch)
    for s in S2:
        for x in(-1.9,1.5): lathe([(.1,-.3),(.3,-.1),(.36,.12),(.3,.12),(.22,-.02)],(x,2.95,.75*s),'br',b,seg=18); sph(.24,(x,3.05,.75*s),'gl',b,sc=(1,.5,1),u=12,v=8); [spike((x+.3*math.cos(a),3.05,.75*s+.3*math.sin(a)),(math.cos(a),.9,math.sin(a)),.05,.3,'bo',b,seg=5) for a in(.5,2.1,3.7,5.3)]
    loft([(2.1,2.05,0),(2.7,2.1,0),(3.2,2.15,0)],[(.62,.82),(.55,.72),(.48,.6)],m,'headA',seg=16); kopf('A',(3.1,2.2,0),1.22,m,1,(1.05,.95,1.05)); [spike((2.5+.3*k,2.6,.3*s),(-.4,1,.3*s),.1,.45,'sc','headA',seg=6) for s in S2 for k in range(3)]
    schwanz(['s2t','s2u'],[[(-2.3,1.85,0),(-3.4,1.7,0),(-4.6,1.4,0)],[(-4.5,1.42,0),(-5.8,1.15,0),(-7.1,1.05,0)]],[[(.72,.82),(.55,.55),(.4,.36)],[(.42,.38),(.26,.22),(.05,.05)]],m,7,.62)
    for a in range(5): c=a*1.257; spike((-6.8,1.08+.1*math.cos(c),.1*math.sin(c)),(-.55,math.cos(c),math.sin(c)),.12,.8,'th','s2u',seg=6)
    for x,r in((-3.3,.66),(-4.1,.52)): torus(r,.09,(x,1.72+.03*(x+3),0),'ir','s2t',rot=(0,0,86),seg=22,ring=7)
    bein('s2l',(1.05,.28),(1.7,-1.35),.36,.56,m,4,sp=1.2)
# ---------------------------------------------------------------- 3 Kriegswaran mit Saenfte
def schuetze(P,b,s,m='hi'):
    """Skarr-Bogenschuetze, sitzt in der Saenfte"""
    x,y,z=P; k0=len(parts); loft([(0,0,0),(.05,.45,0),(.12,.85,0),(.22,1.05,0)],[(.3,.3),(.34,.36),(.26,.34),(.15,.16)],m,b,seg=12); loft([(.24,.05,0),(.34,.5,0),(.34,.85,0)],[(.1,.2),(.12,.25),(.08,.2)],'be',b,seg=9)
    G=Hull([E(.05,1.2,.16,.17,.2),E(.3,1.25,.19,.15,.24),E(.6,1.18,.1,.09,.15),E(.95,1.16,.08,.07,.13),E(1.08,1.15,.04,.04,.08)]); G.body(m,b,sub=4); [sph(.055,(.38,1.38,.15*q),'gl',b,u=8,v=6) for q in S2]; scutes([(.25,1.45,0),(-.1,1.25,0),(-.25,.7,0)],5,b,l=.25,r=.07,rows=(0,),lean=-.5)
    for q in S2: loft([(.12,.88,.32*q),(.25,.62,.5*q),(.75,.78,.18*q)] if q>0 else [(.12,.88,-.32),(-.1,.72,-.55),(.35,.85,-.25)],[.11,.09,.07],m,b,seg=8); sph(.14,(.12,.92,.34*q),'bo',b,sc=(1.1,.7,1),u=10,v=8)
    # Hornbogen quer, Pfeil mit Glutspitze
    tube([(.55,.8,-1.0),(.88,.8,-.55),(.95,.8,0),(.88,.8,.55),(.55,.8,1.0)],.055,'th',b,seg=7,sub=6); [tube([(.55,.8,.98*q),(.3,.82,0)],.014,'ro',b,seg=4,sub=1) for q in S2]; tube([(.3,.82,0),(1.5,.8,0)],.025,'le',b,seg=5,sub=1); spike((1.45,.8,0),(1,0,0),.07,.3,'gl',b,seg=5); wrap((.95,.8,-.12),(.95,.8,.12),.07,3,b)
    for o,_,_ in parts[k0:]:
        for v in o.data.vertices: v.co=(x+v.co.x,-z+v.co.y,y+v.co.z)
def waran():
    b='s3'; m='h3'
    H=Hull([E(-3.4,2.7,.5,.55,.75),E(-2.5,2.9,.95,.9,1.3,.05),E(-.6,3.0,1.1,1.05,1.6,.08),E(1.2,3.05,1.02,1.0,1.5,.06),E(2.4,3.0,.78,.8,1.1),E(3.0,3.0,.5,.55,.8)]); H.body(m,b,sub=5); loft([(-3.0,2.25,0),(-.6,2.1,0),(1.4,2.15,0),(2.8,2.6,0)],[(.2,.6),(.32,1.25),(.32,1.15),(.28,.75)],'be',b,seg=14)
    for i in range(5):
        for s in S2:
            for v in(1.5,2.3,3.0): p=H.S(.6+i*.85,v,s); spike(tuple(p),tuple(H.N(.6+i*.85,v,s)+V3((-.5,.2,0))),.17,.42,'sc',b,seg=6)
    H.plate(.6,1.5,.0,2.6,'le',b,th=.08,off=.03,nu=6); H.plate(3.6,4.5,.0,2.8,'bo',b,th=.13,off=.05,flare=.25,nu=6); frill(H,3.65,.4,2.8,5,b,.9,off=.2,r=.17,mat='th'); gurt(-1.7,2.95,1.36,b,1.12,'ro',.1); gurt(.9,3.05,1.4,b,1.12,'ro',.1)
    for s in S2:
        for i in range(6): talis(tuple(H.S(1.05+i*.55,3.05,s)*V3((1,1,1.12))),b,i,.62)
        fin([(-1.9,3.7,1.15*s),(-.4,3.9,1.2*s),(1.0,3.7,1.2*s)],[(-1.8,2.0,1.68*s),(-.4,1.6,1.85*s),(.9,2.0,1.72*s)],.05,'cl',b,nu=14,nv=9,bulge=(0,.1,.14*s)); rune((-.4,2.35,1.88*s),(1,0,0),(0,1,-.2*s),.36,b,2,r=.05)
    # Hals, Kopf mit Glutzunge
    b='headA'; N=[(2.5,3.0,0),(3.5,3.3,0),(4.4,3.8,0),(5.0,4.1,0)]; loft(N,[(.82,.85),(.62,.58),(.5,.46),(.46,.48)],m,b,seg=16,sub=6); loft([tuple(V3(p)+V3((.12,-.3,0))) for p in N],[(.42,.62),(.34,.46),(.26,.34),(.18,.32)],'be',b,seg=12); scutes([tuple(V3(p)+V3((-.15,.5-.04*i,0))) for i,p in enumerate(N)],8,b,l=.55,r=.14,rows=(0,.8),wd=.45,lean=-.5); kopf('A',(5.1,4.15,0),1.12,m,0,(1.1,.88,.9))
    for i in range(3): p=cr([V3(q) for q in N],.6+.75*i); torus(.68-.08*i,.07,tuple(p),('ir','ro','br')[i],b,rot=(0,0,-64),seg=22,ring=6)
    tube([(6.6,3.62,0),(7.6,3.5,0),(8.4,3.35,0)],.07,'gl','jawA',seg=7,sub=4,r2=.05); [tube([(8.35,3.36,0),(8.7,3.3,.12*s),(9.0,3.42,.24*s)],.05,'gl','jawA',seg=6,r2=.01,sub=4) for s in S2]
    schwanz(['s3t','s3u'],[[(-3.0,2.7,0),(-4.4,2.4,0),(-5.9,1.9,0)],[(-5.8,1.92,0),(-7.6,1.5,0),(-9.4,1.5,0)]],[[(.78,.8),(.6,.56),(.42,.38)],[(.43,.39),(.27,.22),(.04,.04)]],m,8,.5); [torus(.6-.09*i,.08,(-4.2-.7*i,2.42-.2*i,0),('ir','ro')[i%2],'s3t',rot=(0,0,75),seg=20,ring=6) for i in range(2)]
    # Saenfte: drehbar, Hakenwerfer in der Mitte, zwei Schuetzen
    b='s3r'; X,Y=-.5,4.25; lathe([(1.5,-.2),(1.62,-.02),(1.5,.14),(.2,.16)],(X,Y,0),'le',b,seg=28); torus(1.58,.11,(X,Y,0),'bo',b,seg=32,ring=7); [cyl(.09,.09,2.9,(X,Y+.2,-.95+.38*i),'le',b,rot=(0,0,90),seg=7) for i in range(6)]
    for s in S2:
        for x in(-1.15,.95): tube([(X+x,Y+.1,1.1*s),(X+x*1.08,Y+1.4,1.18*s),(X+x*.9,Y+2.55,.95*s)],.1,'th',b,seg=9,r2=.06,sub=5); bigskull((X+x*1.08,Y+1.35,1.24*s),.2,b,'bo',horns=False,jaw=False)
        fin([(X-1.45,Y+2.45,1.35*s),(X,Y+2.75,1.25*s),(X+1.35,Y+2.45,1.3*s)],[(X-1.25,Y+2.95,.0),(X,Y+3.4,0),(X+1.2,Y+2.95,0)],.07,'cl',b,nu=14,nv=8,bulge=(0,.15,.1*s)); [feather((X-1.2+.4*i,Y+2.48+.03*i*(6-i),1.33*s),(0,-1,.25*s),.55,b,'be' if i%2 else 'cl') for i in range(7)]; rune((X,Y+3.0,.72*s),(1,0,0),(0,.55,-.8*s),.3,b,1,r=.045)
        fin([(X-1.3,Y+.75,1.32*s),(X+1.1,Y+.75,1.32*s)],[(X-1.3,Y+.1,1.38*s),(X+1.1,Y+.1,1.38*s)],.09,'bo',b,nu=12,nv=3); [spike((X-1.2+.42*i,Y+.7,1.35*s),(0,.6,1*s),.06,.45,'th',b,seg=6) for i in range(6)]
        schuetze((X+.35,Y+.2,.72*s),b,s,'hi' if s>0 else 'h2')
    bigskull((X+.0,Y+3.55,0),.5,b,'bo'); bigskull((X-1.35,Y+1.3,0),.42,b,'bo',pitch=.1)
    tube([(X-.2,Y+.2,0),(X+.2,Y+.75,0)],.16,'ir',b,seg=10,sub=2); lathe([(.12,-.8),(.24,-.6),(.24,.5),(.32,.6),(.3,.9),(.16,.92),(.14,.5)],(X+1.0,Y+.95,0),'ir',b,rot=(0,0,-90),seg=18); [torus(.27,.05,(X+.6+.3*k,Y+.95,0),'br',b,rot=(0,0,90),seg=18,ring=6) for k in range(3)]
    tube([(X+1.8,Y+.95,0),(X+2.5,Y+.95,0)],.07,'ir',b,seg=8,sub=1); [tube([(X+2.35,Y+.95,0),(X+2.75,Y+.95+.3*math.cos(a),.3*math.sin(a)),(X+2.45,Y+.95+.5*math.cos(a),.5*math.sin(a))],.07,'th',b,seg=7,r2=.012,sub=5) for a in(0,2.09,4.19)]; sph(.14,(X+2.4,Y+.95,0),'gl',b,u=10,v=8)
    bein('s3l',(1.25,.35),(1.95,-2.05),.46,.76,m,4,sp=1.2)
# ---------------------------------------------------------------- 4 Dornenruecken mit Voodoo-Turm
def dorn():
    b='s4'; m='h2'
    H=Hull([E(-4.0,3.5,.6,.7,.95),E(-3.0,3.9,1.35,1.25,1.7,.1),E(-1.0,4.2,1.7,1.5,2.15,.15),E(1.0,4.0,1.55,1.45,2.05,.12),E(2.6,3.6,1.15,1.15,1.6),E(3.4,3.3,.7,.8,1.1)]); H.body(m,b,sub=5); loft([(-3.5,2.9,0),(-1.0,2.8,0),(1.2,2.7,0),(3.1,2.8,0)],[(.25,.8),(.4,1.7),(.4,1.6),(.35,1.0)],'be',b,seg=16)
    H.plate(.5,4.6,0,2.4,'sc',b,th=.2,off=.06,nu=16,flare=.15)
    for i in range(8):
        for v,l in((1.1,1.6),(1.8,1.75),(2.5,1.45),(3.2,.95)):
            if 2<=i<=5 and v<1.5: continue
            for s in S2: u=.45+i*.56+.2*(v%1); p=H.S(u,v,s); N=H.N(u,v,s); spike(tuple(p+N*.1),tuple(N+V3((-.55,.35,0))),.24,l*(1.1-.07*abs(i-3.5)),'th' if (i+int(v*2))%3 else 'bo',b,bend=(-.25,.12,0),seg=8)
    gurt(-2.1,4.0,1.82,b,1.16,'ro',.13); gurt(.75,4.05,1.9,b,1.13,'ro',.13)
    for s in S2:
        for i in range(7): talis(tuple(H.S(.9+i*.55,3.5,s)*V3((1,1,1.1))),b,i,.8)
    # Kopf: Schnabel, drei Hoerner, Knochenkragen mit Runen
    b='headA'; x,y=3.9,3.1; loft([(3.0,3.3,0),(3.6,3.2,0),(4.2,3.1,0)],[(1.0,1.15),(.85,.95),(.72,.8)],m,b,seg=16)
    G=Hull([E(3.6,3.2,.6,.6,.8),E(4.4,3.2,.72,.62,.88),E(5.2,3.0,.5,.45,.62),E(5.9,2.75,.34,.3,.38),E(6.4,2.45,.14,.16,.14)]); G.body(m,b,sub=5); G.plate(2.6,3.98,0,3.2,'bo',b,th=.12,off=.02,nu=8); tube([(5.9,2.95,0),(6.5,2.7,0),(6.65,2.2,0)],.26,'th',b,seg=12,r2=.03,sub=6)
    for a in range(-4,5):
        t=a*.36; c,q=math.cos(t),math.sin(t); fin([(3.9,3.7+.2*c,.7*q),(3.5,4.6+.4*c,1.5*q),(3.0,4.5+1.5*c,2.35*q)],[(3.9,3.7+.2*math.cos(t+.34),.7*math.sin(t+.34)),(3.5,4.6+.4*math.cos(t+.34),1.5*math.sin(t+.34)),(3.0,4.5+1.5*math.cos(t+.34),2.35*math.sin(t+.34))],.16,'bo' if a%2 else 'sc',b,nu=10,nv=4,edge=.6,tipth=.8) if a<4 else None; spike((3.05,4.5+1.45*c,2.3*q),(-.25,c,q),.17,.85,'th',b,seg=7)
    for k in(-1,0,1): rune((3.72,5.1-.2*abs(k),1.05*k),(0,-.15*k,1),(-.35,1,0),.3,b,k+1,r=.05)
    for s in S2: tube([(4.3,3.75,.42*s),(5.2,4.5,.8*s),(6.3,4.7,.95*s),(7.1,4.35,.9*s)],.24,'th',b,seg=12,r2=.02,sub=7); sph(.2,(4.65,3.45,.68*s),m,b,sc=(1.3,.9,.8),u=12,v=9); sph(.14,(4.75,3.46,.78*s),'gl',b,sc=(1.1,.9,.6),u=12,v=8); [torus(.25-.03*k,.05,(4.7+.35*k,4.12+.2*k,(.62+.09*k)*s),'br',b,rot=(0,20*s,-50),seg=16,ring=6) for k in range(2)]
    tube([(5.7,3.05,0),(6.1,3.6,0),(6.15,4.2,0)],.2,'th',b,seg=11,r2=.02,sub=6)
    J=Hull([E(4.0,2.65,.15,.35,.6),E(5.0,2.5,.12,.3,.5),E(5.9,2.3,.08,.2,.28),E(6.2,2.2,.04,.1,.12)]); J.body('be','jawA',sub=4)
    schwanz(['s4t','s4u'],[[(-3.5,3.5,0),(-4.7,3.2,0),(-6.0,2.9,0)],[(-5.9,2.9,0),(-7.0,2.75,0),(-8.0,2.8,0)]],[[(1.0,1.0),(.75,.7),(.52,.48)],[(.53,.49),(.38,.36),(.42,.45)]],m,6,.75); sph(.75,(-8.3,2.85,0),'sc','s4u',sc=(1.2,.85,1.15),u=18,v=12); [spike((-8.3+.5*math.cos(a),2.95,.6*math.sin(a)),(math.cos(a),.35,1.1*math.sin(a)),.2,1.15,'th','s4u',seg=8) for a in(1.2,1.9,2.7,3.6,4.4,5.1)]
    # Voodoo-Turm
    b='s4r'; X,Y=-.6,6.0; lathe([(1.75,-.35),(1.9,-.1),(1.75,.1),(.3,.14)],(X,Y,0),'le',b,seg=30); torus(1.85,.13,(X,Y-.05,0),'bo',b,seg=34,ring=7); [tube([(X+1.6*math.cos(a),Y-.2,1.6*math.sin(a)),(X+1.25*math.cos(a),Y+.9,1.25*math.sin(a)),(X+.95*math.cos(a),Y+2.0,.95*math.sin(a))],.12,'le',b,seg=8,sub=4) for a in(.6,1.57,2.5,3.78,4.71,5.68)]; [torus(1.42-.22*k,.07,(X,Y+.5+.55*k,0),'ro',b,seg=30,ring=6) for k in range(3)]
    for i in range(9): a=i*.698+.35; spike((X+1.8*math.cos(a),Y+.05,1.8*math.sin(a)),(math.cos(a),.75,math.sin(a)),.12,1.0,'th',b,seg=7)
    bigskull((X+.75,Y+1.25,0),1.05,b,'bo',pitch=0); sph(.42,(X+.75,Y+1.0,0),'gl',b,u=16,v=12); [tube([(X+1.35,Y+.95+.42*math.cos(a),.42*math.sin(a)),(X+2.1,Y+1.0+.5*math.cos(a),.5*math.sin(a)),(X+2.75,Y+1.0+.22*math.cos(a),.22*math.sin(a))],.09,'th',b,seg=8,r2=.02,sub=5) for a in np.arange(6)*1.047]; torus(.45,.09,(X+1.45,Y+.97,0),'ir',b,rot=(0,0,90),seg=22,ring=7); [cyl(.13,.1,1.2,(X+1.75,Y+.97+.2*math.cos(a),.2*math.sin(a)),'ir',b,rot=(0,0,-90),seg=10) for a in(0,2.09,4.19)]
    fin([(X-.9,Y+2.0,-1.1),(X-1.0,Y+2.2,0),(X-.9,Y+2.0,1.1)],[(X+.7,Y+2.35,-.95),(X+.8,Y+2.6,0),(X+.7,Y+2.35,.95)],.1,'cl',b,nu=14,nv=8,bulge=(0,.25,0)); tube([(X-.7,Y+.2,0),(X-.85,Y+2.6,0),(X-1.05,Y+4.0,.05)],.13,'le',b,seg=9,sub=4); bigskull((X-1.0,Y+4.15,0),.5,b,'bo'); tube([(X-.95,Y+3.4,-1.1),(X-.97,Y+3.5,0),(X-.95,Y+3.4,1.1)],.08,'le',b,seg=8,sub=4); [feather((X-.98,Y+3.45,.24*k),(-.3,1,.12*k),1.0-.08*abs(k),b) for k in range(-4,5) if k]
    for s in S2: talis((X-.95,Y+3.35,1.0*s),b,2,.7); lathe([(.12,-.3),(.34,-.1),(.4,.14),(.33,.14),(.24,-.02)],(X-.35,Y+.35,1.35*s),'br',b,seg=18); sph(.27,(X-.35,Y+.48,1.35*s),'gl',b,sc=(1,.6,1),u=12,v=8)
    bein('s4l',(.4,-1.45),(.0,-2.95),.5,.92,m,4,sp=.9,cl=.7)
# ---------------------------------------------------------------- 5 Gor'Moth mit Kampfturm
def gor():
    b='s5'; m='hi'
    H=Hull([E(-3.0,6.2,.9,1.1,1.1),E(-2.0,6.4,1.6,1.7,1.8,.1),E(-.2,6.8,1.9,2.1,2.2,.15),E(1.6,7.2,1.75,2.0,2.05,.12),E(3.0,7.6,1.3,1.5,1.5),E(3.7,7.9,.8,.95,1.0)]); H.body(m,b,sub=5); loft([(-2.6,5.3,0),(-.2,5.0,0),(1.8,5.5,0),(3.4,6.9,0)],[(.4,.9),(.55,1.6),(.6,1.5),(.5,1.0)],'be',b,seg=18)
    for i in range(6): p=cr([V3(q) for q in((-2.4,4.95,0),(-.2,4.5,0),(1.9,5.0,0),(3.5,6.5,0))],.3+.48*i); torus(1.0+.4*math.sin(i*.6),.07,tuple(p+V3((0,.35,0))),'be',b,rot=(0,0,90+8*i),seg=26,ring=6,sc=(1,1,1.1)) if 0 else None
    for u0,u1 in((.4,1.3),(3.6,4.7)): H.plate(u0,u1,0,2.8,'ir',b,th=.2,off=.08,flare=.35,nu=7); H.trim(u0+.05,0,2.7,b,w=.09,th=.13,o=.3,mat='br'); frill(H,u0+.1,.5,2.8,6,b,1.35,off=.35,r=.24,mat='th')
    for i in range(7):
        for v in(1.7,2.5,3.3):
            for s in S2: u=.7+i*.6; p=H.S(u,v,s); N=H.N(u,v,s); spike(tuple(p),tuple(N+V3((-.6,.3,0))),.24,.62,'sc',b,seg=6)
    gurt(-1.2,6.55,2.15,b,1.08,'ro',.16); gurt(1.1,7.05,2.2,b,1.05,'ro',.16)
    for s in S2:
        for i in range(8): talis(tuple(H.S(1.2+i*.45,3.4,s)*V3((1,1,1.09))),b,i,.95)
        [bigskull(tuple(H.S(1.5+k*.9,2.6,s)+H.N(1.5+k*.9,2.6,s)*.25),.42,b,'bo',horns=k%2==0,jaw=False) for k in range(3)]; rune(tuple(H.S(4.2,1.9,s)+H.N(4.2,1.9,s)*.34),(1,.2,0),(0,.7,-.7*s),.42,b,1,r=.07)
        # Arme mit Ketten
        S,El,W=V3((3.0,6.7,1.3*s)),V3((3.1,5.3,1.9*s)),V3((4.3,5.0,1.35*s)); sph(.62,tuple(S),m,b,u=16,v=11); loft([tuple(S),tuple((S+El)/2+V3((-.1,0,.1*s))),tuple(El)],[.52,.46,.32],m,b,seg=13); loft([tuple(El),tuple((El+W)/2),tuple(W)],[.35,.33,.24],m,b,seg=12); torus(.38,.1,tuple(El+(W-El)*.6),'ir',b,rot=(0,0,-75),seg=18,ring=7); [torus(.13,.04,tuple(El+(W-El)*.6+V3((0,-.42-.2*k,0))),'ir',b,rot=(90*(k%2),0,0),seg=12,ring=5) for k in range(5)]
        for k in(-1,0,1): tube([tuple(W),tuple(W+V3((.5,.1,.28*k))),tuple(W+V3((.95,-.5,.36*k)))],.15,'dk',b,seg=9,r2=.015,sub=5)
    # Hals und Urzeitschaedel
    b='headA'; N=[(3.0,7.6,0),(4.2,8.5,0),(5.0,9.4,0),(5.9,9.9,0)]; loft(N,[(1.35,1.35),(1.1,1.02),(.98,.9),(.9,.92)],m,b,seg=18,sub=6); loft([tuple(V3(p)+V3((.45,-.42,0))) for p in N],[(.7,.95),(.62,.8),(.5,.66),(.35,.55)],'be',b,seg=13); scutes([tuple(V3(p)+V3((-.6,.75-.05*i,0))) for i,p in enumerate(N)],8,b,l=1.35,r=.32,rows=(0,.75),wd=.85,lean=-.45)
    kopf('A',(6.0,9.85,0),1.95,m,1,(.86,1.18,1.02)); [tube([(5.6,10.6,.5*s),(4.9,11.7,1.1*s),(5.2,12.9,1.35*s)],.3,'th',b,seg=12,r2=.025,sub=7) for s in S2]
    for i in range(2): p=cr([V3(q) for q in N],.7+1.0*i); torus(1.2-.12*i,.15,tuple(p),('ir','br')[i],b,rot=(0,0,-45),seg=28,ring=8); [spike(tuple(p+V3((.72*math.cos(a)*1.2,.72*math.cos(a)*-1.0+0,1.2*math.sin(a)))),(math.cos(a)*.7,-.7*math.cos(a),math.sin(a)),.13,.6,'ir',b,seg=6) for a in np.arange(8)*.785] if i==0 else None
    schwanz(['s5t','s5u','s5v'],[[(-2.6,6.2,0),(-4.2,5.6,0),(-5.9,4.7,0)],[(-5.7,4.8,0),(-7.4,3.9,0),(-9.2,3.1,0)],[(-9.0,3.18,0),(-10.6,2.6,0),(-12.4,2.5,0)]],[[(1.5,1.45),(1.2,1.1),(.92,.84)],[(.95,.87),(.7,.62),(.5,.44)],[(.52,.46),(.32,.28),(.06,.06)]],m,6,1.25); [torus(1.2-.12*i,.13,(-4.2-.9*i,5.6-.5*i,0),('ir','ro')[i%2],'s5t',rot=(0,0,62),seg=26,ring=7) for i in range(2)]; [spike((-12.0,2.55+.12*math.cos(a),.12*math.sin(a)),(-.6,math.cos(a),math.sin(a)),.18,1.3,'th','s5v',seg=7) for a in np.arange(5)*1.257]
    # Kampfturm: Palisade, Echsenschaedel als Flammenwerfer, Moerser dahinter
    b='s5r'; X,Y=-.3,9.0; lathe([(1.95,-.7),(2.1,-.4),(2.25,-.05),(2.1,.1),(.3,.14)],(X,Y,0),'le',b,seg=32); torus(2.2,.15,(X,Y,0),'ir',b,seg=36,ring=7); torus(2.05,.13,(X,Y-.45,0),'ro',b,seg=34,ring=7)
    for i in range(18):
        a=i*.349; 
        if abs(math.atan2(math.sin(a),math.cos(a)))<.4: continue
        c,q=math.cos(a),math.sin(a); tube([(X+2.05*c,Y-.1,2.05*q),(X+2.2*c,Y+1.0+.15*(i%2),2.2*q)],.19,'le',b,seg=8,sub=2); spike((X+2.2*c,Y+.95+.15*(i%2),2.2*q),(c*.2,1,q*.2),.2,.75,'th' if i%3==0 else 'le',b,seg=8)
    for k in(.3,.75): torus(2.15+.08*k,.08,(X,Y+k,0),'ro',b,seg=36,ring=6)
    for s in S2: bigskull((X+.2,Y+.75,2.45*s),.42,b,'bo',jaw=False); tube([(X-1.3,Y+.8,1.5*s),(X-1.5,Y+2.8,1.6*s),(X-1.6,Y+4.4,1.55*s)],.12,'le',b,seg=8,sub=3); fin([(X-1.52,Y+4.3,1.55*s),(X-2.6,Y+4.1,1.6*s),(X-3.6,Y+4.2,1.5*s)],[(X-1.48,Y+2.9,1.6*s),(X-2.5,Y+2.7,1.75*s),(X-3.3,Y+3.1,1.6*s)],.05,'cl',b,nu=12,nv=7,bulge=(0,0,.15*s)); rune((X-2.4,Y+3.5,1.78*s),(1,0,0),(0,1,0),.42,b,0,r=.06); bigskull((X-1.6,Y+4.6,1.55*s),.3,b,'bo',horns=False,jaw=False)
    tube([(X+.2,Y+.1,0),(X+.5,Y+1.1,0)],.34,'ir',b,seg=12,sub=2); lathe([(.3,-1.0),(.5,-.8),(.5,.5),(.66,.7),(.6,1.2),(.34,1.25),(.3,.8)],(X+1.1,Y+1.35,0),'ir',b,rot=(0,0,-90),seg=22); [torus(.55,.08,(X+.4+.45*k,Y+1.35,0),'br',b,rot=(0,0,90),seg=22,ring=6) for k in range(3)]; bigskull((X+2.35,Y+1.75,0),.85,b,'bo'); sph(.36,(X+2.45,Y+1.35,0),'gl',b,u=16,v=12); [tube([(X+2.3,Y+1.35+.45*math.cos(a),.45*math.sin(a)),(X+3.0,Y+1.35+.6*math.cos(a),.6*math.sin(a)),(X+3.6,Y+1.35+.35*math.cos(a),.35*math.sin(a))],.11,'th',b,seg=8,r2=.02,sub=5) for a in np.arange(5)*1.257]
    lathe([(.62,-.7),(.85,-.3),(.8,.4),(.66,1.1),(.82,1.4),(.6,1.42),(.46,.9)],(X-.9,Y+.95,0),'ir',b,rot=(0,0,-22),seg=24); [torus(.84-.07*k,.09,(X-.9+.12*k,Y+.95+.33*k,0),'br',b,rot=(0,0,-22),seg=26,ring=6) for k in range(3)]; sph(.45,(X-.42,Y+2.05,0),'gl',b,sc=(1,.5,1),u=14,v=10); [spike((X-.4+.72*math.cos(a),Y+2.2-.25*math.cos(a),.75*math.sin(a)),(.35+.6*math.cos(a),1,.7*math.sin(a)),.13,.65,'th',b,seg=7) for a in np.arange(7)*.898]
    for s in S2: lathe([(.15,-.4),(.45,-.15),(.55,.2),(.45,.2),(.32,-.02)],(X-.2,Y+1.7,2.2*s),'br',b,seg=18); sph(.36,(X-.2,Y+1.85,2.2*s),'gl',b,sc=(1,.6,1),u=12,v=8)
    bein('s5l',(1.35,-2.1),(.1,-5.3),.75,1.15,m,3,hock=(-.75,-3.7),cl=1.1)
I=1; MODELS={'1':(raptor,['s1','headA','jawA','s1t','s1u']),'2':(kroko2,['s2','headA','jawA','s2t','s2u']),'3':(waran,['s3','headA','jawA','s3t','s3u','s3r']),'4':(dorn,['s4','headA','jawA','s4t','s4u','s4r']),'5':(gor,['s5','headA','jawA','s5t','s5u','s5v','s5r'])}
LEG={'1':('s1l',[(-.25,.55,0)],2.85),'2':('s2l',[(1.35,1.05,65),(-1.75,1.05,115)],1.7),'3':('s3l',[(1.75,1.15,62),(-2.3,1.15,118)],2.5),'4':('s4l',[(2.1,1.35,0),(-2.4,1.45,0)],3.4),'5':('s5l',[(-.7,1.75,0)],6.0)}
def bau(w):
    """baut Modell w, Kopfteile bekommen den Namen des Tieres"""
    k0=len(parts); MODELS[w][0]()
    for i in range(k0,len(parts)): o=parts[i][0]; o['bone']={'headA':'s%sh'%w,'jawA':'s%sj'%w}.get(o['bone'],o['bone'])
    return [{'headA':'s%sh'%w,'jawA':'s%sj'%w}.get(b,b) for b in MODELS[w][1]]
if __name__=='__main__':
    reset(); kit.BEV=.03; kit.AOD=.5; smats(); a=sys.argv[1:]; I=Matrix.Identity(4); w=a[0]
    if w=='back':
        PT=[]
        for q in('123' if a[1]=='a' else '45'): PT+=bau(q)+[LEG[q][0]+x for x in'asf']
        finish('skv'+a[1],{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in PT}},size=2048,samples=6,groups=PT,margin=.002,lod=.36); sys.exit()
    inst={k:[I] for k in bau(w)}; inst.update(legM(*LEG[w])); big={'1':.85,'3':1.3,'4':1.35,'5':2.0}.get(w,1); cam={'a':(12,9,13),'t':(-8,16,11),'f':(16,6,8)}[a[2] if len(a)>2 else 'a']
    preview(a[1],inst,cam=tuple(c*big for c in cam),tgt=(0 if w!='5' else -1,2.4*big,0),lens=52 if w!='5' else 46,spp=12,res=(700,520),mood=1)
