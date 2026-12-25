"""Geisterfahrzeuge des Lumen-Chors: python luveh.py 1..5 bild.png [a|t|f]  |  python luveh.py back a|b
1 Knochengleiter-Sarg · 2 Rippenschlitten · 3 Gebeinlaeufer · 4 Grabkoloss mit Engelsfluegeln · 5 Totenschiff (Wikingerschiff aus Gebein)"""
from lusp import *
from ktveh import legs as legM
nz=lambda v:V3(v)/np.linalg.norm(V3(v))
def schaedel(p,s,b,yaw=0,m='bw',horn=0):
    """Menschenschaedel, Blick nach +X"""
    x,y,z=p; k0=len(parts); G=Hull([(-.42,[(0,.3),(.2,.26),(.3,.05),(.24,-.15),(.1,-.22),(0,-.24)]),(-.1,[(0,.46),(.26,.4),(.4,.1),(.33,-.2),(.16,-.28),(0,-.3)]),(.22,[(0,.38),(.24,.32),(.35,.05),(.3,-.22),(.16,-.36),(0,-.38)]),(.42,[(0,.12),(.14,.1),(.22,-.02),(.2,-.25),(.12,-.4),(0,-.42)])]); G.body(m,b,sub=5)
    for w in S2: sph(.125,(.36,.03,.15*w),'cb',b,sc=(.7,1,1),u=12,v=9); sph(.06,(.41,.03,.15*w),'gl',b,u=9,v=7); tube([(.36,.16,.03*w),(.42,.18,.15*w),(.3,.12,.3*w)],.045,m,b,seg=7,sub=3); tube([(.36,-.1,.24*w),(.2,-.12,.36*w),(-.02,-.06,.38*w)],.045,m,b,seg=7,sub=3)
    spike((.42,-.06,0),(.35,-1,0),.05,.13,'cb',b,seg=5); [cyl(.026,.026,.12,(.42-.03*abs(i),-.4,.05*i),'ma',b,seg=6) for i in range(-3,4)]; tube([(.0,-.3,.3),(.3,-.55,.17),(.42,-.58,0),(.3,-.55,-.17),(.0,-.3,-.3)],.055,m,b,seg=7,sub=4)
    if horn: [spike((-.1,.36,.2*w),(-.4,1,.5*w),.08,horn,'go',b,bend=(-.15,.1,.1*w),seg=8) for w in S2]
    c,q=math.cos(yaw),math.sin(yaw)
    for o,_,_ in parts[k0:]:
        for v in o.data.vertices: a,d,h=v.co.x*s,-v.co.y*s,v.co.z*s; v.co=(x+a*c-d*q,-(z+a*q+d*c),y+h)
def fluegel(b,A,H_,T,dn,L_,nf=4,nh=8,w=.24,r=.13):
    """Ein Engelsfluegel (rechte Seite) als ein Teil"""
    A,H_,T,D=V3(A),V3(H_),V3(T),nz(dn); d1,d2=nz(H_-A),nz(T-H_); sph(r*1.25,tuple(A),'go',b,u=14,v=10); loft([tuple(A),tuple((A+H_)/2+V3((-r,r,0))),tuple(H_)],[r*.9,r*1.1,r*.8],'bw',b,seg=11); sph(r*1.1,tuple(H_),'go',b,u=14,v=10); sph(r*.65,tuple(H_+V3((r*.85,0,0))),'gl',b,u=10,v=8); loft([tuple(H_),tuple((H_+T)/2+V3((-r*.6,r*.6,0))),tuple(T)],[r*.8,r*.7,.02],'bw',b,seg=9)
    for k in range(nf): t=(k+.6)/nf; feder(A+(H_-A)*t,D+d1*.25*t,L_*(.66+.32*t),w,b,k)
    for k in range(nh): t=(k+.3)/nh; feder(H_+(T-H_)*t,D*(1-t*.75)+d2*(.2+1.2*t),L_*(1.08-.25*abs(t-.4)),w*(1.04-.3*t),b,k+1)
    for k in range(nf+nh-1): t=(k+.5)/(nf+nh-1); p=A+(H_-A)*min(1,t*2) if t<.5 else H_+(T-H_)*(t*2-1); feder(p+V3((r*.6,0,0)),D+(d1 if t<.5 else d2)*.35,L_*.42,w*.8,b,4 if k%2 else 1,lit=0)
def sarg(b,x0,x1,y,w,h,m='dk'):
    """Sechseckiger Sarg mit Goldkanten, Deckel, Kreuz aus Licht"""
    L_=x1-x0; P=[(0,.55),(.3,1.0),(1.0,.62)]
    H=Hull([(x0+L_*t,[(0,y+h),(w*k*.7,y+h),(w*k*.82,y+h*.72),(w*k,y+h*.35),(w*k*.94,y-h*.55),(w*k*.7,y-h),(0,y-h)]) for t,k in((0,.5),(.02,.6),(.26,1.0),(.3,1.0),(.98,.62),(1.0,.52))]); H.body(m,b,sub=3); H.plate(.1,4.95,0,1.95,'ma',b,th=.07*h+.02,off=.03,nu=14); H.plate(1.2,4.7,0,1.2,m,b,th=.05*h+.02,off=.09*h+.03,nu=10)
    for v in(2.0,3.0,4.0): H.plate(.12,4.93,v-.05,v+.05,'go',b,th=.07,off=.03,nu=16)
    for u in(.15,2.5,4.85): H.trim(u,0,5.0,b,w=.1,th=.08,o=.06,mat='go')
    return H
