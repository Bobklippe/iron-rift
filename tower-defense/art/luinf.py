"""Geister des Lumen-Chors: drei Koerper auf einem Skelett ohne Beine, unten nur Wirbel, Licht und Fetzen.
python luinf.py f|p|u bild.png [a|k|s]  |  python luinf.py back
f Klingengeist: Porzellanmaske, Lichtklauen · p Geisselgeist: Heiligenschein, Blitzpeitsche · u Sonnentraeger: Kaefig voll gefangener Sonnen"""
from sk import *
SC=.5; shapes.PGLOW=(1,.72,.22,1)
B={'root':(None,(0,0,0)),'hips':('root',(0,2.0,0)),'tail1':('hips',(-.05,1.75,0)),'tail2':('tail1',(-.3,1.2,0)),'tail3':('tail2',(-.7,.7,0)),'spine':('hips',(0,2.3,0)),'chest':('spine',(.05,2.8,0)),'neck':('chest',(.15,3.5,0)),'head':('neck',(.25,3.75,0)),'halo':('chest',(-.45,3.7,0))}
SH=(.05,3.35,.72); EL=(-.1,2.6,1.12); WR=(.75,2.35,1.05)
for s,n in((1,'R'),(-1,'L')):
    m=lambda p:(p[0],p[1],p[2]*s); B['armU'+n]=('chest',m(SH)); B['armL'+n]=('armU'+n,m(EL)); B['hand'+n]=('armL'+n,m(WR))
WH=[(.95,2.3,1.05),(1.6,2.05,1.1),(2.3,1.75,1.0),(3.1,1.6,1.1),(4.0,1.75,1.05)]
B['wh1']=('handR',WH[1]); B['wh2']=('wh1',WH[2]); B['wh3']=('wh2',WH[3])
TL=[(0,2.15,0),(-.05,1.75,0),(-.3,1.2,0),(-.7,.7,0),(-1.25,.38,0),(-1.9,.3,0)]
tw=chain([(0,2.2,0),(-.05,1.75,0),(-.3,1.2,0),(-.7,.7,0),(-1.9,.3,0)],['hips','tail1','tail2','tail3'])
bw=chain([(0,1.9,0),(0,2.3,0),(.05,2.8,0),(.15,3.5,0),(.25,3.8,0)],['hips','spine','chest','neck'])
def lmats():
    kit.GLP=('gl',)
    material('bw','#b9ae94',0,.3,wear='#fff6e0',wearAmt=.35,grime=.75,bump=.35,seed=1,dust='#2a1c0c'); material('ma','#d8d2c6',0,.16,wear='#ffffff',wearAmt=.15,grime=.45,bump=.15,seed=2,dust='#2c2010')
    material('go','#a8741e',.95,.24,wear='#ffe098',wearAmt=.6,grime=.6,bump=.3,seed=3); material('dk','#0c0e18',.6,.36,wear='#5a6488',wearAmt=.4,grime=.35,bump=.3,seed=4)
    material('cl','#1a1c30',0,.85,wear='#56608a',wearAmt=.4,grime=.5,bump=.9,seed=5); material('cw','#8a8270',0,.85,wear='#d8d0b8',wearAmt=.35,grime=.85,bump=.9,seed=6,dust='#1c1208'); material('cb','#040408',0,.6,wearAmt=0,grime=0,seed=7)
    material('li','#5a3a08',0,.25,wearAmt=0,grime=.2,bump=.6,organic=1,seed=8,cell=3.4,vein='#120a02',dust='#1a1004',emis=.15); material('gl','#4a3408',0,.3,wearAmt=0,grime=0,emis=1)
def zack(a,b_,r,bone,n=5,j=.16,mat='gl',w=None,seed=0):
    """erstarrter Blitz"""
    a,b_=V3(a),V3(b_); L_=np.linalg.norm(b_-a); P=[tuple(a+(b_-a)*i/n+(V3((math.sin(i*7.1+seed),math.sin(i*4.3+1+seed*2),math.cos(i*5.7+seed)))*j*L_/n*1.6 if 0<i<n else 0)) for i in range(n+1)]
    for p,q in zip(P,P[1:]): tube([p,tuple((V3(p)+V3(q))/2),q],r,mat,bone,seg=5,sub=1,r2=r*.8)
