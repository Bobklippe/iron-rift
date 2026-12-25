"""Waechter des Brutstocks: hohe, duerre Geister-Mantis, Ruecken der Laenge nach aufgeplatzt, Fluegeldecken klaffen wie Sargdeckel.
python ktman.py v bild.png [a|k|s]   Vorschau   |   python ktman.py back"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ktwar import *
import kit,shapes
from ktinf import chain,W_,lp_,egg
SC=.62
B={'root':(None,(0,0,0)),'hips':('root',(-.4,2.75,0)),'tail1':('hips',(-1.2,2.85,0)),'tail2':('tail1',(-2.8,3.0,0)),'spine':('hips',(.0,3.0,0)),'chest':('spine',(.5,4.2,0)),'neck':('chest',(1.0,5.45,0)),'head':('neck',(1.2,5.85,0)),'jaw':('head',(1.55,5.6,0))}
SH=(.95,5.0,.32); EL=(1.75,3.85,.72); WR=(3.15,5.45,.8)
HF,HB=((.1,2.6,.32),40),((-.75,2.6,.36),132); KN,FT=(1.75,1.55),(2.8,-2.57)
for s,n in((1,'R'),(-1,'L')):
    m=lambda p:(p[0],p[1],p[2]*s)
    B['armU'+n]=('chest',m(SH)); B['armL'+n]=('armU'+n,m(EL)); B['hand'+n]=('armL'+n,m(WR)); B['wa'+n]=('hips',m((-.45,3.2,.3))); B['wb'+n]=('hips',m((-.75,3.15,.25))); B['ten'+n]=('head',m((1.35,6.25,.18))); B['tex'+n]=('ten'+n,m((2.0,7.2,.7)))
    for q,h in(('',HF),('2',HB)): B['thigh'+n+q]=('hips',m(h[0])); B['shin'+n+q]=('thigh'+n+q,lp_(h,KN,s)); B['foot'+n+q]=('shin'+n+q,lp_(h,FT,s))
def bw(x,y,z):
    if x<-.9: return('hips','tail1',min(1,(-.9-x)/.6)) if x>-2.3 else ('tail1','tail2',min(1,(-2.3-x)/1.0))
    if y>5.1: return('chest','neck',min(1,(y-5.1)/.45))
    if y>3.7: return('spine','chest',min(1,(y-3.7)/.7))
    return('hips','spine',max(0,min(1,(y-2.8)/.5)))
def legs():
    for s,n in((1,'R'),(-1,'L')):
        for q,((x,y,z),a) in(('',HF),('2',HB)):
            k0=len(parts); leg('L_',KN,FT,.15,barb=3)
            # Blattlappen wie bei der Geistermantis
            fin([(.7,.95,0),(1.15,1.75,.05),(1.6,1.75,0)],[(.6,.55,0),(1.1,.85,.03),(1.6,1.3,0)],.05,'ch','L_a',nu=9,nv=3,edge=.2); fin([(1.95,.9,0),(2.65,.55,.06),(2.5,-.5,0)],[(1.9,.6,0),(2.15,.1,.03),(2.4,-.6,0)],.045,'c2','L_s',nu=9,nv=3,edge=.2)
            a=math.radians(a); co,si=math.cos(a),math.sin(a)
            for o,_,_ in parts[k0:]:
                for v in o.data.vertices: X,Z,Y=v.co.x,-v.co.y,v.co.z; v.co=(x+X*co-Z*si,-(z+X*si+Z*co)*s,y+Y)
                if s<0: o.data.flip_normals()
                o['bone']={'L_a':'thigh','L_s':'shin','L_f':'foot'}[o['bone']]+n+q
def head():
    X,Y=1.55,5.95
    # dreieckiger Schaedel, oben breit, unten spitz, laengs gespalten
    H=Hull([E(X-.62,Y+.12,.2,.2,.3),E(X-.3,Y+.2,.42,.4,.72),E(X+.1,Y+.05,.44,.5,.66),E(X+.42,Y-.3,.3,.42,.38),E(X+.6,Y-.62,.14,.2,.2)]); H.body('ch','head',sub=4)
    sph(.3,(X+.32,Y-.45,0),'cb','head',sc=(.9,.8,.85),u=14,v=10); tube([(X+.28,Y+.32,0),(X+.56,Y-.02,.02),(X+.7,Y-.4,0)],.06,'me','head',seg=8,r2=.03,sub=5)
    for k in range(3): spike((X+.32+.13*k,Y+.3-.24*k,0),(1,.35,.4*(-1)**k),.035,.2,'th','head',seg=5)
    spike((X-.05,Y+.5,0),(-.25,1,0),.15,1.35,'ch','head',bend=(-.45,.1,0),seg=8)
    for s,n in((1,'R'),(-1,'L')):
        e=(X+.02,Y+.3,.72*s); sph(.36,e,'cb','head',sc=(1.0,1.3,.85),u=18,v=13)
        for k in range(16): # Facettenaugen: glimmende Punkte, zum Rand hin kleiner
            r=.052*math.sqrt(k); a=k*2.4; q=V3((.95-.9*r*r*3,1.25*r*2.6*math.cos(a),.62*s+r*2.2*math.sin(a))); q=q/np.linalg.norm(q); sph(.062-.0022*k,(e[0]+.35*q[0],e[1]+.45*q[1],e[2]+.31*q[2]),'gl','head',u=7,v=5)
        fin([(e[0]-.3,e[1]+.3,e[2]-.28*s),(e[0]+.08,e[1]+.52,e[2]-.02*s),(e[0]+.34,e[1]+.3,e[2]+.1*s)],[(e[0]-.35,e[1],e[2]+.1*s),(e[0]-.02,e[1]+.33,e[2]+.36*s),(e[0]+.3,e[1]+.18,e[2]+.24*s)],.08,'ch','head',nu=10,nv=4,bulge=(0,.05,.04*s))
        mandible((X+.45,Y-.6,.16),.95,'jaw',s,r=.12,open_=.75); mandible((X+.42,Y-.72,.06),.6,'jaw',s,r=.07,open_=.4)
        for k in range(2): tube([(X+.4,Y-.75,.1*s),(X+.75+.1*k,Y-1.05,.3*s),(X+.55,Y-1.45-.2*k,(.25+.2*k)*s)],.045,'me','jaw',seg=6,r2=.01,sub=4)
        with W_(chain([(1.35,6.25,.18*s),(2.0,7.2,.7*s),(3.4,7.3,1.6*s)],['ten'+n,'tex'+n])): tube([(X+.1,Y+.42,.2*s),(X+.3,Y+1.1,.45*s),(X+.95,Y+1.55,.95*s),(X+2.0,Y+1.3,1.7*s)],.05,'c2','ten'+n,seg=6,r2=.012,sub=6)
def leib():
    with W_(bw):
        # Prothorax: langer Stab mit Dornkamm und Hautlappen
        tube([(-.35,2.75,0),(.05,3.15,0),(.45,4.0,0),(.8,4.85,0),(1.05,5.5,0),(1.3,5.9,0)],.36,'me','chest',seg=16,r2=.2,sub=5); sph(.52,(-.3,2.85,0),'me','hips',sc=(1.25,.95,1.0),u=18,v=12); sph(.42,(.92,5.05,0),'me','chest',sc=(.9,1.15,1.1),u=18,v=12)
        for i in range(6):
            y=3.2+.42*i; x=.1+.19*i+.01*i*i
            for s in S2: fin([(x-.36,y+.18,.05*s),(x-.24,y+.3,.36*s),(x+.12,y+.28,.42*s)],[(x-.28,y-.3,.08*s),(x-.14,y-.22,.42*s),(x+.24,y-.12,.38*s)],.09,'c2' if i%2 else 'ch','chest',nu=9,nv=4,bulge=(-.05,0,.06*s)); spike((x-.3,y+.15,.12*s),(-1,.5,.45*s),.07,.5+.25*math.sin(i*.6),'bn','chest',bend=(-.05,.12,0),seg=6)
        for s in S2: fin([(.55,4.3,.3*s),(.9,5.0,.85*s),(1.0,5.5,.55*s)],[(.45,4.0,.25*s),(.75,4.7,.45*s),(.95,5.2,.35*s)],.06,'c2','chest',nu=10,nv=3,edge=.2)
        # Hinterleib: unten Platten, oben offen
        G=Hull([E(-.5,2.8,.32,.35,.34),E(-1.2,2.88,.42,.55,.55),E(-2.3,3.0,.44,.66,.66),E(-3.4,2.95,.4,.6,.58),E(-4.3,2.65,.26,.36,.36),E(-4.9,2.3,.08,.1,.1)]); G.body('me','hips',sub=4)
        for i in range(7): u=.5+i*.62; G.plate(u,min(5,u+.56),1.9,3.7,'ch' if i%2 else 'c2','hips',th=.1,off=.05,flare=.3,nu=4,skew=.12); frill(G,u+.05,2.0,3.3,2,'hips',.32,off=.2,r=.06)
        # aufgeplatzter Ruecken: Riss mit Fleischraendern, Wirbel, nach oben gebogene Rippen
        for i in range(9):
            t=i/8; x=-.75-3.5*t; y=3.32+.1*math.sin(math.pi*t)-.42*t*t; sph(.15-.05*t,(x,y,0),'bn','hips',u=9,v=7); spike((x,y,0),(-.5,1,0),.055,.36,'bn','hips',seg=6)
            for s in S2:
                h=1.05*math.sin(math.pi*(.18+.7*t)); tube([(x,y-.08,.12*s),(x-.05,y+.12,.55*s),(x-.12,y+.55*h+.1,.82*s),(x-.22,y+1.0*h+.15,.55*s)],.075,'bn','hips',seg=7,r2=.018,sub=5)
        for s in S2:
            tube([(-.6,3.22,.2*s),(-1.4,3.42,.5*s),(-2.5,3.55,.58*s),(-3.6,3.38,.45*s),(-4.5,2.85,.12*s)],.12,'sk','hips',seg=8,r2=.06,sub=6)
        for k in range(5): sph(.2-.02*abs(k-2),(-1.2-.6*k,3.5-.03*k*k*.6,(.14 if k%2 else -.14)),'eg','hips',u=12,v=9)
        for s in S2: [tube([(-1.0-.8*k,3.35,.3*s),(-1.3-.8*k,3.0,.75*s),(-1.2-.8*k,2.3,.85*s),(-1.4-.8*k,1.8-.2*(k%2),.8*s)],.045,'me','hips',seg=6,r2=.01,sub=5) for k in range(4)]
        for s in S2: tube([(-4.7,2.4,.1*s),(-5.3,2.5,.4*s),(-5.9,2.9,.55*s)],.07,'bn','tail2',seg=7,r2=.012,sub=4)
    for s,n in((1,'R'),(-1,'L')):
        # Fluegeldecke: hochgeklappter, zerfressener Schild
        b='wa'+n; A=[(-.4,3.3,.3*s),(-1.1,4.5,.75*s),(-2.3,5.5,1.25*s),(-3.8,5.95,1.75*s),(-5.1,5.7,2.1*s)]; C=[(-.6,3.1,.55*s),(-1.7,3.6,1.45*s),(-2.9,4.25,2.15*s),(-4.0,4.85,2.5*s),(-5.1,5.6,2.15*s)]
        fin(A,C,.1,'ch',b,nu=22,nv=6,bulge=(-.1,.2,.22*s),edge=.25,tipth=.3); fin([(p[0]-.02,p[1]-.05,p[2]-.09*s) for p in A[:4]],[(p[0]+.02,p[1]-.02,p[2]-.12*s) for p in C[:4]],.05,'me',b,nu=16,nv=5,bulge=(-.1,.14,.16*s))
        for k in range(5): t=.6+.75*k; p=cr([V3(q) for q in A],min(3.9,t)); spike(tuple(p),(-.6,1,.1*s),.065,.55-.06*k,'bn',b,bend=(-.12,.05,0),seg=6)
        for k in range(4): t=.8+.75*k; p=cr([V3(q) for q in C],t); tube([tuple(p),(p[0]-.1,p[1]-.4,p[2]+.1*s),(p[0]-.3,p[1]-.75-.15*(k%2),p[2]+.05*s)],.05,'me',b,seg=6,r2=.01,sub=4)
        # Hautfluegel: Fingerknochen mit zerrissener Haut
        b='wb'+n; R0=V3((-.75,3.15,.25*s)); T=[V3((-4.6,4.7,3.1*s)),V3((-5.3,3.7,3.0*s)),V3((-5.3,2.75,2.5*s)),V3((-4.7,2.0,1.8*s))]; Mi=[V3((-2.4,4.25,1.9*s)),V3((-2.7,3.65,1.9*s)),V3((-2.7,3.05,1.6*s)),V3((-2.5,2.65,1.1*s))]
        for q,(t,mi) in enumerate(zip(T,Mi)): tube([tuple(R0),tuple(mi),tuple(t)],.07-.008*q,'bn',b,seg=7,r2=.015,sub=6)
        for q in range(3):
            l=[.93,.78,.9][q]; f=lambda t,k:tuple(cr([R0,Mi[k],T[k]],t*2)); fin([f(.08,q),f(.35,q),f(.65*l,q),f(l,q)],[f(.08,q+1),f(.35,q+1),f(.6*l,q+1),f(l*.88,q+1)],.025,'sk',b,nu=14,nv=4,edge=.6,tipth=.5)
    head(); legs()
def fang():
    """Raubbeine: Huefte, dicker Dornenschenkel, lange Sensenklinge"""
    for s,n in((1,'R'),(-1,'L')):
        U,L_,H_='armU'+n,'armL'+n,'hand'+n; S,E1,W=[(p[0],p[1],p[2]*s) for p in(SH,EL,WR)]
        sph(.32,S,'ch',U,u=14,v=10); tube([S,(1.3,4.45,.62*s),E1],.2,'me',U,seg=10,r2=.17,sub=5); fin([(.8,5.0,.5*s),(1.25,4.6,.92*s),(1.75,4.0,.95*s)],[(1.15,5.0,.55*s),(1.6,4.6,.85*s),(1.95,4.05,.8*s)],.1,'ch',U,nu=10,nv=4,bulge=(0,0,.1*s))
        sph(.25,E1,'c2',L_,u=12,v=9); G=[(1.7,3.85,.72*s),(2.15,4.15,.78*s),(2.65,4.85,.82*s),W]; tube(G,.24,'me',L_,seg=12,r2=.16,sub=5)
        fin([(1.5,3.95,.74*s),(1.85,4.75,.8*s),(2.5,5.45,.84*s),(3.1,5.75,.82*s)],[(1.7,3.6,.76*s),(2.25,4.15,1.02*s),(2.85,4.85,1.04*s),(3.25,5.4,.95*s)],.13,'ch',L_,nu=14,nv=5,bulge=(0,0,.12*s),edge=.4)
        for i in range(6):
            p=cr([V3(q) for q in G],.35+2.3*i/5); d=.5 if i%2 else .72
            for q in(-1,1): spike((p[0]+.1,p[1]-.12,p[2]+.1*q),(1,-.75,.35*q),.06,d,'bn',L_,bend=(.02,.08,0),seg=6)
        sph(.22,W,'c2',H_,u=12,v=9)
        A=[(3.05,5.75,.8*s),(4.0,5.95,.78*s),(4.95,5.3,.7*s),(5.45,4.05,.58*s),(5.3,2.5,.42*s)]; Q=[(3.2,5.2,.8*s),(3.95,5.35,.77*s),(4.55,4.85,.69*s),(5.0,3.95,.57*s),(5.26,2.55,.42*s)]
        fin(A,Q,.2,'bn',H_,nu=24,nv=5,edge=.05,tipth=.2); fin([(p[0],p[1]+.06,p[2]) for p in A[:4]],[((p[0]*2+q[0])/3,(p[1]*2+q[1])/3,p[2]) for p,q in zip(A[:4],Q)],.28,'ch',H_,nu=16,nv=4,edge=.4,tipth=.35)
        Bc=[V3(p) for p in Q]
        for i in range(8): t=.35+3.0*i/7; p=cr(Bc,t); d=cr(Bc,t+.05)-p; d/=np.linalg.norm(d); spike(tuple(p),(d[1]+d[0]*.5,-d[0]+d[1]*.5,0),.05,.34-.02*i,'bn',H_,seg=5)
def alles(): leib(); fang()
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.022; kit.AOD=.35; wmats(); material('eg','#8a9a22',0,.16,wearAmt=0,grime=.55,bump=.8,organic=1,seed=11,cell=3.2,vein='#3c1408',dust='#2a1204',emis=.3)
    alles()
    if a[0]=='back': finish('ktman',B,size=2048,samples=6,margin=.002,lod=.16,full=.6,scale=SC); sys.exit()
    m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4); cam,tgt,ln={'a':((16,6.5,10),(.0,3.7,0),44),'k':((9,6.4,3.2),(1.6,5.6,0),55),'s':((-13,9,11),(-1.0,3.8,0),44)}[m]; preview(a[1],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=10,res=(620,600),mood=1)
