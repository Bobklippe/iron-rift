"""Kriegerinnen der Arachnae: drei Koerper auf einem Achtbein-Skelett.
python arinf.py j|w|z bild.png [a|k|s]  |  python arinf.py back
j Springerin: riesige Augen, Reisszaehne, Saegen an den Vorderbeinen · w Weberin: schwarze Witwe mit Fadenspulen und Nadelbeinen · z Zecke: praller Blutsack, Bohrruessel"""
from sk import *
SC=.5
B={'root':(None,(0,0,0)),'hips':('root',(0,1.55,0)),'chest':('hips',(.1,1.6,0)),'head':('chest',(.75,1.6,0)),'jaw':('head',(1.1,1.45,0)),'chR':('head',(1.2,1.5,.2)),'chL':('head',(1.2,1.5,-.2)),'tail1':('hips',(-.7,1.65,0)),'tail2':('tail1',(-1.9,1.85,0))}
AN_=[40,76,112,148]; NM=[('armU','armL','hand',''),('thigh','shin','foot',''),('thigh','shin','foot','2'),('thigh','shin','foot','3')]; KR=[1.55,1.35,1.35,1.6]; FR=[2.85,2.5,2.5,2.9]
def lp(i,s,r,y): a=math.radians(AN_[i]); return (.12+r*math.cos(a),y,s*r*math.sin(a))
for i in range(4):
    for s,n in((1,'R'),(-1,'L')):
        a,b,c,x=NM[i]; B[a+n+x]=('hips',lp(i,s,.55,1.5)); B[b+n+x]=(a+n+x,lp(i,s,KR[i],2.55)); B[c+n+x]=(b+n+x,lp(i,s,FR[i]-.12,.42))
def amats():
    kit.GLP=('gl',)
    material('ch','#0a0b10',.55,.2,wear='#8c86a8',wearAmt=.4,grime=.35,bump=.5,seed=1,dust='#050407',chitin=1,alt='#241040',cell=5)
    material('pl','#2c1446',.6,.28,wear='#b49ad0',wearAmt=.55,grime=.4,bump=.5,seed=2,dust='#08050c',chitin=.7,alt='#0c1530',cell=6)
    material('st','#6c707c',.92,.28,wear='#dfe2ea',wearAmt=.5,grime=.55,bump=.25,seed=3); material('dk','#101116',.7,.42,wear='#5a5c68',wearAmt=.5,grime=.4,bump=.25,seed=4)
    material('fu','#2a2030',0,.7,wear='#6a5878',wearAmt=.5,grime=.4,bump=1.2,seed=5); material('fa','#1a0c12',.2,.12,wear='#c07a8a',wearAmt=.35,grime=.2,bump=.2,seed=6)
    material('bl','#6a0a1c',0,.12,wearAmt=0,grime=.25,bump=.5,organic=1,seed=7,cell=2.6,vein='#16020a',dust='#12020a',emis=.07)
    material('si','#c9c4d6',0,.5,wear='#ffffff',wearAmt=.2,grime=.5,bump=.6,seed=8); material('cb','#07070a',0,.5,wearAmt=0,grime=.2,seed=9); material('gz','#050308',.1,.03,wearAmt=0,grime=0,seed=10); material('br','#8a6a2c',.9,.3,wear='#e4c680',wearAmt=.5,grime=.6,seed=11); material('gl','#2a0a40',0,.3,wearAmt=0,grime=0,emis=1)
