"""Sondertruppen des Lumen-Chors.
lufl Lichtschwinge: Knochenengel, der waagrecht wie ein Speer fliegt · luwe Lichtweber: Fluegel statt Beinen, spinnt Licht (Heiler)
lurit Lichtritter: Grossklinge aus Licht und Porzellanschild · lutit Sternenkern: vierarmiger Todesengel mit zwei Sensen
python lusp.py name v bild.png [a|k|s]  |  python lusp.py name   (backen: art/bake.sh name lusp name)"""
from luinf import *
import luinf as LI, inspect
exec(inspect.getsource(LI.armteil).replace('def armteil','def armteil2').replace("'armU'+n","'armU2'+n").replace("'armL'+n","'armL2'+n").replace("'hand'+n","'hand2'+n").replace('SH,EL,WR','SH2,EL2,WR2'))
M_=lambda p,s:(p[0],p[1],p[2]*s)
def basis(): return {k:v for k,v in LI.B.items() if not k.startswith('wh')}
def feder(p,d,l,w,b,k,nn=(1,0,0),lit=1):
    p,d=V3(p),V3(d)/np.linalg.norm(d); q=np.cross(V3(nn),d); q/=np.linalg.norm(q); m=p+d*l*.55; e=p+d*l
    fin([tuple(p+q*w*.35),tuple(m+q*w),tuple(e)],[tuple(p-q*w*.35),tuple(m-q*w*.8),tuple(e-q*.01)],.055,'bw' if k%4 else 'ma',b,nu=11,nv=5,edge=.15)
    if lit: tube([tuple(p),tuple(m+V3(nn)*.035),tuple(p+d*l*.93)],.026,'gl',b,seg=5,r2=.006,sub=3)
def wingB(B,i,A,H):
    for s,n in((1,'R'),(-1,'L')): B['fg%d'%i+n]=('chest',M_(A,s)); B['fh%d'%i+n]=('fg%d'%i+n,M_(H,s))
def wing(i,A,H,T,dn,L_,nf=4,nh=7,w=.24,r=.13,lit=1):
    for s,n in((1,'R'),(-1,'L')):
        a,b='fg%d'%i+n,'fh%d'%i+n; A_,H_,T_=V3(M_(A,s)),V3(M_(H,s)),V3(M_(T,s)); D=V3(M_(dn,s)); d1=(H_-A_)/np.linalg.norm(H_-A_); d2=(T_-H_)/np.linalg.norm(T_-H_)
        sph(r*1.15,tuple(A_),'go',a,u=14,v=10); loft([tuple(A_),tuple((A_+H_)/2+V3((-.12,.12,0))),tuple(H_)],[r*.8,r,r*.7],'bw',a,seg=9); sph(r*.95,tuple(H_),'go',b,u=12,v=9); sph(r*.55,tuple(H_+V3((r*.7,.02,0))),'gl',b,u=9,v=7); loft([tuple(H_),tuple((H_+T_)/2+V3((-.1,.08,0))),tuple(T_)],[r*.7,r*.6,.02],'bw',b,seg=8)
        for k in range(nf): t=(k+.7)/nf; feder(A_+(H_-A_)*t,D+d1*.25*t,L_*(.66+.32*t),w,a,k,lit=lit)
        for k in range(nh): t=(k+.3)/nh; feder(H_+(T_-H_)*t,D*(1-t*.75)+d2*(.2+1.2*t),L_*(1.08-.25*abs(t-.4)),w*(1.04-.3*t),b,k+1,lit=lit)
def strahlen(c,R,n,b='halo',l=(.6,.26),r=.05):
    torus(R,r,c,'go',b,rot=(0,0,90),seg=44,ring=7); torus(R*.84,r*.55,c,'gl',b,rot=(0,0,90),seg=40,ring=6)
    for i in range(n): a=2*math.pi*i/n; d=V3((0,math.cos(a),math.sin(a))); spike(tuple(V3(c)+d*R*1.02),tuple(d),r*1.05,l[i%len(l)],'go' if i%2 else 'ma',b,seg=6)