def laterne(c,r,h,b,n=8,soul=1):
    """Seelenlaterne: Goldkaefig um eine Lichtseele"""
    x,y,z=c; lathe([(.05*r,-h*.62),(r*.7,-h*.56),(r*1.1,-h*.45),(r*1.0,-h*.38)],c,'go',b,seg=24); lathe([(r*1.0,h*.38),(r*1.15,h*.44),(r*.75,h*.6),(r*.25,h*.74),(.02,h*.95)],c,'go',b,seg=24)
    for i in range(n): a=2*math.pi*i/n; q=V3((math.cos(a),0,math.sin(a))); tube([tuple(V3(c)+q*r*.95+V3((0,-h*.42,0))),tuple(V3(c)+q*r*1.18),tuple(V3(c)+q*r*.95+V3((0,h*.42,0)))],r*.07,'go' if i%2 else 'bw',b,seg=7,sub=5)
    if soul: loft([(x,y-h*.34,z),(x+.03,y-h*.05,z),(x,y+h*.18,z+.03),(x-.05,y+h*.36,z)],[r*.42,r*.66,r*.4,.02],'gl',b,seg=16)
def bahn(P,Q,b,m='cl',nu=12,nv=14,bulge=(0,0,0)): fin(P,Q,.035,m,b,nu=nu,nv=nv,bulge=bulge,edge=.5,tipth=1)
def lauf(P,l,r,b,n=4):
    """Lichtkanone: Knochenlauf zwischen Goldringen, offener Lichtkern"""
    x,y,z=P; cyl(r*.42,r*.42,l,(x+l/2,y,z),'gl',b,rot=(0,0,-90),seg=14)
    for i in range(n): u=x+l*(.12+.76*i/max(1,n-1)); torus(r*.95,r*.17,(u,y,z),'go',b,rot=(0,0,90),seg=24,ring=7)
    for a in np.arange(5)*1.257: c,q=math.cos(a),math.sin(a); tube([(x-.1*l,y+r*.6*c,z+r*.6*q),(x+l*.4,y+r*1.05*c,z+r*1.05*q),(x+l*.85,y+r*.85*c,z+r*.85*q),(x+l*1.12,y+r*1.3*c,z+r*1.3*q)],r*.2,'bw',b,seg=8,r2=r*.05,sub=5)
# ---------------------------------------------------------------- 1 Knochengleiter-Sarg
def gleiter():
    b='l1'; sarg(b,-1.9,1.7,1.35,.72,.34); schaedel((1.95,1.62,0),.85,b,horn=.75); loft([(1.2,1.5,0),(1.6,1.6,0)],[.3,.24],'bw',b,seg=12)
    for i in range(7): x=1.3-.5*i; r=.62-.05*abs(i-3); [tube([(x+.1,1.0,0),(x,.85,r*.7*s),(x-.05,1.15,(r+.3)*s),(x-.1,1.62,(r+.16)*s)],.065,'bw',b,seg=8,r2=.03,sub=5) for s in S2]; sph(.12,(x+.1,.95,0),'bw',b,u=10,v=8); spike((x+.1,.92,0),(-.4,-1,0),.07,.3,'bw',b,seg=6)
    for s in S2: tube([(1.2,1.75,.42*s),(1.45,2.35,.6*s),(1.1,2.55,.72*s)],.06,'go',b,seg=8,sub=5); sph(.11,(1.1,2.55,.72*s),'gl',b,u=10,v=8); bahn([(-1.9,1.55,.15*s),(-2.8,1.45,.25*s),(-3.7,1.2,.2*s)],[(-1.9,1.3,.55*s),(-2.8,1.0,.8*s),(-3.6,.6,.95*s)],b,'cl' if s>0 else 'cw',nu=14,nv=8,bulge=(0,.12,0)); torus(.2,.05,(-1.95,1.35,.25*s),'gl',b,rot=(0,0,90),seg=16,ring=6)
    fin([(-1.2,1.72,-.42),(-1.45,2.5,-.3),(-1.5,2.95,0)],[(-1.2,1.72,.42),(-1.45,2.5,.3),(-1.5,2.95,.01)],.1,'ma',b,nu=12,nv=8,bulge=(-.1,0,0)); strahlen((-1.5,3.0,0),.36,14,b=b,l=(.32,.16),r=.04); sph(.1,(.2,1.76,0),'gl',b,sc=(9,.35,.7),u=14,v=8); sph(.1,(.75,1.76,0),'gl',b,sc=(1,.35,4),u=14,v=8)
    fluegel('l1w',(.4,1.45,.7),(.05,2.35,1.75),(-.75,2.55,3.9),(-.65,-.45,.45),1.55,nf=4,nh=9,w=.24,r=.13)