def unterleib(k=1.,mat='cl',n=9,len_=1.):
    """Lichtkern mit Wirbeln, darum zerrissene Bahnen, die sich nach hinten drehen"""
    with W_(tw):
        loft(TL,[.3*k,.34*k,.26*k,.17*k,.09*k,.02],'li','tail1',seg=12,sub=5)
        for i in range(10): t=.25+.45*i; p=cr([V3(q) for q in TL],t); d=cr([V3(q) for q in TL],t+.05)-p; d/=np.linalg.norm(d); r=(.36-.033*i)*k; torus(r,r*.2,tuple(p),'bw','tail1',rot=(0,0,math.degrees(math.atan2(d[1],d[0]))-90),seg=14,ring=5); u_=V3((-d[1],d[0],0)); u_=u_ if u_[0]<0 else -u_; spike(tuple(p+u_*r*.9),tuple(u_+d*.4),r*.3,r*1.2,'bw','tail1',seg=5)
        for i in range(n):
            a=2*math.pi*i/n+.2; c,q=math.cos(a),math.sin(a); L_=(.75+.35*((i*5)%4)/3)*len_; A=[];C_=[]
            for t in range(7):
                f=t/6; tt=.1+f*3.6*L_; p=cr([V3(x) for x in TL],min(4.9,tt)); aa=a+f*1.1; R1=(.5+.32*math.sin(f*2.6))*k*(1-.35*f); w_=.62*(1-.75*f); A.append((p[0]+R1*math.cos(aa-w_*.5)*.85,p[1]+.05,p[2]+R1*math.sin(aa-w_*.5))); C_.append((p[0]+R1*math.cos(aa+w_*.5)*.85,p[1]+.05+.06*math.sin(t*3),p[2]+R1*math.sin(aa+w_*.5)))
            fin(A,C_,.03,mat if i%3 else 'cw','tail1',nu=14,nv=3,edge=.5,tipth=1)
        for i in range(4): a=i*1.57+.6; zack((.45*k*math.cos(a),1.9,.45*k*math.sin(a)),(-.75+.2*math.cos(a),.42,.42*math.sin(a)),.022,'tail1',n=7,j=.5,seed=i)
def leib(k=1.,m='bw'):
    with W_(bw): loft([(0,2.0,0),(-.05,2.35,0),(0,2.7,0),(.05,3.1,0),(.1,3.45,0),(.18,3.75,0)],[(.24*k,.3*k),(.2*k,.24*k),(.3*k,.4*k),(.36*k,.52*k),(.26*k,.42*k),(.12*k,.13*k)],'li','chest',seg=16)
    for s in S2:
        for i in range(4): y=2.62+.2*i; r=(.42+.05*math.sin(i*1.1))*k; tube([(-.28*k,y+.08,.1*s),(-.12*k,y+.06,(r+.08)*s),(.24*k,y-.02,(r-.02)*s),(.42*k,y-.1,.12*s)],.05*k,m,'chest',seg=7,sub=4,r2=.035)
    fin([(.36*k,3.4,-.14),(.42*k,3.4,0),(.36*k,3.4,.14)],[(.44*k,2.5,-.03),(.47*k,2.45,0),(.44*k,2.5,.03)],.07,'go','chest',nu=6,nv=6); torus(.42*k,.07,(0,2.12,0),'go','hips',seg=22,ring=7,sc=(.85,1,1)); sph(.12*k,(.4*k,2.12,0),'gl','hips',u=12,v=9)
