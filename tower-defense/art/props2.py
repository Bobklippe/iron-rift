"""Kulissen der Einsaetze 2-5: python props2.py acid|lava|ruin|ice [bild.png]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *; from shapes import *; import random
from mathutils import noise as mn
W=sys.argv[1]; R=random.Random(12); reset(); kit.BEV=.05; kit.AOD=.9; kit.GLP=('gl',)
material('st','#6d7176',.85,.42,wear='#b8bbbe',wearAmt=.45,grime=.9,panel=.8,bump=.5,seed=1)
material('dk','#17181a',.5,.62,wear='#5a5e64',wearAmt=.5,grime=.6,seed=2)
material('ru','#5e2c18',.35,.8,wear='#96603c',wearAmt=.6,grime=.8,panel=.9,bump=.6,seed=3)
material('gl','#401006',0,.4,wearAmt=0,grime=0,emis=1)
material('cb','#0d0e10',.1,.62,wearAmt=.08,grime=.35,seed=20); material('gm','#4a4f58',.85,.36,wearAmt=.5,grime=.6,seed=21)
material('bn','#a89876',0,.7,wear='#d8ccb0',wearAmt=.3,grime=.95,bump=.6,seed=4)
def lump(b,mat,pos,r,sc=(1,1,1),sd=0,amp=.25,fq=1.6,sub=3,flat=-.4):
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
    for v in bm.verts: p=v.co.normalized(); d=1+amp*mn.fractal(p*fq+Vector((sd*3.1,sd,0)),1,2,4); v.co=Vector((p.x*d*sc[0],max(p.y*d,flat)*sc[1],p.z*d*sc[2]))*r
    kit._add(kit._xf(bm,pos,(0,0,0)),mat,b,smooth=60)
def shard(b,mat,pos,d,r,l,sd,n=6,smooth=18):
    """Kristall/Obsidian: kantiges Prisma mit schiefer Spitze"""
    rr=random.Random(sd); bm=bmesh.new(); q=Vector((0,1,0)).rotation_difference(Vector(d).normalized()).to_matrix().to_4x4(); rows=[]; ks=[rr.uniform(.75,1.15) for _ in range(n)]
    for y,k in((-.12,.8),(.25,1.0),(.68,.86)): rows.append([bm.verts.new((math.cos(6.283*j/n)*r*k*ks[j],l*(y+(rr.uniform(-.06,.06) if y>.5 else 0)),math.sin(6.283*j/n)*r*k*ks[j])) for j in range(n)])
    t=bm.verts.new((rr.uniform(-.3,.3)*r,l,rr.uniform(-.3,.3)*r))
    for A,B_ in zip(rows,rows[1:]):
        for j in range(n): bm.faces.new((A[j],B_[j],B_[(j+1)%n],A[(j+1)%n]))
    for j in range(n): bm.faces.new((rows[-1][j],t,rows[-1][(j+1)%n]))
    bm.faces.new(rows[0]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.transform(Matrix.Translation(Vector(pos))@q); kit._add(kit._xf(bm,(0,0,0),(0,0,0)),mat,b,smooth=smooth)
def dome(b,mat,r,h,k=9,sd=1):
    lump(b,mat,(0,0,0),r,(1,h,1),sd,.3,1.3,3,-.15)
if W=='acid':
    material('ch','#2c3420',.1,.42,wear='#8a9a52',wearAmt=.6,grime=.7,bump=1,seed=5); material('fl','#6a3a34',0,.42,wear='#b87a5a',wearAmt=.3,grime=.6,bump=.9,seed=6); material('mo','#4c6a26',0,.85,wear='#93b04a',wearAmt=.6,grime=.6,bump=1,seed=7)
    material('sl','#7fae22',0,.12,wear='#d4f06a',wearAmt=.4,grime=.1,bump=.4,seed=8); material('sk','#b9a45c',0,.5,wear='#e8dca0',wearAmt=.5,grime=.7,bump=.6,seed=9)
    NM=['hive','eggs','claw','fungA','fungB','chem','chemB','arch','mound']
    b='hive'  # Brutturm
    prof=[(1.9,-.2),(1.55,.5),(1.15,1.6),(1.25,2.6),(.95,3.6),(1.0,4.5),(.6,5.6),(.42,6.5),(.5,6.9),(.3,7.0),(.2,6.4)]; lathe(prof,(0,0,0),'fl',b,seg=20,smooth=60)
    for k in range(9):
        a=k*.698; c,s=math.cos(a),math.sin(a); tube([(c*2.5,-.2,s*2.5),(c*1.6,.9,s*1.6),(c*1.28,2.4+.3*(k%2),s*1.28),(c*.98,4.2,s*.98),(c*.5+.05*k%.3,6.2,s*.5)],.2,'ch',b,seg=7,r2=.04,sub=4)
    for k in range(11): a=k*2.4; y=.9+k*.46; r=1.3-.1*y+.12; p=(math.cos(a)*r,y,math.sin(a)*r); torus(.27,.09,p,'ch',b,rot=(90,-math.degrees(a)+90,0),seg=12,ring=6); sph(.22,(p[0]*.95,y,p[2]*.95),'gl',b,u=10,v=8)
    [fin([(math.cos(a)*.5,6.2,math.sin(a)*.5),(math.cos(a)*1.1,7.2,math.sin(a)*1.1),(math.cos(a)*.9,8.6,math.sin(a)*.9)],[(math.cos(a+.7)*.5,6.1,math.sin(a+.7)*.5),(math.cos(a+.5)*1.1,7.1,math.sin(a+.5)*1.1),(math.cos(a)*.88,8.6,math.sin(a)*.88)],.12,'ch',b,nu=7,nv=3) for a in(0,1.57,3.14,4.71)]
    b='eggs'
    for k,(x,z,r) in enumerate(((0,0,.62),(1.0,.25,.5),(-.85,.5,.52),(.3,1.05,.45),(-.3,-.95,.5),(.85,-.75,.42),(-1.1,-.45,.36))):
        lathe([(r*.5,-.1),(r*.95,r*.5),(r,r*1.1),(r*.72,r*1.9),(r*.3,r*2.35),(r*.12,r*2.3)],(x,0,z),'sk',b,seg=14,smooth=60); sph(r*.32,(x,r*2.28,z),'gl',b,u=10,v=8)
        for j in range(4): a=j*1.57+k; c,s=math.cos(a),math.sin(a); tube([(x+c*r*1.5,-.05,z+s*r*1.5),(x+c*r*1.05,r*.6,z+s*r*1.05),(x+c*r*.85,r*1.5,z+s*r*.85),(x+c*r*.38,r*2.25,z+s*r*.38)],.07,'fl',b,seg=6,r2=.03,sub=3)
    lump(b,'mo',(0,-.1,0),1.8,(1,.18,1),3)
    b='claw'
    for k,(x,z,h,a) in enumerate(((0,0,4.6,.3),(1.1,.7,3.2,.9),(-1.0,.5,3.6,2.6),(.2,-1.1,2.6,4.6),(-1.5,-.8,1.8,3.7))): c,s=math.cos(a),math.sin(a); tube([(x,-.3,z),(x+c*.5,h*.4,z+s*.5),(x+c*.35,h*.75,z+s*.35),(x-c*.6,h,z-s*.6)],.34*h/3.6,'ch',b,seg=9,r2=.015,sub=5); torus(.36*h/3.6,.09,(x+c*.12,.25,z+s*.12),'fl',b,seg=12,ring=6)
    lump(b,'fl',(0,-.1,0),1.7,(1,.25,1),5)
    for b,n,sd in(('fungA',5,3),('fungB',3,8)):
        rr=random.Random(sd)
        for k in range(n):
            a=k*2.4+sd; d=.0 if k==0 else rr.uniform(.8,1.4); x,z=math.cos(a)*d,math.sin(a)*d; h=(2.9 if n==5 else 4.4)*(1-.16*k)*rr.uniform(.85,1.1); r=h*.42; tube([(x,-.1,z),(x+.15,h*.5,z),(x,h*.95,z+.1)],.16*h/2.5,'sk',b,seg=9,r2=.1*h/2.5,sub=4)
            lathe([(r*.2,-.05),(r*.95,-.12),(r*1.02,.02),(r*.85,r*.32),(r*.45,r*.55),(.04,r*.62)],(x,h,z+.1),'fl' if k%2 else 'mo',b,seg=20,smooth=60,rot=(rr.uniform(-12,12),0,rr.uniform(-12,12))); torus(r*.72,.05,(x,h-.1,z+.1),'gl',b,seg=20,ring=5)
            for j in range(5): q=j*1.256+k; sph(.1*r+.03,(x+math.cos(q)*r*.6,h+r*.42,z+.1+math.sin(q)*r*.6),'sk',b,u=8,v=6)
    b='chem' # geplatzter Tank
    lathe([(1.5,0),(1.52,.2),(1.5,3.2),(1.35,3.7),(.9,4.05)],(0,0,0),'st',b,seg=26); [torus(1.53,.08,(0,y,0),'ru',b,seg=26,ring=6) for y in(.25,1.3,2.35,3.3)]; lump(b,'sl',(0,3.95,0),.95,(1,.35,1),2); 
    for a,l in((.4,3.4),(1.1,2.2),(2.9,3.0),(4.4,1.8)): c,s=math.cos(a),math.sin(a); tube([(c*.8,4.05,s*.8),(c*1.45,3.7,s*1.45),(c*1.6,3.7-l*.5,s*1.6),(c*1.58,3.7-l,s*1.58)],.2,'sl',b,seg=8,r2=.1,sub=4)
    lump(b,'sl',(1.6,0,.6),1.3,(1,.08,1),6); tube([(-1.4,.7,0),(-2.4,.7,.2),(-2.6,.2,1.4)],.26,'ru',b,seg=12); [tube([(1.62*math.cos(.9+z),0,1.62*math.sin(.9+z)),(1.62*math.cos(.9+z),4.1,1.62*math.sin(.9+z))],.045,'dk',b,seg=5,sub=1) for z in(0,.3)]; [box((.05,.05,.5),(1.62*math.cos(1.05),.35+k*.42,1.62*math.sin(1.05)),'dk',b,rot=(0,-60+90,0)) for k in range(9)]
    b='chemB' # liegender Tank mit Rohren
    lathe([(.5,-2.4),(1.0,-2.1),(1.1,-1.7),(1.1,1.7),(1.0,2.1),(.5,2.4)],(0,1.0,0),'ru',b,rot=(0,0,90),seg=22); [torus(1.12,.07,(x,1.0,0),'dk',b,rot=(0,0,90),seg=22,ring=6) for x in(-1.6,-.4,.9,1.7)]; box((.5,.6,2.3),(-1.2,.25,0),'dk',b); box((.5,.6,2.3),(1.2,.25,0),'dk',b); sph(.45,(.3,1.75,.35),'gl',b,sc=(1,.5,1),u=12,v=8); tube([(.3,1.8,.4),(.6,1.6,1.05),(.7,.6,1.25),(.8,.05,1.5)],.2,'sl',b,seg=8,r2=.3); lump(b,'sl',(.9,0,1.8),1.0,(1,.09,1),4); tube([(2.3,1.0,0),(3.1,1.0,0),(3.4,1.6,0),(3.4,2.4,.4)],.2,'st',b,seg=10)
    b='arch'
    for z in(0,.9): tube([(-2.4,-.3,z*.6),(-2.1,2.2,z),(-.6,4.0,z*.4),(1.1,3.7,z*.8),(2.2,1.9,z*.3),(2.5,-.3,z)],.36,'fl',b,seg=10,sub=6)
    for k in range(7): t=k/6*math.pi; spike((-2.3*math.cos(t),.6+3.2*math.sin(t),.35),(-math.cos(t)*.6,math.sin(t)+.1,R.uniform(-.4,.4)),.16,1.0,'ch',b); 
    for k in range(5): x=-1.4+k*.7; tube([(x,3.5-.2*abs(k-2),.4),(x+.1,2.7,.4),(x,2.1-.2*(k%2),.45)],.06,'sl',b,seg=6,r2=.09,sub=3)
    b='mound'; lump(b,'mo',(0,0,0),1.7,(1.2,.55,1),7,.35,1.9,4); [torus(.24,.09,p,'fl',b,rot=(rx,0,rz),seg=12,ring=6) or sph(.17,p,'gl',b,u=8,v=6) for p,rx,rz in(((.3,.95,.3),20,0),((-.8,.7,.2),0,30),((.9,.55,-.5),-20,-30))]
elif W=='lava':
    material('ob','#0c0a0d',.25,.14,wear='#5a4a52',wearAmt=.5,grime=.1,bump=.25,seed=5); material('ba','#2a2220',0,.85,wear='#6a5248',wearAmt=.5,grime=.5,bump=1,seed=6); material('rd','#5e120a',.4,.4,wear='#a89a92',wearAmt=.7,grime=.5,bump=.4,seed=7); material('br','#8a6428',.9,.35,wear='#d0a860',wearAmt=.5,grime=.7,seed=8)
    NM=['obsA','obsB','obsC','vent','colA','colB','totem','forge','idol','chain']
    for b,n,h,sd in(('obsA',7,4.2,1),('obsB',9,2.6,2),('obsC',5,6.2,3)):
        rr=random.Random(sd); lump(b,'ba',(0,-.15,0),h*.42,(1.1,.28,1),sd)
        for k in range(n): a=k*2.399; d=.12*h*math.sqrt(k); hh=h*(1-.085*k)*rr.uniform(.75,1.05); c,s=math.cos(a),math.sin(a); shard(b,'ob',(c*d,0,s*d),(c*(.12+.09*k),1,s*(.12+.09*k)),h*.1*rr.uniform(.8,1.3),hh,sd*20+k)
        [box((.07,.05,rr.uniform(.5,1.0)*h*.22),(math.cos(q)*h*.27,.1*h*.42+.12,math.sin(q)*h*.27),'gl',b,rot=(0,-math.degrees(q)+rr.uniform(-40,40),0)) for q in(.4,1.7,2.9,4.0,5.3)]
    b='vent'; lathe([(2.6,-.2),(2.0,.4),(1.4,1.3),(1.05,2.2),(.95,2.5),(.7,2.45),(.6,2.0),(.05,1.9)],(0,0,0),'ba',b,seg=20,smooth=40); cyl(.62,.62,.12,(0,2.12,0),'gl',b,seg=16)
    for a,l in((.3,2.0),(2.2,1.5),(4.0,2.2)): c,s=math.cos(a),math.sin(a); tube([(c*.8,2.45,s*.8),(c*1.1,2.1,s*1.1),(c*1.5,1.3,s*1.5),(c*2.0,.5,s*2.0),(c*(2.0+l*.4),.08,s*(2.0+l*.4))],.13,'gl',b,seg=6,r2=.2,sub=3)
    [lump(b,'ba',(math.cos(a)*2.3,.1,math.sin(a)*2.3),R.uniform(.4,.7),sd=k) for k,a in enumerate((1,3,5.2))]
    for b,n,sd in(('colA',11,4),('colB',7,9)): # Basaltsaeulen
        rr=random.Random(sd)
        for k in range(n):
            a=k*2.399; d=.56*math.sqrt(k); h=(4.4 if n==11 else 2.6)*(1-.05*k)*rr.uniform(.6,1.05); cyl(.52,.5,h,(math.cos(a)*d,h/2-.2,math.sin(a)*d),'ba',b,seg=6,rot=(rr.uniform(-3,3),rr.uniform(0,20),rr.uniform(-3,3)))
    b='totem' # Skarr-Pfahl mit Schaedel
    tube([(0,-.2,0),(.1,2.2,0),(-.05,4.6,.05)],.2,'dk',b,seg=8,r2=.13); bigskull((.1,4.7,0),1.15,b,mat='bn',pitch=8,horns=True,jaw=True); [torus(.24,.06,(.05,y,0),'br',b,seg=12,ring=6) for y in(1.1,2.4,3.6)]; box((.14,.14,2.6),(0,3.2,0),'dk',b)
    for z in(1.1,-1.1): tube([(0,3.2,z),(.03,2.4,z*1.02),(0,1.9,z)],.045,'st',b,seg=5); sph(.3,(0,1.62,z),'bn',b,sc=(1,1.1,.85),u=12,v=9); surf(lambda u,v,z=z:(.05*math.sin(v*6+u*3),3.1-u*1.5,z*.55+(v-.5)*.55),6,4,.04,'rd',b,smooth=60)
    [spike((math.cos(a)*.5,0,math.sin(a)*.5),(math.cos(a)*.7,.9,math.sin(a)*.7),.13,1.3,'bn',b) for a in(0.2,1.4,2.7,3.9,5.2)]
    b='forge' # Schmelzofen
    lathe([(1.7,0),(1.75,.3),(1.3,2.2),(1.0,3.4),(1.0,5.4),(1.2,5.6),(1.15,5.8),(.8,5.75),(.75,4.0)],(0,0,0),'ru',b,seg=22); [torus(r,.1,(0,y,0),'dk',b,seg=24,ring=6) for r,y in((1.74,.35),(1.36,2.1),(1.05,3.4),(1.04,4.5))]; cyl(.76,.76,.1,(0,5.5,0),'gl',b,seg=16); box((.7,1.3,1.3),(1.35,.7,0),'dk',b,top=(.7,.75)); box((.1,.8,.8),(1.68,.6,0),'gl',b,top=(1,.7)); 
    for k in range(5): box((.14,.9,.07),(1.74,.6,-.34+k*.17),'dk',b)
    tube([(-1.2,2.6,0),(-2.4,2.8,.1),(-2.8,1.6,.2),(-2.9,-.1,.2)],.34,'st',b,seg=12); box((2.4,.12,.9),(2.6,.12,0),'dk',b); box((2.2,.05,.4),(2.7,.2,0),'gl',b); [box((.5,.4,.5),(3.4-.6*k,.35,1.2),'st',b,rot=(0,20*k,0)) for k in range(3)]
    b='idol' # zerbrochener Daemonenkopf aus Basalt
    lump(b,'ba',(0,1.2,0),1.5,(1.05,1.15,.95),11,.2,1.8,4,-1); box((.5,.45,1.9),(1.15,2.0,0),'ba',b,rot=(0,0,-18),top=(.6,.9)); [box((.12,.22,.45),(1.42,1.62,.5*s),'gl',b,rot=(18*s,0,0)) for s in(1,-1)]; [tube([(.2,2.2,.9*s),(.1,3.0,1.6*s),(.7,3.9,1.9*s),(1.5,4.4,1.6*s)],.36,'ba',b,seg=9,r2=.04,sub=5) for s in(1,-1)]; box((.5,.35,1.2),(1.35,.7,0),'ba',b,rot=(0,0,12)); [spike((1.55,.75,-.45+k*.3),(.25,.9,0),.09,.42,'bn',b) for k in range(4)]; box((.1,.12,.85),(1.5,1.02,0),'gl',b); [lump(b,'ba',(math.cos(a)*1.9,.1,math.sin(a)*1.9),R.uniform(.35,.6),sd=k+20) for k,a in enumerate((.9,2.2,3.6,5.1))]
    b='chain'
    for s in(1,-1): tube([(-1.8*s,-.2,.3*s),(-1.75*s,2.4,0),(-1.2*s,3.6,0)],.24,'dk',b,seg=9,r2=.12); spike((-1.2*s,3.5,0),(.4*s,.9,0),.15,1.0,'bn',b)
    for k in range(11): t=k/10; x=-1.2+2.4*t; y=3.4-1.7*(1-(2*t-1)**2); torus(.17,.05,(x,y,0),'st',b,rot=(90 if k%2 else 0,0,20*(2*t-1)),seg=10,ring=5,sc=(1.35,1,1))
    box((.9,1.2,.9),(0,.95,0),'dk',b,top=(.8,.8),inset=.1); sph(.36,(0,1.05,0),'gl',b,u=12,v=8)
elif W=='ruin':
    material('co','#7f7a70',0,.9,wear='#a8a196',wearAmt=.5,grime=.8,bump=.9,seed=5); material('cd','#4c4a48',0,.88,wear='#86827a',wearAmt=.5,grime=.8,bump=.9,seed=6); material('bk','#6a3c2c',0,.9,wear='#94604a',wearAmt=.5,grime=.9,panel=1.8,bump=.8,seed=7); material('ye','#8f6f1c',.3,.6,wear='#6a5a3c',wearAmt=.9,grime=.8,bump=.4,seed=8); material('gs','#0c1418',.4,.12,wear='#5a6a70',wearAmt=.3,grime=.5,seed=9)
    NM=['bldA','bldB','bldC','bldD','lamp','barr','mbt','holo','mast']
    def bld(b,nx,nz,fl,sd,mt,s=2.1,fh=2.2):
        """Gebaeuderuine: Stuetzen, Decken, Brüstungen; obere Stockwerke brechen zu einer Ecke hin weg"""
        rr=random.Random(sd); cut=lambda i,j,k:(i/nx+j/nz)*.5*fl+rr.uniform(-.35,.35)*1.2+k<fl+.15
        x0,z0=-nx*s/2,-nz*s/2; alive={}
        for k in range(fl):
            for i in range(nx+1):
                for j in range(nz+1):
                    ok=(k==0 or alive.get((i,j,k-1))) and cut(i,j,k); alive[i,j,k]=ok
                    if not ok: continue
                    h=fh if (k+1<fl and cut(i,j,k+.6)) else fh*rr.uniform(.35,.95); x,z=x0+i*s,z0+j*s; box((.3,h,.3),(x,k*fh+h/2,z),'cd',b)
                    if h<fh*.96: [tube([(x+dx,k*fh+h-.1,z),(x+dx*1.6,k*fh+h+.4,z+rr.uniform(-.1,.1)),(x+dx*3+rr.uniform(-.2,.2),k*fh+h+rr.uniform(.5,.95),z+rr.uniform(-.3,.3))],.03,'ru',b,seg=4,sub=2) for dx in(-.08,.08)]
                    for ax_,(ii,jj) in enumerate(((i+1,j),(i,j+1))):
                        if ii>nx or jj>nz or (0<i<nx and ax_==1) or (0<j<nz and ax_==0): continue
                        if not((k==0 or alive.get((ii,jj,k-1))) and rr.random()<.88): continue
                        cx,cz=(x+s/2,z) if ax_==0 else (x,z+s/2); sz=lambda l,h_,t:(l,h_,t) if ax_==0 else (t,h_,l); door=k==0 and rr.random()<.3
                        if not door: box(sz(s-.3,.8,.2),(cx,k*fh+.4,cz),mt,b)
                        if h>fh*.96: box(sz(s-.3,.42,.22),(cx,k*fh+fh-.21,cz),mt,b); 
                        if not door and h>fh*.96:
                            if rr.random()<.55: box(sz(.1,fh-1.2,.1),(cx,k*fh+.8+(fh-1.2)/2,cz),'dk',b)
                            if rr.random()<.45: g=rr.uniform(.35,.8); box(sz((s-.4)*g,(fh-1.25)*rr.uniform(.5,1),.04),(cx+(rr.uniform(-.2,.2) if ax_==0 else 0),k*fh+.8+(fh-1.25)*.4,cz),'gs',b)
                            elif rr.random()<.2: box(sz(s-.45,fh-1.3,.03),(cx,k*fh+.8+(fh-1.25)*.5,cz),'gl',b)
            for i in range(nx):
                for j in range(nz):
                    if all(alive.get((a_,c_,k)) for a_,c_ in((i,j),(i+1,j),(i,j+1))) and rr.random()<.9: box((s*1.0,.18,s*1.0),(x0+(i+.5)*s,(k+1)*fh-.09,z0+(j+.5)*s),'co',b,rot=(0,0,0) if rr.random()<.85 else (rr.uniform(-14,14),0,rr.uniform(-14,14)))
        for k in range(16): a=rr.uniform(-.4,1.97); d=rr.uniform(.3,1.0)*max(nx,nz)*s*.62; q=rr.uniform(.25,.75); box((q*1.5,q*.5,q),(math.cos(a)*d,q*.2,math.sin(a)*d),rr.choice(('co','cd',mt)),b,rot=(rr.uniform(-30,30),rr.uniform(0,90),rr.uniform(-30,30)))
    bld('bldA',2,2,4,3,'co'); bld('bldB',3,2,3,5,'bk'); bld('bldC',2,1,5,8,'cd'); bld('bldD',2,2,2,13,'bk')
    b='lamp'; tube([(0,0,0),(.05,2.6,0),(.35,4.3,.1),(1.3,4.6,.25)],.09,'dk',b,seg=7,r2=.06); box((.8,.12,.26),(1.65,4.55,.3),'st',b,rot=(0,-10,-14)); box((.55,.05,.18),(1.65,4.47,.3),'gl',b,rot=(0,-10,-14)); cyl(.2,.16,.4,(0,.2,0),'dk',b,seg=10)
    b='barr'
    for k,(x,z,r_) in enumerate(((-1.7,0,4),(.2,.15,-6),(2.1,-.2,14))): box((1.8,.95,.7),(x,.47,z),'co',b,rot=(0,r_,0),top=(1,.42)); [box((.28,.3,.03),(x-.6+j*.42,.55,z+.27),'ye',b,rot=(-14,r_,28)) for j in range(4)]
    tube([(-2.6,.95,0),(-1,1.35,.2),(.6,1.05,-.2),(2.8,1.3,0)],.03,'ru',b,seg=4); tube([(-2.6,1.0,.1),(-1.2,1.2,-.2),(.4,1.35,.2),(2.8,1.0,.1)],.03,'ru',b,seg=4)
    b='mbt' # Panzerwrack
    box((4.6,.9,1.9),(0,.95,0),'cd',b,top=(.92,.9),inset=.04); [box((4.9,.95,.6),(0,.5,1.2*s),'dk',b,top=(.9,1),bot=(.8,1)) for s in(1,-1)]; [cyl(.36,.36,.66,(-1.8+k*.72,.4,1.2*s),'ru',b,rot=(90,0,0),seg=12) for k in range(6) for s in(1,-1)]; box((1.2,.35,2.4),(1.9,1.25,0),'ru',b,rot=(0,0,-14)); lathe([(1.15,0),(1.2,.3),(.8,.75),(.3,.8)],(-.2,1.5,.35),'ru',b,rot=(8,0,10),seg=12,sc=(1.2,1,.9)); tube([(.8,1.95,.45),(2.4,2.0,.8),(3.7,1.55,1.05)],.13,'dk',b,seg=10); cyl(.32,.32,.1,(-.5,2.35,.3),'dk',b,rot=(10,0,30),seg=12); box((.7,.05,.8),(-1.6,1.45,-.2),'gl',b)
    b='holo'; [tube([(-1.5*s,0,0),(-1.5*s,3.2,.0),(-1.5*s,5.4,.1)],.12,'dk',b,seg=7,sub=1) for s in(1,-1)]; box((3.9,2.1,.18),(0,4.4,.05),'st',b,rot=(4,0,-5)); box((3.5,1.7,.06),(0,4.4,.17),'cd',b,rot=(4,0,-5)); [box((l,.16,.05),(x,y,.22),'gl',b,rot=(4,0,-5)) for l,x,y in((1.9,-.6,4.95),(2.6,-.25,4.55),(1.2,-.95,4.15),(.6,1.1,4.1),(.5,1.2,4.95))]; tube([(1.4,3.4,0),(1.7,2.2,.4),(1.5,.8,.2)],.04,'dk',b,seg=4)
    b='mast'; box((.9,.5,.9),(0,.25,0),'co',b); lathe([(.2,.4),(.16,3),(.1,6.4)],(0,0,0),'st',b,seg=9); [box((.05,.05,2.2-k*.4),(0,4.2+k*.7,0),'dk',b,rot=(0,40*k,0)) for k in range(4)]; lathe([(.05,0),(.4,.08),(.75,.3),(.7,.32),(.36,.14),(.04,.1)],(.2,5.4,0),'st',b,rot=(0,0,-60),seg=16); sph(.1,(0,6.5,0),'gl',b,u=8,v=6); tube([(0,5.8,0),(1.6,2.8,1.2),(2.8,0,2.0)],.025,'dk',b,seg=4,sub=2); tube([(0,5.8,0),(-1.9,2.8,.6),(-3.2,0,1.0)],.025,'dk',b,seg=4,sub=2)
else:
    material('ic','#4f93b8',0,.08,wear='#e6f6ff',wearAmt=.8,grime=.1,bump=.35,seed=5); material('ib','#1d5478',0,.1,wear='#a8dcf4',wearAmt=.7,grime=.1,bump=.4,seed=6); material('sn','#e2edf4',0,.9,wear='#ffffff',wearAmt=.2,grime=.05,bump=.5,seed=7); material('hu','#3a4652',.7,.45,wear='#a8b4bc',wearAmt=.6,grime=.5,panel=.7,bump=.5,seed=8); material('or','#a04a14',.4,.5,wear='#a8a49c',wearAmt=.8,grime=.5,bump=.4,seed=9)
    NM=['cryA','cryB','cryC','berg','bergB','fangs','ship','cryo','dish','drift']
    for b,n,h,sd,m in(('cryA',9,4.4,1,'ic'),('cryB',7,2.6,2,'ic'),('cryC',6,6.4,3,'ib')):
        rr=random.Random(sd); lump(b,'sn',(0,-.15,0),h*.4,(1.15,.25,1),sd)
        for k in range(n): a=k*2.399+sd; d=.13*h*math.sqrt(k); c,s=math.cos(a),math.sin(a); shard(b,m if k%3 else 'ib',(c*d,0,s*d),(c*(.1+.1*k),1,s*(.1+.1*k)),h*.11*rr.uniform(.75,1.2),h*(1-.08*k)*rr.uniform(.75,1.05),sd*30+k)
        for k in range(5): a=k*1.3+.6; shard(b,'gl',(math.cos(a)*h*.2,.02,math.sin(a)*h*.2),(math.cos(a)*.9,1,math.sin(a)*.9),h*.035,h*.3,k+90)
    def berg(b,sd,r,sc,cuts=10):
        rr=random.Random(sd); P=[]; 
        for i in range(cuts): a=rr.uniform(0,6.283); y=rr.uniform(-.2,.95); q=math.sqrt(1-y*y); P.append((Vector((math.cos(a)*q,y,math.sin(a)*q)),rr.uniform(.5,.8)))
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1)
        for v in bm.verts:
            p=v.co.normalized(); d=1.
            for n_,k in P:
                c=p.dot(n_)
                if c>.05: d=min(d,k/c)
            v.co=Vector((p.x*d*sc[0],max(p.y*d,-.3)*sc[1],p.z*d*sc[2]))*r
        kit._add(kit._xf(bm,(0,0,0),(0,0,0)),'ic',b,smooth=20); lump(b,'sn',(0,.62*r*sc[1],0),r*.62,(sc[0]*1.0,.22*sc[1],sc[2]*1.0),sd,.2); lump(b,'sn',(0,-.1,0),r*1.15,(sc[0],.12,sc[2]),sd+1)
    berg('berg',5,1.7,(1.2,1.5,1)); berg('bergB',9,1.5,(1.6,.85,1.0))
    b='fangs'
    for k,(x,h) in enumerate(((-2.2,1.6),(-1.3,3.2),(-.2,4.4),(.9,3.4),(1.8,2.1),(2.5,1.2))): z=.25*math.sin(k*2.); tube([(x,-.3,z),(x+.15,h*.45,z+.1),(x+.55,h*.8,z+.05),(x+1.05,h,z)],.16*h**.7,'ic' if k%2 else 'ib',b,seg=8,r2=.01,sub=5,smooth=25)
    lump(b,'sn',(0,-.1,0),2.6,(1.1,.14,.45),4)
    b='ship' # abgestuerzter Landungsgleiter, halb im Schnee
    H=Hull([(-4.6,[(0,2.3),(.9,2.1),(1.3,1.4),(1.0,.6),(.4,.2),(0,.1)]),(-2.0,[(0,2.7),(1.2,2.4),(1.7,1.5),(1.2,.5),(.5,.1),(0,0)]),(1.4,[(0,2.3),(1.0,2.0),(1.5,1.2),(1.0,.4),(.4,0),(0,-.1)]),(4.6,[(0,1.1),(.4,1.0),(.6,.7),(.4,.4),(.2,.25),(0,.2)])],off=(0,-.35,0)); H.body('hu',b); H.plate(.3,1.3,.1,1.8,'or',b,th=.1,skew=.2); H.plate(2.1,2.7,0,.9,'dk',b,th=.12); H.vent(1.5,.5,1.4,5,b)
    fin([(-3.4,1.0,1.4),(-3.2,1.6,3.4),(-4.2,2.6,5.0)],[(-.6,.9,1.5),(-2.0,1.4,3.5),(-3.8,2.5,5.05)],.22,'hu',b,nu=8,nv=4); fin([(-3.4,.8,-1.4),(-3.0,.5,-2.8)],[(-.6,.7,-1.5),(-1.6,.4,-2.9)],.22,'hu',b,nu=5,nv=4,tipth=1); [nozzle((-4.7,1.0,.6*s),.45,.8,b,mat='dk') if 0 else cyl(.48,.4,.7,(-4.8,.95,.6*s),'dk',b,rot=(0,0,90),seg=16) for s in(1,-1)]
    lump(b,'sn',(.6,-.2,0),4.2,(1.15,.16,.75),6); lump(b,'sn',(-1.6,2.1,-.3),1.3,(1.3,.25,.7),8,.2)
    b='cryo' # Kryotanks
    for x,z,h in((-.9,0,2.8),(.9,.1,2.4),(0,1.4,2.0)): lathe([(.7,0),(.74,.15),(.72,h-.4),(.55,h-.05),(.2,h+.05)],(x,0,z),'hu',b,seg=20); [torus(.75,.06,(x,y,z),'or',b,seg=20,ring=6) for y in(.3,h-.45)]; box((.04,h-1.1,.16),(x+.73,h/2,z),'gl',b); lump(b,'sn',(x,h-.02,z),.55,(1,.22,1),x+5,.15)
    tube([(-.9,2.9,0),(-.4,3.2,.2),(.4,3.0,.2),(.9,2.5,.1)],.1,'dk',b,seg=8); lump(b,'sn',(0,-.05,.4),2.0,(1,.13,.9),2)
    b='dish'; box((1.5,.6,1.5),(0,.3,0),'hu',b,top=(.8,.8)); cyl(.2,.16,2.4,(0,1.7,0),'st',b,seg=10); lathe([(.1,0),(.9,.12),(1.7,.5),(2.1,.95),(2.05,1.0),(1.62,.58),(.85,.2),(.06,.1)],(.25,3.0,0),'hu',b,rot=(0,20,-48),seg=26); tube([(.35,3.1,0),(1.5,4.1,.5)],.06,'st',b,seg=5,sub=1); sph(.14,(1.5,4.1,.5),'gl',b,u=8,v=6); lump(b,'sn',(0,-.05,0),1.6,(1,.14,1),3)
    b='drift'; lump(b,'sn',(0,-.1,0),2.2,(1.5,.3,.8),12,.22,1.2,3,-.2)
B={'hips':(None,(0,0,0))}; B.update({n:('hips',(0,0,0)) for n in NM})
if len(sys.argv)>2:
    n=len(NM); inst={k:[Matrix.Translation(Vector(((i%5-2)*8.5,0,(i//5)*11-5)))] for i,k in enumerate(NM)}; preview(sys.argv[2],inst,cam=(6,26,34),tgt=(0,1.5,1.5),lens=38,spp=16)
else: finish('p_'+W,B,size=1536 if W=='ruin' else 1024,samples=6,groups=NM,margin=.002)