def schulter(s,k=1.,n=3,m='ma'):
    b='armU'+('R' if s>0 else 'L'); S_=V3(M_(LI.SH,s)); q=lambda x,y,z:tuple(S_+V3((x*k,y*k,z*k*s)))
    for j in range(n): h=.12*j; fin([q(-.48+.05*j,.25-h,.02+.1*j),q(.0,.46-h,.16+.12*j),q(.45-.05*j,.22-h,.05+.1*j)],[q(-.52+.05*j,-.12-h,.42+.12*j),q(0,-.05-h,.66+.12*j),q(.45-.05*j,-.1-h,.44+.12*j)],.1,m if j%2==0 else 'go',b,nu=12,nv=6,bulge=(0,.08*k,.06*k*s))
    for j in range(3): spike(q(-.25+.25*j,.36,.28),(-.35,1,.7*s),.055*k,(.5-.1*abs(j-1))*k,'go',b,seg=6)
# ---------------------------------------------------------------- Lichtschwinge
FB=basis(); FA_,FH,FT=(-.3,3.45,.35),(-.75,4.1,1.65),(-1.35,3.5,3.5); wingB(FB,0,FA_,FH); FA2,FH2,FT2=(-.25,2.9,.3),(-.8,2.6,1.2),(-1.3,1.6,2.0); wingB(FB,1,FA2,FH2)
def schwinge():
    unterleib(.8,'cl',n=7,len_=1.25); leib(.84); maske(.98,crack=1,crown=3)
    wing(0,FA_,FH,FT,(-.2,-1,-.02),1.65,nf=5,nh=9,w=.27,r=.15); wing(1,FA2,FH2,FT2,(-.25,-1,-.1),.95,nf=3,nh=5,w=.2,r=.1)
    fin([(.22,3.62,-.3),(.42,3.72,0),(.22,3.62,.3)],[(.34,2.75,-.16),(.5,2.55,0),(.34,2.75,.16)],.09,'ma','chest',nu=12,nv=8,bulge=(.1,0,0)); sph(.13,(.52,3.22,0),'gl','chest',u=14,v=10); torus(.16,.03,(.51,3.22,0),'go','chest',rot=(0,0,90),seg=18,ring=5)
    fin([(-.05,4.05,-.03),(-.35,4.75,-.02),(-1.1,5.0,0)],[(-.1,4.3,.0),(-.42,4.55,.0),(-1.08,4.96,0)],.07,'go','head',nu=12,nv=4)
    for s,n in((1,'R'),(-1,'L')):
        armteil(s,.92); schulter(s,.72,n=2); W=V3(M_(WR,s)); H_='hand'+n
        # Lichtlanzen an den Unterarmen, beide zeigen nach vorn
        X=lambda a,b,c:tuple(W+V3((a,b,c*s))); fin([X(-.55,.18,.12),X(.2,.32,.14),X(.65,.14,.1)],[X(-.55,-.08,.26),X(.2,-.12,.3),X(.65,.02,.2)],.09,'ma',H_,nu=11,nv=5); torus(.13,.035,X(.55,.02,.08),'go',H_,rot=(0,0,90),seg=16,ring=5)
        fin([X(.45,.12,.08),X(1.1,.17,.08),X(2.35,.0,.02)],[X(.45,-.12,.08),X(1.1,-.13,.08),X(2.33,-.01,.02)],.09,'gl',H_,nu=16,nv=5,edge=.1); [spike(X(.5,.1*w,.08),(.75,.7*w,.2*s),.045,.4,'go',H_,seg=5) for w in(-1,1)]
