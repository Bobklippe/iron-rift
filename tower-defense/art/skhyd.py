"""Sumpfhydra der Skarr: vierbeiniger Koloss mit drei Haelsen und drei Krokodilkoepfen. python skhyd.py v bild.png [a|k|s] | back"""
from skinf import *
SC=.5
B={'root':(None,(0,0,0)),'hips':('root',(-.6,3.1,0)),'tail1':('hips',(-3.0,2.9,0)),'tail2':('tail1',(-5.0,2.1,0)),'tail3':('tail2',(-7.0,1.3,0)),'chest':('hips',(1.3,3.3,0))}
NK={'M':[(2.0,4.1,0),(2.7,5.6,0),(3.3,7.0,0),(4.1,7.9,0)],'R':[(2.2,3.7,1.0),(3.4,4.6,2.1),(4.5,5.5,2.7),(5.5,5.9,2.8)],'L':[(2.2,3.7,-1.0),(3.3,4.9,-2.2),(4.2,6.1,-2.9),(5.1,6.6,-3.0)]}
for q,P in NK.items(): t='' if q=='M' else q; B['neck'+t]=('chest',P[0]); B['nkb'+t]=('neck'+t,P[1]); B['nkc'+t]=('nkb'+t,P[2]); B['head'+t]=('nkc'+t,P[3]); B['jaw'+t]=('head'+t,(P[3][0]+.05,P[3][1]-.2,P[3][2]))
LG=[('',1.5,1.45,.35),('2',-2.3,1.4,-.45)]
for q,x,z,o in LG:
    for s,n in((1,'R'),(-1,'L')): B['thigh'+n+q]=('hips',(x,2.9,z*s)); B['shin'+n+q]=('thigh'+n+q,(x+o,1.7,(z+.45)*s)); B['foot'+n+q]=('shin'+n+q,(x+.05,.55,(z+.4)*s))
BD=[(-3.4,2.8,0),(-2.4,3.15,0),(-.6,3.5,0),(1.0,3.55,0),(2.2,3.7,0)]
bw=chain([(-3.6,2.9,0),(-.6,3.1,0),(1.3,3.3,0),(3,3.6,0)],['hips','chest','chest']); bw=chain([(-3.0,2.9,0),(-.6,3.1,0),(1.6,3.3,0)],['hips','chest'])
TL=[(-2.6,2.9,0),(-3.6,2.7,0),(-5.0,2.1,0),(-7.0,1.3,0),(-8.6,.95,0),(-9.8,1.1,0)]; tw=chain([(-2.4,2.9,0),(-3.0,2.9,0),(-5.0,2.1,0),(-7.0,1.3,0),(-9.8,1.1,0)],['hips','tail1','tail2','tail3'])
def kopf(q,sc,m,horn):
    t='' if q=='M' else q; k0=len(parts); h,j='head'+t,'jaw'+t
    G=Hull([E(-.5,.0,.42,.44,.5),E(.1,.1,.46,.38,.62),E(.7,.06,.32,.3,.5),E(1.4,-.06,.22,.2,.38),E(2.1,-.1,.2,.18,.36),E(2.6,-.08,.24,.16,.4),E(2.85,-.12,.12,.1,.26)]); G.body(m,h,sub=5)
    J=Hull([E(-.2,-.38,.14,.26,.5),E(.6,-.44,.09,.24,.46),E(1.5,-.48,.06,.17,.33),E(2.2,-.46,.05,.13,.3),E(2.7,-.44,.05,.1,.2)]); J.body('be',j,sub=5); loft([(.1,-.33,0),(1.0,-.38,0),(1.9,-.4,0),(2.4,-.36,0)],[(.05,.3),(.07,.24),(.07,.16),(.02,.05)],'me',j,seg=10)
    for s in S2:
        for i in range(10): p=G.S(1.5+.36*i,4.1,s); spike((p[0],p[1]+.05,p[2]),(.05,-1,.22*s),.065,.26+.24*(i%3==1),'th',h,seg=6); p=J.S(1.0+.28*i,1.6,s); spike((p[0]+.05,p[1]-.05,p[2]),(.05,1,.25*s),.06,.2+.2*(i%3==0),'th',j,seg=6)
        sph(.2,(.42,.36,.4*s),m,h,sc=(1.3,.9,.8),u=14,v=10); sph(.13,(.52,.38,.5*s),'gl',h,sc=(1.1,.9,.6),u=12,v=8); fin([(.05,.42,.24*s),(.4,.68,.35*s),(.85,.36,.33*s)],[(.05,.36,.55*s),(.4,.52,.66*s),(.8,.26,.5*s)],.1,'sc',h,nu=9,nv=3); sph(.07,(2.62,.14,.15*s),'cb',h,u=8,v=6)
        if horn: tube([(-.2,.4,.42*s),(-.75,.75,.85*s),(-.7,1.4,1.1*s),(-.1,1.75,1.0*s)],.18,'th',h,seg=10,r2=.014,sub=6)
        for k in range(4): spike((-.35-.12*k,.3-.2*k,(.5+.03*k)*s),(-1,.45-.25*k,.7*s),.12-.012*k,.8-.1*k,'bo',h,bend=(-.12,.1,0),seg=7)
        [spike(tuple(G.S(3.0+.6*k,.9,s)),(-.35,1,.3*s),.08,.2,'sc',h,seg=5) for k in range(4)]
    if horn: bigskull((.1,.62,0),.3,h,'bo',horns=False,jaw=False)
    x,y,z=[p for p in NK[q][3]]
    for o,_,_ in parts[k0:]:
        for v in o.data.vertices: v.co=(x+v.co.x*sc,-z+v.co.y*sc,y+v.co.z*sc)
