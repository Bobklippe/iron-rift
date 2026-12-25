"""Bauwerke des Lumen-Chors: Marmor, Gold und Gebein, gefangenes Licht hinter Kirchenfenstern"""
from bau import *; from lusp import *; from bau import P_,knolle,fangring,reif,run,TA,TB
ring=kit.ring; S=math.sin; C_=math.cos
def mats(): lmats(); material('mr','#a39c90',0,.32,wear='#f4eee0',wearAmt=.45,grime=.8,bump=.35,seed=41,dust='#1e160c'); material('sn','#4a4a5c',0,.6,wear='#9a9ab0',wearAmt=.5,grime=.75,bump=.9,seed=42,dust='#0e0c12')
def kerze(p,h,b,r=.07):
    x,y,z=p; cyl(r,r*1.05,h,(x,y+h/2,z),'ma',b,seg=9); sph(r*.55,(x,y+h+r*1.0,z),'gl',b,sc=(1,2.1,1),u=9,v=7); [tube([(x+r*C_(a),y+h,z+r*S(a)),(x+r*1.15*C_(a),y+h*.6,z+r*1.15*S(a))],r*.25,'ma',b,seg=5,sub=2) for a in(.5,2.8,4.6)]
def saeule(p,h,r,b,mat='mr'):
    """Buendelpfeiler mit Goldringen"""
    x,y,z=p; lathe([(r*1.6,0),(r*1.6,h*.05),(r*1.2,h*.09),(r,h*.13),(r*.92,h*.8),(r*1.25,h*.88),(r*1.55,h*.94),(r*1.55,h)],p,mat,b,seg=14,smooth=28); [tube([(x+r*C_(a),y+h*.12,z+r*S(a)),(x+r*.95*C_(a),y+h*.85,z+r*.95*S(a))],r*.24,mat,b,seg=6,sub=1) for a in[k*1.047 for k in range(6)]]; [reif((x,y+h*t,z),(0.001,1),r*1.12,r*.13,'go',b,seg=18,rg=5) for t in(.14,.8)]
def spitze(p,h,r,b,mat='sn',kr=1):
    """Turmhelm mit Krabben und Lichtkugel"""
    x,y,z=p; lathe([(r*1.15,0),(r*1.2,h*.04),(r,h*.07),(r*.45,h*.5),(.03,h*.93)],p,mat,b,seg=8,smooth=20); sph(r*.22,(x,y+h*.95,z),'gl',b,u=10,v=8); reif((x,y+h*.93,z),(0.001,1),r*.4,r*.06,'go',b,seg=16,rg=5)
    if kr:
        for i in range(4):
            a=i*1.5708+.785
            for k in range(3): t=.18+.2*k; q=r*(1-.95*t)*1.0; spike((x+q*C_(a),y+h*t,z+q*S(a)),(C_(a),.9,S(a)),r*.09,r*.42,'go',b,seg=5)
def fenster(p,u,h,w,b,n=(1,0,0),gl=1):
    """Spitzbogenfenster in der Ebene (u waagrecht, y hoch), n = nach aussen"""
    p,u,n=V3(p),V3(u),V3(n); q=lambda a,c,o=0:tuple(p+u*a*w+V3((0,c*h,0))+n*o); B=[(-.5,0),(-.5,.55),(-.32,.82),(0,1),(.32,.82),(.5,.55),(.5,0)]
    if gl: A=[q(-.44,.02),q(-.44,.55),q(-.28,.79),q(0,.95)]; D=[q(.44,.02),q(.44,.55),q(.28,.79),q(0,.95)]; fin(A,D,.05,'gl',b,nu=10,nv=2,edge=1,tipth=1)
    tube([q(a,c,.04) for a,c in B],.05*max(.7,w),'go',b,seg=6,sub=3); tube([q(0,0,.05),q(0,.96,.05)],.03,'mr',b,seg=5,sub=1); [tube([q(-.47,c,.05),q(.47,c,.05)],.025,'mr',b,seg=5,sub=1) for c in(.3,.58)]
def rose(p,R,b,n=8):
    """Fensterrose, Blick +X"""
    x,y,z=p; cyl(R*.95,R*.95,.05,p,'gl',b,rot=(0,0,90),seg=32); reif((x+.05,y,z),(1,0),R,R*.11,'go',b,seg=36); reif((x+.06,y,z),(1,0),R*.3,R*.07,'go',b,seg=20)
    for i in range(n): a=i*6.2832/n; tube([(x+.06,y+R*.3*S(a),z+R*.3*C_(a)),(x+.06,y+R*.95*S(a),z+R*.95*C_(a))],R*.045,'mr',b,seg=5,sub=1); reif((x+.05,y+R*.72*S(a+.39),z+R*.72*C_(a+.39)),(1,0),R*.2,R*.035,'mr',b,seg=14,rg=5)