# ---------------------------------------------------------------- Lichtweber
WB=basis(); wingB(WB,0,(-.15,2.2,.3),(-.45,1.75,1.05)); wingB(WB,1,(.1,2.15,.28),(.35,1.6,.95)); wingB(WB,2,(-.3,3.4,.35),(-.75,3.95,1.0)); WB['spu']=('halo',(-.5,4.05,0))
def weber():
    unterleib(.72,'cw',n=6,len_=.8); leib(.9); maske(1.0,crack=0,crown=7)
    wing(0,(-.15,2.2,.3),(-.45,1.75,1.05),(-.95,.75,1.5),(-.3,-1,-.15),1.25,nf=4,nh=6,w=.23,r=.11); wing(1,(.1,2.15,.28),(.35,1.6,.95),(.45,.7,1.25),(.12,-1,-.1),1.05,nf=3,nh=5,w=.21,r=.1); wing(2,(-.3,3.4,.35),(-.75,3.95,1.0),(-1.05,4.3,1.75),(-.3,-.8,.45),.75,nf=2,nh=5,w=.17,r=.09)
    # Webrad als Heiligenschein, Faeden laufen zu den Haenden
    c=(-.5,4.05,0); strahlen(c,.8,20,l=(.42,.16,.24,.16),r=.045); torus(.42,.03,c,'go','spu',rot=(0,0,90),seg=28,ring=6)
    for i in range(10): a=2*math.pi*i/10; d=V3((0,math.cos(a),math.sin(a))); tube([tuple(V3(c)+d*.12),tuple(V3(c)+d*.42)],.02,'go','spu',seg=5,sub=1); tube([tuple(V3(c)+d*.42),tuple(V3(c)+d*.7)],.012,'gl','spu',seg=4,sub=1)
    surf(lambda u,v_:((lambda a,r:(.36-.2*u-.36*u*u,3.98+r*math.sin(a)*1.2-.1*u*u,r*math.cos(a)))(-.95+v_*(math.pi+1.9),(.33+.05*math.sin(u*3))*(1-.88*max(0,(u-.45)/.55)**1.6))),8,18,.03,'cw','head',smooth=60)
    fin([(-.1,3.72,-.42),(-.3,3.85,0),(-.1,3.72,.42)],[(-.85,2.1,-.6),(-1.1,1.85,0),(-.85,2.1,.6)],.03,'cw','chest',nu=16,nv=10,bulge=(-.15,0,0))
    for k in(-1,1): fin([(.32,3.55,.05*k),(.32,3.55,.27*k)],[(.62,1.1,.06*k),(.56,1.15,.24*k)],.03,'cw','chest',nu=4,nv=14,bulge=(.12,0,0)); tube([(.36,3.5,.16*k),(.56,2.3,.16*k),(.62,1.25,.15*k)],.016,'gl','chest',seg=5,sub=5)
    for s,n in((1,'R'),(-1,'L')):
        armteil(s,.92); W=V3(M_(WR,s)); H_='hand'+n; X=lambda a,b,c:tuple(W+V3((a,b,c*s)))
        fin([(.15,2.78,1.32*s),(-.1,2.75,1.3*s),(-.2,2.72,1.0*s)],[(-.1,1.3,1.4*s),(-.38,1.2,1.25*s),(-.38,1.4,1.0*s)],.025,'cw','armL'+n,nu=8,nv=9,bulge=(-.08,0,.05*s)); sph(.2,(.03,3.42,.74*s),'go','armU'+n,sc=(1.15,.8,1),u=14,v=10)
        # Lichtkugel, drei Goldringe, Fadenspulen
        c2=X(.42,.34,-.05); sph(.24,c2,'gl',H_,u=20,v=14)
        for j,ro in enumerate(((0,0,20),(60,0,-30),(-55,40,10))): torus(.36+.05*j,.02,c2,'go' if j!=1 else 'gl',H_,rot=ro,seg=28,ring=5)
        for j in range(4): a=j*1.57+.4; zack(X(.42+.2*math.cos(a),.34+.2*math.sin(a),-.05),X(.42+.55*math.cos(a),.34+.5*math.sin(a),-.2+.1*j),.016,H_,n=3,j=.7,seed=j)
