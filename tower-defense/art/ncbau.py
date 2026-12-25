"""Hauptlager des Kollektivs: Maschinen-Kathedrale um einen riesigen Totenschaedel (Rahmen bau.py, Teil hq)
Der Kern (Spielkugel) schwebt bei Hoehe 8 in den Krallen; im Spiel 1.5-fach vergroessert"""
from bau import *; from sk import loft; from bau import P_,knolle,fangring,reif,run; from tmat import skull,strip
import tmat
S=math.sin; C_=math.cos; S2=(1,-1); ring=kit.ring
def material(n,*a,**k):
    if n in bpy.data.materials: bpy.data.materials.remove(bpy.data.materials[n])
    kit.material(n,*a,**k)
def mats():
    tmat.mats(); material('co','#33292c',.1,.8,wear='#8c7a74',wearAmt=.4,grime=.8,bump=.9,panel=.9,seed=1); material('rd','#3a1230',.5,.36,wear='#b59ab8',wearAmt=.65,grime=.55,bump=.3,seed=5); material('gm','#2f3238',.8,.38,wear='#a9aeb8',wearAmt=.65,grime=.6,panel=1.4,bump=.35,seed=2)
def slit(a,r,y,h,b,w=.16): box((.12,h+.16,w+.14),P_(a,r,y),'dk',b,rot=(0,-math.degrees(a),0)); box((.17,h,w),P_(a,r,y),'gl',b,rot=(0,-math.degrees(a),0))
def leib(p,s,b,a):
    """eingemauerter Cyborg: Schaedel, Brustkorb, erhobene Arme"""
    x,y,z=p; c,q=C_(a),S(a); T=lambda f,h,r:(x+(f*c-r*q)*s,y+h*s,z+(f*q+r*c)*s)
    skull(T(.12,1.25,0),.55*s,b,ry=-math.degrees(a)); tube([T(0,-.2,0),T(.05,.4,0),T(0,.95,0)],.1*s,'st',b,seg=7)
    for k in range(4): tube([T(-.1,.35+.17*k,-.36+.02*k),T(.22,.3+.17*k,-.2),T(.25,.29+.17*k,0),T(.22,.3+.17*k,.2),T(-.1,.35+.17*k,.36-.02*k)],.045*s,'bo',b,seg=6)
    for e in S2: tube([T(-.05,.95,.3*e),T(.05,1.3,.72*e),T(0,1.95,.6*e)],.075*s,'st',b,seg=7); sph(.12*s,T(0,2.0,.6*e),'gm',b,u=8,v=6); cable([T(-.05,1.0,.2*e),T(-.2,.4,.6*e),T(-.3,-.6,.5*e)],.05*s,b)