def fluegel(p,s,b,k=1.,up=.5,n=7,lit=1):
    """Engelsfluegel aus gestaffelten Federn; s = Seite"""
    x,y,z=p; tube([(x,y,z),(x-.35*k,y+.75*k*(.6+up),z+.55*k*s),(x-.7*k,y+.95*k*(.6+up),z+1.35*k*s)],.12*k,'bw',b,seg=8,r2=.05*k,sub=5)
    for i in range(n):
        t=i/(n-1); q=V3((x-.08*k-.6*k*t,y+(.95*k*(.6+up))*min(1,t*1.5+.05)*(1-.1*t),z+(.12+1.25*t)*k*s)); d=V3((-.35-.15*t,-1+1.5*t*up*1.25,(.15+.9*t)*s)); d/=np.linalg.norm(d); l=(1.0+.85*S(t*2.4))*k
        w=np.cross(d,V3((1,0,.1*s))); w/=np.linalg.norm(w); fin([tuple(q+w*.05*k),tuple(q+d*l*.5+w*.17*k),tuple(q+d*l)],[tuple(q-w*.05*k),tuple(q+d*l*.5-w*.14*k),tuple(q+d*l*.98)],.05*k,'ma' if i%2 else 'bw',b,nu=9,nv=3,edge=.35)
        if lit and i%2==0: tube([tuple(q+d*l*.2),tuple(q+d*l*.92)],.022*k,'gl',b,seg=5,r2=.01,sub=1)
def engel(p,k,b,arme=1,w=1,up=.5):
    """verhuellte Engelsfigur mit Totenmaske, Blick +X"""
    x,y,z=p; q=lambda a,c,d=0:(x+a*k,y+c*k,z+d*k); knolle([(.62*k,0),(.5*k,.35*k),(.33*k,1.0*k),(.36*k,1.45*k),(.26*k,1.75*k),(.1*k,1.9*k)],p,'mr',b,lob=((9,.09,0),(5,.04,1)),seg=36,tw=.15); sph(.24*k,q(-.05,2.07),'mr',b,sc=(.95,1.15,1.05),u=16,v=11); bigskull(q(.13,2.03),.25*k,b,'ma',horns=False,jaw=True)
    tube([q(-.05,1.7,-.3),q(-.18,2.15,-.28),q(-.12,2.42,0),q(-.18,2.15,.28),q(-.05,1.7,.3)],.1*k,'mr',b,seg=8,sub=5); reif(q(-.16,2.25),(1,0),.52*k,.045*k,'gl',b,seg=30); [spike(q(-.16,2.25+.55*C_(a),.55*S(a)),(0,C_(a),S(a)),.035*k,.3*k,'go',b,seg=5) for a in[-1.4+.35*i for i in range(9)]]
    for s in S2:
        if arme: tube([q(.0,1.6,.32*s),q(.12,1.2,.5*s),q(.5,1.15,.22*s)],.11*k,'mr',b,seg=8,r2=.07*k); sph(.08*k,q(.54,1.17,.17*s),'ma',b,u=8,v=6)
        if w: fluegel(q(-.22,1.35,.15*s),s,b,k*w,up)
def pl():
    b='pl'
    for r,y in((2.35,-.95),(2.1,-.02),(1.8,.24)): lathe([(r,0),(r,.75 if y<-.5 else .16),(r*.965,.86 if y<-.5 else .22),(r*.8,.88 if y<-.5 else .24)],(0,y,0),'mr',b,seg=8,smooth=20)
    torus(1.88,.05,(0,.28,0),'go',b,seg=8,ring=6); torus(1.42,.06,(0,.5,0),'gl',b,seg=44,ring=6); [box((.08,.42,.9),P_(a,2.2,-.42),'go',b,rot=(0,-math.degrees(a),0),inset=.12) for a in[k*.7854+.39 for k in range(8)]]
    for i in range(4): a=i*1.5708+.785; [kerze(P_(a+w,1.93,.2),h,b,r=.075) for w,h in((-.12,.38),(0,.6),(.12,.28))]; skullbit(P_(a+.785,2.1,.12),.18,b)
def l2():
    b='l2'
    for i in range(3): a=i*2.094+.6; saeule(P_(a,1.95,.05),1.25,.13,b); sph(.17,P_(a,1.95,1.5),'gl',b,sc=(1,1.3,1)); reif(P_(a,1.95,1.5),(.3,1),.27,.03,'go',b,seg=18,rg=5)
def l3():
    b='l3'
    for i in range(4): a=i*1.5708; tube([P_(a,2.0,.1),P_(a,2.5,1.1),P_(a,2.35,2.1),P_(a,1.7,2.7)],.12,'go',b,seg=8,r2=.02,sub=5); [spike(P_(a,2.45-.1*k,.9+.55*k),P_(a,1,.6),.05,.35,'ma',b,seg=5) for k in range(3)]; sph(.12,P_(a,1.68,2.75),'gl',b,u=9,v=7)
