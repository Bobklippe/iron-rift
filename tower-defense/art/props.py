"""Kulisse Rostschlucht: Felsen, Schrott, Ruinen. Jedes Teil ein eigenes Netz im gemeinsamen Atlas."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *; import random
from mathutils import noise as mn
reset(); kit.BEV=.05; kit.AOD=.9
material('ro','#8f6a52',0,.88,wear='#c4a184',wearAmt=.55,grime=.7,bump=1,seed=1)
material('ru','#6b3018',.35,.8,wear='#a0643c',wearAmt=.6,grime=.8,panel=.9,bump=.6,seed=2)
material('pt','#7d7340',.3,.6,wear='#7a4422',wearAmt=.95,grime=.8,panel=.8,bump=.5,seed=3)
material('co','#8b8377',0,.9,wear='#b5ad9f',wearAmt=.5,grime=.8,bump=.9,seed=4)
material('dk','#1c1a19',.5,.65,wear='#6b4a35',wearAmt=.6,grime=.6,seed=5)
material('st','#7b7d80',.85,.4,wear='#c0bfba',wearAmt=.4,grime=.9,seed=6)
material('bn','#cbbb98',0,.7,wear='#efe6cf',wearAmt=.3,grime=.9,bump=.6,seed=7)
NM=['rockA','rockB','rockC','slab','car','crate','drum','pipes','wall','wallB','pylon','ribs','heap']
B={'hips':(None,(0,0,0))}; B.update({n:('hips',(0,0,0)) for n in NM}); R=random.Random(4)
def rock(b,sd,r,sc,strata=.0,sub=4,cuts=11):
    """Kantiger Felsblock: Kugel, von zufaelligen Ebenen beschnitten, dazu Bruchstufen und leichte Unruhe"""
    rr=random.Random(sd); P=[]
    for i in range(cuts):
        a=rr.uniform(0,6.283); y=rr.uniform(-.25,1); q=math.sqrt(max(0,1-y*y)); P.append((Vector((math.cos(a)*q,y,math.sin(a)*q)),rr.uniform(.52,.8)))
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
    for v in bm.verts:
        p=v.co.normalized(); d=1.0
        for n,k in P:
            c=p.dot(n)
            if c>.05: d=min(d,k/c)
        d*=1+.05*mn.fractal(p*2.3+Vector((sd,0,0)),1,2,4); y=p.y*d
        if strata: g=y*6+.5*mn.noise(p*1.5); d*=1-.09*strata*(g%1)
        v.co=Vector((p.x*d*sc[0],max(p.y*d,-.35)*sc[1],p.z*d*sc[2]))*r
    kit._add(kit._xf(bm,(0,0,0),(0,0,0)),'ro',b,smooth=24)
rock('rockA',1,1.15,(1.15,1.0,1)); rock('rockB',2,1.15,(.95,1.45,.9),.6); rock('rockC',5,1.15,(1.5,.75,1.15),.8,cuts=8); rock('slab',9,1.2,(.7,2.3,.55),1,cuts=9)
# Wrack eines Transporters
b='car'; box((4.4,.8,2.1),(0,.75,0),'ru',b,top=(.97,.94),inset=.05); box((1.5,1.0,1.9),(1.15,1.6,0),'pt',b,top=(.66,.82),shift=(-.12,0),inset=.07); box((.9,.5,1.92),(2.0,1.25,0),'pt',b,top=(.5,.9),inset=.06); box((2.1,.16,2.0),(-1.0,1.2,0),'dk',b)
for z in(1,-1): box((2.1,.5,.1),(-1.05,1.42,.98*z),'pt',b,rot=(4*z,0,2*z),inset=.05)
for x in(-1.4,1.45):
    for z in(1,-1):
        if (x,z)!=(1.45,1): cyl(.52,.52,.36,(x,.48,1.0*z),'dk',b,rot=(90,0,0),seg=16); cyl(.26,.26,.4,(x,.48,1.0*z),'ru',b,rot=(90,0,0),seg=10)
box((.1,.45,1.5),(1.72,1.72,0),'dk',b,rot=(0,0,22)); tube([(-.6,1.3,.5),(-.4,1.9,.7),(-1.1,2.3,.4),(-1.5,1.8,.2)],.06,'st',b,seg=6); box((1.2,.08,.9),(-1.9,.95,-1.5),'pt',b,rot=(25,20,12))
b='crate'; box((1.4,1.4,1.4),(0,.7,0),'pt',b,inset=.09)
for x in(1,-1):
    for z in(1,-1): box((.16,1.46,.16),(.65*x,.71,.65*z),'st',b)
box((1.0,.7,.9),(1.4,.35,.4),'ru',b,rot=(0,28,0),inset=.09)
b='drum'
for x,z,rt,m in((0,0,(0,0,0),'ru'),(.95,.2,(0,0,0),'pt'),(.35,1.1,(90,20,0),'ru')):
    y=.62 if rt[0]==0 else .42; cyl(.42,.42,1.24,(x,y,z),m,b,rot=rt,seg=20)
    if rt[0]==0: [torus(.425,.035,(x,yy,z),m,b,seg=20,ring=5) for yy in(.03,.42,.82,1.22)]
b='pipes'
for i,(y,z) in enumerate(((.32,-.7),(.32,0),(.32,.7),(.88,-.35),(.88,.35))): cyl(.34,.34,5-i*.4,(R.uniform(-.3,.3),y,z),'ru' if i%2 else 'st',b,rot=(0,0,90),seg=14); [torus(.35,.05,(R.uniform(-1.8,1.8),y,z),'dk',b,rot=(0,0,90),seg=14,ring=5) for _ in range(2)]
def wall(b,w,hs,sd):
    r=random.Random(sd); n=len(hs); s=w/n
    for i,h in enumerate(hs):
        x=-w/2+(i+.5)*s; box((s*1.01,h,.55),(x,h/2,0),'co',b,top=(1,.92),shift=(r.uniform(-.08,.08),0),inset=0); 
        for k in range(2): tube([(x+r.uniform(-.3,.3)*s,h-.2,0),(x+r.uniform(-.4,.4)*s,h+.4,r.uniform(-.1,.1)),(x+r.uniform(-.7,.7)*s,h+r.uniform(.5,1.1),r.uniform(-.3,.3))],.035,'ru',b,seg=5,sub=3)
    box((w*1.02,.3,.75),(0,.15,0),'co',b,inset=0); 
    for k in range(7): d=r.uniform(.25,.6); box((d*1.3,d,d),(r.uniform(-w/2,w/2),d*.35,r.choice((-1,1))*r.uniform(.6,1.4)),'co',b,rot=(r.uniform(-30,30),r.uniform(0,90),r.uniform(-30,30)),top=(.8,.75))
wall('wall',6,[3.6,4.4,2.8,1.5,.9],1); wall('wallB',5,[1.1,2.6,5.6,4.9],2); box((.55,2.6,3),(2.2,1.3,1.6),'co','wallB',top=(1,.7)); box((1.2,1.1,.62),(-.55,2.5,0),'dk','wall')
b='pylon'
for x in(1,-1):
    for z in(1,-1): tube([(x*1.1,0,z*1.1),(x*.55,4.2,z*.55),(x*.3+.5,7.5,z*.3)],.1,'ru',b,seg=6,sub=3)
for y,k in((1.4,.93),(2.8,.74),(4.2,.55),(5.8,.42)):
    ox_=max(0,(y-4.2))*.15
    for a in range(4): c,s_=[(1,0),(0,1),(-1,0),(0,-1)][a]; box((.07 if c else k*2,.07,k*2 if c else .07),(c*k+ox_,y,s_*k),'ru',b); 
    tube([(-k+ox_,y,-k),(k+ox_,y+1.0,k*.85)],.04,'ru',b,seg=5,sub=1)
box((.3,.2,3.6),(.75,7.2,0),'ru',b,rot=(14,0,0)); [cyl(.1,.16,.35,(.75,6.9-z*.25,z*1.5),'dk',b,seg=8) for z in(1,-1)]; tube([(.75,6.7,-1.5),(1.6,3,-2.2),(2.6,.05,-2.0),(4.2,.05,-1.3)],.035,'dk',b,seg=5)
b='ribs'
for i in range(6):
    x=-2+i*.8; h=1.9*math.sin((i+1.3)/7.5*math.pi)+.7
    for z in(1,-1): tube([(x,.3,0),(x+.1,.5,z*h*.6),(x+.22,h*.75,z*h*.85),(x+.35,h*1.25,z*h*.42)],.12,'bn',b,seg=7,r2=.03,sub=4)
    sph(.26,(x,.3,0),'bn',b,sc=(1,.9,1.1),u=10,v=8)
sph(.75,(3.3,.6,0),'bn',b,sc=(1.35,.8,.85),u=16,v=12); box((1.1,.3,.7),(4.2,.35,0),'bn',b,top=(.8,.8)); [sph(.2,(3.75,.85,.42*z),'dk',b,u=10,v=8) for z in(1,-1)]; [tube([(2.9,1.0,.4*z),(2.5,1.6,.9*z),(2.9,2.3,1.0*z)],.17,'bn',b,seg=7,r2=.01,sub=4) for z in(1,-1)]
b='heap'
for k in range(26):
    a=R.uniform(0,6.28); d=R.uniform(0,1.7); s=R.uniform(.3,.95); m=R.choice(('ru','ru','pt','dk','st')); p=(math.cos(a)*d,max(.1,(1.7-d)*.55*R.random()+.12),math.sin(a)*d); rt=[R.uniform(-60,60) for _ in range(3)]
    R.choice((lambda:box((s*1.5,s*.18,s),p,m,b,rot=rt),lambda:cyl(s*.2,s*.2,s*1.8,p,m,b,rot=rt,seg=9),lambda:box((s*.7,s*.7,s*.6),p,m,b,rot=rt,inset=.12),lambda:torus(s*.42,s*.1,p,m,b,rot=rt,seg=14,ring=6)))()
if __name__=='__main__': finish('props',B,size=1024,samples=8,groups=NM,margin=.003,lod=.22)
