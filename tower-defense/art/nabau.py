"""Hauptlager der Vael-Brut: Brutmutter Ysh'Kara, ein riesiges Muttertier im Eis (Rahmen bau.py)
hq_b Leib, hq_s wiegende Fangarme (im Spiel nur geschwenkt); der Kern sitzt bei Hoehe 8 im Rueckenkelch"""
from bau import *; from kt import *; from sk import loft
S=math.sin; C_=math.cos
def material(n,*a,**k):
    if n in bpy.data.materials: bpy.data.materials.remove(bpy.data.materials[n])
    kit.material(n,*a,**k)
def mats():
    kmats(); material('c2','#2a3a4c',.35,.24,wear='#c8dce6',wearAmt=.5,grime=.4,bump=.8,seed=2,dust='#06090c',chitin=1,alt='#3a1840',cell=5.5); material('ch','#101c2a',.55,.2,wear='#a8c4d4',wearAmt=.5,grime=.4,bump=.75,seed=1,dust='#04060a',chitin=1,alt='#2a0f38',cell=4.2)
    material('fl','#6a2c44',0,.26,wearAmt=0,grime=.45,bump=1.0,organic=1,seed=3,cell=7,vein='#38102c',dust='#140610'); material('hf','#6d6880',0,.26,wearAmt=0,grime=.5,bump=.8,organic=1,seed=9,cell=8,vein='#4a3a5e',dust='#1c1424'); material('ic','#9ccfe6',.05,.14,wear='#f4fcff',wearAmt=.5,grime=.08,bump=.45,seed=10,dust='#2c5468')
def arm(b,a,L,r,h,n=7,k=1):
    """Fangarm mit Saugnaepfen, der aus dem Eis bricht"""
    Q=[P_(a,L*.62,-1.4),P_(a+.05*k,L*.86,.6*h),P_(a+.02*k,L*1.02,1.5*h),P_(a-.12*k,L*1.12,1.1*h),P_(a-.24*k,L*1.18,.35*h),P_(a-.34*k,L*1.1,.5*h),P_(a-.4*k,L*1.0,.95*h)]; tube(Q,r,'hf',b,seg=13,r2=.05,sub=7); q=[V3(p) for p in Q]
    for i in range(16):
        t=.7+i*.32; p=cr(q,t); d=cr(q,t+.05)-cr(q,t-.05); d/=np.linalg.norm(d); rr=r*(1-t/6)+.04; u=np.cross(d,V3((-S(a),0,C_(a)))); u/=np.linalg.norm(u)
        for e in S2: w=V3((-S(a),0,C_(a)))*e*.45-u*.8*(1 if u[1]>0 else -1); torus(rr*.3,rr*.12,tuple(p+w*rr),'fl',b,rot=(0,0,math.degrees(math.atan2(w[1],w[0]))-90),seg=10,ring=5)
        if i%2==0: spike(tuple(p+u*rr*.8*(1 if u[1]>0 else -1)),tuple(u*(1 if u[1]>0 else -1)-d*.5),rr*.2,rr*1.3,'bn',b,seg=6)