def gat():
    b='gat_b'; G=2.3; [saeule(P_(a,.62,.45),G-.55,.17,b) for a in[k*1.2566 for k in range(5)]]; cyl(.3,.3,G-.6,(0,G/2+.1,0),'gl',b,seg=14); lathe([(.95,G-.12),(1.0,G),(.8,G+.05)],(0,0,0),'mr',b,seg=20)
    b='gat_t'; y=G+.95; engel((-.35,G+.02,0),.95,b,arme=0,w=1.0,up=.55); [tube([(-.3,G+1.6,.3*s),(.2,y+.2,.55*s),(.75,y,.42*s)],.11,'mr',b,seg=8,r2=.08) for s in S2]; reif((.72,y,0),(1,0),.42,.09,'go',b,seg=28)
    b='gat_s'; sph(.2,(.8,y,0),'gl',b); ring(8,lambda a,c,s,d:(tube([(.7,y+.34*c,.34*s),(1.4,y+.3*c,.3*s),(2.35,y+.24*c,.24*s)],.05,'go',b,seg=7,sub=2),spike((2.2,y+.25*c,.25*s),(1,0,0),.075,.62,'gl',b,seg=6))); [reif((x,y,0),(1,0),r,.04,'ma',b,seg=24) for x,r in((1.2,.33),(1.85,.28))]
def roc():
    b='roc_b'; K=1.8; lathe([(1.15,.45),(1.2,.6),(.95,.8),(.85,1.4),(1.0,K-.1),(1.0,K)],(0,0,0),'mr',b,seg=8,smooth=20); [fenster(P_(a,1.0,.75),(-S(a),0,C_(a)),.75,.5,b,n=(C_(a),0,S(a))) for a in[k*.7854 for k in range(8)]]
    b='roc_t'; y=K+.8; lathe([(.9,K-.05),(1.0,K+.1),(.6,K+.2)],(0,0,0),'go',b,seg=24)
    for s in S2: saeule((-.25,K+.1,.95*s),1.5,.13,b); fluegel((-.55,y-.2,.95*s),s,b,.75,.5,n=6); tube([(-.25,y+.7,.95*s),(-.25,y+1.35,.55*s),(-.25,y+1.55,0)],.11,'go',b,seg=8)
    for z,dy,k in((0,.25,1.0),(.52,-.2,.72),(-.52,-.2,.72)): # drei Glocken, die Licht laeuten
        d=V3((.8,.6,0)); A=V3((-.25,y+dy,z)); rz_=math.degrees(math.atan2(d[1],d[0]))-90; lathe([(.03,-.75*k),(.2*k,-.72*k),(.34*k,-.45*k),(.36*k,.1*k),(.45*k,.45*k),(.62*k,.68*k),(.58*k,.72*k),(.42*k,.5*k)],tuple(A+d*.45*k),'go',b,rot=(0,0,rz_),seg=24); sph(.4*k,tuple(A+d*(.45+.45)*k),'gl',b,u=16,v=11); reif(A+d*.55*k,d,.4*k,.035,'ma',b,seg=24); skullbit(tuple(A+d*.3*k+V3((-.2,.32,0))*k),.16*k,b)
    spitze((-.25,y+1.5,0),.9,.2,b,'go',kr=0)
def las():
    b='las_b'; G=2.7; lathe([(.95,.45),(.98,.6),(.62,.85),(.42,G-.3),(.62,G-.1),(.62,G)],(0,0,0),'mr',b,seg=6,smooth=20); [tube([P_(a,.95,.6),P_(a,.6,1.5),P_(a,.62,G)],.08,'go',b,seg=6) for a in[k*1.047 for k in range(6)]]; [fenster(P_(a,.64,1.0),(-S(a),0,C_(a)),1.1,.36,b,n=(C_(a),0,S(a))) for a in[k*1.047+.52 for k in range(6)]]
    b='las_t'; y=G+.95; lathe([(.03,-.85),(.42,-.25),(.5,.15),(.03,1.15)],(0,y,0),'gl',b,seg=6,smooth=15); [tube([(.55*C_(a),y-.35,.55*S(a)),(.72*C_(a),y+.1,.72*S(a)),(.35*C_(a),y+.95,.35*S(a))],.06,'go',b,seg=6) for a in[k*1.047+.52 for k in range(6)]]
    reif((.75,y,0),(1,0),.55,.08,'go',b,seg=30); reif((1.15,y,0),(1,0),.38,.06,'go',b,seg=26); reif((1.5,y,0),(1,0),.24,.05,'go',b,seg=22); [tube([(.75,y+.55*C_(a),.55*S(a)),(1.5,y+.24*C_(a),.24*S(a))],.035,'ma',b,seg=5,sub=1) for a in[k*1.5708+.785 for k in range(4)]]; sph(.18,(1.5,y,0),'gl',b)
    for s in S2: fluegel((-.45,y-.35,.3*s),s,b,1.05,.75,n=8)
    [skullbit((.62,y-.62,.0),.2,b)]