def beine(k=1.,mat='ch',fur=0,tip='st',band='pl',claw=1):
    for i in range(4):
        for s,n in((1,'R'),(-1,'L')):
            a,b,c,x=NM[i]; a,b,c=a+n+x,b+n+x,c+n+x; q=lambda r,y:lp(i,s,r,y); f=k*(1.15 if i==0 else 1); K=KR[i]; F=FR[i]; side=V3((-math.sin(math.radians(AN_[i])),0,s*math.cos(math.radians(AN_[i]))))
            sph(.2*f,q(.55,1.5),'dk',a,u=12,v=9); loft([q(.5,1.48),q(.8,1.95),q(1.15,2.42),q(K,2.55)],[(.15*f,.15*f),(.23*f,.17*f),(.2*f,.15*f),(.12*f,.11*f)],mat,a,seg=10); torus(.17*f,.035,q(.66,1.72),'st',a,rot=(0,0,0),seg=12,ring=5)
            sph(.145*f,q(K,2.55),'dk',b,u=12,v=9); sph(.06*f,tuple(V3(q(K,2.55))+side*.12*f),'gl',b,u=8,v=6); m1,m2=q(K+(F-K)*.28,2.32),q(K+(F-K)*.62,1.42)
            loft([q(K,2.55),m1,m2,q(F-.12,.42)],[(.12*f,.1*f),(.17*f,.12*f),(.115*f,.09*f),(.06*f,.055*f)],mat,b,seg=10); fin([q(K+.02,2.7),tuple(V3(m1)+V3((0,.17*f,0))),tuple(V3(m2)+V3(q(.14,0))*.9*V3((1,0,1))-V3((.12*.9,0,0)))],[q(K+.1,2.4),tuple(V3(m1)-V3((0,.04,0))),m2],.12*f,band,b,nu=9,nv=3,edge=.4)
            sph(.08*f,q(F-.12,.42),'dk',c,u=8,v=7); spike(q(F-.12,.44),tuple(V3(q(F+.06,0))-V3(q(F-.12,.42))),.065*f,.46,tip,c,seg=7)
            if claw: spike(q(F-.1,.22),tuple(V3(q(F+.3,.02))-V3(q(F-.1,.22))),.035*f,.24,tip,c,seg=5)
            for t in range(5 if fur else 2): u=.2+.6*t/(4 if fur else 1); p=V3(q(.62+(K-.62)*u,1.62+.95*u**.8)); spike(tuple(p),tuple(V3((0,1,0))+side*(.7*(-1)**t)-V3(q(1,0))*.25),.03*f if fur else .05*f,(.34 if fur else .24)*f,'fu' if fur else tip,a,seg=5); p=V3(m1)+(V3(m2)-V3(m1))*u; spike(tuple(p),tuple(V3(q(1,0))*.8+side*(.6*(-1)**t)+V3((0,.35,0))),.028*f if fur else .045*f,(.3 if fur else .22)*f,'fu' if fur else tip,b,seg=5)
def zangen(k=1.,fang=.6):
    for s,n in((1,'R'),(-1,'L')):
        b='ch'+n; loft([(1.05,1.55,.2*s),(1.3,1.45,.23*s),(1.42,1.15,.22*s),(1.4,.95,.2*s)],[.17*k,(.22*k,.19*k),(.17*k,.15*k),.1*k],'pl',b,seg=10); [spike((1.42,1.32-.12*i,(.1+.02*i)*s),(.6,-.2,-.8*s),.03,.12,'st',b,seg=5) for i in range(3)]
        tube([(1.4,1.02,.21*s),(1.56,.86,.23*s),(1.55,.86-fang*.5,.17*s),(1.38,.86-fang,.08*s)],.085*k,'fa',b,seg=9,r2=.012,sub=6); sph(.05*k,(1.5,1.0,.21*s),'gl',b,u=8,v=6)
        tube([(1.0,1.42,.42*s),(1.35,1.62,.58*s),(1.72,1.3,.52*s),(1.85,1.0,.42*s)],.085*k,'ch','head',seg=8,r2=.05,sub=4); sph(.085*k,(1.85,1.0,.42*s),'fu','head',u=8,v=6)
def runes(H,L,b,w=.05): 
    for u,v in L:
        for s in S2: p=H.S(u,v,s); q=H.S(u+.35,v+.12,s); r=H.S(u+.5,v+.6,s); tube([tuple(p),tuple(q),tuple(r)],w,'gl',b,seg=6,r2=w*.4,sub=3)