def hq():
    b='hq_b'; knolle([(8.0,-2.2),(7.9,-.9),(6.9,-.1),(5.6,.35),(4.6,.45)],(0,0,0),'ic',b,lob=((7,.05,0),(11,.03,1),(4,.03,2)),seg=72,tw=.1); knolle([(6.0,-.2),(5.9,.25),(5.0,.6),(4.2,.7)],(0,0,0),'fl',b,lob=((9,.06,0),(5,.05,1)),seg=60)
    for i in range(26): # Eisschollen, vom Leib aufgebrochen
        a=i*.2417+.1; l=1.2+1.5*((i*7)%5)/5; 
        if abs((a+3.1416)%6.2832-3.1416)>.42: p=P_(a,6.3+.5*((i*3)%3),-.6); spike(p,P_(a+.2*((i%3)-1),.75,.9),.42+.12*(i%3),l,'ic',b,seg=5)
    # Leib: hinten der pralle Hinterleib, vorn der aufgerichtete Oberkoerper
    H=Hull([E(-6.4,2.6,.3,.3,.3),E(-5.6,2.9,1.5,1.5,1.7,.1),E(-4.0,3.2,2.6,2.6,3.0,.15),E(-2.0,3.3,3.0,3.0,3.5,.15),E(0,3.1,2.8,2.9,3.2,.1),E(1.8,3.0,2.3,2.7,2.4,.1),E(3.2,3.3,1.9,2.5,1.9),E(4.2,3.7,1.3,1.8,1.3)]); H.body('hf',b)
    for u in(1.0,1.75,2.5,3.3,4.1,4.9): H.plate(u-.42,u+.36,0,1.9,'c2',b,th=.3,off=.26,nu=8); H.trim(u+.36,0,1.9,b,w=.12,th=.16,o=.4,mat='ch')
    ridge(H,.9,2.6,6,b,1.7,r=.3); 
    for s in S2:
        for k in range(4): p=H.S(1.4+.95*k,2.6,s); sac((p[0],p[1],p[2]+.1*s),.85-.09*abs(k-1),b,sc=(1.1,1.1,.8))
        for k in range(5): p=H.S(1.0+.9*k,1.5,s); N=H.N(1.0+.9*k,1.5,s); spike(tuple(p+N*.25),tuple(N+V3((-.6,.4,0))),.22,1.3,'bn',b,bend=(-.5,.2,0))
    # Rueckenkelch um den Kern
    for i in range(9): a=i*.698; tube([P_(a,1.3,5.6),P_(a,2.1,6.6),P_(a,2.6,7.8),P_(a,2.35,9.3),P_(a,1.75,10.2)],.28,'fl',b,seg=9,r2=.03,sub=6); fin([P_(a-.24,1.5,5.8),P_(a-.3,2.35,7.0),P_(a-.2,2.75,8.4),P_(a,2.45,9.7)],[P_(a+.24,1.5,5.8),P_(a+.3,2.35,7.0),P_(a+.2,2.75,8.4),P_(a,2.5,9.6)],.14,'pl',b,nu=10,nv=5); spike(P_(a,2.55,8.2),P_(a,1,.6),.1,.6,'bn',b)
    # Kopf: bleicher Schaedel, senkrecht gespaltenes Maul, viele Augen, Hornkrone
    K=Hull([E(3.4,4.9,1.4,1.9,1.2),E(4.4,5.3,1.7,2.4,1.7,.1),E(5.4,5.3,1.6,2.6,1.75,.1),E(6.3,5.0,1.2,2.3,1.35,.05),E(6.9,4.5,.6,1.5,.7)]); K.body('hf',b); K.plate(.4,3.2,0,1.1,'c2',b,th=.26,off=.22,nu=12); K.trim(3.15,0,1.2,b,w=.16,th=.2,o=.34,mat='ch')
    fin([(6.75,5.0,-.9),(7.35,3.4,-1.15),(6.9,1.9,-.6)],[(6.95,4.7,-.1),(7.2,3.4,-.12),(6.9,2.0,-.08)],.3,'fl',b,nu=12,nv=5); fin([(6.75,5.0,.9),(7.35,3.4,1.15),(6.9,1.9,.6)],[(6.95,4.7,.1),(7.2,3.4,.12),(6.9,2.0,.08)],.3,'fl',b,nu=12,nv=5); sph(.95,(6.45,3.4,0),'gl',b,sc=(.6,1.7,.85),u=18,v=14)
    for s in S2:
        for k in range(9): t=k/8; y=4.8-2.8*t; w=.2+.62*S(t*3.0+.1); spike((7.15+.2*S(t*3.14),y,(w+.25)*s),(.55,-.05,-1*s),.12,.55+.45*S(t*3.14),'bn',b,seg=6)
        for k,(x,y,z,r) in enumerate(((6.35,5.75,.85,.3),(5.7,6.05,1.35,.24),(6.75,5.15,1.05,.2),(6.1,5.3,1.5,.22),(5.3,5.4,1.8,.18),(6.45,4.5,1.42,.16))): sph(r*1.35,(x,y,z*s),'dk',b,u=12,v=9); sph(r,(x+r*.45,y+r*.1,(z+r*.4)*s),'gl',b,u=12,v=9)
        for k in range(4): a=.35+.42*k; tube([(4.4-.3*k,6.4-.25*k,(.6+.4*k)*s),(3.9-.5*k,7.6-.35*k,(1.3+.75*k)*s),(4.5-.6*k,8.7-.55*k,(1.7+1.05*k)*s),(5.4-.6*k,9.1-.7*k,(1.6+1.2*k)*s)],.3-.03*k,'bn',b,seg=9,r2=.02,sub=6)
        # Sensenarme
        tube([(3.0,3.6,1.9*s),(4.2,5.2,4.0*s),(4.9,5.6,4.7*s)],.5,'fl',b,seg=11,r2=.34,sub=5); fin([(3.0,4.2,2.2*s),(4.2,5.9,4.0*s),(5.0,6.2,4.8*s)],[(2.7,3.4,2.9*s),(3.9,4.8,4.6*s),(4.9,5.2,5.2*s)],.3,'c2',b,nu=12,nv=5); sph(.52,(4.95,5.65,4.75*s),'ch',b); tube([(4.95,5.65,4.75*s),(6.6,4.9,4.5*s),(7.9,3.0,3.4*s),(8.3,.6,2.2*s)],.42,'bn',b,seg=10,r2=.03,sub=8); [spike((5.9+.55*k,5.1-.55*k-.12*k*k,(4.6-.32*k)*s),(-.7,-.8,-.4*s),.13,.75,'bn',b) for k in range(4)]
        for k in range(3): z=(1.3+.55*k)*s; tube([(4.9-.3*k,2.6,z),(6.3,2.2,z*1.25),(7.2,1.3,z*1.3),(7.6-.1*k,.3,z*1.05)],.17,'fl',b,seg=8,r2=.03,sub=5)
        for k in range(7): a=(.55+.13*k)*s; sac(P_(a,6.5+.35*(k%2),.3),.42+.08*(k%3),b,sc=(1,1.35,1),rib=2)
    b='hq_s'
    for i,(a,L,r,h) in enumerate(((1.35,6.6,.62,2.6),(2.0,7.0,.7,3.4),(2.75,6.8,.62,2.4),(3.55,6.9,.68,3.2),(4.25,7.0,.62,2.7),(4.95,6.6,.6,2.4))): arm(b,a,L,r,h,k=1 if i%2 else -1)
F={'hq':hq}
if __name__=='__main__': run(mats,F,'na',(1,.1,.5,1),extra=['hq'],alias=(('gm','c2'),('st','bn')))