# ---------------------------------------------------------------- 2 Rippenschlitten
def schlitten():
    b='l2'
    for s in S2:
        # Kufen: Rippenknochen mit Lichtschneide
        tube([(-2.6,.75,1.15*s),(-1.4,.42,1.25*s),(.9,.42,1.25*s),(2.3,.85,1.1*s),(2.9,1.75,.85*s),(2.55,2.3,.75*s)],.17,'bw',b,seg=11,r2=.07,sub=7); fin([(-2.4,.52,1.18*s),(-1.4,.26,1.26*s),(.9,.26,1.26*s),(2.3,.68,1.12*s)],[(-2.3,.42,1.18*s),(-1.4,.1,1.26*s),(.9,.1,1.26*s),(2.2,.5,1.12*s)],.07,'gl',b,nu=22,nv=2); [torus(.2,.05,(x,.43,1.25*s),'go',b,rot=(0,0,90),seg=16,ring=6) for x in(-1.2,-.2,.8)]
        for x in(-1.5,-.3,.9): tube([(x,.5,1.24*s),(x+.05,.95,1.0*s),(x,1.35,.55*s)],.1,'go',b,seg=9,sub=4)
        # Rippen, die sich ueber den Fahrer beugen
        for i in range(6): x=1.45-.62*i; k=1-.07*abs(i-2.5); tube([(x+.2,1.35,.1*s),(x+.1,1.45,1.0*k*s),(x-.1,2.3,1.5*k*s),(x-.35,3.2*k+.1,1.35*k*s),(x-.35,3.75*k,.85*k*s)],.12,'bw',b,seg=10,r2=.03,sub=7); torus(.15,.04,(x+.02,1.8,1.24*k*s),'go',b,rot=(20*s,0,0),seg=14,ring=5); tube([(x+.13,1.5,1.0*k*s),(x-.02,2.25,1.42*k*s),(x-.24,3.0*k+.1,1.32*k*s)],.03,'gl',b,seg=5,sub=5)
        lathe([(.08,-.3),(.28,-.1),(.3,.12),(.22,.24)],(1.8,1.75,.72*s),'go',b,seg=18); sph(.22,(1.8,2.05,.72*s),'gl',b,sc=(.8,1.4,.8),u=14,v=10); bahn([(-2.1,1.9,.2*s),(-3.0,1.75,.35*s),(-4.0,1.3,.35*s)],[(-2.1,1.4,.8*s),(-3.0,1.05,1.1*s),(-3.8,.5,1.3*s)],b,'cl' if s<0 else 'cw',nu=14,nv=9,bulge=(0,.15,0))
    for i in range(13): x=1.9-.34*i; sph(.2,(x,1.38+.03*math.sin(i),0),'bw',b,sc=(.8,.9,1.2),u=12,v=9); spike((x,1.25,0),(-.4,-1,0),.09,.4,'bw',b,seg=6)
    loft([(-2.0,1.5,0),(-1.0,1.42,0),(.4,1.42,0),(1.4,1.55,0)],[(.1,.3),(.16,.72),(.16,.75),(.12,.35)],'dk',b,seg=16); fin([(-.9,1.6,-.6),(-1.3,2.5,-.5),(-1.45,3.1,0)],[(-.9,1.6,.6),(-1.3,2.5,.5),(-1.45,3.1,.01)],.12,'ma',b,nu=13,nv=8,bulge=(-.15,0,0)); strahlen((-1.5,3.25,0),.42,16,b=b,l=(.36,.18),r=.045); schaedel((2.35,1.75,0),1.05,b,horn=.9)
    for s in S2: tube([(1.35,1.6,.3*s),(1.5,2.3,.5*s),(1.2,2.55,.68*s)],.06,'go',b,seg=8,sub=5)