def hals(q,m,k):
    t='' if q=='M' else q; P=NK[q]; z=P[0][2]; A=(1.2,3.3,z*.55); PP=[A]+P+[(P[3][0]+.35,P[3][1]+.02,P[3][2])]; w=chain([A]+P,['chest','neck'+t,'nkb'+t,'nkc'+t])
    w=chain([(1.2,3.2,z*.5),P[0],P[1],P[2],P[3]],['chest','neck'+t,'nkb'+t,'nkc'+t])
    loft(PP,[(.95*k,.9*k),(.8*k,.72*k),(.6*k,.54*k),(.52*k,.46*k),(.46*k,.46*k),(.4*k,.44*k)],m,'neck'+t,seg=16,sub=6,w=w)
    Q=[tuple(V3(p)+V3((.36*k*(1.4 if i<2 else 1),-.26*k,0))) for i,p in enumerate(PP[:-1])]; loft(Q,[(.4*k,.5*k),(.42*k,.5*k),(.32*k,.38*k),(.27*k,.33*k),(.2*k,.3*k)],'be','neck'+t,seg=12,sub=6,w=w)
    with W_(w): scutes([tuple(V3(p)+V3((-.42*k,.3*k,0))) for p in PP[1:-1]],9,'neck'+t,l=.6,r=.16,rows=(0,.8),wd=.5,lean=-.4)
    for i in range(3): p=cr([V3(x) for x in P],.5+.5*i); d=cr([V3(x) for x in P],.6+.5*i)-p; torus(.6*k-.05*i,.07,tuple(p),('ro','ir','le')[i],'neck'+t if i<1 else 'nkb'+t,rot=(math.degrees(math.atan2(d[2],d[1])),0,-math.degrees(math.atan2(d[0],d[1]))),seg=20,ring=6)
def bein(q,x,z,o):
    for s,n in((1,'R'),(-1,'L')):
        H,K_,F=V3((x,2.9,z*s)),V3((x+o,1.7,(z+.45)*s)),V3((x+.05,.55,(z+.4)*s)); T,S_,F_='thigh'+n+q,'shin'+n+q,'foot'+n+q; m='hi'
        sph(.95,tuple(H),m,T,sc=(1.05,1.1,.75),u=18,v=12); loft([tuple(H+V3((0,.2,0))),tuple((H+K_)/2+V3((0,0,.1*s))),tuple(K_)],[(.85,.7),(.72,.62),(.5,.48)],m,T,seg=16); sph(.5,tuple(K_),m,S_,u=14,v=10); loft([tuple(K_),tuple((K_+F)/2),tuple(F)],[(.48,.46),(.44,.42),(.42,.42)],m,S_,seg=16)
        loft([tuple(F),tuple(F+V3((.12,-.3,0))),tuple(F+V3((.18,-.5,0)))],[.42,.52,.56],m,F_,seg=16)
        for a in(-38,-12,14,40): d=V3((math.cos(math.radians(a)),0,math.sin(math.radians(a)))); b=F+V3((.18,-.36,0)); loft([tuple(b+d*.2),tuple(b+d*.55),tuple(b+d*.78+V3((0,-.06,0)))],[.2,.2,.13],m,F_,seg=8,sub=3); spike(tuple(b+d*.72+V3((0,-.02,0))),tuple(d+V3((0,-.2,0))),.13,.5,'dk',F_,seg=6)
        spike(tuple(K_+V3((.4*np.sign(o),.05,.1*s))),(np.sign(o),.35,.4*s),.18,.6,'bo',S_,seg=7)
        for i in range(6): a=i*1.05; spike(tuple(H+V3((.7*math.cos(a),.35+.4*math.sin(a),.55*s))),(.5*math.cos(a),.6,1*s),.17,.42,'sc',T,seg=6)
        [torus(.47,.06,tuple(K_+(F-K_)*(.35+.25*i)),('le','ro','ir')[i],S_,rot=(8*s,0,10*np.sign(o)),seg=18,ring=6) for i in range(3)]
