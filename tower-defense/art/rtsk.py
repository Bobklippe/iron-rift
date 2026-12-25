"""Rostfront, Skarr: python rtsk.py 1|2 bild.png [a|t|f]  |  python rtsk.py back
1 Giftschleuder (Schildkroete mit Knochenmoerser) · 2 Kriegsechse (Dreihorn mit Eisenkragen und Feuerschlund)"""
from skveh import *
def kroete():
    b='u1'; m='h2'
    # Panzer aus Hornplatten, darunter der weiche Leib
    H=Hull([E(-2.6,1.7,.35,.4,.9),E(-1.9,2.0,.95,.6,1.75),E(-.3,2.25,1.35,.7,2.15,.1),E(1.2,2.05,1.05,.65,1.85,.05),E(2.1,1.75,.45,.45,1.0)]); H.body('sc',b,sub=5); loft([(-2.3,1.4,0),(-.3,1.2,0),(1.3,1.25,0),(2.1,1.5,0)],[(.25,.9),(.4,1.75),(.38,1.55),(.3,.8)],'be',b,seg=16)
    torus(1.0,.2,(-.2,1.75,0),'bo',b,seg=44,ring=9,sc=(2.42,1,2.12))
    for i in range(16):
        a=i*.3927+.2; spike((-.2+2.4*math.cos(a),1.75,2.12*math.sin(a)),(math.cos(a),.15,math.sin(a)),.17,.62+.2*(i%2),'th' if i%2 else 'bo',b,seg=7)
    for u,v,k in((.8,1.0,.8),(1.7,.9,1.0),(2.7,1.0,.9),(1.25,2.2,.9),(2.2,2.3,1.0),(3.1,2.2,.75)):
        for s in S2:
            p,n=H.S(u,v,s),H.N(u,v,s); q=nrm(n); lathe([(.62*k,-.12),(.55*k,.1),(.34*k,.22),(.12*k,.42),(.01,.62)],tuple(p),'sc',b,seg=6,rot=(math.degrees(math.atan2(q[2],q[1])),0,-math.degrees(math.atan2(q[0],math.hypot(q[1],q[2])))),smooth=20)
    for s in S2:
        for i in range(6): talis((-1.7+.62*i,1.55,(1.75+.32*math.sin(.5+i*.5))*s),b,i,.62)
    loft([(1.7,1.7,0),(2.3,1.85,0),(2.8,2.0,0)],[(.5,.6),(.42,.5),(.36,.45)],m,'headA',seg=14); kopf('A',(2.75,2.05,0),.85,m,1,(.8,1.05,1.05)); [torus(.5-.05*k,.06,(2.1+.3*k,1.8+.07*k,0),('ir','ro')[k],'headA',rot=(0,0,78),seg=20,ring=6) for k in range(2)]
    schwanz(['u1t'],[[(-2.3,1.6,0),(-3.1,1.4,0),(-4.0,1.35,0)]],[[(.4,.42),(.25,.22),(.05,.05)]],m,6,.4)
    # Moerser: Riesenschaedel auf Drehkranz, Schlund nach vorn oben
    b='u1r'; X,Y=-.35,3.35; lathe([(1.15,-.45),(1.25,-.1),(1.1,.1),(.2,.14)],(X,Y,0),'le',b,seg=26); torus(1.2,.1,(X,Y-.05,0),'bo',b,seg=30,ring=7); [spike((X+1.15*math.cos(a),Y+.02,1.15*math.sin(a)),(math.cos(a),.7,math.sin(a)),.08,.5,'th',b,seg=6) for a in np.arange(9)*.698+.35 if abs(math.sin(a))>.3]
    for s in S2: tube([(X-.6,Y,.8*s),(X-.35,Y+.75,.85*s),(X+.1,Y+1.15,.75*s)],.14,'le',b,seg=9,sub=4); torus(.24,.08,(X+.05,Y+1.1,.78*s),'ir',b,rot=(90,0,0),seg=18,ring=7)
    d=V3((.8,.6,0)); A=V3((X-.55,Y+.65,0)); lathe([(.25,-.35),(.62,-.2),(.72,.3),(.6,.9),(.56,1.5),(.7,1.95),(.86,2.1),(.62,2.12),(.46,1.4)],tuple(A),'ir',b,rot=(0,0,-53),seg=24); [torus(.7-.05*k,.08,tuple(A+d*(.3+.5*k)),'br' if k%2 else 'bo',b,rot=(0,0,-53),seg=26,ring=7) for k in range(4)]
    M=A+d*2.05; sph(.55,tuple(M),'gl',b,sc=(1,1,1),u=16,v=12); bigskull(tuple(A+d*1.0+V3((-.45,.62,0))),.62,b,'bo',pitch=.55); u=V3((-.6,.8,0))
    for g in np.arange(8)*.785: r=u*math.cos(g)+V3((0,0,math.sin(g))); tube([tuple(M-d*.1+r*.8),tuple(M+d*.45+r*1.05),tuple(M+d*.95+r*.7)],.12,'th',b,seg=8,r2=.015,sub=5)
    for s in S2: lathe([(.1,-.25),(.3,-.08),(.34,.14),(.27,.14),(.2,0)],(X-1.0,Y+.35,.7*s),'br',b,seg=16); [sph(.17,(X-1.0+.2*math.cos(a),Y+.55,(.7+.02)*s+.2*math.sin(a)),'gl',b,u=10,v=8) for a in(0,2.1,4.2)]
    tube([(X-.95,Y,0),(X-1.05,Y+1.6,0),(X-1.2,Y+2.7,0)],.08,'le',b,seg=7,sub=3); fin([(X-1.1,Y+2.6,.02),(X-1.8,Y+2.5,.05),(X-2.5,Y+2.6,.02)],[(X-1.08,Y+1.6,.02),(X-1.7,Y+1.45,.1),(X-2.2,Y+1.7,.04)],.04,'cl',b,nu=10,nv=6); bigskull((X-1.2,Y+2.85,0),.3,b,'bo')
    bein('u1l',(1.0,.1),(1.5,-1.2),.36,.52,m,4,sp=1.)