def cry():
    b='cry_b'; lathe([(1.0,.45),(1.05,.6),(.6,.8),(.42,1.5),(.5,1.9),(1.05,2.2),(1.2,2.4),(1.1,2.42),(.85,2.25)],(0,0,0),'mr',b,seg=16,smooth=28); cyl(.95,.95,.06,(0,2.32,0),'gl',b,seg=28); torus(1.18,.06,(0,2.38,0),'go',b,seg=36); [skullbit(P_(a,1.0,2.12),.2,b) for a in[k*1.5708 for k in range(4)]]
    for i in range(4): a=i*1.5708+.785; engel((1.45*C_(a),.4,1.45*S(a)),.62,b,arme=1,w=0)
    b='cry_s'; Y=3.75; sph(.42,(0,Y,0),'gl',b,u=22,v=15); [torus(R,.055,(0,Y,0),m,b,rot=r,seg=50,ring=6) for R,m,r in((1.05,'go',(0,0,0)),(1.25,'ma',(62,0,20)),(1.45,'go',(-55,0,35)))]; [lathe([(.02,-.4),(.11,0),(.02,.4)],P_(a,1.05,Y),'gl',b,seg=6,smooth=15) for a in[k*1.047 for k in range(6)]]; [spike(P_(a+.52,1.08,Y),P_(a+.52,1,0),.04,.35,'go',b,seg=5) for a in[k*1.047 for k in range(6)]]
def art():
    b='art_b'; K=1.7; lathe([(1.35,.45),(1.4,.65),(1.1,.85),(1.05,1.4),(1.3,K-.08),(1.3,K)],(0,0,0),'mr',b,seg=8,smooth=20); [fenster(P_(a,1.16,.8),(-S(a),0,C_(a)),.72,.62,b,n=(C_(a),0,S(a))) for a in[k*.7854 for k in range(8)]]
    b='art_t'; y=K+.6; lathe([(1.15,K-.05),(1.25,K+.1),(.9,K+.25)],(0,0,0),'go',b,seg=28); d=V3((.84,.54,0)); d/=np.linalg.norm(d); up_=V3((-d[1],d[0],0)); rz_=math.degrees(math.atan2(d[1],d[0]))-90
    for r in range(3): # Orgelpfeifen-Batterie
        for i in range(5-r%2): z=(i-(4-r%2)/2)*.46; L=3.9-.38*abs(i-(4-r%2)/2)**1.4-.42*r; A=V3((-.75,y+.2,z))+up_*(.05+.44*r); cyl(.19,.19,L,tuple(A+d*L/2),'go' if (i+r)%2 else 'ma',b,rot=(0,0,rz_),seg=14); reif(A+d*L,d,.2,.045,'go',b,seg=16,rg=5); sph(.155,tuple(A+d*(L-.02)),'gl',b,u=10,v=8); box((.05,.3,.16),tuple(A+d*.75+up_*.185),'dk',b,rot=(0,0,rz_)); reif(A+d*L*.55,d,.2,.03,'dk',b,seg=14,rg=5)
    for t in(.35,1.6,2.6): box((2.5-.25*t,.16,1.25),tuple(V3((-.75,y+.2,0))+up_*.5+d*t),'mr',b,rot=(0,0,rz_)) if 0 else [tube([tuple(V3((-.75,y+.2,1.22*s))+d*t-up_*.15),tuple(V3((-.75,y+.2,1.28*s))+d*t+up_*.6),tuple(V3((-.75,y+.2,0))+d*t+up_*1.35)],.08,'mr',b,seg=7) for s in S2]
    box((1.3,1.5,2.5),(-1.0,y+.0,0),'mr',b,top=(.75,.9),inset=.05); [fenster((-1.68,y-.55,z),(0,0,1),1.05,.55,b,n=(-1,0,0)) for z in(-.7,0,.7)]; [spitze((-1.05,y+.7,1.05*s),1.5,.25,b) for s in S2]; engel((-1.35,y+.7,0),.62,b,arme=0,w=1.35,up=.75)
    for s in S2: saeule((.35,K+.1,1.2*s),1.35,.16,b)