def hq():
    b='hq_b'
    for R,y,h in((8.1,-2.2,1.5),(7.2,-.75,.7),(6.3,-.1,.6)): lathe([(R*1.03,0),(R,h*.55),(R*.965,h*.8),(R*.94,h),(R*.5,h)],(0,y,0),'co',b,seg=12,smooth=20); torus(R*.985,.07,(0,y+h*.72,0),'gl' if R<7.5 else 'gm',b,seg=12,ring=6)
    for i in range(12):
        a=(i+.5)*.5236
        if i not in(0,11): slit(a,7.02,-.45,.3,b,.9); box((.5,1.1,.7),P_(a+.2618,7.35,-.5),'gm',b,rot=(0,-math.degrees(a+.2618),0),top=(.7,.7),inset=.06)
    lathe([(5.2,0),(5.05,.5),(4.4,1.1),(4.2,2.6),(3.5,3.3),(3.2,5.0),(2.5,5.6),(2.2,6.4),(2.45,6.7)],(0,.4,0),'gm',b,seg=8,smooth=20)
    for i in range(8): # Strebepfeiler mit Rohren und Koerpern dazwischen
        a=i*.7854+.3927; n=abs((a+3.1416)%6.2832-3.1416)<.5
        if not n:
            r=(0,-math.degrees(a),0); X=lambda p:P_(a,p,0); c=P_(a,0,0); plate([(3.4,0),(6.1,0),(5.7,1.6),(4.9,3.0),(4.2,5.6),(3.2,7.1),(2.2,7.0),(2.6,4.6)],.5,(0,.4,0),'rd',b,rot=r); plate([(5.4,.2),(6.35,.2),(5.95,1.8),(5.15,3.2),(4.95,3.0)],.78,(0,.4,0),'gm',b,rot=r); strip((.08,1.0,.2),P_(a,6.12,1.4),b,rot=(0,-math.degrees(a),14)); [box((.34,.34,.62),P_(a,5.5-.42*k,3.0+1.1*k),'dk',b,rot=(0,-math.degrees(a),20),inset=.05) for k in range(3)]; spike(P_(a,3.0,7.2),P_(a,.5,1),.22,1.7,'st',b)
        e=a+.3927; w=abs((e+3.1416)%6.2832-3.1416)
        if w>.5: leib(P_(e,4.35,1.65),1.15,b,e); slit(e,3.5,4.75,1.0,b,.5); [cable([P_(e+.1*k,3.3,5.2),P_(e+.16*k,4.9,4.0),P_(e+.2*k,5.4,1.5),P_(e+.16*k,6.3,.5)],.11,b) for k in(-1,1)]
    # Gesicht vorn: Totenschaedel mit offenem Kiefer als Tor
    bigskull((4.7,4.2,0),3.3,b,'bo',pitch=-6,horns=False,jaw=False); fin([(3.6,1.6,-1.9),(5.7,.75,-1.35),(6.6,.62,0),(5.7,.75,1.35),(3.6,1.6,1.9)],[(3.6,.8,-1.8),(5.6,.1,-1.25),(6.5,-.05,0),(5.6,.1,1.25),(3.6,.8,1.8)],.5,'bo',b,nu=14,nv=3,edge=.6,tipth=1)
    for k in range(-3,4): box((.24,.5,.26),(6.42-.07*k*k,1.0,k*.34),'bo',b,top=(.75,.7))
    box((.5,1.5,1.9),(4.9,1.75,0),'gl',b); [tube([(5.3,2.9,1.45*s),(5.6,1.9,1.62*s),(5.2,.7,1.45*s)],.14,'st',b,seg=8) for s in S2]
    for s in S2: # Schlaefen-Maschinen, Kabel in den Augen
        cyl(.85,.95,.5,(4.3,4.5,1.75*s),'gm',b,rot=(90,0,0),seg=16); torus(.62,.1,(4.3,4.5,2.03*s),'gl',b,rot=(90,0,0),seg=22,ring=6); [cable([(4.5+.2*k,4.9,1.8*s),(5.0+.15*k,5.9,1.9*s),(3.6,6.4,1.4*s)],.09,b) for k in range(3)]; rohr=[(4.3,3.6,1.9*s),(4.6,2.2,2.6*s),(5.5,.6,2.9*s)]; tube(rohr,.24,'gm',b,seg=10); [reif(rohr[1],(0,1),.27+.02*k,.07,'br',b) for k in range(1)]
        plate([(-.2,0),(.9,0),(.6,2.6),(0,3.6),(-.3,2.4)],.3,(3.3,6.0,.75*s),'rd',b,rot=(0,12*s,12))
        for k in range(3): skull((6.75-.35*k,.35,(1.9+.62*k)*s),.62,b,ry=-14*k*s)
    plate([(-.8,0),(.5,0),(.9,1.4),(.2,3.4),(-.5,2.2)],.32,(3.4,6.1,0),'rd',b,rot=(0,0,10))
    for i in range(6): # Krallen halten den Kern
        a=i*1.0472+.52; tube([P_(a,2.0,6.6),P_(a,2.75,7.5),P_(a,2.6,8.9),P_(a,1.55,10.0)],.3,'gm',b,seg=8,r2=.05,sub=5); piston(P_(a,1.7,6.7),P_(a,2.45,7.9),.12,b); [box((.2,.3,.44),P_(a,2.85-.05*k,7.6+.6*k),'rd',b,rot=(0,-math.degrees(a),0),inset=.04) for k in range(2)]
    for i in range(5): # Obelisken im Umkreis, mit Starkstromkabeln am Turm
        a=.95+i*1.087; p=P_(a,7.0,.4); box((1.3,.5,1.3),(p[0],p[1]+.2,p[2]),'gm',b,rot=(0,-math.degrees(a),0),inset=.08); box((.95,4.4,.95),(p[0],p[1]+2.5,p[2]),'co',b,rot=(0,-math.degrees(a),0),top=(.62,.62),inset=.05); spike((p[0],p[1]+4.65,p[2]),(0,1,0),.3,1.0,'st',b,seg=5); [slit(a,7.5-.08*k,1.6+1.1*k,.6,b,.24) for k in range(3)]; torus(.52,.07,(p[0],p[1]+4.3,p[2]),'gl',b,seg=20,ring=6); [cable([P_(a+.03*k,6.8,4.4),P_(a+.05*k,5.2,4.3),P_(a,3.2,5.8)],.075,b) for k in(-1,1)]; skull((7.62*C_(a),.95,7.62*S(a)),.5,b,ry=-math.degrees(a))
    b='hq_s'; torus(3.9,.13,(0,8,0),'st',b,seg=60,ring=7); torus(3.6,.06,(0,8,0),'gl',b,seg=60,ring=5)
    for i in range(12): a=i*.5236; (skull(P_(a,3.95,8.0),.62,b,ry=-math.degrees(a)) if i%3==0 else box((.5,.34,.42),P_(a,3.95,8),'rd' if i%3==1 else 'gm',b,rot=(0,-math.degrees(a),0),inset=.05)); spike(P_(a,4.1,8),P_(a,1,0),.1,.75 if i%3 else 1.1,'st',b,seg=6)
F={'hq':hq}
if __name__=='__main__': run(mats,F,'nc',(.62,.12,1,1),extra=['hq'])