# ---------------------------------------------------------------- Lichtritter
RB=basis(); wingB(RB,0,(-.35,3.5,.35),(-.85,4.05,.95))
def ritter():
    unterleib(1.05,'cl',n=10,len_=1.05); leib(1.02); maske(1.1,crack=0,crown=0)
    # Vollhelm mit Sonnenkamm, Brustpanzer, Kragen, Schossplatten
    fin([(.36,4.32,-.24),(.52,4.38,0),(.36,4.32,.24)],[(.3,4.02,-.3),(.5,4.08,0),(.3,4.02,.3)],.08,'ma','head',nu=11,nv=5,bulge=(.05,0,0)); [spike((-.02-.05*abs(i),4.3-.05*abs(i),.1*i),(-.35,1,.28*i),.06,.95-.17*abs(i),'go' if i%2 else 'ma','head',seg=6) for i in range(-3,4)]
    fin([(.3,3.68,-.45),(.55,3.75,0),(.3,3.68,.45)],[(.4,2.6,-.24),(.6,2.4,0),(.4,2.6,.24)],.12,'ma','chest',nu=16,nv=10,bulge=(.12,0,0)); fin([(.4,3.5,-.3),(.64,3.55,0),(.4,3.5,.3)],[(.5,3.2,-.05),(.72,3.05,0),(.5,3.2,.05)],.07,'go','chest',nu=11,nv=4); sph(.17,(.72,2.95,0),'gl','chest',u=16,v=11); torus(.21,.035,(.7,2.95,0),'go','chest',rot=(0,0,90),seg=20,ring=6)
    for i in range(8): a=i*math.pi/4; spike((.7,2.95+.2*math.cos(a),.2*math.sin(a)),(.25,math.cos(a),math.sin(a)),.03,.22,'go','chest',seg=5)
    with W_(bw): lathe([(.46,3.3),(.6,3.45),(.5,3.78),(.35,3.9)],(.05,0,0),'go','chest',sc=(.95,1,1.2),seg=22)
    for i in range(9): a=2*math.pi*i/9; c,q=math.cos(a),math.sin(a); fin([(.42*c-.2*q*.6,2.2,.5*q+.2*c),(.42*c+.2*q*.6,2.2,.5*q-.2*c)],[(.72*c-.1*q,1.25+.12*(i%2),.8*q+.1*c),(.72*c+.1*q,1.25+.12*(i%2),.8*q-.1*c)],.07,'ma' if i%2 else 'go','hips',nu=5,nv=8,edge=.2)
    fin([(-.2,3.7,-.5),(-.42,3.85,0),(-.2,3.7,.5)],[(-1.1,1.2,-.75),(-1.4,.9,0),(-1.1,1.2,.75)],.035,'cl','chest',nu=18,nv=12,bulge=(-.2,0,0)); [tube([(-.4,3.6,z),(-.95,2.3,z*1.3),(-1.22,1.25,z*1.5)],.018,'gl','chest',seg=5,sub=5) for z in(-.3,0,.3)]
    wing(0,(-.35,3.5,.35),(-.85,4.05,.95),(-1.3,4.75,1.7),(-.45,-.7,.45),1.0,nf=3,nh=6,w=.21,r=.11)
    for s in S2: armteil(s,1.18,gaunt=1); schulter(s,1.15)
    # Grossklinge aus Licht: Heft in der rechten Hand, Schneide nach vorn
    W=V3(WR); H_='handR'; d=V3((.62,1,.0)); d/=np.linalg.norm(d); e=V3((d[1],-d[0],0)); X=lambda t,b=0,c=0:tuple(W+V3((.08,0,.02))+d*t+e*b+V3((0,0,c)))
    tube([X(-.62),X(0),X(.38)],.06,'dk',H_,seg=9,sub=2); sph(.12,X(-.68),'go',H_,u=12,v=9); [torus(.075,.02,X(-.45+.2*k),'go',H_,rot=(0,0,math.degrees(math.atan2(d[1],d[0]))-90),seg=12,ring=5) for k in range(4)]
    fin([X(.36,-.55,-.0),X(.5,-.2),X(.52,.2),X(.36,.6)],[X(.2,-.5),X(.32,-.2),X(.32,.2),X(.18,.55)],.13,'go',H_,nu=16,nv=4,edge=.25); sph(.13,X(.42,0),'gl',H_,u=12,v=9)
    fin([X(.5,-.2),X(1.4,-.24),X(2.6,-.3),X(3.5,.1)],[X(.5,.2),X(1.4,.26),X(2.6,.32),X(3.48,.12)],.11,'gl',H_,nu=30,nv=6,edge=.08); fin([X(.5,-.09),X(1.6,-.08),X(2.7,-.02)],[X(.5,.09),X(1.6,.08),X(2.68,.0)],.17,'ma',H_,nu=18,nv=4); [spike(X(.75+.0*k,.2*w),tuple(d*.8+e*w),.05,.45,'bw',H_,seg=5) for k,w in enumerate((-1,1))]
    # Schild aus Porzellanscherben, Sonne in der Mitte
    W=V3(M_(WR,-1)); b='armLL'; Y=lambda x,y,z:tuple(W+V3((x+.3,y,z)))
    fin([Y(-.1,1.15,.5),Y(.02,.4,.72),Y(.0,-.6,.55),Y(-.05,-1.55,.02)],[Y(-.1,1.15,-.5),Y(.02,.4,-.72),Y(.0,-.6,-.55),Y(-.05,-1.55,-.02)],.11,'ma',b,nu=22,nv=12,bulge=(.2,0,0)); [tube([Y(-.06,1.18,.5*w),Y(.06,.4,.74*w),Y(.04,-.6,.57*w),Y(-.03,-1.6,.0)],.055,'go',b,seg=7,sub=6) for w in(-1,1)]; tube([Y(-.06,1.18,.5),Y(.2,1.32,0),Y(-.06,1.18,-.5)],.055,'go',b,seg=7,sub=6)
    c=Y(.34,.15,0); sph(.17,c,'gl',b,sc=(.6,1,1),u=16,v=11); torus(.25,.04,c,'go',b,rot=(0,0,90),seg=24,ring=6)
    for i in range(12): a=i*math.pi/6; o=V3((0,math.cos(a),math.sin(a))); spike(tuple(V3(c)+o*.27),tuple(o+V3((-.12,0,0))),.05,.42 if i%2 else .26,'go',b,seg=5)
    [zack(Y(.24,-.2,.1*w),Y(.02,-1.2,.12*w),.022,b,n=6,j=.5,seed=w+3) for w in(-1,1)]