def dachstuhl(b,x0,x1,y,w,h,mat='sn'):
    for s in S2: f=lambda u,v:(x0+(x1-x0)*u,y+h*(1-v)+.05,w*v*s); surf(f,8,6,.12,mat,b,smooth=20); [tube([(x0+(x1-x0)*k/6,y+h+.1,0),(x0+(x1-x0)*k/6,y+.1,w*s)],.045,'go',b,seg=5,sub=1) for k in range(7)]
    tube([(x0,y+h+.1,0),(x1,y+h+.1,0)],.09,'go',b,seg=7,sub=1); [spike((x0+(x1-x0)*(k+.5)/7,y+h+.1,0),(0,1,0),.05,.35,'go',b,seg=5) for k in range(7)]
def stufen(b,R,y0=-.95,n=3,seg=8,d=.35,h=.2,cx=0):
    for i in range(n): r=R-d*i; lathe([(r,0),(r,(.8 if i==0 else h*.75)),(r*.985,(.9 if i==0 else h)),(r*.8,(.92 if i==0 else h+.02))],(cx,y0 if i==0 else y0+.9+h*(i-1),0),'mr',b,seg=seg,smooth=20)
def bar():
    b='bar_b'; stufen(b,2.7); y=.35; box((2.9,1.7,2.3),(-.35,y+.85,0),'mr',b,inset=.04); dachstuhl(b,-1.9,1.2,y+1.7,1.45,1.25); [saeule((1.35,y,z),1.75,.15,b) for z in(-1.05,-.42,.42,1.05)]; plate([(-1.3,0),(1.3,0),(0,1.15)],.3,(1.3,y+1.75,0),'mr',b); skullbit((1.5,y+2.15,0),.36,b); box((.1,1.5,.75),(1.12,y+.75,0),'gl',b)
    for s in S2: [fenster((x,y+.35,1.16*s),(1,0,0),1.05,.5,b,n=(0,0,s)) for x in(-1.35,-.55,.25)]; loft([(1.6,y+.12,1.75*s),(2.0,y+.12,1.75*s),(2.35,y+.12,1.75*s)],[(.2,.24),(.22,.3),(.14,.2)],'mr',b,seg=8,sub=2); [kerze((1.75+.2*k,.1,(2.0+.12*k)*s),.35+.1*k,b,r=.06) for k in range(3)]; engel((1.95,y-.1,1.45*s),.62,b,arme=1,w=.7)
    spitze((-1.3,y+2.55,0),1.9,.3,b)
def wal():
    b='wal_b'
    for k in range(-3,4):
        z=k*1.12; x=-.055*(k*1.08)**2*.8+.3; h=2.55+.25*(k%2==0); box((.62,.5,1.14),(x,-.35,z),'mr',b,rot=(0,-6*k,0)); box((.42,h,.98),(x,h/2-.1,z),'mr',b,rot=(0,-6*k,0),top=(.75,.82),inset=.05)
        if k%2: spitze((x,h-.1,z),1.0,.26,b); fenster((x+.24,.35,z),(0,0,1),1.7,.6,b)
        else: skullbit((x+.24,1.75,z),.3,b); reif((x+.16,1.8,z),(1,0),.5,.045,'gl',b,seg=26); [spike((x+.2,1.8+.52*C_(a),z+.52*S(a)),(.2,C_(a),S(a)),.05,.42,'go',b,seg=5) for a in[j*.698 for j in range(9)]]; [spike((x+.25,.55+.4*j,z),(1,.35,0),.1,.7,'go',b) for j in(0,1)]
        [kerze((x+.42,-.1,z+.3*s),.28,b,r=.055) for s in S2]
def gen():
    b='gen_b'; stufen(b,2.4); [saeule(P_(a,1.55,.3),2.6,.15,b) for a in[k*1.047 for k in range(6)]]; torus(1.55,.13,(0,3.0,0),'mr',b,seg=6*6,ring=8); torus(1.55,.05,(0,3.16,0),'go',b,seg=40); [tube([P_(a,1.55,3.1),P_(a,1.2,3.9),P_(a,.35,4.5)],.09,'go',b,seg=7) for a in[k*1.047 for k in range(6)]]; spitze((0,4.45,0),1.2,.28,b,'go',kr=0); [spike(P_(a,1.68,3.05),P_(a,.6,1),.06,.55,'go',b,seg=5) for a in[k*1.047+.52 for k in range(6)]]; [skullbit(P_(a,1.68,2.75),.18,b) for a in[k*1.047+.52 for k in range(6)]]
    b='gen_s'; Y=1.75; sph(.5,(0,Y,0),'gl',b,u=22,v=15); torus(.85,.05,(0,Y,0),'go',b,rot=(30,0,10),seg=36); [fin([P_(a-.18,.35,Y-.5),P_(a-.3,.95,Y+.1),P_(a,1.12,Y+.95)],[P_(a+.18,.35,Y-.5),P_(a+.3,.95,Y+.1),P_(a+.02,1.1,Y+.93)],.06,'ma',b,nu=9,nv=4) for a in[k*1.047 for k in range(6)]]
