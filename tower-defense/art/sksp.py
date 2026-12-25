"""Skarr-Spezialtruppen auf dem Kriegerskelett: b Dornen-Berserker mit Schaedelhelm und zwei Knochensaegen, m Knochenschamane mit Laternenstab.
python sksp.py b|m bild.png [a|k|s]  |  python sksp.py back"""
from skinf import *
import skinf as K
SC=.5
B=dict(K.B); B['lat']=('handR',(1.75,5.35,1.25)); B['rob']=('hips',(-.55,2.4,0))
def dornen(P,b,n,l,r,mat='th',w=None,out=(0,0,0)):
    for i in range(n):
        p=cr([V3(q) for q in P],i/(n-1)*(len(P)-1)); d=V3(out)+V3((-.35,.55,0)); spike(tuple(p),tuple(d),r*(.75+.5*math.sin(3.1*i/(n-1))),l*(.6+.7*math.sin(3.1*i/(n-1))),mat,b,bend=(-.12*l,.12*l,0),seg=7)
def berserker():
    m='h2'; K.rumpf(m,1.24); K.tail(m,1.12,n=12); K.legs(m,1.3); K.schurz(1.15)
    with W_(K.bw):
        for z,l in((0,1.15),(.42,.95),(-.42,.95),(.8,.7),(-.8,.7)): dornen([(-.75,2.7,z),(-.55,3.3,z),(-.3,3.95,z*.95),(.2,4.45,z*.85)],'chest',6,l,.13,out=(-.5,.25,z*.8))
        for s in S2: # Riemen und Eisenplatte
            fin([(.95,3.75,.05*s),(.9,3.9,.5*s),(.55,4.1,.85*s)],[(1.0,3.35,.05*s),(1.02,3.35,.55*s),(.75,3.5,.95*s)],.1,'ir','chest',nu=9,nv=5,bulge=(.06,0,.04*s)); [sph(.06,(1.08-.1*k,3.62+.06*k,(.2+.28*k)*s),'br','chest',u=8,v=6) for k in range(3)]
        for i in range(7): a=-1.0+.33*i; spike((.82+.42*math.cos(a),4.0-.16*math.cos(a),.78*math.sin(a)),(.4*math.cos(a),-1,.4*math.sin(a)),.06,.36+.1*(i%2),'th','chest',seg=6)
    # Raubechsenkopf, darueber ein ganzer Schaedel als Helm
    G=Hull([E(.75,4.15,.34,.34,.44),E(1.2,4.25,.34,.3,.5),E(1.7,4.12,.24,.22,.38),E(2.2,3.98,.19,.17,.3),E(2.6,3.92,.13,.12,.2)]); G.body(m,'head',sub=5)
    J=Hull([E(.9,3.82,.12,.2,.42),E(1.5,3.7,.08,.2,.36),E(2.1,3.62,.06,.14,.26),E(2.5,3.62,.05,.09,.15)]); J.body('be','jaw',sub=5); loft([(1.1,3.86,0),(1.7,3.76,0),(2.4,3.7,0)],[(.05,.26),(.06,.2),(.03,.07)],'me','jaw',seg=10)
    for s in S2:
        for i in range(8): p=G.S(1.6+.32*i,4.1,s); spike((p[0],p[1]+.04,p[2]),(.05,-1,.2*s),.055,.24+.14*(i%3==0),'th','head',seg=6); p=J.S(.9+.27*i,1.6,s); spike((p[0]+.03,p[1]-.04,p[2]),(.05,1,.25*s),.045,.2,'th','jaw',seg=6)
    bigskull((1.35,4.62,0),.78,'head','bo',pitch=-14,horns=False,jaw=False)
    for i in range(6): t=i/5; p=(1.75-1.35*t,5.18+.32*math.sin(math.pi*(.25+.6*t)),0); spike(p,(-.45-.3*t,1,0),.13,.62+.35*math.sin(3.1*t),'th' if i%2 else 'ir','head',bend=(-.18,.05,0),seg=7); [feather((p[0]-.05,p[1]-.05,.1*s),(-.6-.3*t,1,.55*s),.75,'head','cl') for s in S2]
    for s in S2: tube([(1.95,4.95,.12*s),(1.35,5.28,.42*s),(.75,5.1,.6*s),(.45,4.6,.62*s)],.055,'ir','head',seg=7,sub=5); [sph(.07,q,'br','head',u=8,v=6) for q in((1.7,5.12,.26*s),(1.05,5.26,.52*s),(.6,4.9,.63*s))]
    for s in S2:
        tube([(.9,4.85,.5*s),(.55,5.25,1.05*s),(.95,5.8,1.4*s),(1.7,5.95,1.25*s)],.17,'th','head',seg=10,r2=.014,sub=6); tube([(.8,4.5,.62*s),(.4,4.45,1.1*s),(.55,4.0,1.4*s),(1.0,3.75,1.35*s)],.12,'th','head',seg=9,r2=.012,sub=6)
        for k in range(3): torus(.18-.02*k,.03,cr([V3((.9,4.85,.5*s)),V3((.55,5.25,1.05*s)),V3((.95,5.8,1.4*s))],.3+.35*k),'ir','head',rot=(40*s,0,20),seg=12,ring=5)
        n,W=K.arm(s,m,1.36); 
        for k in range(5): spike((.3-.06*k,3.95-.24*k,(1.12+.09*k)*s),(-.4,.7-.12*k,1.0*s),.13-.012*k,.85-.09*k,'th','armU'+n,bend=(-.05,.12,0),seg=7)
        fin([(-.25,4.0,.65*s),(.35,4.25,.8*s),(.9,3.95,.75*s)],[(-.3,3.35,1.3*s),(.35,3.35,1.5*s),(.85,3.4,1.25*s)],.13,'ir','armU'+n,nu=11,nv=6,bulge=(0,.08,.12*s))
        for i in range(4): torus(.28-.015*i,.04,(.32+.17*i,2.62-.09*i,1.28*s),'ir' if i%2 else 'le','armL'+n,rot=(0,0,66),seg=14,ring=5); spike((.25+.18*i,2.8-.09*i,1.4*s),(-.2,.8,.7*s),.06,.3,'ir','armL'+n,seg=6)
        # Knochensaege: Kieferast mit Eisenruecken und Zaehnen
        z=1.25*s; H_='hand'+n; haft((.72,1.75,z),(1.35,2.95,z),.085,H_); wrap((.8,1.9,z),(1.15,2.6,z),.095,6,H_,'ro'); fin([(1.2,2.75,z),(1.75,3.5,z),(2.45,4.2,z),(3.35,4.6,z)],[(1.55,2.5,z),(2.2,3.0,z),(2.95,3.6,z),(3.5,4.45,z)],.17,'ir',H_,nu=16,nv=6,edge=.2,tipth=.5)
        C_=[V3((1.55,2.5,z)),V3((2.2,3.0,z)),V3((2.95,3.6,z)),V3((3.5,4.45,z))]; [spike(tuple(cr(C_,i/8*2.9)),(.75,-.65+.07*i,0),.1,.34+.12*(i%2),'th',H_,seg=5) for i in range(9)]
        tube([(1.25,2.95,z),(1.9,3.75,z),(2.7,4.4,z),(3.3,4.62,z)],.09,'bo',H_,seg=8,r2=.04,sub=5); [rune((1.75+.5*k,3.16+.42*k,z+.13*o),(.72,-.68,0),(.68,.72,0),.17,H_,k) for k in range(3) for o in S2]; [torus(.075,.022,(.68-.06*i,1.68-.13*i,z),'ir',H_,rot=(90*(i%2),0,75),seg=9,ring=5,sc=(1.3,1,1)) for i in range(4)]