# ---------------------------------------------------------------- 3 Gebeinlaeufer
def lbein(k,K,F,r):
    a,s,f=k+'a',k+'s',k+'f'; K,F=V3((*K,0)),V3((*F,0)); d=nz(K); n=V3((-d[1],d[0],0)); e=nz(F-K); m=V3((-e[1],e[0],0)); m=m if m[0]>0 else -m
    sph(r*1.3,(0,0,0),'go',a,u=16,v=11); sph(r*.8,(r*.75,.05,0),'gl',a,u=12,v=9)
    for w in S2: tube([(0,0,.35*r*w),tuple(K*.5+n*r*.35+V3((0,0,r*.75*w))),tuple(K+V3((0,0,.3*r*w)))],r*.42,'bw',a,seg=10,sub=5)
    tube([(0,0,0),tuple(K)],r*.26,'gl',a,seg=8,sub=2); fin([tuple(d*r*.2+n*r*1.0),tuple(K*.45+n*r*1.55),tuple(K*.98+n*r*.7)],[tuple(d*r*.4+n*r*.3+V3((0,0,.01))),tuple(K*.5+n*r*.7),tuple(K*.98)],r*.9,'ma',a,nu=12,nv=5,edge=.3); [torus(r*.85,r*.13,tuple(K*t),'go',a,rot=(0,0,math.degrees(math.atan2(d[1],d[0]))-90),seg=18,ring=6) for t in(.28,.75)]
    sph(r*.95,tuple(K),'bw',s,u=14,v=10); torus(r*.8,r*.16,tuple(K),'gl',s,rot=(90,0,0),seg=18,ring=6); spike(tuple(K+n*r*.6),tuple(n-d*.2),r*.4,r*1.9,'go',s,seg=7)
    q=lambda t,o=0:tuple(K+(F-K)*t+m*o); loft([tuple(K),q(.2,r*.25),q(.6,r*.05),tuple(F)],[(r*.62,r*.5),(r*.8,r*.62),(r*.44,r*.4),(r*.5,r*.5)],'bw',s,seg=12); fin([q(.0,r*1.2),q(.3,r*1.5),q(.75,r*.8),q(.98,r*.4)],[q(.02,r*.4),q(.3,r*.55),q(.75,r*.3),q(.98,r*.1)],r*.7,'ma',s,nu=14,nv=5,edge=.2); tube([q(.05,-r*.7),q(.5,-r*.75),q(.92,-r*.4)],r*.13,'gl',s,seg=6,sub=4)
    sph(r*.6,tuple(F),'go',f,u=12,v=9)
    for g in(-.75,-.25,.25,.75,3.14): c,z=math.cos(g),math.sin(g); tube([tuple(F),tuple(F+V3((r*1.0*c,r*.1,r*1.0*z))),tuple(F+V3((r*2.0*c,-r*.62,r*2.0*z)))],r*.26,'bw',f,seg=8,r2=.02,sub=5)
def laeufer():
    b='l3'; loft([(-2.2,3.3,0),(-1.3,3.35,0),(.3,3.4,0),(1.6,3.45,0),(2.2,3.55,0)],[(.4,.6),(.62,1.0),(.66,1.1),(.55,.85),(.3,.42)],'dk',b,seg=20); [sph(.27,(2.3-.42*i,4.05-.02*abs(i-5),0),'bw',b,sc=(.8,.9,1.1),u=12,v=9) for i in range(11)]; [spike((2.3-.42*i,4.15,0),(-.55,1,0),.12,.6+.25*math.sin(i*.35),'bw',b,seg=7) for i in range(11)]
    for s in S2:
        for i in range(8): x=1.75-.5*i; k=1-.05*abs(i-3); tube([(x+.1,4.0,.12*s),(x,3.95,.95*k*s),(x-.05,3.3,1.42*k*s),(x+.05,2.6,1.05*k*s),(x+.2,2.4,.25*s)],.11,'bw',b,seg=9,r2=.05,sub=6)
        fin([(1.8,3.9,.6*s),(.4,4.15,.95*s),(-1.6,3.95,.75*s)],[(1.7,3.3,1.15*s),(.4,3.3,1.62*s),(-1.6,3.3,1.2*s)],.12,'ma',b,nu=16,nv=6,bulge=(0,.05,.15*s)); tube([(1.7,3.28,1.2*s),(.4,3.26,1.68*s),(-1.6,3.27,1.26*s)],.05,'go',b,seg=7,sub=6); bahn([(-.9,3.2,1.55*s),(.2,3.15,1.66*s),(1.1,3.2,1.5*s)],[(-1.0,1.4,1.7*s),(.2,1.0,1.75*s),(1.1,1.5,1.6*s)],b,'cl',nu=14,nv=12,bulge=(0,0,.12*s)); tube([(.2,2.9,1.78*s),(.2,1.6,1.84*s)],.05,'gl',b,seg=6,sub=2); tube([(-.25,2.4,1.78*s),(.65,2.4,1.78*s)],.045,'gl',b,seg=6,sub=2)
    loft([(-1.6,2.95,0),(0,2.85,0),(1.4,3.0,0)],[(.2,.4),(.4,.75),(.2,.4)],'li',b,seg=16)
    # Schwanz aus Wirbeln, Hals und Rossschaedel
    for i in range(8): x=-2.3-.38*i; sph(.24-.02*i,(x,3.35-.05*i+.02*i*i,0),'bw','l3t',sc=(.9,.9,1.05),u=11,v=8); spike((x,3.45-.05*i+.02*i*i,0),(-.6,1,0),.09,.42-.03*i,'bw','l3t',seg=6)
    spike((-5.2,4.05,0),(-1,.5,0),.14,1.0,'gl','l3t',seg=7); torus(.3,.05,(-5.15,4.02,0),'go','l3t',rot=(0,0,115),seg=18,ring=6)
    N=[(2.1,3.7,0),(2.8,4.3,0),(3.3,5.0,0),(3.75,5.4,0)]; [ (sph(.27-.015*i,tuple(cr([V3(q) for q in N],i*.42)),'bw','l3h',sc=(1,.95,1.15),u=12,v=9),spike(tuple(cr([V3(q) for q in N],i*.42)+V3((-.18,.1,0))),(-1,.6,0),.11,.65,'go' if i%2 else 'bw','l3h',seg=6)) for i in range(8)]; tube(N,.13,'li','l3h',seg=9,sub=6)
    G=Hull([E(3.4,5.45,.3,.4,.36),E(3.85,5.5,.42,.42,.46),E(4.4,5.25,.3,.3,.33),E(5.0,4.9,.2,.2,.22),E(5.5,4.6,.2,.18,.24),E(5.75,4.45,.1,.12,.14)]); G.body('bw','l3h',sub=5); [spike((3.6-.1*i,5.85,.12*(i-1.5)),(-.55+.1*i,1,.35*(i-1.5)),.08,1.0-.12*abs(i-1.5),'go','l3h',seg=7) for i in range(4)]
    for s in S2: sph(.17,(4.1,5.5,.36*s),'cb','l3h',sc=(1.3,1,.6),u=14,v=10); sph(.09,(4.14,5.5,.43*s),'gl','l3h',u=10,v=8); tube([(5.0,4.72,.2*s),(4.4,4.75,.32*s),(3.7,5.05,.38*s)],.07,'bw','l3h',seg=8,sub=4); [spike((4.6+.16*i,4.78-.07*i,.2*s),(0,-1,0),.045,.16,'ma','l3h',seg=5) for i in range(6)]; [bahn([(2.6+.35*i,4.3+.45*i,.1*s),(2.2+.35*i,3.9+.4*i,.4*s)],[(2.4+.35*i,4.4+.45*i,.08*s),(2.0+.35*i,3.5+.4*i,.5*s)],'l3h','cw',nu=6,nv=3) for i in range(2)]
    # Blitzbogen-Kanone
    b='l3r'; X,Y=-.3,4.45; lathe([(.8,-.3),(.95,-.1),(.8,.12),(.4,.3)],(X,Y,0),'go',b,seg=26); loft([(X,Y,0),(X-.05,Y+.7,0),(X+.1,Y+1.1,0)],[(.4,.45),(.34,.4),(.3,.32)],'dk',b,seg=14); [tube([(X,Y+.1,.4*s),(X-.2,Y+.8,.75*s),(X+.2,Y+1.25,.42*s)],.1,'bw',b,seg=9,sub=5) for s in S2]
    laterne((X-.25,Y+1.35,0),.48,1.35,b,8); lauf((X+.35,Y+1.2,0),1.7,.34,b,4)
    for w in(-1,1): tube([(X+1.6,Y+1.2+.3*w,0),(X+2.5,Y+1.2+.75*w,0),(X+3.3,Y+1.2+.35*w,0)],.12,'go',b,seg=9,r2=.02,sub=6); zack((X+2.1,Y+1.2+.1*w,0),(X+3.1,Y+1.2+.35*w,0),.035,b,n=5,j=.5,seed=w)
    lbein('l3l',(1.5,.55),(2.35,-3.0),.32)