def rep():
    b='rep_b'; stufen(b,2.4); lathe([(1.6,.3),(1.65,.75),(1.55,.8),(1.4,.55),(.4,.5)],(0,0,0),'mr',b,seg=8,smooth=20); cyl(1.42,1.42,.06,(0,.66,0),'gl',b,seg=8); lathe([(.3,.5),(.22,1.2),(.3,1.45),(.95,1.65),(1.0,1.78),(.85,1.75)],(0,0,0),'mr',b,seg=20); cyl(.85,.85,.05,(0,1.73,0),'gl',b,seg=22); [tube([P_(a,.95,1.75),P_(a,1.15,1.6),P_(a,1.2,.7)],.05,'gl',b,seg=6,r2=.03) for a in[k*1.047 for k in range(6)]]
    engel((0,1.7,0),.8,b,arme=1,w=1.1,up=.6); [saeule(P_(a,1.95,.05),1.0,.13,b) for a in[k*1.5708+.785 for k in range(4)]]; [sph(.17,P_(a,1.95,1.25),'gl',b,sc=(1,1.3,1)) for a in[k*1.5708+.785 for k in range(4)]]; [kerze(P_(a,2.1,-.05),.35,b) for a in(.2,-.2,1.77,1.37,3.34,2.94,4.9,4.5)]
    b='rep_s'; torus(1.35,.05,(0,3.0,0),'go',b,seg=44); [lathe([(.02,-.3),(.1,0),(.02,.3)],P_(a,1.35,3.0),'gl',b,seg=6,smooth=15) for a in[k*.7854 for k in range(8)]]
def cmp():
    b='cmp_b'; stufen(b,3.6,seg=10); y=.35; box((4.4,2.5,2.5),(-.4,y+1.25,0),'mr',b,inset=.03); dachstuhl(b,-2.7,1.7,y+2.5,1.6,1.7); box((4.0,1.4,4.0),(-.5,y+.7,0),'mr',b,top=(.98,.85))
    for s in S2:
        [fenster((x,y+1.5,1.27*s),(1,0,0),1.0,.55,b,n=(0,0,s)) for x in(-2.0,-1.1,-.2,.7)]; [fenster((x,y+.15,2.0*s),(1,0,0),.95,.55,b,n=(0,0,s)) for x in(-1.9,-1.0,-.1,.8)]; [tube([(x,y+1.0,2.15*s),(x,y+1.9,2.0*s),(x,y+2.4,1.35*s)],.12,'mr',b,seg=7) for x in(-2.4,-1.5,-.6,.35)]; [spitze((x,y+1.0,2.2*s),.9,.17,b,kr=0) for x in(-2.4,-1.5,-.6,.35)]
        box((.95,3.7,.95),(1.75,y+1.85,1.25*s),'mr',b,top=(.9,.9),inset=.05); spitze((1.75,y+3.7,1.25*s),2.3,.5,b); fenster((2.22,y+1.9,1.25*s),(0,0,1),1.2,.45,b); engel((2.75,y-.15,1.55*s),.72,b,arme=1,w=.75)
    plate([(-.85,0),(.85,0),(.85,2.6),(0,3.7),(-.85,2.6)],.4,(1.8,y,0),'mr',b); rose((2.02,y+2.35,0),.62,b); fenster((2.05,y,0),(0,0,1),1.5,1.05,b); skullbit((2.15,y+1.65,0),.3,b)
def rec():
    b='rec_b'; stufen(b,2.9,seg=10); lathe([(2.05,.3),(2.1,.95),(1.9,1.0),(1.75,.6),(.5,.5)],(0,0,0),'mr',b,seg=10,smooth=20); [skullbit(P_(a,2.1,.65),.22,b) for a in[k*.628 for k in range(10)]]; [saeule(P_(a,2.3,.1),2.3,.18,b) for a in(.785,2.356,3.927,5.498)]; [tube([P_(a,2.3,2.4),P_(a,1.5,3.2),(0,3.5,0)],.12,'go',b,seg=8) for a in(.785,2.356,3.927,5.498)]; spitze((0,3.4,0),1.3,.3,b)
    for i in range(14): a=i*2.4; r=.3+.09*i; (skullbit(P_(a,r,.72),.16,b) if i%3==0 else box((.35,.14,.22),P_(a,r,.68),('go','dk')[i%2],b,rot=(25*S(i),i*47,12)))
    b='rec_s'
    for R,y,r in((1.35,1.7,(0,0,0)),(1.0,2.1,(18,0,0))): torus(R,.1,(0,y,0),'go',b,rot=r,seg=44,ring=8); [box((.2,.16,.2),P_(a,R*1.08,y),'go',b,rot=(0,-math.degrees(a),0)) for a in[k*.449 for k in range(14)]] if r==(0,0,0) else None; [tube([P_(a,.12,y),P_(a,R,y)],.05,'ma',b,seg=5,sub=1) for a in[k*1.047 for k in range(6)]]
    cyl(.1,.1,2.3,(0,1.9,0),'go',b,seg=10); sph(.32,(0,1.9,0),'gl',b)