def dreihorn():
    b='u2'; m='h3'
    H=Hull([E(-3.7,3.3,.6,.65,.9),E(-2.7,3.7,1.3,1.2,1.6,.08),E(-.8,3.9,1.55,1.45,1.95,.12),E(1.1,3.75,1.45,1.4,1.85,.1),E(2.4,3.45,1.05,1.1,1.45),E(3.1,3.2,.65,.75,1.0)]); H.body(m,b,sub=5); loft([(-3.2,2.75,0),(-.8,2.55,0),(1.2,2.5,0),(2.8,2.65,0)],[(.25,.75),(.4,1.55),(.4,1.45),(.32,.95)],'be',b,seg=16)
    # Rossharnisch: Eisenplatten, Leder, Kriegsbemalung
    for i in range(5): u=.5+i*.85; H.plate(u,u+.72,0,2.35,('ir','le','ir','le','ir')[i],b,th=.17,off=.06,flare=.25,nu=7); H.trim(u+.04,0,2.3,b,w=.08,th=.11,o=.24,mat='br' if i%2==0 else 'bo'); (H.rivets(u+.35,u+.36,1.7,1,b,r=.09,o=.26,mat='br'),frill(H,u+.2,.3,2.2,4,b,.85,off=.28,r=.17,mat='th')) if i%2==0 else None
    scutes([(-2.9,4.9,0),(-.8,5.45,0),(1.4,5.2,0)],7,b,l=1.0,r=.24,rows=(0,),wd=.6,lean=-.5); gurt(-1.7,3.75,1.72,b,1.16,'ro',.11); gurt(1.5,3.65,1.6,b,1.18,'ro',.11)
    for s in S2:
        for i in range(6): talis(tuple(H.S(1.0+i*.6,3.2,s)*V3((1,1,1.1))),b,i,.75)
        fin([(-1.3,4.3,1.72*s),(-.3,4.4,1.82*s),(.8,4.2,1.78*s)],[(-1.2,2.6,2.05*s),(-.3,2.2,2.2*s),(.6,2.6,2.05*s)],.05,'cl',b,nu=14,nv=9,bulge=(0,.05,.12*s)); rune((-.3,3.2,2.18*s),(1,0,0),(0,1,-.15*s),.42,b,1,r=.055)
        tube([(-2.6,4.6,1.0*s),(-2.9,6.2,1.25*s),(-3.0,7.4,1.2*s)],.1,'le',b,seg=8,sub=4); fin([(-3.0,7.3,1.2*s),(-3.8,7.15,1.3*s),(-4.7,7.3,1.15*s)],[(-2.95,6.1,1.24*s),(-3.7,5.85,1.4*s),(-4.3,6.2,1.25*s)],.045,'cl' if s>0 else 'ro',b,nu=12,nv=7,bulge=(0,0,.12*s)); bigskull((-3.0,7.6,1.2*s),.34,b,'bo')
    # Kopf: Stachelkragen, drei lange Hoerner mit Eisenspitzen, Schnabel
    b='headA'; loft([(2.7,3.3,0),(3.3,3.25,0),(3.9,3.2,0)],[(.95,1.1),(.82,.92),(.7,.8)],m,b,seg=16); G=Hull([E(3.4,3.25,.62,.6,.85),E(4.2,3.3,.72,.62,.9),E(5.0,3.1,.52,.46,.64),E(5.7,2.85,.34,.3,.4),E(6.2,2.55,.14,.16,.15)]); G.body(m,b,sub=5); G.plate(2.5,3.98,0,3.2,'ir',b,th=.13,off=.03,nu=8); G.trim(2.55,0,3.2,b,w=.09,th=.09,o=.14,mat='br'); tube([(5.7,3.05,0),(6.3,2.8,0),(6.45,2.3,0)],.26,'th',b,seg=12,r2=.03,sub=6)
    K=lambda t,r:(3.75-.95*r,3.75+(.35+1.75*r)*math.cos(t)+.25*r,(.7+1.75*r)*math.sin(t))
    for a in range(-5,5):
        t,t2=a*.3,(a+1)*.3; fin([K(t,0),K(t,.5),K(t,1)],[K(t2,0),K(t2,.5),K(t2,1)],.2,'sc' if a%2 else 'bo',b,nu=10,nv=4,edge=.6,tipth=.8)
    for a in range(-5,6): t=a*.3; p=V3(K(t,1)); L_=1.7-.12*abs(a); spike(tuple(p),(-.45,math.cos(t),math.sin(t)),.2,L_,'th',b,bend=(.18,0,0),seg=8)
    torus(1.0,.1,(3.1,4.6,0),'ir',b,rot=(0,0,75),seg=1+30,ring=7,sc=(1.35,1,1.75)) if 0 else None
    for k in(-1,0,1): rune(tuple(V3(K(k*.62,.55))+V3((.17,.02,0))),(0,-.2*k,1),(-.4,1,0),.34,b,k+1,r=.055)
    for s in S2:
        P=[(4.1,3.85,.44*s),(5.0,4.75,.85*s),(6.3,5.15,1.0*s),(7.6,4.85,.9*s)]; tube(P,.29,'th',b,seg=13,r2=.09,sub=8); spike(P[-1],(1,-.35,-.05*s),.13,.75,'ir',b,seg=9); torus(.13,.05,P[-1],'br',b,rot=(0,0,75),seg=14,ring=6); [torus(.29-.045*k,.055,tuple(cr([V3(q) for q in P],.45+.55*k)),'br' if k%2 else 'ir',b,rot=(0,20*s,-60+22*k),seg=18,ring=6) for k in range(3)]; talis((5.2,4.6,.88*s),b,0 if s>0 else 1,.6)
        sph(.2,(4.45,3.55,.7*s),m,b,sc=(1.3,.9,.8),u=12,v=9); sph(.14,(4.55,3.56,.8*s),'gl',b,sc=(1.1,.9,.6),u=12,v=8)
    P=[(5.45,3.15,0),(5.9,3.8,0),(6.05,4.7,0)]; tube(P,.24,'th',b,seg=12,r2=.03,sub=6); torus(.25,.05,(5.6,3.4,0),'ir',b,rot=(0,0,-30),seg=16,ring=6)
    J=Hull([E(3.8,2.7,.15,.35,.62),E(4.8,2.55,.12,.3,.52),E(5.7,2.35,.08,.2,.3),E(6.0,2.25,.04,.1,.12)]); J.body('be','jawA',sub=4); sph(.34,(5.2,2.72,0),'gl','jawA',sc=(1.7,.35,.75),u=14,v=8); [tube([(4.3+.4*k,2.45,.5*s),(4.4+.4*k,2.25,.56*s),(4.5+.4*k,2.1,.45*s)],.05,'ir','jawA',seg=6,sub=3) for k in range(3) for s in S2]
    schwanz(['u2t','u2u'],[[(-3.3,3.3,0),(-4.4,3.0,0),(-5.6,2.6,0)],[(-5.5,2.62,0),(-6.8,2.3,0),(-8.2,2.3,0)]],[[(.9,.9),(.65,.6),(.44,.4)],[(.45,.41),(.28,.24),(.05,.05)]],m,7,.65); [torus(.68-.1*k,.09,(-4.3-.8*k,3.03-.25*k,0),('ir','ro')[k],'u2t',rot=(0,0,75),seg=20,ring=7) for k in range(2)]
    bein('u2l',(.4,-1.35),(.0,-2.75),.48,.85,m,4,sp=.9,cl=.7)