# ---------------------------------------------------------------- 4 Grabkoloss
def grab():
    b='l4'; H=sarg(b,-3.4,3.1,2.5,2.0,1.05)
    # liegende Koenigsfigur auf dem Deckel vorn: Maske und gefaltete Haende
    maske(2.3,crack=1,crown=7,c=(2.6,3.55,0)) if 0 else None; schaedel((3.35,2.75,0),1.6,b,horn=1.3); [spike((3.1,2.1+.3*i,(1.0+.1*i)*s),(.8,.1,.7*s),.16,1.0,'go',b,seg=7) for i in range(3) for s in S2]
    for s in S2:
        for i in range(5): x=-2.5+1.1*i; w=1.98-.13*abs(i-1)-(.12*max(0,i-2)); tube([(x,3.5,(w-.45)*s),(x,3.3,(w+.02)*s),(x,2.3,(w+.2)*s),(x,1.55,(w-.3)*s)],.15,'bw',b,seg=9,sub=6); schaedel((x+.55,2.75,(w+.02)*s),.62,b,yaw=1.57*s)
        for i in range(4): x=-2.0+1.1*i; laterne((x+.0,1.05,(1.55-.08*abs(i-1))*s),.24,.8,b,6)
        tube([(-3.2,1.62,1.0*s),(-.8,1.45,1.85*s),(2.6,1.62,1.2*s)],.1,'gl',b,seg=8,sub=8); bahn([(-3.3,2.9,.3*s),(-4.4,2.7,.5*s),(-5.6,2.1,.4*s)],[(-3.3,1.9,1.1*s),(-4.4,1.4,1.6*s),(-5.4,.8,1.7*s)],b,'cl' if s>0 else 'cw',nu=15,nv=10,bulge=(0,.2,0))
        [spike((-2.8+1.0*i,3.5,.95*s),(-.3,1,.5*s),.13,.75,'go',b,seg=7) for i in range(6)]
    strahlen((-3.3,4.3,0),1.05,24,b=b,l=(.9,.4,.6,.4),r=.09); fin([(-3.0,3.4,-.9),(-3.25,4.4,-.6),(-3.3,5.0,0)],[(-3.0,3.4,.9),(-3.25,4.4,.6),(-3.3,5.0,.01)],.14,'ma',b,nu=12,nv=8,bulge=(-.1,0,0))
    fluegel('l4w',(-1.2,3.3,1.75),(-1.8,5.6,3.3),(-3.1,6.7,6.4),(-.5,-1,.25),3.3,nf=5,nh=11,w=.5,r=.26); fluegel('l4v',(-1.9,2.9,1.7),(-2.7,3.4,3.1),(-3.9,2.9,5.0),(-.6,-1,.15),2.1,nf=4,nh=7,w=.38,r=.18)
    # Turm: Seelenlaterne mit Doppelkanone
    b='l4r'; X,Y=-.1,3.75; lathe([(1.35,-.35),(1.55,-.1),(1.35,.2),(.7,.4)],(X,Y,0),'go',b,seg=30); torus(1.35,.07,(X,Y+.22,0),'gl',b,seg=32,ring=6); laterne((X-.4,Y+1.6,0),.9,2.5,b,10)
    for s in S2: loft([(X-.2,Y+.3,.9*s),(X-.1,Y+1.0,1.15*s),(X+.3,Y+1.35,.8*s)],[(.34,.24),(.3,.24),(.25,.22)],'ma',b,seg=12); lauf((X+.5,Y+1.25,.78*s),2.2,.36,b,5); schaedel((X+.55,Y+1.75,.78*s),.6,b,horn=.4)
    fin([(X+.4,Y+.4,-.5),(X+.9,Y+.8,0),(X+.4,Y+.4,.5)],[(X+.4,Y+1.9,-.35),(X+.8,Y+2.0,0),(X+.4,Y+1.9,.35)],.12,'ma',b,nu=10,nv=8,bulge=(.1,0,0)); sph(.2,(X+.95,Y+1.3,0),'gl',b,u=14,v=10)