def dri():
    b='dri_b'; stufen(b,2.8); [saeule(P_(a,2.1,-.1),3.2,.17,b) for a in[k*1.5708+.785 for k in range(4)]]; [tube([P_(a,2.1,3.05),P_(a,1.7,4.2),P_(a,.35,5.0)],.13,'mr',b,seg=8) for a in[k*1.5708+.785 for k in range(4)]]; torus(2.1,.1,(0,3.1,0),'go',b,seg=44); engel((0,4.7,0),.75,b,arme=1,w=1.2,up=.6); [skullbit(P_(a,2.2,2.6),.22,b) for a in[k*1.5708+.785 for k in range(4)]]
    b='dri_s'; lathe([(.03,-.6),(.2,.6),(.32,2.6),(.18,3.3),(.4,3.7),(.15,4.3)],(0,0,0),'gl',b,seg=6,smooth=15); [torus(R,.07,(0,y,0),'go',b,seg=30) for R,y in((.42,2.7),(.55,3.3),(.36,1.7))]; tube([P_(t*.9,.5-.028*t,3.3-.25*t) for t in range(15)],.055,'go',b,seg=6,r2=.03)
def op():
    b='op_b'; stufen(b,5.4,y0=-1.2,seg=12,d=.42,h=.22); torus(4.1,.07,(0,.18,0),'gl',b,seg=64,ring=5)
    for i in range(6):
        a=i*1.047+.52; saeule(P_(a,4.35,.1),2.6,.26,b); spitze(P_(a,4.35,2.7),1.7,.36,b); q=a+.52
        for s in(-1,1): c=P_(a+.2*s,4.35,.1); box((.3,1.2,1.0),(c[0],.6,c[2]),'mr',b,rot=(0,-math.degrees(a+.2*s),0),top=(.8,.95),inset=.05)
        (engel(P_(q,4.0,.1),.85,b,arme=1,w=.8) if 0 else [kerze(P_(q+w,3.9,.05),h,b,r=.1) for w,h in((-.09,.5),(0,.8),(.09,.4))]); skullbit(P_(a,4.65,1.6),.3,b)
    lathe([(2.0,.15),(2.0,.45),(1.5,.6),(1.3,1.2),(1.35,2.4),(1.65,2.75),(1.7,3.0)],(0,0,0),'mr',b,seg=8,smooth=20); [fenster(P_(a,1.36,.75),(-S(a),0,C_(a)),1.6,.7,b,n=(C_(a),0,S(a))) for a in[k*.7854 for k in range(8)]]; torus(1.68,.07,(0,2.9,0),'go',b,seg=8)
    b='op_t'; y=3.1; engel((-.25,y,0),1.0,b,arme=0,w=1.0,up=.6); [tube([(-.2,y+1.6,.32*s),(.35,y+1.05,.5*s),(.8,y+.95,.32*s)],.11,'mr',b,seg=8) for s in S2]; [(cyl(.09,.07,1.5,(1.45,y+.95,.32*s),'go',b,rot=(0,0,-90),seg=10),spike((2.15,y+.95,.32*s),(1,0,0),.1,.6,'gl',b,seg=6),reif((1.2,y+.95,.32*s),(1,0),.17,.04,'ma',b,seg=16)) for s in S2]