def armteil(s,k=1.,m='bw',claw=0,gaunt=0):
    n='R' if s>0 else 'L'; S_,E1,W=[V3((p[0],p[1],p[2]*s)) for p in(SH,EL,WR)]; U,L_,H_='armU'+n,'armL'+n,'hand'+n; q=lambda a,b,t,o=(0,0,0):tuple(a+(b-a)*t+V3(o))
    sph(.15*k,tuple(S_),'li',U,u=12,v=9); loft([tuple(S_),q(S_,E1,.5),tuple(E1)],[.09*k,.07*k,.08*k],'li',U,seg=9); loft([q(S_,E1,.12),q(S_,E1,.4,(-.02,0,.03*s)),q(S_,E1,.88)],[.13*k,.17*k,.08*k],m,U,seg=10); sph(.12*k,tuple(E1),'go',L_,u=12,v=9); spike(tuple(E1),(-1,.2,.2*s),.07*k,.45*k,m,L_,seg=6)
    loft([tuple(E1),tuple(W)],[.06*k,.06*k],'li',L_,seg=8); loft([q(E1,W,.1),q(E1,W,.35,(0,-.02,.02*s)),q(E1,W,.9)],[.11*k,(.17*k,.15*k),.09*k],m,L_,seg=10); torus(.11*k,.03*k,q(E1,W,.92),'go',L_,rot=(0,0,74),seg=14,ring=5)
    sph(.12*k,tuple(W),'dk' if gaunt else m,H_,sc=(1.2,.8,1),u=10,v=8)
    for a in range(4):
        z=(-.11+.075*a)*k*(1.35 if gaunt else 1); p=W+V3((.1*k,0,z))
        if claw: l=claw*(1+.18*math.sin(a*1.4+.5)); tube([tuple(p),tuple(p+V3((.22,.06,z*.9))),tuple(p+V3((.4,.0,z*1.4)))],.045*k,m,H_,seg=7,sub=3); tube([tuple(p+V3((.36,.02,z*1.3))),tuple(p+V3((.36+l*.55,.08,z*2.0))),tuple(p+V3((.36+l,-.22,z*1.7)))],.055*k,'gl',H_,seg=6,r2=.008,sub=5)
        else: tube([tuple(p),tuple(p+V3((.16*k,.03,0))),tuple(p+V3((.2*k,-.13*k,0))),tuple(p+V3((.07*k,-.18*k,0)))],.055*k,m,H_,seg=7,sub=3)
def maske(k=1.,crack=1,crown=5,c=(.25,3.95,0),m='ma'):
    x,y,z=c; o=lambda a,b_,d=0:(x+a*k,y+b_*k,z+d*k); loft([o(-.12,-.38),o(-.05,-.15),o(-.03,.1),o(-.08,.3)],[(.1*k,.09*k),(.2*k,.19*k),(.24*k,.23*k),(.1*k,.1*k)],'li','head',seg=14)
    H=Hull([(x+a*k,[(0,y+t*k),(w*.5*k,y+t*.92*k),(w*k,y+t*.4*k),(w*.95*k,y-b*.2*k),(w*.6*k,y-b*.75*k),(0,y-b*k)]) for a,t,b,w in((.02,.34,.3,.25),(.12,.33,.36,.22),(.2,.24,.36,.14),(.24,.12,.3,.05))]); H.body(m,'head',sub=4)
    for s in S2: tube([o(.262,.06,.035*s),o(.235,.075,.1*s),o(.17,.115,.17*s)],.034*k,'gl','head',seg=7,sub=4,r2=.012); tube([o(.262,.105,.035*s),o(.24,.13,.1*s),o(.17,.17,.18*s)],.022*k,'go','head',seg=6,sub=4,r2=.01); tube([o(.215,.0,.09*s),o(.2,-.15,.085*s),o(.17,-.3,.06*s)],.014*k,'go','head',seg=5,sub=3)
    if crack: zack(o(.17,.32,.03),o(.215,-.3,-.03),.018*k,'head',n=6,j=.35)
    for i in range(crown): a=(i-(crown-1)/2)*.42; spike(o(-.05-.05*abs(a),.27-.08*abs(a),.24*math.sin(a)),(-.25,1,.9*math.sin(a)),.05*k,(.62-.18*abs(a))*k,'go','head',seg=6)
def klinge():
    unterleib(1.0,'cl'); leib(1.); maske(1.08)
    for s in S2:
        armteil(s,1.15,claw=1.15); n='R' if s>0 else 'L'
        for i in range(3): fin([(-.25+.2*i,3.6-.12*i,(.7+.08*i)*s),(.0+.2*i,3.68-.14*i,(.78+.08*i)*s)],[(-.55+.18*i,3.62-.2*i,(1.3+.05*i)*s),(-.4+.18*i,3.6-.2*i,(1.36+.05*i)*s)],.08,'bw' if i%2 else 'go','armU'+n,nu=6,nv=5,edge=.2)
        for i in range(3): c=V3((-.75-.12*i,3.95-.55*i,(.55+.32*i)*s)); d=V3((-.55,.75-.35*i,.6*s)); d/=np.linalg.norm(d); fin([tuple(c-d*.45),tuple(c+V3((.1,.05,0))),tuple(c+d*.75)],[tuple(c-d*.42),tuple(c-V3((.12,.1,0))),tuple(c+d*.73)],.09,'bw','halo',nu=8,nv=3,edge=.3); fin([tuple(c-d*.2+V3((.02,.0,.05*s))),tuple(c+d*.45+V3((.02,0,.05*s)))],[tuple(c-d*.2+V3((-.05,-.05,.05*s))),tuple(c+d*.45+V3((-.04,-.04,.05*s)))],.08,'gl','halo',nu=5,nv=2)
    fin([(-.1,3.7,-.45),(-.32,3.85,0),(-.1,3.7,.45)],[(-.7,2.2,-.55),(-.95,2.0,0),(-.7,2.2,.55)],.03,'cl','chest',nu=14,nv=8,bulge=(-.12,0,0))