# ---------------------------------------------------------------- 5 Totenschiff
def schiff():
    b='l5'; m='dk'
    X=[(-6.2,4.3,.12,.25),(-5.2,3.3,.75,.75),(-3.2,2.55,1.65,1.1),(0,2.3,2.05,1.25),(3.2,2.55,1.65,1.1),(5.2,3.3,.75,.75),(6.2,4.3,.12,.25)]
    H=Hull([(x,[(0,y-.1),(w*.6,y),(w,y+.55*h),(w*.98,y-.05*h),(w*.72,y-.75*h),(w*.3,y-1.15*h),(0,y-1.3*h)]) for x,y,w,h in X]); H.body(m,b,sub=5)
    # Klinkerplanken aus Gebein, Reling, Kiel
    for k,v in enumerate((2.05,2.6,3.2,3.8,4.4)): H.plate(.25,5.75,v,v+.42,'bw' if k%2==0 else 'dk',b,th=.13,off=.02+.03*(4-k),nu=30)
    H.plate(.15,5.85,1.85,2.1,'go',b,th=.16,off=.08,nu=30); tube([(-6.0,3.7,0),(-4.4,1.9,0),(-2.0,.95,0),(2.0,.95,0),(4.4,1.9,0),(6.0,3.7,0)],.2,'bw',b,seg=10,sub=8); tube([(-5.4,2.75,0),(-3.4,1.15,0),(0,.62,0),(3.4,1.15,0),(5.4,2.75,0)],.09,'gl',b,seg=8,sub=8); H.plate(1.0,5.0,.0,.95,'bw',b,th=.06,off=.03,nu=20)
    for s in S2:
        # Schildreihe
        for i in range(8):
            x=-3.5+i; u=3+x/3.2 if abs(x)<=3.2 else 3+x/3.2; p=H.S(3+x/3.15,2.05,s); q=(x,p[1]+.05,p[2]+.17*s); lathe([(.02,.22),(.16,.2),(.2,.1),(.5,.06),(.56,0),(.5,-.05),(.02,-.05)],q,('ma','cl','go')[i%3],b,rot=(90*s,0,0),seg=22); torus(.53,.05,(q[0],q[1],q[2]+.03*s),'go',b,rot=(90,0,0),seg=24,ring=6); [tube([(q[0]+.15*math.cos(a),q[1]+.15*math.sin(a),q[2]+.12*s),(q[0]+.48*math.cos(a),q[1]+.48*math.sin(a),q[2]+.07*s)],.025,'gl' if i%3==0 else 'go',b,seg=5,sub=1) for a in np.arange(4)*1.57+.4*(i%2)]
        for i in range(9): p=H.S(1.4+.4*i,2.0,s); tube([tuple(p),tuple(p+V3((-.05,.7,.12*s))),tuple(p+V3((-.15,1.2,-.05*s)))],.08,'bw',b,seg=7,r2=.02,sub=4) if i%2==0 else None
        [laterne((x,y,z*s),.26,.85,b,6) for x,y,z in((4.4,3.7,1.2),(-4.4,3.7,1.2))]; bahn([(-5.6,4.2,.1*s),(-6.8,3.9,.3*s),(-8.2,3.1,.2*s)],[(-5.4,3.2,.5*s),(-6.7,2.6,1.0*s),(-8.0,1.6,1.1*s)],b,'cw' if s>0 else 'cl',nu=15,nv=9,bulge=(0,.2,0))
    # Drachenbug: Wirbelhals mit Drachenschaedel, Heck gerollt
    N=[(5.6,3.7,0),(6.5,4.7,0),(6.7,5.9,0),(7.1,6.9,0)]; tube(N,.32,'bw',b,seg=12,r2=.26,sub=7)
    for i in range(10): t=.2+i*.3; p=cr([V3(q) for q in N],t); d=nz(cr([V3(q) for q in N],t+.05)-p); torus(.4-.012*i,.09,tuple(p),'go' if i%3==0 else 'bw',b,rot=(0,0,math.degrees(math.atan2(d[1],d[0]))-90),seg=18,ring=6); spike(tuple(p+V3((-d[1],d[0],0))*.3),(-d[1]-.2,d[0]*1.0,0),.14,.75,'bw',b,seg=7)
    G=Hull([E(6.6,7.05,.4,.4,.5),E(7.1,7.15,.5,.4,.6),E(7.8,6.95,.34,.28,.42),E(8.6,6.65,.24,.2,.3),E(9.1,6.5,.26,.18,.32),E(9.4,6.4,.12,.12,.18)]); G.body('bw',b,sub=5); J=Hull([E(6.8,6.6,.12,.24,.42),E(7.8,6.2,.08,.2,.36),E(8.7,5.85,.05,.14,.24),E(9.0,5.75,.03,.08,.12)]); J.body('bw',b,sub=4); sph(.3,(7.7,6.55,0),'gl',b,sc=(2,.6,.8),u=16,v=10)
    for s in S2:
        sph(.2,(7.35,7.2,.48*s),'cb',b,sc=(1.3,.9,.6),u=14,v=10); sph(.11,(7.4,7.2,.56*s),'gl',b,u=10,v=8); tube([(6.8,7.4,.35*s),(6.0,7.9,.75*s),(5.5,8.8,.85*s)],.17,'go',b,seg=10,r2=.02,sub=6); [spike(tuple(G.S(2.0+.42*i,4.1,s)),(0,-1,.1*s),.06,.34 if i%2 else .24,'ma',b,seg=6) for i in range(7)]; [spike(tuple(J.S(1.1+.35*i,1.2,s)),(.1,1,.1*s),.05,.24,'ma',b,seg=6) for i in range(5)]
        [spike((6.7-.1*k,7.2-.3*k,.5*s),(-1,.3-.2*k,.6*s),.11,.8-.12*k,'bw',b,seg=7) for k in range(3)]
    A=np.arange(15)*.42; tube([(-5.8,3.8,0),(-6.6,4.9,0),(-6.7,6.1,0)]+[(-6.05+(.75-.045*i)*math.cos(2.9-a),6.35+(.75-.045*i)*math.sin(2.9-a),0) for i,a in enumerate(A)],.26,'bw',b,seg=11,r2=.09,sub=4); sph(.24,(-6.05,6.35,0),'gl',b,u=14,v=10)
    # Mast mit Rahsegel, darauf der Sonnenschaedel
    tube([(-1.7,2.4,0),(-1.7,6.0,0),(-1.75,9.6,0)],.24,'bw',b,seg=12,r2=.16,sub=5); [torus(.28-.02*i,.07,(-1.7,3.6+1.4*i,0),'go',b,seg=20,ring=6) for i in range(5)]; tube([(-1.5,9.0,-3.0),(-1.45,9.15,0),(-1.5,9.0,3.0)],.14,'bw',b,seg=10,sub=6); schaedel((-1.7,10.0,0),.9,b,horn=.7); strahlen((-1.95,10.05,0),.75,18,b=b,l=(.55,.25),r=.06)
    fin([(-1.35,9.0,-2.9),(-1.2,9.1,0),(-1.35,9.0,2.9)],[(-1.0,4.9,-2.5),(-.9,4.6,0),(-1.0,4.9,2.5)],.05,'cw',b,nu=30,nv=22,bulge=(1.0,0,0),edge=.7,tipth=1)
    sv=lambda y,z:(-.86+1.02*(1-abs(y-6.9)/3.4)*(1-(z/3.4)**2)*.93-.1,y,z)
    for z in(-1.9,1.9): tube([sv(8.8,z*1.1),sv(7.8,z*1.1),sv(6.4,z),sv(5.1,z*.95)],.05,'gl',b,seg=6,sub=5)
    R_=1.05; tube([sv(6.95+R_*math.cos(a),R_*math.sin(a)) for a in np.arange(17)*math.pi/8],.075,'gl',b,seg=7,sub=2); [tube([sv(6.95+1.2*math.cos(a),1.2*math.sin(a)),sv(6.95+(1.75 if i%2 else 1.5)*math.cos(a),(1.75 if i%2 else 1.5)*math.sin(a))],.06,'gl',b,seg=6,r2=.015,sub=2) for i,a in enumerate(np.arange(12)*math.pi/6)]; [tube([sv(7.55,0),sv(6.95,0),sv(6.3,0)],.08,'gl',b,seg=6,sub=3),tube([sv(7.15,-.45),sv(7.15,0),sv(7.15,.45)],.07,'gl',b,seg=6,sub=3)]
    for s in S2: tube([(-1.75,9.4,0),(-3.4,5.5,.8*s),(-4.6,3.4,1.0*s)],.035,'cw',b,seg=5,sub=3); tube([(-1.75,9.4,0),(1.8,6.0,.7*s),(4.5,3.4,1.0*s)],.035,'cw',b,seg=5,sub=3)
    # Ruder: ein Teil, wird sechsmal je Seite gesetzt
    b='l5o'; tube([(0,.25,-.7),(0,0,0),(-.1,-.75,1.6),(-.2,-1.5,3.1)],.085,'bw',b,seg=9,sub=5); fin([(-.05,-1.25,2.6),(.18,-1.7,3.35),(.0,-2.1,4.1)],[(-.35,-1.25,2.6),(-.6,-1.7,3.35),(-.3,-2.1,4.1)],.08,'ma',b,nu=10,nv=4); tube([(-.2,-1.35,2.75),(-.17,-1.95,3.95)],.035,'gl',b,seg=6,sub=2); torus(.14,.04,(0,0,0),'go',b,rot=(90,0,0),seg=14,ring=6)
    # Turm vor dem Mast: Zwillingskanone, dahinter Seelenmoerser
    b='l5r'; X,Y=1.5,3.0; lathe([(1.25,-.6),(1.4,-.1),(1.2,.25),(.6,.45)],(X,Y,0),'go',b,seg=30); torus(1.2,.07,(X,Y+.27,0),'gl',b,seg=30,ring=6); loft([(X-.3,Y+.3,0),(X-.2,Y+.95,0),(X+.3,Y+1.3,0)],[(.7,.8),(.6,.75),(.4,.5)],'dk',b,seg=16)
    for s in S2: tube([(X-.4,Y+.3,.85*s),(X-.5,Y+1.0,1.15*s),(X+.2,Y+1.4,.75*s)],.14,'bw',b,seg=9,sub=5); lauf((X+.4,Y+1.15,.62*s),2.5,.34,b,5)
    schaedel((X+.6,Y+1.75,0),1.15,b,horn=.9); lathe([(.35,-.5),(.55,-.2),(.52,.5),(.42,.9),(.6,1.1),(.42,1.12),(.3,.7)],(X-.55,Y+1.55,0),'go',b,rot=(0,0,-24),seg=24); sph(.36,(X-.12,Y+2.55,0),'gl',b,u=16,v=11); [spike((X-.1+.52*math.cos(a),Y+2.6-.2*math.cos(a),.52*math.sin(a)),(.3+.6*math.cos(a),1,.6*math.sin(a)),.09,.6,'bw',b,seg=6) for a in np.arange(8)*.785]
