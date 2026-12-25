"""Rostfront, Lumen: python rtlu.py 1|2 bild.png [a|t|f]  |  python rtlu.py back
1 Blitzwandler (gefangene Sonne zwischen Knochenringen) · 2 Todesengel (gefluegelter Engel ueber einer Lichtkanone)"""
from luveh import *
def wandler():
    b='q1'
    # Gestell: drei Gebeinpfeiler tragen eine Krone, darin schwebt der Kern
    loft([(0,.55,0),(0,1.0,0),(0,1.5,0)],[(.35,.35),(.8,.8),(1.1,1.1)],'dk',b,seg=22); lathe([(1.0,-.15),(1.45,-.05),(1.5,.12),(1.2,.25),(.5,.32)],(0,1.55,0),'go',b,seg=32); torus(1.25,.06,(0,1.79,0),'gl',b,seg=34,ring=6)
    spike((0,.65,0),(0,-1,0),.3,.75,'gl',b,seg=9)
    for k in range(4):
        a=k*1.5708+.785; c,q=math.cos(a),math.sin(a); tube([(1.1*c,1.7,1.1*q),(1.95*c,2.5,1.95*q),(2.1*c,3.7,2.1*q),(1.45*c,5.0,1.45*q),(.5*c,5.75,.5*q)],.2,'bw',b,seg=11,r2=.07,sub=7); [torus(.21-.02*i,.05,(p[0]*c,p[1],p[0]*q),'go',b,seg=16,ring=6) for i,p in enumerate(((1.75,2.25),(2.12,3.4),(1.75,4.55)))]
        schaedel((1.75*c,2.05,1.75*q),.62,b,yaw=a); [spike((2.08*c,2.9+.55*i,2.08*q),(c,.45,q),.09,.55-.05*i,'bw',b,seg=6) for i in range(3)]
        d=a+.785; e,f=math.cos(d),math.sin(d); bahn([(.9*e-.45*f,1.5,.9*f+.45*e),(1.25*e,1.45,1.25*f),(.9*e+.45*f,1.5,.9*f-.45*e)],[(1.0*e-.6*f,-.15-.2*(k%2),1.0*f+.6*e),(1.6*e,-.35,1.6*f),(1.0*e+.6*f,.0,1.0*f-.6*e)],b,'cl' if k%2 else 'cw',nu=12,nv=10,bulge=(.1*e,0,.1*f))
    # Krone aus Strahlen
    lathe([(.55,-.1),(.7,.0),(.6,.2),(.2,.35)],(0,5.75,0),'go',b,seg=24); [spike((.6*math.cos(a),5.85,.6*math.sin(a)),(.55*math.cos(a),1,.55*math.sin(a)),.08,.95 if i%2 else .6,'go' if i%2 else 'ma',b,seg=6) for i,a in enumerate(np.arange(10)*.628)]; sph(.24,(0,6.2,0),'gl',b,u=14,v=10)
    # Kern mit zwei Ringen, dreht sich als Turm mit und zielt
    b='q1r'; C=(0,3.6,0); sph(.78,C,'gl',b,u=26,v=18); [zack((0,3.6,0),(1.0*math.cos(a)*math.cos(e),3.6+1.0*math.sin(e),1.0*math.sin(a)*math.cos(e)),.035,b,n=4,j=.4,seed=i) for i,(a,e) in enumerate(((.5,.6),(1.9,-.5),(3.1,.7),(4.3,-.3),(5.4,.4)))]
    torus(1.18,.1,C,'go',b,rot=(0,0,90),seg=44,ring=7); torus(1.42,.075,C,'bw',b,rot=(62,0,0),seg=44,ring=7); [spike((0,3.6+1.22*math.cos(a),1.22*math.sin(a)),(0,math.cos(a),math.sin(a)),.06,.3,'ma',b,seg=6) for a in np.arange(12)*.5236]
    lauf((.95,3.6,0),1.35,.27,b,3)