def springer():
    beine(1.25,'ch',fur=1); zangen(1.35,.75)
    G=Hull([E(-.75,1.6,.3,.25,.4),E(-.4,1.72,.52,.4,.68),E(.2,1.8,.62,.45,.78),E(.75,1.8,.58,.42,.74),E(1.12,1.75,.44,.34,.62),E(1.25,1.72,.3,.26,.5)]); G.body('ch','chest',sub=5); G.plate(.5,2.6,0,1.5,'pl','chest',th=.08,off=.05,nu=8); G.trim(2.75,0,2.6,'chest',w=.05,th=.08,o=.05,mat='st')
    for s in S2: # Augen: zwei riesige Linsen vorn, zwei kleinere, vier oben
        for (x,y,z),r in(((1.22,1.88,.25),.235),((1.08,1.95,.6),.14)): d=V3((1,.08,.25*s if r>.2 else .7*s)); d/=np.linalg.norm(d); p=V3((x,y,z*s)); sph(r,tuple(p),'gz','head',u=20,v=14); M=Vector((0,1,0)).rotation_difference(Vector(d)).to_euler(); rt=tuple(math.degrees(q) for q in M); torus(r*.98,r*.16,tuple(p),'st','head',rot=rt,seg=20,ring=6); torus(r*.55,r*.13,tuple(p+d*r*.84),'gl','head',rot=rt,seg=18,ring=5); sph(r*.16,tuple(p+d*r*.97),'gl','head',u=8,v=6)
        [sph(.07-.015*k,(.8-.3*k,2.32-.03*k,.36*s),'gl','head',u=9,v=7) for k in range(2)]
        for k in range(7): a=k/6; p=G.S(1.2+2.6*a,.9+.5*(k%2),s); spike(tuple(p),(-.6,1,.35*s),.04,.34,'fu','chest',seg=5)
        fin([(.95,2.28,.12*s),(1.2,2.24,.35*s),(1.0,2.2,.68*s)],[(1.2,2.12,.12*s),(1.42,2.08,.38*s),(1.14,2.08,.72*s)],.07,'pl','head',nu=8,nv=3)
    A=Hull([E(-.55,1.65,.16,.14,.18),E(-.95,1.8,.52,.4,.55),E(-1.5,1.92,.72,.6,.82),E(-2.1,1.85,.62,.55,.72),E(-2.6,1.65,.34,.32,.4),E(-2.85,1.5,.1,.1,.12)]); wt=lambda x,y,z:('tail1','tail2',max(0,min(1,(-1.4-x)/.9)))
    with W_(wt):
        A.body('fu','tail1',sub=5); [A.plate(u,u+.7,0,1.2,'pl','tail1',th=.07,off=.05,nu=5) for u in(1.0,1.8,2.6,3.4)]; runes(A,[(1.4,1.6),(2.3,1.6),(3.2,1.6)],'tail1',.045)
        for k in range(34): u=.8+3.4*((k*.618)%1); v=1.3+2.2*((k*.37)%1); s=1 if k%2 else -1; p=A.S(u,v,s); N=A.N(u,v,s); spike(tuple(p-N*.02),tuple(N+V3((-.7,.2,0))),.035,.36,'fu','tail1',seg=5)
    # Saegeblaetter an den Vorderbeinen
    for s,n in((1,'R'),(-1,'L')):
        p=lp(0,s,2.2,1.75); b='armL'+n; q=V3(p)+V3((.12,.1,-.05*s)); cyl(.34,.34,.03,tuple(q),'st',b,rot=(90,0,0),seg=26); cyl(.13,.13,.1,tuple(q),'dk',b,rot=(90,0,0),seg=16); torus(.2,.02,tuple(q),'gl',b,rot=(90,0,0),seg=20,ring=5); [spike(tuple(q+V3((math.cos(a),math.sin(a),0))*.32),(math.cos(a+.7),math.sin(a+.7),0),.045,.14,'st',b,seg=4) for a in(2*math.pi*k/14 for k in range(14))]