def hq():
    b='hq_b'; stufen(b,7.8,y0=-1.8,n=4,seg=16,d=.5,h=.26); torus(6.1,.09,(0,-.05,0),'gl',b,seg=90,ring=6); y=.0
    box((8.6,4.2,3.4),(-.8,y+2.1,0),'mr',b,inset=.02); box((8.0,2.3,6.4),(-1.0,y+1.15,0),'mr',b,top=(.99,.88)); box((3.0,4.2,8.4),(-1.6,y+2.1,0),'mr',b,inset=.03); dachstuhl(b,-5.1,3.5,y+4.2,2.05,2.4)
    for s in S2: f=lambda u,v:(-1.6+(v-.5)*3.6*(1),y+4.2+2.1*(1-abs(2*v-1)),(1.0+3.35*u)*s); surf(f,8,8,.12,'sn',b,smooth=20); rose_z=(-1.6,y+3.0,4.25*s); fenster((-1.6,y+.7,4.22*s),(1,0,0),3.0,1.7,b,n=(0,0,s)); spitze((-3.1,y+4.2,3.9*s),2.4,.42,b); spitze((-.1,y+4.2,3.9*s),2.4,.42,b)
    lathe([(1.7,0),(1.75,.3),(1.5,.5),(1.45,2.2),(1.75,2.5),(1.75,2.7)],(-1.6,y+5.4,0),'mr',b,seg=8,smooth=20); [fenster((-1.6+1.56*C_(a),y+5.95,1.56*S(a)),(-S(a),0,C_(a)),1.6,.8,b,n=(C_(a),0,S(a))) for a in[k*.7854 for k in range(8)]]; spitze((-1.6,y+8.1,0),4.6,1.6,b) # Vierungsturm
    for s in S2: # Westtuerme
        box((2.0,7.0,2.0),(3.6,y+3.5,2.6*s),'mr',b,top=(.9,.9),inset=.03); [fenster((4.58-.04*k,y+.6+2.3*k,2.6*s),(0,0,1),1.8,.95,b) for k in range(3)]; [fenster((3.6,y+2.9+2.1*k,(3.58-.06*k)*s),(1,0,0),1.6,.9,b,n=(0,0,s)) for k in range(2)]; spitze((3.6,y+7.0,2.6*s),4.4,1.05,b); [spitze((3.6+.85*i,y+7.0,(2.6+.85*j)*s),1.5,.24,b,kr=0) for i in S2 for j in S2]
        for x in(-4.4,-3.2,.6,1.8): tube([(x,y+1.8,3.7*s),(x,y+3.2,3.2*s),(x,y+3.9,1.85*s)],.19,'mr',b,seg=8); box((.45,2.7,.7),(x,y+1.3,3.75*s),'mr',b,top=(.8,.7)); spitze((x,y+2.6,3.75*s),1.3,.25,b,kr=0); fenster((x+.6,y+.5,3.12*s),(1,0,0),1.4,.7,b,n=(0,0,s)); fenster((x+.6,y+2.6,1.72*s),(1,0,0),1.4,.65,b,n=(0,0,s))
        engel((5.9,y-.2,3.3*s),1.35,b,arme=1,w=.9,up=.5); [kerze((5.6+.25*k,y-.15,(1.7+.22*k)*s),.7-.12*k,b,r=.12) for k in range(3)]
    plate([(-1.65,0),(1.65,0),(1.65,4.6),(0,6.9),(-1.65,4.6)],.6,(3.75,y,0),'mr',b); rose((4.12,y+4.3,0),1.25,b,10); fenster((4.15,y,0),(0,0,1),2.7,2.0,b); [tube([(4.12+.1*k,y,(1.1+.16*k)*s),(4.12+.1*k,y+1.6,(1.1+.16*k)*s),(4.12+.1*k,y+2.9+.15*k,0)],.1,'mr',b,seg=7) for k in range(3) for s in S2]; bigskull((4.35,y+3.0,0),.42,b,'ma',horns=False,jaw=False); engel((3.9,y+6.6,0),1.1,b,arme=0,w=1.3,up=.8)
    b='hq_s'; Y=10.4; torus(2.6,.1,(-1.6,Y,0),'go',b,seg=70,ring=7); torus(2.35,.05,(-1.6,Y,0),'gl',b,seg=70,ring=5); [spike((-1.6+2.65*C_(a),Y,2.65*S(a)),(C_(a),.1,S(a)),.1,.95 if k%2 else .55,'go',b,seg=6) for k,a in enumerate([j*.3927 for j in range(16)])]
    b='hq_2'
    for i in range(4): a=i*1.5708+.785; p=P_(a,6.9,-.7); lathe([(1.1,0),(1.1,.5),(.8,.8),(.72,3.2),(1.0,3.6),(1.0,3.8)],p,'mr',b,seg=8,smooth=20); [fenster((p[0]+.78*C_(q),p[1]+1.1,p[2]+.78*S(q)),(-S(q),0,C_(q)),1.8,.5,b,n=(C_(q),0,S(q))) for q in[k*1.5708 for k in range(4)]]; spitze((p[0],p[1]+3.8,p[2]),2.6,.85,b)
    b='hq_3'
    for i in range(8): a=i*.7854+.39; p=P_(a,7.4,-1.0); saeule(p,3.4,.3,b); (sph(.42,(p[0],p[1]+3.95,p[2]),'gl',b,sc=(1,1.3,1)),reif((p[0],p[1]+3.95,p[2]),(.3,1),.65,.06,'go',b,seg=26)); tube([P_(a,7.4,2.3),P_(a+.39,7.7,3.3),P_(a+.785,7.4,2.3)],.12,'go',b,seg=7,sub=6); [spike(P_(a+.39+w,7.68,3.15),P_(a,0.2,1),.07,.6,'go',b,seg=5) for w in(-.12,0,.12)]
F={k:v for k,v in globals().items() if k in TA+TB+['pl','l2','l3']}
if __name__=='__main__': run(mats,F,'lu',(1,.72,.22,1),alias=(('gm','dk'),('st','go'),('le','go'),('ro','go'),('bo','ma'),('be','ma'),('th','ma'),('br','go'),('ir','go')))