def engel():
    b='q2'
    # Unterleib: Lichtsaeule mit Wirbeln, zerrissene Schleppe
    P=[(.1,4.4,0),(-.1,3.6,0),(-.5,2.7,0),(-1.2,1.9,0),(-2.2,1.3,0),(-3.4,1.0,0)]; loft(P,[.62,.6,.5,.36,.22,.03],'li',b,seg=16,sub=6)
    for i in range(12): t=.2+.38*i; p=cr([V3(q) for q in P],t); d=nz(cr([V3(q) for q in P],t+.05)-p); r=.66-.045*i; torus(r,r*.17,tuple(p),'bw',b,rot=(0,0,math.degrees(math.atan2(d[1],d[0]))-90),seg=20,ring=6); u=V3((-d[1],d[0],0)); u=u if u[0]<0 else -u; spike(tuple(p+u*r*.9),tuple(u+d*.5),r*.24,r*1.3,'bw' if i%2 else 'go',b,seg=6)
    for s in S2:
        for k in range(3): z=.35+.3*k; bahn([(.35-.35*k,4.3,z*s),(-.3-.5*k,3.4,(z+.25)*s),(-1.2-.5*k,2.4,(z+.3)*s)],[(-.2-.4*k,4.0,(z+.3)*s),(-1.1-.5*k,2.6,(z+.8)*s),(-2.9-.45*k,.9-.2*k,(z+.6)*s)],b,('cl','cw','cl')[k],nu=13,nv=8,bulge=(-.15,.1,.15*s))
    # Brustkorb mit Sonne, Porzellanpanzer
    loft([(.05,4.3,0),(.12,5.0,0),(.05,5.8,0),(0,6.4,0)],[(.5,.62),(.72,.95),(.8,1.12),(.45,.7)],'dk',b,seg=20); sph(.36,(.72,5.35,0),'gl',b,u=18,v=13); torus(.46,.08,(.72,5.35,0),'go',b,rot=(0,0,82),seg=26,ring=7)
    for i in range(6):
        for s in S2: y=4.65+.27*i; w=.8+.32*math.sin((i+1)*.5); tube([(-.6,y+.15,.12*s),(-.35,y+.1,w*s),(.4,y-.02,(w-.02)*s),(.86,y-.12,.4*s)],.085,'bw',b,seg=9,r2=.05,sub=6)
    for s in S2:
        for j in range(3): h=.2*j; fin([(-.55,6.65-h,(.75+.12*j)*s),(.0,6.95-h,(1.1+.15*j)*s),(.6,6.6-h,(.8+.12*j)*s)],[(-.6,6.15-h,(1.3+.15*j)*s),(0,6.2-h,(1.75+.15*j)*s),(.6,6.1-h,(1.3+.15*j)*s)],.13,'ma' if j%2==0 else 'go',b,nu=13,nv=6,bulge=(0,.12,.08*s)); spike((-.25+.25*j,6.85,1.2*s),(-.35,1,.6*s),.08,.7-.1*j,'go',b,seg=7)
    # Kopf: Schaedel unter der Kapuze, Strahlenkranz
    loft([(0,6.4,0),(.15,6.9,0)],[.28,.24],'bw',b,seg=12); schaedel((.35,7.25,0),1.25,b); fin([(.75,6.7,-.55),(.45,7.9,-.55),(.5,8.05,0)],[(-.5,6.4,-.7),(-.75,7.6,-.4),(-.7,7.9,0)],.08,'cl',b,nu=14,nv=8,bulge=(-.1,.1,-.15)); fin([(.75,6.7,.55),(.45,7.9,.55),(.5,8.05,0)],[(-.5,6.4,.7),(-.75,7.6,.4),(-.7,7.9,0)],.08,'cl',b,nu=14,nv=8,bulge=(-.1,.1,.15)); strahlen((-.75,7.6,0),1.05,28,b=b,l=(.85,.35,.55,.35),r=.075)
    fluegel('q2w',(-.35,6.1,.55),(-1.0,7.6,2.2),(-2.2,8.3,5.4),(-.45,-1,.25),2.9,nf=5,nh=11,w=.46,r=.22); fluegel('q2v',(-.35,5.3,.5),(-1.1,5.2,1.9),(-2.2,4.3,3.9),(-.55,-1,.15),2.0,nf=4,nh=7,w=.36,r=.16)
    # Beide Arme fuehren die lange Lichtkanone (Turm)
    b='q2r'; Y=5.0; lauf((1.4,Y-.1,0),3.3,.36,b,6); loft([(-.1,Y-.1,0),(.7,Y-.1,0),(1.5,Y-.1,0)],[(.2,.2),(.42,.36),(.36,.32)],'ma',b,seg=14); laterne((.55,Y+.45,0),.26,.9,b,6); schaedel((1.75,Y+.3,0),.7,b,horn=.5); fin([(1.2,Y-.35,.02),(2.6,Y-.75,.02),(4.0,Y-.4,.02)],[(1.6,Y-.45,.02),(2.7,Y-1.35,.02),(3.7,Y-.6,.02)],.09,'ma',b,nu=14,nv=5,edge=.15)
    for s in S2:
        E_,W_2=(.25,4.75,1.55*s),((.75 if s>0 else 2.0),Y-.25,.3*s); tube([(-.05,6.2,1.15*s),(.0,5.4,1.55*s),E_],.17,'bw',b,seg=10,r2=.14,sub=5); sph(.21,E_,'go',b,u=13,v=9); [tube([E_,tuple((V3(E_)+V3(W_2))/2+V3((0,-.1+.12*q,.12*s))),W_2],.085,'bw',b,seg=8,sub=4) for q in(0,1)]; loft([E_,tuple(V3(E_)*.55+V3(W_2)*.45),tuple(V3(E_)*.2+V3(W_2)*.8)],[(.2,.2),(.27,.25),(.17,.16)],'ma',b,seg=11); [tube([W_2,tuple(V3(W_2)+V3((.12*(q-1),-.18,-.12*s))),tuple(V3(W_2)+V3((.12*(q-1),-.12,-.42*s)))],.05,'bw',b,seg=6,r2=.02,sub=4) for q in range(3)]
MODELS={'1':(wandler,{'q1':1,'q1r':1}),'2':(engel,{'q2':1,'q2w':'m','q2v':'m','q2r':1})}
if __name__=='__main__':
    reset(); kit.BEV=.022; kit.AOD=.5; lmats(); [kit.MATS.setdefault(k,kit.MATS[v]) for k,v in(('gm','cb'),('st','go'),('bo','bw'))]; a=sys.argv[1:]; I=Matrix.Identity(4); w=a[0]; MI=Matrix.Diagonal((1,1,-1,1))
    if w=='back':
        PT=[]
        for q in'12': MODELS[q][0](); PT+=list(MODELS[q][1])
        finish('rtlu',{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in PT}},size=2048,samples=6,groups=PT,margin=.002,lod=.36); sys.exit()
    f,g=MODELS[w]; f(); inst={k:[I] if v==1 else [I,MI] for k,v in g.items()}
    big={'1':1.05,'2':1.5}[w]; cam={'a':(12,9,13),'t':(-8,16,11),'f':(16,6,8)}[a[2] if len(a)>2 else 'a']; preview(a[1],inst,cam=tuple(c*big for c in cam),tgt=(0,3.1*big,0),lens=50,spp=10,res=(640,480),mood=1)