def weberin():
    beine(.86,'ch',tip='st',band='pl',claw=0); zangen(.95,.6)
    G=Hull([E(-.75,1.6,.2,.18,.26),E(-.35,1.68,.36,.32,.48),E(.2,1.72,.42,.36,.56),E(.75,1.72,.36,.32,.44),E(1.15,1.68,.24,.24,.32),E(1.28,1.66,.14,.16,.22)]); G.body('ch','chest',sub=5); G.trim(2.6,0,2.4,'chest',w=.05,th=.07,o=.04,mat='br')
    for s in S2:
        [sph(r,(x,y,z*s),'gl','head',u=10,v=8) for x,y,z,r in((1.24,1.86,.1,.09),(1.18,1.92,.24,.07),(1.02,2.02,.16,.065),(1.0,1.98,.32,.055))]; spike((.85,2.0,.25*s),(-.5,1,.4*s),.07,.55,'fa','head',bend=(.12,.12,0),seg=7)
    A=Hull([E(-.6,1.68,.1,.1,.12),E(-.9,1.95,.45,.42,.5),E(-1.5,2.2,.86,.8,.95),E(-2.15,2.15,.86,.82,.95),E(-2.75,1.85,.52,.5,.6),E(-3.05,1.6,.16,.16,.18)]); wt=lambda x,y,z:('tail1','tail2',max(0,min(1,(-1.4-x)/.9)))
    with W_(wt):
        A.body('ch','tail1',sub=6); runes(A,[(1.2,1.1),(2.1,1.0),(3.0,1.1)],'tail1',.05)
        # Sanduhr auf dem Ruecken (von oben gut zu sehen) und am Bauch
        for sy in(1,-1): fin([(-1.35,3.03,.26),(-1.35,3.05,-.26)],[(-1.82,3.05,.05),(-1.82,3.05,-.05)],.05,'gl','tail1') if sy>0 else fin([(-1.8,3.05,.05),(-1.8,3.05,-.05)],[(-2.28,2.97,.26),(-2.28,2.97,-.26)],.05,'gl','tail1')
        for s in S2: # Fadenspulen, Faeden laufen zu den Spinnwarzen
            p=V3((-1.55,2.95,.62*s)); lathe([(.0,-.3),(.26,-.3),(.26,-.24),(.17,-.2),(.17,.2),(.26,.24),(.26,.3),(0,.3)],tuple(p),'st','tail1',rot=(0,0,90),seg=20); lathe([(.17,-.2),(.235,-.12),(.24,.12),(.17,.2)],tuple(p),'si','tail1',rot=(0,0,90),seg=20); [torus(.236,.012,tuple(p+V3((-.13+.05*k,0,0))),'si','tail1',rot=(0,0,90),seg=20,ring=4) for k in range(6)]; tube([tuple(p+V3((-.1,.22,0))),(-2.3,2.95,.5*s),(-2.85,2.4,.3*s),(-3.15,1.75,.1*s)],.018,'si','tail1',seg=5,sub=5); tube([(-1.55,2.6,.62*s),tuple(p)],.07,'dk','tail1',seg=8,sub=2)
            [fin([(-1.2-.35*k,2.3-.1*abs(k-1),.88*s),(-1.2-.35*k,1.9,.9*s)],[(-1.35-.35*k,2.25-.1*abs(k-1),1.0*s),(-1.32-.35*k,1.9,.98*s)],.06,'br','tail1',nu=5,nv=2) for k in range(3)]
        for a in range(4): c,q=math.cos(a*1.57+.78),math.sin(a*1.57+.78); tube([(-2.95,1.65+.08*c,.08*q),(-3.25,1.55+.13*c,.13*q),(-3.45,1.5+.07*c,.07*q)],.06,'pl','tail2',seg=7,r2=.02,sub=3)
        tube([(-3.4,1.5,0),(-3.7,1.2,.05),(-3.8,.7,-.05),(-3.75,.35,.02)],.014,'si','tail2',seg=5,sub=4)
    # Rueckenkamm aus Nadeln
    for k in range(5): spike((-.45+.28*k,2.02+.07*math.sin(k),0),(-.5,1,0),.055,.5+.12*math.sin(k*.8),'st','chest',seg=6)