def schamane():
    m='h3'; K.rumpf(m,.92); K.tail(m,.8,n=8); K.legs(m,.95,plate_='bo')
    with W_(K.bw):
        sph(.62,(-.15,3.75,0),m,'chest',sc=(1.0,.9,1.05),u=18,v=12)
        # Federmantel in drei Reihen
        for r,(y,n,l) in enumerate(((4.15,11,1.15),(3.7,13,1.3),(3.2,13,1.4))):
            for i in range(n): a=math.radians(65+230*i/(n-1)); c,q=math.cos(a),math.sin(a); feather((-.05+(.72+.05*r)*c,y,(.85+.06*r)*q),(.55*c,-1,.6*q),l,'chest',('cl','le','cl','ro')[(i+r)%4])
        for i in range(9): a=-1.2+.3*i; sph(.1 if i%2 else .13,(.6+.38*math.cos(a),3.75-.3*math.cos(a)+.08*abs(a),.62*math.sin(a)),'bo','chest',u=8,v=6)
        for i in range(3): bigskull((.95-.03*i,3.25-.02*(i%2),(-.32+.32*i)),.19,'chest','bo',horns=False,jaw=False)
    with W_(chain([(-.4,2.5,0),(-.6,1.5,0),(-.7,.6,0)],['hips','rob'])):
        for i in range(12): a=math.radians(40+280*i/11); c,q=math.cos(a),math.sin(a); fin([(-.2+.6*c,2.35,.62*q-.12),(-.2+.6*c,2.35,.62*q+.12)],[(-.25+.85*c,.75+.2*(i%3),.85*q-.1),(-.25+.85*c,.7+.2*(i%3),.85*q+.1)],.05,('le','cl','ro')[i%3],'rob',nu=3,nv=6,bulge=(.06*c,0,.06*q))
    K.schurz(.9)
    # Kopf: Tierschaedel als Maske mit Geweih
    G=Hull([E(.7,4.15,.32,.3,.38),E(1.15,4.25,.34,.28,.46),E(1.65,4.15,.24,.2,.32),E(2.15,4.0,.15,.14,.2)]); G.body(m,'head',sub=4); J=Hull([E(.95,3.85,.1,.16,.34),E(1.5,3.76,.07,.14,.27),E(2.0,3.74,.05,.09,.15)]); J.body('be','jaw',sub=4)
    H=Hull([E(.95,4.45,.34,.16,.52),E(1.35,4.52,.32,.16,.54),E(1.8,4.38,.22,.12,.36),E(2.35,4.18,.17,.09,.25),E(2.8,4.02,.12,.08,.16)]); H.body('bo','head',sub=5)
    for s in S2:
        sph(.17,(1.62,4.52,.34*s),'cb','head',sc=(1.2,.9,.8),u=12,v=8); sph(.085,(1.72,4.54,.38*s),'gl','head',u=10,v=7); sph(.06,(2.68,4.1,.12*s),'cb','head',u=8,v=6); [spike(tuple(H.S(2.2+.32*k,4.1,s)),(0,-1,.1*s),.05,.22,'th','head',seg=5) for k in range(5)]
        P=[(1.05,4.7,.4*s),(.75,5.3,.85*s),(.95,6.0,1.25*s),(1.5,6.5,1.35*s)]; tube(P,.13,'th','head',seg=9,r2=.02,sub=6); [tube([cr([V3(q) for q in P],t),tuple(V3(cr([V3(q) for q in P],t))+V3((.35,.28,.1*s))),tuple(V3(cr([V3(q) for q in P],t))+V3((.5,.75,.0)))],.08,'th','head',seg=7,r2=.012,sub=4) for t in(.8,1.5,2.2)]
        tube([(.8,5.25,.85*s),(.78,4.9,.88*s),(.8,4.6,.86*s)],.022,'ro','head',seg=5,sub=3); bigskull((.82,4.5,.86*s),.14,'head','bo',horns=False,jaw=False)
        for k in range(4): feather((.65,4.65-.12*k,(.25+.12*k)*s),(-1,.35-.2*k,.4*s),.85,'head','cl')
        n,W=K.arm(s,m,.95); [torus(.22,.035,(.35+.18*i,2.6-.09*i,1.27*s),'bo' if i%2 else 'br','armL'+n,rot=(0,0,66),seg=12,ring=5) for i in range(3)]
        for i in range(3): p=(.42-.1*i,3.35-.24*i,(1.2+.09*i)*s); fin([(p[0]+.1,p[1]+.08,p[2]),(p[0]-.12,p[1]+.02,p[2]+.03*s)],[(p[0]+.08,p[1],p[2]+.02*s),(p[0]-.12,p[1]-.08,p[2]+.03*s)],.05,'gl','armU'+n,nu=3,nv=2)
    # Stab mit Schaedel, Geweih, Laterne
    z=1.25; tube([(.95,.45,z),(1.1,2.3,z),(1.2,4.2,z+.05),(1.15,5.6,z),(1.45,6.1,z),(1.75,5.75,z)],.09,'le','handR',seg=9,sub=6,r2=.06); wrap((1.08,2.0,z),(1.12,2.7,z),.1,7,'handR','ro'); bigskull((1.2,5.75,z),.42,'handR','bo',pitch=-5); [feather((1.12,5.2-.15*k,z+.08*s),(-.6,-.8,.5*s),.8,'handR','cl') for k in range(3) for s in S2]
    [torus(.06,.018,(1.75,5.62-.11*i,z),'ir','lat',rot=(90*(i%2),0,0),seg=9,ring=5,sc=(1,1.3,1)) for i in range(4)]; sph(.24,(1.75,4.85,z),'gl','lat',u=14,v=10)
    for k in range(6): a=k*math.pi/3; c,q=math.cos(a),math.sin(a); tube([(1.75+.08*c,5.2,z+.08*q),(1.75+.34*c,4.95,z+.34*q),(1.75+.3*c,4.6,z+.3*q),(1.75+.06*c,4.45,z+.06*q)],.035,'bo','lat',seg=6,sub=4)
    # offene Linke mit Seelenfeuer
    for i,(r,y) in enumerate(((.2,2.62),(.14,2.88),(.08,3.08))): sph(r,(1.35+.04*i,y,-1.25),'gl','handL',sc=(1,1.35,1),u=12,v=8)
V_={'b':berserker,'m':schamane}
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.028; kit.AOD=.35; smats()
    if a[0]=='back':
        for k in'bm':
            n0=len(parts); V_[k]()
            for o,_,_ in parts[n0:]: o['var']=k
        finish('sksp',B,size=2048,samples=6,margin=.002,lod=.125,full=.5,variants='bm',scale=SC); sys.exit()
    V_[a[0]](); m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4)
    cam,tgt,ln={'a':((14.5,5.8,8.6),(.7,3.1,0),72),'k':((10,5.8,4.5),(1.5,4.4,0),85),'s':((-10.5,8,10.5),(-.3,3.1,0),70)}[m]; preview(a[1],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=10,res=(600,600),mood=1)