def geissel():
    unterleib(.85,'cw',n=8,len_=1.1); leib(.86); maske(.95,crack=0,crown=0)
    # Kapuze und grosser Heiligenschein
    surf(lambda u,v_:((lambda a,r:(.38-.2*u-.32*u*u,3.98+r*math.sin(a)*1.15-.1*u*u,r*math.cos(a)))(-.95+v_*(math.pi+1.9),(.3+.05*math.sin(u*3))*(1-.88*max(0,(u-.45)/.55)**1.6))),8,18,.03,'cw','head',smooth=60)
    c=(-.5,4.0,0); torus(.78,.045,c,'go','halo',rot=(0,0,90),seg=40,ring=7); torus(.64,.028,c,'gl','halo',rot=(0,0,90),seg=36,ring=6)
    for i in range(16): a=2*math.pi*i/16; d=V3((0,math.cos(a),math.sin(a))); spike(tuple(V3(c)+d*.8),tuple(d),.05,.5 if i%2==0 else .24,'go' if i%2 else 'bw','halo',seg=5)
    for i in range(4): a=i*1.571+.785; tube([tuple(V3(c)+V3((0,math.cos(a),math.sin(a)))*.62),(-.35,3.75,0)],.02,'go','halo',seg=5,sub=1)
    for s in S2:
        armteil(s,.95); n='R' if s>0 else 'L'
        fin([(.15,2.75,1.3*s),(-.1,2.72,1.28*s),(-.2,2.7,1.0*s)],[(-.1,1.45,1.3*s),(-.35,1.35,1.2*s),(-.35,1.5,1.0*s)],.025,'cw','armL'+n,nu=8,nv=8,bulge=(-.08,0,.05*s)); sph(.2,(.03,3.42,.74*s),'go','armU'+n,sc=(1.15,.8,1),u=14,v=10); spike((.03,3.52,.8*s),(-.2,1,.5*s),.06,.34,'bw','armU'+n,seg=6)
    # Blitzpeitsche: Griff und drei Glieder
    cyl(.06,.06,.42,(.8,2.32,1.05),'go','handR',rot=(0,0,-104),seg=10); sph(.09,(1.02,2.28,1.05),'gl','handR',u=10,v=8)
    for (a,b_,bn) in((WH[0],WH[1],'handR'),(WH[1],WH[2],'wh1'),(WH[2],WH[3],'wh2'),(WH[3],WH[4],'wh3')): i=int(bn[-1]) if bn[-1].isdigit() else 0; zack(a,b_,.06-.011*i,bn,n=4,j=.3,seed=i); zack(a,b_,.02,bn,n=5,j=1.0,seed=i+5); torus(.09-.012*i,.022,b_ if bn!='wh3' else a,'go',bn,rot=(0,0,70),seg=10,ring=5)
    # Stab mit Lichtkugel links
    tube([(.6,1.3,-1.05),(.8,2.35,-1.05),(1.0,3.6,-1.05)],.045,'bw','handL',seg=8,sub=3); sph(.17,(1.06,3.98,-1.05),'gl','handL',u=14,v=10); [tube([(1.0,3.55,-1.05),(1.03+.24*math.cos(a),3.85,-1.05+.24*math.sin(a)),(1.08+.08*math.cos(a),4.3,-1.05+.08*math.sin(a))],.03,'go','handL',seg=6,sub=5,r2=.008) for a in(0,1.57,3.14,4.71)]