def bau():
    m='hi'; loft(BD,[(.75,.75),(1.35,1.4),(1.6,1.75),(1.5,1.65),(1.0,1.2)],m,'hips',seg=26,sub=6,w=bw); loft([(-2.9,2.0,0),(-1.6,2.0,0),(.2,2.15,0),(1.6,2.5,0),(2.5,3.1,0)],[(.35,.5),(.5,1.1),(.55,1.25),(.6,1.1),(.5,.7)],'be','hips',seg=18,sub=5,w=bw)
    loft(TL,[(.95,.9),(.85,.78),(.6,.52),(.36,.3),(.2,.16),(.05,.05)],m,'tail1',seg=16,sub=6,w=tw)
    with W_(bw): scutes([(-3.0,3.75,0),(-1.6,4.8,0),(.2,5.15,0),(1.5,4.85,0)],10,'hips',l=1.1,r=.34,rows=(0,.55,1.05),wd=1.45,lean=-.35)
    with W_(tw):
        for i in range(13): t=i/12*4.6; p=cr([V3(q) for q in TL],t); r=cr([V3((a,0,0)) for a in(.95,.85,.6,.36,.2,.05)],t)[0]; h=(.95-.14*t); [fin([(p[0]+.3,p[1]+r*.8,.3*r*s),(p[0]-.05,p[1]+r+h*.8,.5*r*s),(p[0]-.35,p[1]+r+h,.55*r*s)],[(p[0]-.35,p[1]+r*.8,.3*r*s),(p[0]-.4,p[1]+r+h*.4,.5*r*s),(p[0]-.4,p[1]+r+h*.95,.55*r*s)],.12,'sc','tail1',nu=5,nv=3,edge=.3) for s in((1,-1) if t<2.4 else (0,))]
        for a in range(5): b=a*1.257; spike((-9.4,1.08+.12*math.cos(b),.12*math.sin(b)),(-.6,math.cos(b),math.sin(b)),.12,.8,'th','tail3',seg=6)
    for a in LG: bein(*a)
    hals('R','h2',1.0); hals('L','h3',.98); hals('M','hi',1.14); kopf('R',1.0,'h2',0); kopf('L',.96,'h3',0); kopf('M',1.22,'hi',1)
    # Kriegsgeschirr: Seile, Schaedeltotem auf dem Ruecken, Banner, Ketten
    with W_(bw):
        for x,r in((-1.9,1.52),(-.2,1.78)): torus(r,.1,(x,3.35,0),'ro','hips',rot=(0,0,90),seg=32,ring=7,sc=(1.0,1,1.02))
        for s in S2:
            for i in range(5): bigskull((-1.9+.85*i-.15,2.75-.12*(i%2),(1.72+.05*(i%2))*s),.27,'hips','bo',horns=bool(i%2),jaw=False)
            for i in range(9): p=V3((1.35-.42*i,4.05+.1*math.sin(i),(1.45-.03*abs(i-4))*s)); fin([tuple(p+V3((.16,.1,0))),tuple(p+V3((-.14,.06,.02*s)))],[tuple(p+V3((.12,-.05,.05*s))),tuple(p+V3((-.16,-.1,.06*s)))],.06,'gl','hips',nu=3,nv=2)
            fin([(-1.4,4.2,1.35*s),(-.3,4.5,1.3*s),(.7,4.2,1.4*s)],[(-1.3,2.4,1.98*s),(-.3,1.9,2.08*s),(.6,2.4,1.95*s)],.05,'cl','hips',nu=14,nv=10,bulge=(0,.1,.12*s)); bigskull((-.3,3.45,1.88*s),.3,'hips','bo',horns=True,jaw=False); rune((-.3,2.75,2.12*s),(1,0,0),(0,1,-.2*s),.34,'hips',1,r=.05)
    tube([(-1.0,4.8,0),(-1.15,6.0,0),(-1.35,7.2,.03)],.12,'le','hips',seg=9,sub=4); wrap((-1.02,5.0,0),(-1.12,5.8,0),.14,7,'hips','ro'); bigskull((-1.3,7.4,0),.62,'hips','bo'); tube([(-1.22,6.6,-1.0),(-1.24,6.72,0),(-1.22,6.6,1.0)],.08,'le','hips',seg=8,sub=4); [feather((-1.25,6.68,.22*k),(-.3,1,.12*k),1.0-.08*abs(k),'hips','cl') for k in range(-4,5) if k]; [sph(.13,(-1.24,6.3,.85*s),'gl','hips',u=10,v=8) for s in S2]
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.034; kit.AOD=.45; smats(); bau()
    if a[0]=='back': finish('skhyd',B,size=2048,samples=6,margin=.002,lod=.14,full=.5,scale=SC); sys.exit()
    m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4); cam,tgt,ln={'a':((21,9.5,15),(-.6,3.9,0),50),'k':((16,8,7),(4.2,6.0,0),58),'s':((-17,12,15),(-1.6,3.6,0),48)}[m]; preview(a[1],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=10,res=(640,560),mood=1)