def zecke():
    beine(1.1,'dk',tip='st',band='pl')
    G=Hull([E(-.85,1.55,.22,.25,.55),E(-.4,1.68,.4,.36,.95),E(.2,1.7,.45,.38,1.0),E(.75,1.62,.36,.32,.74),E(1.1,1.52,.2,.22,.4),E(1.2,1.5,.1,.12,.25)]); G.body('dk','chest',sub=5); G.plate(.4,2.0,0,1.9,'pl','chest',th=.1,off=.06,nu=8); G.plate(2.1,3.4,0,1.8,'ch','chest',th=.1,off=.06,nu=6)
    for s in S2:
        [sph(.05,tuple(G.S(.7+.45*k,1.75,s)+V3((0,.1,0))),'br','chest',u=8,v=6) for k in range(6)]; sph(.14,(.95,1.74,.36*s),'dk','head',u=14,v=10); sph(.1,(1.03,1.76,.4*s),'gl','head',u=12,v=8); sph(.05,(.75,1.92,.42*s),'gl','head',u=8,v=6)
        for k in range(2): fin([(.2-.6*k,1.85,.98*s),(-.15-.6*k,1.8,.95*s)],[(.05-.6*k,1.72,1.32*s),(-.2-.6*k,1.7,1.25*s)],.08,'st','chest',nu=5,nv=3,edge=.2)
        tube([(.95,1.4,.34*s),(1.4,1.5,.5*s),(1.75,1.25,.36*s),(1.9,1.05,.2*s)],.08,'st','ch'+('R' if s>0 else 'L'),seg=8,r2=.02,sub=5); [spike((1.5+.12*k,1.42-.12*k,(.46-.06*k)*s),(.2,.1,-1*s),.03,.14,'st','ch'+('R' if s>0 else 'L'),seg=5) for k in range(3)]
        tube([(.7,2.0,.5*s),(.2,2.45,.6*s),(-.6,2.55,.55*s),(-1.1,2.45,.6*s)],.07,'cb','chest',seg=8,sub=5); tube([(.6,1.98,.62*s),(-.1,2.25,.85*s),(-.8,2.2,.85*s)],.045,'bl','chest',seg=7,sub=5)
    # Bohrruessel
    lathe([(.2,0),(.19,.18),(.13,.25),(.125,.5),(.09,.58)],(1.05,1.45,0),'st','jaw',rot=(0,0,-100),seg=16); lathe([(.1,.5),(.085,.8),(.05,1.15),(0,1.4)],(1.05,1.45,0),'fa','jaw',rot=(0,0,-100),seg=12)
    for k in range(9): t=.55+.09*k; r=.115-.011*k; torus(r,.022,(1.05+t*.985,1.45-t*.174,0),'st','jaw',rot=(0,14,-100),seg=12,ring=4)
    torus(.16,.03,(1.35,1.4,0),'gl','jaw',rot=(0,0,-100),seg=16,ring=5)
    # Blutsack: prall, von Stahlspangen gehalten, Kreuzbeschlag oben
    A=Hull([E(-.55,1.7,.25,.25,.45),E(-.95,2.0,.72,.62,1.0),E(-1.7,2.35,1.15,1.0,1.38),E(-2.5,2.35,1.1,1.02,1.34),E(-3.15,2.05,.7,.72,.9),E(-3.45,1.85,.2,.2,.25)]); wt=lambda x,y,z:('tail1','tail2',max(0,min(1,(-1.4-x)/.9)))
    with W_(wt):
        A.body('bl','tail1',sub=6); [A.trim(u,0,5.2,'tail1',w=.06,th=.09,o=.05,mat='dk') for u in(1.25,2.1,3.0,3.8)]; [A.plate(.7,4.2,v,v+.22,'st','tail1',th=.05,off=.04,nu=14,both=True) for v in(1.4,)]; A.plate(1.3,3.6,0,.32,'pl','tail1',th=.09,off=.07,nu=12)
        for s in S2: [sph(.045,tuple(A.S(u,v,s)+A.N(u,v,s)*.09),'br','tail1',u=8,v=6) for u in(1.25,2.1,3.0,3.8) for v in(.7,2.2,3.2)]; [(sph(.12,tuple(A.S(u,v,s)+A.N(u,v,s)*.03),'gl','tail1',u=12,v=8),torus(.13,.03,tuple(A.S(u,v,s)+A.N(u,v,s)*.05),'dk','tail1',rot=(62*s,0,0),seg=14,ring=5)) for u,v in((1.7,.95),(2.55,.95),(3.35,.95))]
        bigskull((-2.0,3.55,0),.2,'tail1','st',pitch=60,horns=False,jaw=False)
V_={'j':springer,'w':weberin,'z':zecke}
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.02; kit.AOD=.35; amats()
    if a[0]=='back':
        for k in'jwz':
            n0=len(parts); V_[k]()
            for o,_,_ in parts[n0:]: o['var']=k
        finish('arinf',B,size=2048,samples=6,margin=.002,lod=.125,full=.5,variants='jwz',scale=SC); sys.exit()
    V_[a[0]](); m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4)
    cam,tgt,ln={'a':((9,6.4,6.5),(-.3,1.5,0),62),'k':((8,3.6,3.2),(1.0,1.6,0),90),'s':((-8,7.5,6),(-.6,1.6,0),60)}[m]; preview(a[1],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=12,res=(640,520),mood=1)
