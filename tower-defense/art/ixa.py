"""Koenigin Ixa: bleiche Braut des Schwarms. Ein Leib 'b', drei Waffensaetze: s Sensenklauen, d Dornenwerfer, m Saeureschlund (lange Haende, Kehlsack).
python ixa.py s|d|m bild.png [a|k|s]   Vorschau   |   python ixa.py back"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from ktwar import *
import kit,shapes
from ktinf import chain,W_,lp_,egg
SC=.66
B={'root':(None,(0,0,0)),'hips':('root',(-.35,3.0,0)),'tail1':('hips',(-.9,3.0,0)),'tail2':('tail1',(-2.1,2.75,0)),'tail3':('tail2',(-3.2,2.2,0)),'spine':('hips',(-.2,3.45,0)),'chest':('spine',(.0,4.3,0)),'neck':('chest',(.25,5.25,0)),'head':('neck',(.55,5.85,0)),'jaw':('head',(.6,5.62,0))}
SH=(.05,4.95,.5); EL=(.35,6.0,1.35); WR=(1.65,6.5,1.4)
HF,HB=((.0,2.85,.3),36),((-.65,2.85,.38),128); KN,FT=(1.55,1.75),(2.35,-2.85)
for s,n in((1,'R'),(-1,'L')):
    m=lambda p:(p[0],p[1],p[2]*s)
    B['armU'+n]=('chest',m(SH)); B['armL'+n]=('armU'+n,m(EL)); B['hand'+n]=('armL'+n,m(WR)); B['fin'+n]=('hand'+n,m((2.5,6.45,1.4)))
    B['sma'+n]=('chest',m((.1,4.55,.42))); B['smb'+n]=('sma'+n,m((.55,3.95,.62)))
    B['ve'+n]=('chest',m((-.3,5.1,.35))); B['vf'+n]=('ve'+n,m((-.75,3.6,.7))); B['vg'+n]=('vf'+n,m((-1.2,2.1,.95)))
    for q,h in(('',HF),('2',HB)): B['thigh'+n+q]=('hips',m(h[0])); B['shin'+n+q]=('thigh'+n+q,lp_(h,KN,s)); B['foot'+n+q]=('shin'+n+q,lp_(h,FT,s))
def bw(x,y,z):
    if x<-.65 and y<4: 
        if x>-1.7: return('hips','tail1',min(1,(-.65-x)/.5))
        if x>-2.8: return('tail1','tail2',min(1,(-1.7-x)/.7))
        return('tail2','tail3',min(1,(-2.8-x)/.7))
    if y>5.0: return('chest','neck',min(1,(y-5.0)/.4))
    if y>3.95: return('spine','chest',min(1,(y-3.95)/.5))
    return('hips','spine',max(0,min(1,(y-3.1)/.5)))
def legs():
    for s,n in((1,'R'),(-1,'L')):
        for q,((x,y,z),a) in(('',HF),('2',HB)):
            k0=len(parts); leg('L_',KN,FT,.155,barb=3); a=math.radians(a); co,si=math.cos(a),math.sin(a)
            for o,_,_ in parts[k0:]:
                for v in o.data.vertices: X,Z,Y=v.co.x,-v.co.y,v.co.z; v.co=(x+X*co-Z*si,-(z+X*si+Z*co)*s,y+Y)
                if s<0: o.data.flip_normals()
                b=o['bone']; o['bone']={'L_a':'thigh','L_s':'shin','L_f':'foot'}[b]+n+q; mt=o.data.materials
                for i,mm in enumerate(mt):
                    r={'ch':'pa' if b=='L_a' else 'c2','fl':'pa','pl':'pa','bn':'th'}.get(mm.name)
                    if r: mt[i]=MATS[r][0]
def head():
    X,Y=1.0,6.15
    H=Hull([E(X-2.1,Y+.95,.14,.14,.16),E(X-1.55,Y+.72,.38,.33,.36),E(X-.7,Y+.4,.62,.5,.55),E(X+.1,Y+.15,.6,.46,.54),E(X+.5,Y+.02,.42,.38,.43),E(X+.66,Y-.06,.2,.3,.24)]); H.body('pa','head',sub=5)
    J=Hull([E(X-.35,Y-.35,.12,.2,.42),E(X+.05,Y-.5,.1,.22,.44),E(X+.42,Y-.62,.09,.2,.32),E(X+.62,Y-.64,.07,.13,.17)]); J.body('pa','jaw',sub=4)
    sph(.42,(X-.02,Y-.18,0),'cb','head',sc=(1.15,.62,.95),u=16,v=12); tube([(X-.3,Y-.42,0),(X+.1,Y-.45,.02),(X+.45,Y-.46,0),(X+.6,Y-.42,-.03)],.13,'me','jaw',seg=9,r2=.05,sub=4)
    for s in S2:
        sph(.17,(X+.5,Y+.2,.22*s),'sk','head',sc=(.6,.8,1.05),u=14,v=10); sph(.09,(X+.55,Y+.19,.22*s),'cb','head',sc=(.5,.8,1.1),u=10,v=8) # leere Augenmulden
        fin([(X+.28,Y+.46,.42*s),(X+.6,Y+.42,.2*s),(X+.64,Y+.32,.04*s)],[(X+.28,Y+.33,.45*s),(X+.62,Y+.31,.22*s),(X+.67,Y+.2,.05*s)],.07,'pa','head',nu=8,nv=3)
        up=[V3((X+.68,Y-.32,.03)),V3((X+.6,Y-.3,.25)),V3((X+.34,Y-.18,.46)),V3((X-.1,Y+.08,.58))]; lo=[V3((X+.66,Y-.55,.03)),V3((X+.58,Y-.52,.23)),V3((X+.32,Y-.38,.43)),V3((X-.1,Y-.18,.52))]
        tube([(p[0],p[1]+.04,p[2]*s) for p in up],.05,'me','head',seg=8,r2=.02,sub=6); tube([(p[0],p[1]-.05,p[2]*s) for p in lo],.05,'me','jaw',seg=8,r2=.02,sub=6)
        for i in range(10):
            t=.015+.092*i; hh=.14*(1-.5*t)
            p=cr(up,t*3); box((.05,hh*1.25,.072*(1-.3*t)),(p[0]+.02,p[1]-hh*.5,p[2]*s),'th','head',rot=(0,(-62*t)*s,0),bot=(.8,.8)); p=cr(lo,t*3); box((.05,hh*1.15,.066*(1-.3*t)),(p[0]+.01,p[1]+hh*.42,p[2]*s),'th','jaw',rot=(0,(-62*t)*s,0))
        for k in range(3): tube([(X-.1-.5*k,Y+.78+.1*k,.4*s),(X+.0-.5*k,Y+.35+.12*k,.57*s),(X-.2-.45*k,Y-.02+.1*k,.42*s)],.025,'me','head',seg=6,r2=.008,sub=5)
        # Dornenkrone
        for k in range(5): a=math.radians(28+34*k); spike((X-.35-.38*k,Y+.72+.13*k-.1*(k==0),(.36-.02*k)*s),(-.35-.1*k,1,.75*s),.085,1.25-.13*abs(k-1.4),'ch' if k%2 else 'c2','head',bend=(-.3,.12,.05*s),seg=7)
    for k in range(4): spike((X-.55-.42*k,Y+1.0+.09*k,0),(-.45,1,0),.09,1.0-.12*k,'c2','head',bend=(-.3,.1,0),seg=7)
def leib():
    with W_(bw):
        tube([(-.4,2.85,0),(-.32,3.2,0),(-.16,3.7,0),(-.02,4.3,0),(.02,4.85,0),(.2,5.3,0),(.5,5.85,0)],.36,'pa','chest',seg=16,r2=.2,sub=5); sph(.5,(.05,4.72,0),'pa','chest',sc=(.8,1.05,1.05),u=20,v=14); sph(.44,(-.35,3.0,0),'pa','hips',sc=(1.1,.95,1.05),u=18,v=12)
        for i in range(8): # eingefallene Rippen
            y=3.95+.155*i; w=.44+.13*math.sin(math.pi*(i+1)/9)
            for s in S2: tube([(-.34,y+.1,.1*s),(-.12,y+.12,w*.98*s),(.25,y-.02,w*.82*s),(.46,y-.12,.1*s)],.048,'pa','chest',seg=7,r2=.034,sub=5)
        for i in range(13): t=i/12; y=3.0+2.75*t; x=-.55+.12*math.sin(t*3)+.62*t*t; sph(.1,(x,y,0),'pa','chest',u=8,v=6); spike((x,y,0),(-1,.35,0),.055,.3+.28*math.sin(math.pi*t),'th','chest',seg=6)
        G=Hull([E(-.4,3.0,.3,.3,.3),E(-1.0,3.02,.46,.46,.44),E(-1.9,2.85,.6,.62,.56),E(-2.8,2.5,.52,.54,.5),E(-3.6,2.0,.32,.34,.32),E(-4.3,1.5,.1,.1,.1)]); G.body('pa','hips',sub=4)
        for i in range(9): u=.35+i*.5; G.plate(u,min(5,u+.42),0,1.5-.05*i,'c2' if i%2 else 'ch','hips',th=.07,off=.03,flare=.22,nu=4,skew=.25)
        for i in range(7): frill(G,.6+.6*i,.25,1.35,2,'hips',.42,off=.12,r=.055)
        tube([(-4.25,1.52,0),(-4.7,1.15,0),(-4.85,.75,0)],.1,'me','tail3',seg=8,r2=.03,sub=4); spike((-4.85,.8,0),(-.1,-1,0),.07,.6,'th','tail3',bend=(.15,0,0),seg=7)
    for s in S2:
        for k,(u,v,r) in enumerate([(1.35,3.4,.26),(2.0,3.25,.3),(2.7,3.35,.27),(3.3,3.2,.2)]): p=G.S(u,v,s)+G.N(u,v,s)*r*.3; egg(tuple(p),r,s,bw,k)
        n='R' if s>0 else 'L'
        # kleine Menschenarme, Haende vor dem Bauch gefaltet
        a0,b0='sma'+n,'smb'+n; tube([(.1,4.55,.42*s),(.3,4.2,.62*s),(.55,3.95,.62*s)],.085,'pa',a0,seg=8,r2=.065,sub=4); tube([(.55,3.95,.62*s),(.85,4.05,.35*s),(1.05,4.25,.1*s)],.068,'pa',b0,seg=8,r2=.045,sub=4); sph(.085,(1.08,4.3,.07*s),'pa',b0,sc=(.8,1.3,.6),u=10,v=8)
        for k in range(5): z=(.03+.035*k)*s; tube([(1.08,4.34,z),(1.13+.03*k,4.6-.03*k,z*1.3),(1.1+.02*k+.03,4.86-.06*k,z*.8)],.025,'pa',b0,seg=6,r2=.01,sub=4)
        # Brautschleier: zerfetzte Hautbahnen ueber Schultern und Ruecken
        ws=chain([(-.3,5.1,.35*s),(-.75,3.6,.7*s),(-1.2,2.1,.95*s),(-1.6,.6,1.15*s)],['ve'+n,'vf'+n,'vg'+n])
        with W_(ws):
            for k in range(6):
                l=[1.0,.86,.97,.72,.92,.62][k]; z0=.12+.1*k; z1=.2+.24*k; bx=-.1*k+.05; A=[]; C_=[]
                for j in range(6): t=j/5*l; w=(.27+.06*math.sin(k*2+j))*(1-.75*(j/5)**2); x=-.42+bx*.2-1.55*t-.25*math.sin(t*3+k)*.4+.1*k*t; y=5.35-.1*k-4.85*t; z=(z0+(z1-z0)*min(1,t*1.6)+.07*math.sin(j*1.9+k)); A.append((x,y,(z-w)*s)); C_.append((x+.05,y-.03*(j%2),(z+w)*s))
                fin(A,C_,.035,'sk' if k%3==1 else 'pa','ve'+n,nu=18,nv=4,edge=.25,tipth=.3)
        fin([(-.45,5.15,.12*s),(-.15,5.4,.5*s),(.3,5.25,.72*s)],[(-.3,4.6,.35*s),(.05,4.75,.75*s),(.38,4.85,.78*s)],.1,'c2','chest',nu=11,nv=5,bulge=(0,.06,.1*s)); [spike((-.25+.24*k,5.3,(.45+.1*k)*s),(-.4,1,.6*s),.07,.62-.08*k,'ch','chest',bend=(-.1,.1,0),seg=6) for k in range(3)]
    head(); legs()
def oberarm(s,r=.13):
    n='R' if s>0 else 'L'; S,E1,W=[(p[0],p[1],p[2]*s) for p in(SH,EL,WR)]
    sph(r*1.7,S,'pa','armU'+n,u=14,v=10); tube([S,(.1,5.5,1.05*s),E1],r,'pa','armU'+n,seg=10,r2=r*.8,sub=5); sph(r*1.15,E1,'c2','armL'+n,u=12,v=9); tube([E1,(1.0,6.4,1.38*s),W],r*.9,'pa','armL'+n,seg=10,r2=r*.7,sub=5)
    for k in range(3): spike((.55+.35*k,6.05+.12*k,1.33*s),(.2,-1,0),.045,.3,'th','armL'+n,seg=5)
    return n,W
def sensen():
    for s in S2:
        n,W=oberarm(s); H_='hand'+n; sph(.15,W,'c2',H_,u=12,v=9)
        A=[(1.6,6.75,1.4*s),(2.6,6.85,1.36*s),(3.5,6.1,1.25*s),(3.95,4.75,1.08*s),(3.75,3.2,.85*s)]; Q=[(1.7,6.35,1.4*s),(2.5,6.4,1.35*s),(3.12,5.75,1.24*s),(3.62,4.6,1.07*s),(3.73,3.24,.85*s)]
        fin(A,Q,.2,'th',H_,nu=26,nv=5,edge=.05,tipth=.2); fin([(p[0]+.03,p[1]+.06,p[2]) for p in A[:4]],[((p[0]*2+q[0])/3,(p[1]*2+q[1])/3,p[2]) for p,q in zip(A[:4],Q)],.26,'c2',H_,nu=18,nv=4,edge=.4,tipth=.35)
        Bc=[V3(p) for p in Q]
        for i in range(9): t=.4+3.0*i/8; p=cr(Bc,t); d=cr(Bc,t+.05)-p; d/=np.linalg.norm(d); spike(tuple(p),(d[1]+d[0]*.5,-d[0]+d[1]*.5,0),.045,.28-.014*i,'th',H_,seg=5)
        for k in range(3): tube([(2.0+.4*k,6.55,1.38*s),(2.2+.4*k,6.2,1.5*s),(2.1+.45*k,5.8-.15*k,1.42*s)],.03,'me',H_,seg=6,r2=.008,sub=4) # Hautfetzen
def dornen():
    for s in S2:
        n,W=oberarm(s,.15); H_='hand'+n; x,y,z=W
        lathe([(.12,-.5),(.3,-.35),(.42,.0),(.36,.55),(.25,1.1),(.27,1.55),(.33,1.75),(.2,1.78),(.16,1.3)],W,'pa',H_,rot=(0,0,-90),seg=20)
        for k in range(5): torus(.4-.05*k,.05,(x+.05+k*.28,y,z),'me',H_,rot=(0,0,90),seg=20,ring=6)
        sac((x-.15,y-.42,z),.27,H_,sc=(1.3,.9,.9),rib=2); cyl(.17,.17,.07,(x+1.5,y,z),'gl',H_,rot=(0,0,-90),seg=14)
        for k in range(7): a=2*math.pi*k/7; c,q=math.cos(a),math.sin(a); tube([(x+1.0,y+.24*c,z+.24*q),(x+1.7,y+.46*c,z+.46*q),(x+2.25,y+.24*c,z+.24*q)],.06,'th',H_,seg=6,r2=.012,sub=5)
        for k in range(9): a=math.radians(-60+30*(k%5)); r=k//5; spike((x-.1+.45*r,y+.36*math.cos(a),z+.36*math.sin(a)),(-1.0,1.0*math.cos(a),1.1*math.sin(a)),.06,1.35-.2*r-.1*abs(k%5-2),'th',H_,bend=(-.35,0,0),seg=6) # Dornenfaecher nach hinten
def schlund():
    for s in S2:
        n,W=oberarm(s,.12); H_='hand'+n; F='fin'+n; sph(.15,W,'pa',H_,sc=(1.2,.8,1.1),u=12,v=9); x,y,z=W
        fin([(x-.05,y+.08,z-.2),(x+.45,y+.1,z-.26),(x+.85,y+.02,z-.3)],[(x-.05,y+.08,z+.2),(x+.45,y+.1,z+.26),(x+.85,y+.02,z+.3)],.16,'pa',H_,nu=10,nv=5)
        for k in range(5):
            f=-1+.5*k; l=[.8,1.15,1.3,1.2,.95][k]; b=(x+.8-.1*abs(f),y+.03,z+.28*f); 
            if k==(0 if s>0 else 4): b=(x+.3,y-.02,z+.3*f); l=.75
            P=[b,(b[0]+l*.5,b[1]+.22,b[2]+.16*f),(b[0]+l*.95,b[1]-.05,b[2]+.26*f),(b[0]+l*1.12,b[1]-.55,b[2]+.24*f)]; tube(P,.058,'pa',F,seg=7,r2=.035,sub=4); spike((P[3][0],P[3][1]+.04,P[3][2]),(.15,-1,0),.05,.42,'c2',F,bend=(-.1,0,0),seg=6)
            for q in P[1:3]: sph(.068,q,'pa',F,u=8,v=6)
    with W_(chain([(.0,4.9,0),(.25,5.25,0),(.55,5.85,0)],['chest','neck'])): sac((.55,5.2,0),.4,'neck',sc=(.95,1.1,.95),rib=3); [sac((.3,5.05-.1*k,.42*s),.2-.03*k,'neck',rib=2) for s in S2 for k in range(2)]
P_={'s':sensen,'d':dornen,'m':schlund}
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.022; kit.AOD=.35; wmats(); material('eg','#8a9a22',0,.16,wearAmt=0,grime=.55,bump=.8,organic=1,seed=11,cell=3.2,vein='#3c1408',dust='#2a1204',emis=.3)
    if a[0]=='back':
        for k,f in(('b',leib),('s',sensen),('d',dornen),('m',schlund)):
            n0=len(parts); f()
            for o,_,_ in parts[n0:]: o['var']=k
        finish('ixa',B,size=2048,samples=6,margin=.002,lod=.18,full=.62,variants='bsdm',scale=SC); sys.exit()
    leib(); P_[a[0]](); m=a[2] if len(a)>2 else 'a'; I=Matrix.Identity(4)
    cam,tgt,ln={'a':((16,6.2,9),(.2,3.9,0),46),'k':((7,6.3,3.2),(.7,5.9,0),55),'s':((-13,8,11),(-.6,3.6,0),46)}[m]; preview(a[1],{b:[I] for b in B},cam=cam,tgt=tgt,lens=ln,spp=12,res=(640,700),mood=1)