def sonne():
    unterleib(1.35,'dk',n=10,len_=.85); leib(1.4,'go'); maske(.85,crack=1,crown=3,c=(.55,3.72,0))
    # Halsberge und Brustplatten
    with W_(bw): lathe([(.5,3.15),(.72,3.3),(.62,3.62),(.42,3.78)],(.05,0,0),'bw','chest',sc=(.95,1,1.25),seg=22)
    for s in S2:
        fin([(.5,3.45,.06*s),(.45,3.45,.5*s),(.1,3.4,.82*s)],[(.66,2.6,.05*s),(.5,2.55,.45*s),(.15,2.6,.7*s)],.1,'bw','chest',nu=10,nv=6,bulge=(.1,0,.05*s)); armteil(s,1.75,'bw',gaunt=1); n='R' if s>0 else 'L'
        fin([(-.5,3.75,.78*s),(.05,4.02,.88*s),(.55,3.7,.8*s)],[(-.55,3.05,1.4*s),(.05,2.95,1.6*s),(.55,3.0,1.42*s)],.14,'bw','armU'+n,nu=14,nv=7,bulge=(0,.14,.14*s)); fin([(-.45,3.2,1.42*s),(.05,3.12,1.62*s),(.48,3.16,1.44*s)],[(-.45,2.95,1.44*s),(.05,2.85,1.64*s),(.48,2.92,1.46*s)],.1,'go','armU'+n,nu=10,nv=3); sph(.13,(.05,3.52,1.42*s),'gl','armU'+n,u=12,v=9); [spike((-.3+.3*i,3.86,1.0*s),(-.3+.15*i,1,.5*s),.07,.42,'go','armU'+n,seg=6) for i in range(3)]
        for i in range(4): torus(.055,.018,(.25,2.1-.13*i,.62*s),'go','hips',rot=(90*(i%2),0,0),seg=8,ring=4,sc=(1,1.3,1))
        lathe([(0,-.2),(.13,-.16),(.16,0),(.1,.14),(.03,.2)],(.25,1.45,.62*s),'go','hips',seg=12); sph(.1,(.25,1.45,.62*s),'gl','hips',sc=(1.2,.8,1.2),u=10,v=8)
    # Kaefig auf dem Ruecken mit einer grossen und vier kleinen Sonnen
    c=V3((-.95,3.55,0)); sph(.62,tuple(c),'li','halo',u=26,v=18); [torus(.8,.05,tuple(c),'go','halo',rot=r,seg=34,ring=6) for r in((0,0,0),(90,0,0),(90,60,0),(90,-60,0))]
    for i in range(9): d=V3((math.cos(i*2.4)*math.sqrt(1-((i+.5)/4.5-1)**2),(i+.5)/4.5-1,math.sin(i*2.4)*math.sqrt(1-((i+.5)/4.5-1)**2))); zack(tuple(c+d*.55),tuple(c+d*.98),.026,'halo',n=3,j=.6,seed=i)
    for i,(x,y,z) in enumerate([(-1.15,4.55,.5),(-1.15,4.55,-.5),(-1.35,2.75,.85),(-1.35,2.75,-.85)]): sph(.21,(x,y,z),'gl','halo',u=14,v=10); torus(.27,.03,(x,y,z),'go','halo',rot=(30+40*i,20,0),seg=18,ring=5); torus(.27,.03,(x,y,z),'go','halo',rot=(90+30*i,60,0),seg=18,ring=5); tube([(x+.1,y-.1,z*.9),tuple((V3((x,y,z))+c)/2),tuple(c+(V3((x,y,z))-c)*.7)],.035,'go','halo',seg=6,sub=2)
    for s in S2: tube([(-.35,3.1,.35*s),(-.6,3.2,.5*s),(-.95,2.95,.55*s)],.07,'dk','halo',seg=8,sub=4)
V_={'f':klinge,'p':geissel,'u':sonne}
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.02; kit.AOD=.3; lmats()
    if a[0]=='back':
        for k in'fpu':
            n0=len(parts); V_[k]()
            for o,_,_ in parts[n0:]: o['var']=k
        finish('luinf',B,size=2048,samples=6,margin=.002,lod=.125,full=.5,variants='fpu',scale=SC); sys.exit()
    V_[a[0]](); m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4)
    cam,tgt,ln={'a':((9,5.6,6.5),(.2,2.5,0),68),'k':((8,4.6,3.2),(.3,3.5,0),100),'s':((-8,6,7),(-.4,2.5,0),66)}[m]; preview(a[1],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=12,res=(560,600),mood=1)