MODELS={'1':(gleiter,{'l1':1,'l1w':'m'}),'2':(schlitten,{'l2':1}),'3':(laeufer,{'l3':1,'l3t':1,'l3h':1,'l3r':1}),'4':(grab,{'l4':1,'l4w':'m','l4v':'m','l4r':1}),'5':(schiff,{'l5':1,'l5o':'o','l5r':1})}
LEG={'3':('l3l',[(1.55,1.0,40),(-1.5,1.0,140)],3.15)}
OAR=[(-3.0+1.2*i,2.75,2.0-.06*abs(i-2.5)**2) for i in range(6)]
if __name__=='__main__':
    reset(); kit.BEV=.022; kit.AOD=.5; lmats(); [kit.MATS.setdefault(k,kit.MATS[v]) for k,v in(('gm','cb'),('st','go'),('bo','bw'))]; a=sys.argv[1:]; I=Matrix.Identity(4); w=a[0]; MI=Matrix.Diagonal((1,1,-1,1))
    if w=='back':
        PT=[]
        for q in('123' if a[1]=='a' else '45'): MODELS[q][0](); PT+=list(MODELS[q][1])
        if a[1]=='a': PT+=['l3l'+x for x in'asf']
        finish('luv'+a[1],{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in PT}},size=2048,samples=6,groups=PT,margin=.002,lod=.36); sys.exit()
    f,g=MODELS[w]; f(); T_=lambda p:Matrix.Translation((p[0],p[1],p[2])); inst={k:[I] if v==1 else [I,MI] if v=='m' else [q@T_(p) for p in OAR for q in(I,MI)] for k,v in g.items()}
    if w in LEG: inst.update(legM(*LEG[w]))
    big={'1':.8,'2':.85,'3':1.15,'4':1.5,'5':2.1}[w]; cam={'a':(12,9,13),'t':(-8,16,11),'f':(16,6,8)}[a[2] if len(a)>2 else 'a']; preview(a[1],inst,cam=tuple(c*big for c in cam),tgt=(0,2.4*big,0),lens=50,spp=12,res=(700,520),mood=1)
