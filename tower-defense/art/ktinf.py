"""Schwarmkrieger der Kh'tar (Fleischparasit): drei Koerper auf einem Skelett, eine gemeinsame Textur.
python ktinf.py v|p|b bild.png [a|k|s]   Vorschau   |   python ktinf.py back
v Beisser: Bauchmaul vom Hals bis zum Unterleib · p Peitscher: Neunaugenmaul, linker Arm ist ein Tentakelstrang · b Bruttraeger: Buckel voller Eiersaecke"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ktwar import *
import kit,shapes
SC=.46
B={'root':(None,(0,0,0)),'hips':('root',(-.3,1.95,0)),'tail1':('hips',(-1.0,2.05,0)),'tail2':('tail1',(-2.4,1.9,0)),'spine':('hips',(.0,2.35,0)),'chest':('spine',(.35,3.0,0)),'neck':('chest',(.8,3.85,0)),'head':('neck',(1.05,4.15,0)),
 'jaw':('head',(1.35,3.95,0)),'ton1':('chest',(.75,2.55,0)),'ton2':('ton1',(1.9,2.4,0))}
SH=(.45,3.35,.62); EL=(.75,4.3,1.75); WR=(2.1,4.95,1.85); W1,W2,W3,W4=(3.2,4.6,1.95),(4.15,3.75,1.7),(4.95,3.15,1.3),(5.75,3.35,.95)
HF,HB=((.1,1.78,.45),42),((-.75,1.78,.6),125); KN,FT=(1.35,1.0),(2.35,-1.75)
def lp_(h,q,s):
    (x,y,z),a=h; a=math.radians(a); return (round(x+q[0]*math.cos(a),4),round(y+q[1],4),round((z+q[0]*math.sin(a))*s,4))
for s,n in((1,'R'),(-1,'L')):
    m=lambda p:(p[0],p[1],p[2]*s)
    B['armU'+n]=('chest',m(SH)); B['armL'+n]=('armU'+n,m(EL)); B['hand'+n]=('armL'+n,m(WR)); B['maw'+n]=('chest',(.35,2.9,.3*s)); B['ten'+n]=('head',(1.0,4.45,.15*s)); B['tex'+n]=('ten'+n,(1.6,5.3,.55*s))
    for q,h in(('',HF),('2',HB)): B['thigh'+n+q]=('hips',m(h[0])); B['shin'+n+q]=('thigh'+n+q,lp_(h,KN,s)); B['foot'+n+q]=('shin'+n+q,lp_(h,FT,s))
B['wh1']=('handL',(W1[0],W1[1],-W1[2])); B['wh2']=('wh1',(W2[0],W2[1],-W2[2])); B['wh3']=('wh2',(W3[0],W3[1],-W3[2]))
def chain(P,bs,k=.28):
    """Gewichte entlang einer Kette: P Gelenke (n+1 Punkte), bs n Knochen, an den Gelenken weich"""
    P=[V3(p) for p in P]
    def w(x,y,z):
        q=V3((x,y,z)); b=(1e9,0,0)
        for i in range(len(bs)):
            d=P[i+1]-P[i]; t=float(np.dot(q-P[i],d)/np.dot(d,d)); c=min(1,max(0,t)); e=np.linalg.norm(q-P[i]-d*c)
            if e<b[0]: b=(e,i,c)
        _,i,t=b
        if t<k and i>0: return(bs[i-1],bs[i],.5+.5*t/k)
        if t>1-k and i<len(bs)-1: return(bs[i],bs[i+1],.5*(t-1+k)/k)
        return(bs[i],bs[i],0)
    return w
def bw(x,y,z):
    if x<-.55: return('hips','tail1',min(1,(-.55-x)/.6)) if x>-1.8 else ('tail1','tail2',min(1,(-1.8-x)/.8))
    if y>3.55: return('chest','neck',min(1,(y-3.55)/.4))
    if y>2.55: return('spine','chest',min(1,(y-2.55)/.5))
    return('hips','spine',max(0,min(1,(y-1.95)/.5)))
class W_:
    """alle Teile im Block bekommen diese Gewichte"""
    def __init__(s,w): s.w=w
    def __enter__(s): s.n=len(parts)
    def __exit__(s,*a):
        for i in range(s.n,len(parts)): o,sm,_=parts[i]; parts[i]=(o,sm,s.w)
def sarm(s,mu,ch,bl,k=1.,thin=1.):
    n='R' if s>0 else 'L'; U,L_,H_='armU'+n,'armL'+n,'hand'+n; S,E1,W=[(p[0],p[1],p[2]*s) for p in(SH,EL,WR)]; r=.27*thin
    sph(r*1.55,S,ch,U,u=14,v=10); tube([S,(.65,3.95,1.25*s),E1],r,mu,U,seg=10,r2=r*.75,sub=5); fin([(.35,3.6,.95*s),(.5,4.25,1.8*s),(.95,4.75,1.9*s)],[(.95,3.35,1.0*s),(1.05,3.9,1.7*s),(1.25,4.35,1.75*s)],.16,ch,U,nu=10,nv=4,bulge=(0,0,.12*s))
    sph(r*1.05,E1,ch,L_,u=12,v=9); tube([E1,(1.5,4.95,1.75*s),W],r*.85,mu,L_,seg=10,r2=r*.6,sub=4); fin([(1.0,4.6,1.75*s),(1.55,5.3,1.8*s),(2.25,5.2,1.5*s)],[(1.1,4.3,1.8*s),(1.6,4.75,1.6*s),(2.15,4.75,1.5*s)],.2,ch,L_,nu=10,nv=4)
    for i in range(3): spike((1.2+.33*i,4.6+.08*i,1.5*s),(.25,-1,0),.07*thin,.42,bl,L_,seg=6)
    sph(r*.95,W,ch,H_,u=12,v=9); T=(1.9+1.35*k,4.95-2.6*k,1.1*s); X=lambda a,b,c:(2.1+(a-2.1)*k,4.95+(b-4.95)*k,c*s)
    A=[X(2.15,5.2,1.86),X(2.95,5.1,1.8),X(3.55,4.35,1.62),X(3.62,3.3,1.4),T]; Q=[X(2.25,4.8,1.85),X(2.8,4.68,1.79),X(3.2,4.1,1.61),X(3.38,3.25,1.39),(T[0]-.02,T[1]+.03,T[2])]
    fin(A,Q,.3*thin,bl,H_,nu=20,nv=5,edge=.05,tipth=.2); fin([(p[0]+.03,p[1]+.05,p[2]) for p in A[:4]],[((p[0]*2+q[0])/3,(p[1]*2+q[1])/3,p[2]) for p,q in zip(A[:4],Q)],.38*thin,ch,H_,nu=14,nv=4,edge=.4,tipth=.35)
    Bc=[V3(p) for p in Q]
    for i in range(6): t=.4+2.8*i/5; p=cr(Bc,t); d=cr(Bc,t+.05)-p; d/=np.linalg.norm(d); spike(tuple(p+np.array([d[1]*-.04,d[0]*.04,0])),(d[1]+d[0]*.5,-d[0]+d[1]*.5,0),.05*thin,.24-.014*i,bl,H_,seg=5)
def legs4(r,mu=None):
    """Beine einmal in der Ebene bauen und viermal an ihren Platz drehen"""
    for s,n in((1,'R'),(-1,'L')):
        for q,((x,y,z),a) in(('',HF),('2',HB)):
            k0=len(parts); leg('L_',KN,FT,r,barb=2); a=math.radians(a); co,si=math.cos(a),math.sin(a)
            for o,_,_ in parts[k0:]:
                for v in o.data.vertices: X,Z,Y=v.co.x,-v.co.y,v.co.z; v.co=(x+X*co-Z*si,-(z+X*si+Z*co)*s,y+Y)
                if s<0: o.data.flip_normals()
                o['bone']={'L_a':'thigh','L_s':'shin','L_f':'foot'}[o['bone']]+n+q
                if mu:
                    for i,mm in enumerate(o.data.materials):
                        if mm.name=='fl': o.data.materials[i]=MATS[mu][0]
def eggs(G,L,s,b='tail1',w=bw):
    for k,(u,v,r) in enumerate(L):
        p=G.S(u,v,s)+G.N(u,v,s)*r*.35; egg(tuple(p),r,s,w,k)
def egg(p,r,s,w,k=0):
    """Eiersack: Leuchtblase in Hautspangen, darin zusammengerollte Larve"""
    p=V3(p)
    with W_(w):
        sph(r,tuple(p),'eg','tail1',u=14,v=10); torus(r*.99,.05,tuple(p),'sk','tail1',rot=(90,0,25*k),seg=16,ring=5); torus(r*.99,.045,tuple(p),'sk','tail1',rot=(25*k,90,0),seg=16,ring=5)
        tube([tuple(p+np.array([-r*.5,r*.25,r*.78*s])),tuple(p+np.array([-.1*r,r*.6,r*.84*s])),tuple(p+np.array([r*.5,r*.1,r*.88*s])),tuple(p+np.array([.1*r,-r*.45,r*.92*s])),tuple(p+np.array([-.25*r,-r*.1,r*1.0*s]))],r*.14,'me','tail1',seg=6,r2=r*.05,sub=3)
def bodyhull(k,P,R,mat='me'):
    G=Hull([E(x,y,r*k,r*.92*k,r*k) for (x,y),r in zip(P,R)])
    with W_(bw): G.body(mat,'hips',sub=3)
    return G
AP=[(-.2,1.95),(-.9,2.05),(-1.8,2.1),(-2.7,1.85),(-3.4,1.45),(-3.75,1.1)]; AR=[.4,.72,.88,.76,.45,.14]
def torso(m,w,k=1.):
    with W_(bw): tube([(-.35,1.9,0),(-.1,2.45,0),(.25,3.0,0),(.55,3.5,0),(.8,3.95,0)],.62*w,m,'chest',seg=16,r2=.34*w,sub=4); sph(.74*w,(.3,3.2,0),m,'chest',sc=(.85,1.05,1.0),u=20,v=14)
def frays(n=4,z=.45):
    """Hautfetzen unter dem Bauch"""
    with W_(bw):
        for s in S2:
            for k in range(n): x=-.3-.75*k; tube([(x,1.5,z*s),(x+.1,.95,(z+.45)*s),(x-.25,.6,(z+.65)*s),(x,.4,(z+.8)*s)],.075,'me','hips',seg=6,r2=.015,sub=3)
def beisser():
    torso('me',1.12); G=bodyhull(1.0,AP,AR)
    M=lambda t:(.42+.92*math.sin(math.pi*(.16+.68*t)),1.75+2.15*t); wd=lambda t:.74*math.sin(math.pi*t)**.7
    for s,n in((1,'R'),(-1,'L')):
        b='maw'+n; L=[(M(t)[0]+.05,M(t)[1],wd(t)*s) for t in np.linspace(0,1,9)]; tube([(x-.02,y,z+.05*s) for x,y,z in L],.2,'sk',b,seg=9,sub=3)
        fin([(x-.05,y,z+.1*s) for x,y,z in L[1:8:2]],[(x-.4,y,z+.42*s) for x,y,z in L[1:8:2]],.16,'ch',b,nu=12,nv=4,bulge=(.12,0,.1*s))
        for i,t in enumerate(np.linspace(.08,.92,10)): x,y=M(t); spike((x+.08,y,(wd(t)+.04)*s),(.6,(-.15 if i%2 else .15),-1*s),.065,.68+.3*(i%2),'th',b,bend=(.06,0,0),seg=6)
        for i,t in enumerate(np.linspace(.2,.8,5)): x,y=M(t); spike((x-.12,y,(wd(t)-.02)*s),(.3,0,-1*s),.045,.34,'th',b,seg=5)
        for k in range(3): spike((.15-.15*k,3.75-.55*k,.72*s),(-.5,.7,.8*s),.1,.62-.1*k,'bn','chest',bend=(-.1,.2,0),seg=6)
    with W_(bw): sph(.7,(.72,2.85,0),'cb','chest',sc=(.75,1.45,.85),u=16,v=12); sph(.2,(1.2,2.85,0),'gl','chest',sc=(.6,1.7,.8),u=10,v=8)
    with W_(chain([(.6,2.6,0),(1.9,2.4,0),(3.5,2.5,.1)],['ton1','ton2'])): tube([(.7,2.55,0),(1.5,2.3,.12),(2.2,2.65,-.15),(2.8,2.35,.1),(3.4,2.6,.2)],.18,'me','ton1',seg=9,r2=.04,sub=5); [spike((1.2+.42*i,2.42+.1*(i%2),0),(.5,1 if i%2 else -1,0),.04,.2,'th','ton1',seg=5) for i in range(5)]
    sph(.55,(1.05,4.2,0),'me','head',sc=(1.05,.9,1.0),u=18,v=13)
    for s,n in((1,'R'),(-1,'L')):
        fin([(.5,4.5,.15*s),(1.1,5.0,.35*s),(1.85,4.55,.5*s)],[(.55,4.0,.65*s),(1.15,4.2,.92*s),(1.8,4.0,.72*s)],.14,'ch','head',nu=11,nv=5,bulge=(0,.1,.14*s)); mandible((1.4,3.95,.3),1.1,'jaw',s,r=.14,open_=.7); spike((.7,4.75,.3*s),(-1,.8,.3*s),.13,.95,'bn','head',bend=(-.1,.3,0),seg=7)
        with W_(chain([(1.0,4.45,.15*s),(1.6,5.3,.55*s),(2.8,5.0,1.2*s)],['ten'+n,'tex'+n])):
            for i,(a,r,l) in enumerate([(.2,.11,1.6),(.6,.09,1.9)]): tube([(1.1,4.5,.15*s),(1.2+.3*i,5.1+.2*i,(.2+a*.6)*s),(1.7+.35*i,5.35-.1*i,(.35+a)*s),(1.9+.45*i,4.7+.25*i,(.4+a*1.4)*s),(2.4+.4*i,4.6+.5*i,(.3+a*1.5)*s)],r,'me','ten'+n,seg=7,r2=.02,sub=5)
    for i in range(11): a=i*2.4; q=.075*math.sqrt(i)*1.3; sph(.125-.005*i,(1.55-.35*q,4.32+q*math.cos(a)*1.1,q*math.sin(a)*1.1),'gl' if i%3 else 'th','head',u=9,v=7)
    with W_(bw):
        for i in range(4): G.plate(.5+i*1.05,min(5,1.2+i*1.05),0,2.0-.1*i,'ch' if i%2 else 'c2','hips',th=.13,off=.08,flare=.4,nu=5,skew=.3); frill(G,.6+i*1.05,.5,1.9,2,'hips',.5,off=.3,r=.1)
    for s in S2: eggs(G,[(1.2,3.0,.36),(2.4,2.9,.32)],s); sarm(s,'me','ch','bn')
    frays(); legs4(.27,'me')
def peitscher():
    torso('sk',.82); G=bodyhull(.78,[(-.2,1.95),(-.9,2.05),(-1.8,2.2),(-2.9,2.3),(-4.0,2.6),(-4.6,3.3)],[.42,.68,.72,.6,.42,.12],'sk')
    with W_(bw):
        for i in range(9): t=i/8; p=(-.5+1.2*t,2.25+1.75*t,0); sph(.13,p,'bn','chest',u=8,v=6); spike(p,(-1,.7,0),.075,.55+.3*math.sin(3*t),'bn','chest',seg=6)
        for i in range(6): G.plate(.3+i*.8,min(5,.9+i*.8),0,1.7,'c2' if i%2 else 'ch','hips',th=.1,off=.04,flare=.35,nu=4); frill(G,.4+i*.8,.3,1.5,2,'hips',.55,off=.2,r=.08)
        for i in range(5):
            for s in S2: w=.62; y=2.35+.28*i; x=-.02+.16*i; tube([(x-.35,y+.1,.12*s),(x-.05,y+.12,w*.95*s),(x+.4,y-.04,w*.8*s),(x+.62,y-.16,.12*s)],.075,'bn','chest',seg=6,r2=.045,sub=4)
        sac((.42,2.95,0),.36,'chest',sc=(.8,1.25,.8),rib=2)
        spike((-4.6,3.25,0),(-.1,1,0),.2,1.1,'bn','tail2',bend=(.5,.1,0)); [tube([(-4.4,3.0,.1*s),(-4.7,3.4,.4*s),(-4.4,4.0,.45*s)],.09,'bn','tail2',seg=6,r2=.015,sub=4) for s in S2]
    # Kopf: langer Schlauchhals mit rundem Neunaugenmaul, augenlos
    with W_(chain([(.8,3.85,0),(1.05,4.15,0),(2.6,4.5,0)],['neck','head'])): tube([(.7,3.7,0),(1.0,4.25,0),(1.6,4.6,0),(2.15,4.5,0),(2.5,4.3,0)],.38,'sk','head',seg=16,r2=.56,sub=5); [torus(.44+.03*i,.075,(1.15+.3*i,4.4+.09*i-.045*i*i,0),'me','head',rot=(0,0,-60-12*i),seg=18,ring=5) for i in range(4)]
    C0=V3((2.62,4.24,0)); ax=V3((.88,-.47,0)); u_=V3((.47,.88,0)); z_=V3((0,0,1)); torus(.55,.17,tuple(C0),'me','head',rot=(0,0,-118),seg=22,ring=8); cyl(.52,.3,.5,tuple(C0-ax*.25),'cb','head',rot=(0,0,-118),seg=16)
    for R_,N_,l,r in((.5,14,.42,.06),(.34,10,.34,.05),(.2,7,.26,.04)):
        for i in range(N_): a=2*math.pi*i/N_; d=u_*math.cos(a)+z_*math.sin(a); p=C0+d*R_-ax*(.55-R_)*.5; spike(tuple(p),tuple(ax*.8-d*.9),r,l,'th','head',seg=5)
    sph(.13,tuple(C0-ax*.3),'gl','head',u=10,v=8)
    for s,n in((1,'R'),(-1,'L')):
        for k in range(3): sph(.075,(1.35+.32*k,4.62-.02*k,.4*s),'gl','head',sc=(1.4,.8,.6),u=8,v=6)
        fin([(.75,4.4,.15*s),(1.3,4.95,.2*s),(2.1,5.0,.25*s)],[(.85,4.05,.5*s),(1.4,4.45,.62*s),(2.2,4.55,.66*s)],.11,'ch','head',nu=10,nv=4,bulge=(0,.08,.06*s))
        with W_(chain([(1.0,4.45,.15*s),(1.6,5.3,.55*s),(2.8,5.0,1.2*s)],['ten'+n,'tex'+n])): tube([(1.1,4.7,.2*s),(.7,5.3,.5*s),(-.1,5.5,.8*s),(-.9,5.1,1.0*s)],.09,'me','ten'+n,seg=7,r2=.02,sub=5)
        mandible((2.45,3.95,.3),.7,'jaw',s,r=.1,open_=.7)
    sarm(1,'sk','ch','bn',1.12,.85)
    # Peitschenarm: verdrillter Strang mit Knochenhaken
    J=[(SH[0],SH[1],-SH[2]),(EL[0],EL[1],-EL[2]),(WR[0],WR[1],-WR[2])]+[(p[0],p[1],-p[2]) for p in(W1,W2,W3,W4)]; Jc=[V3(p) for p in J]; bs=['armUL','armLL','handL','wh1','wh2','wh3']
    with W_(chain(J,bs)):
        sph(.5,J[0],'me','armUL',u=14,v=10)
        for q in range(3):
            P=[]
            for i in range(25): t=i/24*6; p=cr(Jc,t); a=q*2.094+t*2.1; f=.21*(1-t/6.6); P.append((p[0],p[1]+f*math.sin(a),p[2]+f*math.cos(a)))
            tube(P,.23,['me','sk','me'][q],'armUL',seg=8,r2=.05,sub=1)
        for i in range(13): t=1.0+i*.37; p=cr(Jc,t); a=i*2.2; spike((p[0],p[1],p[2]),(.5,math.sin(a),math.cos(a)),.085*(1-t/9),.62-.06*t,'bn','armUL',bend=(.15,0,0),seg=6)
        p=cr(Jc,6); spike(tuple(p-V3((.1,0,0))),(.8,.5,.2),.15,.95,'bn','wh3',bend=(-.1,.35,0)); spike(tuple(p-V3((.2,0,0))),(.8,-.6,.2),.12,.7,'bn','wh3'); sph(.2,tuple(p-V3((.25,0,0))),'gl','wh3',u=10,v=8)
    for s in(-1,): fin([(.1,3.9,.4*s),(.3,4.35,.9*s),(.75,4.3,1.35*s)],[(.75,3.4,.7*s),(.95,3.7,1.15*s),(1.1,4.0,1.45*s)],.15,'ch','armUL',nu=10,nv=4,bulge=(0,.1,.1*s))
    frays(3,.35); legs4(.21,'sk')
def brut():
    torso('me',1.25); G=bodyhull(1.34,AP,AR)
    with W_(bw):
        for i in range(5): G.plate(.3+i*.9,min(5,1.0+i*.9),1.7,3.4,'ch' if i%2 else 'c2','hips',th=.14,off=.05,flare=.3,nu=4,skew=.15); frill(G,.4+i*.9,1.9,3.2,2,'hips',.5,off=.28,r=.12)
        for s in S2: fin([(-.4,3.5,.5*s),(.3,4.1,.9*s),(.9,4.1,.8*s)],[(-.2,2.6,1.0*s),(.45,3.2,1.2*s),(1.05,3.5,.95*s)],.2,'ch','chest',nu=11,nv=5,bulge=(0,.05,.2*s)); [spike((-.1+.4*k,3.95+.1*k,.85*s),(-.3,1,.7*s),.12,.6,'bn','chest',seg=6) for k in range(3)]
    # Buckel: Traube aus Eiern, grosse aussen, dazwischen Haut
    for k,(x,y,z,r) in enumerate([(-.8,4.0,0,.85),(-1.75,3.75,.62,.76),(-1.8,3.8,-.66,.72),(-2.8,3.3,.1,.74),(-.45,4.75,.55,.5),(-.5,4.8,-.5,.54),(-1.4,4.75,.05,.64),(-3.6,2.6,.42,.5),(-3.55,2.65,-.45,.46),(-2.3,4.25,.1,.5)]): egg((x,y,z),r,1 if z>=0 else -1,bw,k)
    for s in S2:
        eggs(G,[(1.1,3.7,.42),(2.1,3.9,.46),(3.1,3.7,.36)],s)
        with W_(bw):
            for k in range(3): tube([(-.1-.9*k,3.0-.1*k,.75*s),(-.5-.9*k,3.9-.2*k,.8*s),(-.9-.9*k,4.35-.35*k,.35*s)],.09,'me','hips',seg=6,r2=.05,sub=4)
    # Kopf: breiter Ameisenschaedel, tief zwischen den Schultern, riesige Zangen
    sph(.62,(1.35,3.95,0),'ch','head',sc=(1.05,.72,1.15),u=20,v=14); fin([(.8,4.35,-.6),(1.2,4.6,0),(.8,4.35,.6)],[(1.9,3.95,-.4),(2.15,3.85,0),(1.9,3.95,.4)],.15,'c2','head',nu=12,nv=5,bulge=(0,.12,0)); sph(.26,(1.85,3.62,0),'cb','head',sc=(.8,.6,1.1),u=10,v=8)
    for s,n in((1,'R'),(-1,'L')):
        mandible((1.75,3.65,.3),1.5,'jaw',s,r=.24,open_=.62); mandible((1.8,3.5,.12),.7,'jaw',s,r=.1,open_=.4)
        for k in range(4): sph(.11-.015*k,(1.75-.18*k,4.08+.03*k,(.5+.05*k)*s),'gl','head',u=8,v=6)
        with W_(chain([(1.0,4.45,.15*s),(1.6,5.3,.55*s),(2.8,5.0,1.2*s)],['ten'+n,'tex'+n])): tube([(1.35,4.35,.3*s),(1.75,4.95,.6*s),(2.4,4.8,.95*s),(3.0,4.2,1.1*s)],.075,'c2','ten'+n,seg=6,r2=.02,sub=5)
        sarm(s,'me','ch','bn',.7,1.45)
    frays(4,.75); legs4(.33,'me')
V_={'v':beisser,'p':peitscher,'b':brut}
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.03; kit.AOD=.35; wmats(); material('eg','#8a9a22',0,.16,wearAmt=0,grime=.55,bump=.8,organic=1,seed=11,cell=3.2,vein='#3c1408',dust='#2a1204',emis=.3)
    if a[0]=='back':
        for k in'vpb':
            n0=len(parts); V_[k]()
            for o,_,_ in parts[n0:]: o['var']=k
        finish('ktinf',B,size=2048,samples=6,margin=.002,lod=.125,full=.5,variants='vpb',scale=SC); sys.exit()
    V_[a[0]](); m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4); inst={b:[I] for b in B}
    cam,tgt,ln={'a':((13.4,5.2,7.0),(.3,2.7,0),50),'k':((10,5,3.5),(1.4,3.7,0),62),'s':((-9,8,11),(.2,2.6,0),48)}[m]; preview(a[1],inst,cam=cam,tgt=tgt,lens=ln,spp=12,res=(640,560),mood=1)