MD={'1':(kroete,['u1','headA','jawA','u1t','u1r'],'u1'),'2':(dreihorn,['u2','headA','jawA','u2t','u2u'],'u2')}
LG={'1':('u1l',[(1.25,1.25,58),(-1.55,1.25,122)],1.55),'2':('u2l',[(1.9,1.2,0),(-2.2,1.3,0)],3.2)}
def bau2(w):
    k0=len(parts); f,l,p=MD[w]; f(); N={'headA':p+'h','jawA':p+'j'}
    for i in range(k0,len(parts)): o=parts[i][0]; o['bone']=N.get(o['bone'],o['bone'])
    return [N.get(b,b) for b in l]
if __name__=='__main__':
    reset(); kit.BEV=.03; kit.AOD=.5; smats(); a=sys.argv[1:]; I=Matrix.Identity(4); w=a[0]
    if w=='back':
        PT=[]
        for q in'12': PT+=bau2(q)+[LG[q][0]+x for x in'asf']
        finish('rtsk',{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in PT}},size=2048,samples=6,groups=PT,margin=.002,lod=.36); sys.exit()
    inst={k:[I] for k in bau2(w)}; inst.update(legM(*LG[w])); big={'1':1.0,'2':1.5}[w]; cam={'a':(12,9,13),'t':(-8,16,11),'f':(16,6,8)}[a[2] if len(a)>2 else 'a']
    preview(a[1],inst,cam=tuple(c*big for c in cam),tgt=(0,2.5*big,0),lens=52,spp=10,res=(640,480),mood=1)