# ---------------------------------------------------------------- Sternenkern
TB=basis(); SH2,EL2,WR2=(-.1,2.95,.6),(-.15,2.2,1.35),(.75,1.95,1.35)
for s,n in((1,'R'),(-1,'L')): TB['armU2'+n]=('chest',M_(SH2,s)); TB['armL2'+n]=('armU2'+n,M_(EL2,s)); TB['hand2'+n]=('armL2'+n,M_(WR2,s))
wingB(TB,0,(-.35,3.5,.4),(-1.0,4.6,1.6)); wingB(TB,1,(-.35,3.0,.38),(-1.05,2.9,1.7)); TB['stern']=('chest',(.12,3.0,0)); TB['hal2']=('halo',(-.6,4.2,0))
def titan():
    unterleib(1.3,'cl',n=13,len_=1.15); leib(1.24); maske(1.15,crack=1,crown=9)
    c=(.2,3.0,0); sph(.34,c,'gl','stern',u=26,v=18); [torus(.46+.07*j,.03,c,'go','stern',rot=r,seg=32,ring=6) for j,r in enumerate(((0,0,85),(50,0,30),(-50,20,0)))]
    for k in range(10): a=k*.628; d=V3((.25,math.cos(a),math.sin(a))); zack(tuple(V3(c)+d*.32),tuple(V3(c)+d*.85),.022,'chest',n=4,j=.8,seed=k)
    with W_(bw): lathe([(.5,3.35),(.72,3.52),(.6,3.85),(.42,4.0)],(.05,-.05,0),'go','chest',sc=(.95,1,1.25),seg=24)
    for i in range(9): a=-1.35+.3375*i; spike((.05+.6*math.cos(a),3.7,.74*math.sin(a)),(.5*math.cos(a),1,.7*math.sin(a)),.07,.6,'go','chest',seg=6)
    h=(-.6,4.2,0); strahlen(h,1.15,28,l=(1.15,.35,.65,.35),r=.065); torus(1.55,.045,h,'go','hal2',rot=(0,0,90),seg=52,ring=6)
    for i in range(12): a=i*math.pi/6+.26; d=V3((0,math.cos(a),math.sin(a))); q=V3(h)+d*1.55; e=V3((0,-d[2],d[1])); fin([tuple(q+d*.2),tuple(q+e*.13)],[tuple(q-e*.13),tuple(q-d*.2)],.09,'gl' if i%2 else 'ma','hal2',nu=3,nv=3,edge=.3)
    wing(0,(-.35,3.5,.4),(-1.0,4.6,1.6),(-1.8,5.7,3.0),(-.3,-.75,.6),2.0,nf=5,nh=9,w=.3,r=.19); wing(1,(-.35,3.0,.38),(-1.05,2.9,1.7),(-1.8,2.0,3.2),(-.35,-1,.15),1.6,nf=5,nh=8,w=.27,r=.17)
    # Schaedelguertel und Ketten
    for i in range(7): a=-1.2+.4*i; p=(.56*math.cos(a),1.95-.06*math.cos(a*2),.66*math.sin(a)); sph(.13,p,'bw','hips',sc=(1,1.1,.9),u=14,v=10); [sph(.034,(p[0]+.1*math.cos(a+w*.35),p[1]+.02,p[2]+.1*math.sin(a+w*.35)),'cb','hips',u=8,v=6) for w in(-1,1)]; loft([(p[0]*1.02,p[1]-.09,p[2]*1.02),(p[0]*1.04,p[1]-.2,p[2]*1.04)],[.07,.05],'bw','hips',seg=8)
    for k in(-1,0,1): fin([(-.35,3.6,(.3*k-.2)),(-.38,3.6,(.3*k+.2))],[(-1.3,.8+.2*abs(k),(.55*k-.12)),(-1.35,.7+.2*abs(k),(.55*k+.2))],.035,'cl' if k else 'cw','chest',nu=6,nv=14,bulge=(-.25,0,0))
    LI.SH2=SH2
    for s,n in((1,'R'),(-1,'L')):
        armteil(s,1.35,gaunt=1); schulter(s,1.35); armteil2(s,1.12,claw=1.0)
        for k in range(3): W=V3(M_(LI.WR,s)); E1=V3(M_(LI.EL,s)); p=E1+(W-E1)*(.15+.25*k); fin([tuple(p),tuple(p+(W-E1)*.2)],[tuple(p+V3((-.4,-1.0-.2*(k%2),.12*s))),tuple(p+V3((.0,-.9,.15*s)))],.025,'cw' if k%2 else 'cl','armL'+n,nu=5,nv=9,bulge=(-.08,0,.06*s))
        # Sense: langer Schaft, Lichtschneide nach vorn
        W=V3(M_(LI.WR,s)); H_='hand'+n; X=lambda x,y,z=0:tuple(W+V3((x+.08,y,z*s)))
        tube([X(-.35,-1.75),X(0,0),X(.18,1.0),X(.15,2.3)],.075,'dk',H_,seg=9,sub=6); [torus(.1,.028,X(-.02+.09*y if y>0 else .19*y,y),'go',H_,rot=(0,0,-8),seg=14,ring=5) for y in(-1.3,-.9,-.35,.35,.8,1.3,1.8)]; spike(X(-.35,-1.7),(-.2,-1,0),.1,.6,'go',H_,seg=6); sph(.2,X(.15,2.3),'go',H_,u=16,v=11); [sph(.12,X(.15,2.3,.14*w),'gl',H_,u=10,v=8) for w in(-1,1)]
        fin([X(.1,2.55),X(1.0,2.95),X(2.1,2.65),X(3.0,1.55)],[X(.2,2.1),X(1.1,2.3),X(1.95,2.05),X(2.98,1.53)],.11,'gl',H_,nu=28,nv=6,edge=.1); tube([X(-.2,2.5),X(.7,2.95),X(1.7,2.95),X(2.55,2.35),X(3.05,1.5)],.11,'bw',H_,seg=9,r2=.02,sub=7); [spike(X(.6+.55*k,2.95-.05*k*k),(.35*k-.2,1,0),.075,.55-.06*k,'bw',H_,seg=6) for k in range(4)]; fin([X(.05,2.5),X(-.55,2.75),X(-1.15,2.45)],[X(.05,2.1),X(-.5,2.35),X(-1.13,2.43)],.1,'ma',H_,nu=12,nv=5,edge=.12); spike(X(.15,2.35),(0,1,0),.1,.8,'go',H_,seg=7)
MD={'lufl':(schwinge,FB),'luwe':(weber,WB),'lurit':(ritter,RB),'lutit':(titan,TB)}
if __name__=='__main__':
    a=sys.argv[1:]; reset(); kit.BEV=.018; kit.AOD=.3; lmats(); f,Bn=MD[a[0]]; f()
    if len(a)<2: finish(a[0],Bn,size=2048 if a[0]=='lutit' else 1024,samples=6,margin=.002,lod=.2,full=.6,scale=SC); sys.exit()
    m=a[3] if len(a)>3 else 'a'; I=Matrix.Identity(4); cam,tgt,ln={'a':((12,6.5,8),(.0,2.8,0),48 if a[0]=='lutit' else 56),'k':((9,5.4,4),(.4,3.7,0),76),'s':((-11,8,9),(-.4,3.0,0),50)}[m]; preview(a[2],{b:[I] for b in Bn},cam=cam,tgt=tgt,lens=ln,spp=8,res=(520,540),mood=1)
