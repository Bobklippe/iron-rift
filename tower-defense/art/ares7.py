"""ARES-7: Legionaer-Kampfanzug mit Totenschaedel, Stachelschultern, Umhang und drei Waffen"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *
reset(); kit.BEV=.035; kit.AOD=.55
material('ar','#33363d',.75,.4,wear='#a9aeb6',wearAmt=.65,grime=.6,panel=1.5,bump=.3,seed=1)
material('dk','#17181c',.6,.5,wear='#6d727a',wearAmt=.55,grime=.5,bump=.25,seed=2)
material('st','#8d929b',.92,.28,wear='#d5d9df',wearAmt=.4,grime=.7,seed=3)
material('rd','#9c1a14',.35,.38,wear='#b4b7bc',wearAmt=.75,grime=.55,paint=1,bump=.3,seed=4)
material('bo','#d9ccae',0,.55,wear='#f2ead6',wearAmt=.3,grime=.9,bump=.7,seed=5)
material('cb','#101114',.1,.65,wearAmt=.1,grime=.4,seed=6)
material('br','#b0813a',.9,.3,wear='#e8c98a',wearAmt=.5,grime=.8,seed=7)
material('cl','#6e1210',0,.85,wear='#3a0a08',wearAmt=.35,grime=.8,paint=1,bump=.5,seed=8)
material('gl','#400c06',0,.4,wearAmt=0,grime=0,emis=1)
B={'root':(None,(0,0,0)),'hips':('root',(0,3.0,0)),'spine':('hips',(0,3.3,0)),'chest':('spine',(0,3.75,0)),'head':('chest',(.08,5.02,0))}
for s,n in ((1,'R'),(-1,'L')):
    B['armU'+n]=('chest',(-.05,4.62,1.2*s)); B['armL'+n]=('armU'+n,(-.05,3.66,1.2*s)); B['hand'+n]=('armL'+n,(-.05,2.76,1.2*s))
    B['thigh'+n]=('hips',(0,2.95,.55*s)); B['shin'+n]=('thigh'+n,(.06,1.68,.62*s)); B['foot'+n]=('shin'+n,(-.04,.42,.66*s))
    B['cape'+n]=('chest',(-1.02,4.75,.5*s)); B['capeB'+n]=('cape'+n,(-1.12,3.7,.52*s)); B['capeC'+n]=('capeB'+n,(-1.18,2.7,.54*s))
B['weapon']=('chest',(0,0,0))
for w in('rifle','gat','blade'): B[w]=('weapon',(0,0,0))
# Becken
box((.85,.45,1.0),(0,3.0,0),'dk','hips',bot=(.75,.65),inset=.1); plate([(-.24,.2),(.24,.2),(.16,-.42),(0,-.55),(-.16,-.42)],.12,(.46,2.92,0),'rd','hips',rot=(0,0,-6),bow=.06); sph(.13,(.57,2.95,0),'bo','hips',sc=(.6,1,.9),u=12,v=8)
for s in(1,-1): box((.5,.5,.12),(0,2.98,.62*s),'ar','hips',bot=(.8,1),inset=.12); box((.22,.24,.2),(-.1,3.18,.5*s),'br','hips',inset=.12)
box((.3,.4,.6),(-.42,2.9,0),'ar','hips',bot=(.6,.7),inset=.1)
# Bauch: Balg
for i in range(5):
    y=3.24+i*.115; f=i/4; torus(.44-.03*abs(i-2),.085,(0,y,0),'dk' if i%2 else 'cb','spine',seg=20,ring=7,sc=(.85,1,1.1),w=lambda x,yy,z,f=f:('hips','chest',f))
for s in(1,-1): tube([(.2,3.15,.42*s),(.3,3.42,.5*s),(.25,3.75,.5*s)],.05,'st','spine',seg=7,sub=4,w=lambda x,y,z:('hips','chest',max(0,min(1,(y-3.15)/.55))))
# Brust
lathe([(.4,3.62),(.72,3.78),(1.0,4.25),(1.02,4.62),(.78,4.95),(.42,5.04)],(0,0,0),'ar','chest',sc=(.78,1,1),seg=28,sq=2.9)
for s in(1,-1):
    plate([(-.4,-.3),(.36,-.36),(.42,.12),(.26,.36),(-.38,.34)][::1] if s>0 else [(.4,-.3),(.38,.34),(-.26,.36),(-.42,.12),(-.36,-.36)],.13,(.78,4.52,.42*s),'rd','chest',rot=(0,-16*s,6),bow=.09)
    box((.34,.2,.55),(.55,3.86,.42*s),'ar','chest',rot=(0,-14*s,14),inset=.12)
box((.2,.5,.34),(.8,4.05,0),'dk','chest',rot=(0,0,8),inset=.12)
for k in range(3): box((.05,.05,.24),(.915-.02*k*-1,3.9+k*.13,0),'gl','chest',rot=(0,0,8))
sph(.16,(.93,4.62,0),'bo','chest',sc=(.6,1,.9),u=14,v=10); 
for s in(1,-1): tube([(.9,4.66,.1*s),(.93,4.76,.32*s),(.8,4.72,.6*s)],.05,'br','chest',seg=6,r2=.012,sub=4); sph(.04,(1.01,4.65,.06*s),'gl','chest',u=8,v=6)
torus(.42,.1,(.02,5.0,0),'st','chest',seg=22,ring=8,sc=(.95,1,1.05)); box((.5,.24,1.5),(-.2,4.98,0),'dk','chest',top=(.7,.75))
# Rueckenaggregat
box((.6,1.25,1.15),(-.92,4.42,0),'ar','chest',top=(.8,.85),inset=.08); box((.2,.7,.5),(-1.25,4.5,0),'dk','chest',inset=.14)
for k in range(4): box((.05,.05,.4),(-1.36,4.28+k*.14,0),'st','chest')
for s in(1,-1):
    lathe([(.2,0),(.25,.12),(.18,.3),(.2,.62),(.1,.7)],(-1.12,3.42,.38*s),'dk','chest',seg=16); torus(.225,.045,(-1.12,3.5,.38*s),'st','chest',seg=16,ring=6); cyl(.15,.15,.04,(-1.12,3.425,.38*s),'gl','chest',seg=14)
    cyl(.1,.12,.75,(-1.0,5.2,.46*s),'dk','chest',seg=12,rot=(0,0,10)); torus(.11,.03,(-1.065,5.56,.46*s),'br','chest',seg=12,ring=6,rot=(0,0,10)); cyl(.075,.075,.03,(-1.066,5.57,.46*s),'gl','chest',seg=10,rot=(0,0,10))
# Kopf: Helm mit Schaedelgesicht
sph(.43,(.03,5.5,0),'ar','head',sc=(1.12,1.02,.94),u=24,v=16); torus(.4,.045,(.1,5.48,0),'st','head',rot=(0,0,78),seg=22,ring=6,sc=(1.02,1,.95))
sph(.34,(.28,5.5,0),'bo','head',sc=(.95,1,.92),u=22,v=16); box((.3,.2,.46),(.42,5.34,0),'bo','head',bot=(.85,.7),top=(1,1.05)); box((.26,.13,.3),(.44,5.1,0),'bo','head',bot=(.8,.75))
box((.12,.07,.52),(.56,5.65,0),'bo','head',rot=(0,0,-14)); plate([(-.045,-.07),(.045,-.07),(0,.08)],.05,(.6,5.4,0),'cb','head')
for s in(1,-1):
    sph(.105,(.525,5.52,.145*s),'cb','head',sc=(.75,.9,1.05),u=12,v=8); sph(.05,(.585,5.52,.14*s),'gl','head',u=10,v=8); box((.2,.07,.1),(.45,5.4,.23*s),'bo','head',rot=(0,25*s,-10))
    tube([(-.02,5.78,.26*s),(-.12,6.05,.42*s),(-.02,6.32,.46*s)],.085,'bo','head',seg=9,r2=.006,sub=5); cyl(.13,.13,.08,(.02,5.46,.42*s),'st','head',rot=(90,0,0),seg=14); tube([(.1,5.3,.36*s),(.15,5.08,.3*s),(-.05,4.98,.3*s)],.035,'cb','head',seg=6,sub=4)
for k in range(-3,4): box((.05,.09,.032),(.575-.012*abs(k),5.235,k*.042),'bo','head'); box((.05,.07,.03),(.56-.012*abs(k),5.155,k*.04),'bo','head')
box((.05,.02,.32),(.55,5.195,0),'cb','head')
for k in range(6): a=k/5; box((.2,.34-.05*abs(k-2),.05),(.2-.13*k,5.98-.012*k*k,0),'rd','head',rot=(0,0,12+k*9),top=(.55,.5))
cyl(.018,.01,.9,(-.2,6.05,.3),'st','head',seg=5); sph(.035,(-.2,6.5,.3),'gl','head',u=8,v=6)
# Arme (haengend modelliert, Haltung kommt aus der Animation)
for s,n in ((1,'R'),(-1,'L')):
    U,F,H='armU'+n,'armL'+n,'hand'+n; z=1.2*s
    sph(.3,(-.05,4.62,z),'dk',U,u=16,v=12); sph(.68,(-.05,4.66,1.3*s),'rd',U,sc=(1.05,.92,.86),half=-.18,u=26,v=16); torus(.6,.06,(-.05,4.55,1.3*s),'br',U,sc=(1.13,1,.92),seg=28,ring=7); torus(.5,.035,(-.05,4.95,1.32*s),'st',U,sc=(1.0,1,.82),seg=24,ring=6)
    for k,(dx,dy,rz) in enumerate(((-.38,.42,28),(-.05,.56,0),(.28,.42,-26))): tube([(-.05+dx,4.66+dy,1.36*s),(-.05+dx*1.15,4.9+dy,1.46*s),(-.05+dx*1.2,5.12+dy,1.62*s)],.085,'bo',U,seg=8,r2=.006,sub=4); torus(.09,.03,(-.05+dx,4.68+dy,1.37*s),'br',U,seg=10,ring=5,rot=(18*s,0,rz))
    cyl(.2,.17,.75,(-.05,4.15,z),'st',U,seg=12); box((.42,.52,.4),(-.05,4.08,z+.03*s),'ar',U,bot=(.85,.85),inset=.1); box((.44,.08,.42),(-.05,3.86,z+.03*s),'br',U)
    sph(.2,(-.05,3.66,z),'dk',F,u=14,v=10); cyl(.12,.12,.46,(-.05,3.66,z),'st',F,rot=(90,0,0),seg=12); 
    box((.46,.68,.46),(-.05,3.22,z),'ar',F,top=(.82,.82),bot=(1.05,1.05),inset=.08); plate([(-.18,-.28),(.18,-.28),(.14,.3),(-.14,.3)],.08,(-.05,3.22,z+.26*s),'rd',F,rot=(0,-90*s,0),bow=.04); box((.03,.34,.06),(.2,3.24,z),'gl',F); torus(.24,.05,(-.05,2.88,z),'br',F,seg=16,ring=6)
    box((.3,.26,.32),(-.05,2.68,z),'dk',H,inset=.08)
    for k in range(4): zz=z+(-.12+k*.08); box((.1,.16,.07),(.09,2.56,zz),'ar',H); box((.14,.09,.066),(.05,2.45,zz),'dk',H,rot=(0,0,20))
    box((.1,.2,.09),(.1,2.66,z-.19*s),'ar',H,rot=(20*s,0,20))
# Beine
for s,n in ((1,'R'),(-1,'L')):
    T,S,F='thigh'+n,'shin'+n,'foot'+n
    sph(.32,(0,2.95,.55*s),'dk',T,u=16,v=12); cyl(.21,.18,1.1,(.03,2.35,.58*s),'cb',T,seg=12); box((.66,.86,.6),(.04,2.36,.6*s),'ar',T,bot=(.8,.82),inset=.07); plate([(-.24,-.36),(.24,-.36),(.29,.3),(.1,.42),(-.1,.42),(-.29,.3)],.11,(.4,2.4,.61*s),'rd',T,rot=(0,0,5),bow=.08); cyl(.07,.07,.8,(-.32,2.3,.6*s),'st',T,seg=9,rot=(0,0,-6)); box((.4,.1,.64),(.04,2.05,.6*s),'br',T)
    sph(.25,(.06,1.68,.62*s),'dk',S,u=16,v=10); plate([(-.2,-.26),(.2,-.26),(.25,.06),(0,.32),(-.25,.06)],.12,(.36,1.72,.62*s),'rd',S,rot=(0,0,-6),bow=.1); tube([(.42,1.72,.62*s),(.6,1.76,.62*s),(.74,1.9,.62*s)],.075,'bo',S,seg=8,r2=.006,sub=4)
    box((.66,1.0,.66),(.0,1.02,.65*s),'ar',S,top=(.78,.78),bot=(1.05,1.05),inset=.07); plate([(-.2,-.42),(.2,-.42),(.23,.3),(0,.42),(-.23,.3)],.1,(.33,1.02,.65*s),'ar',S,rot=(0,0,3),bow=.09); box((.05,.55,.1),(.43,1.02,.65*s),'gl',S,rot=(0,0,3))
    for dz in(-.14,.14): cyl(.055,.055,.7,(-.38,1.06,.65*s+dz),'st',S,seg=8); cyl(.085,.085,.35,(-.38,1.28,.65*s+dz),'dk',S,seg=10)
    torus(.3,.06,(-.0,.52,.655*s),'br',S,seg=18,ring=6,sc=(1.1,1,1.08))
    sph(.22,(-.04,.42,.66*s),'dk',F,u=12,v=8); box((.8,.3,.66),(.08,.2,.66*s),'ar',F,top=(.62,.72),shift=(-.08,0),inset=.06); 
    for dz in(-.21,0,.21): box((.42,.22,.19),(.6,.13,.66*s+dz),'dk',F,top=(.6,.8),shift=(-.08,0)); box((.12,.1,.13),(.8,.07,.66*s+dz),'bo',F,top=(.4,.6),shift=(-.03,0))
    box((.3,.24,.42),(-.42,.13,.66*s),'dk',F,top=(.6,.75)); box((.5,.07,.7),(.1,.035,.66*s),'cb',F)
# Umhang: zwei Bahnen, weich gewichtet
def capeW(n,s):
    def w(x,y,z):
        if y>3.7: f=max(0,min(1,(4.75-y)/1.05)); return ('cape'+n,'capeB'+n,f*.5 if f<.98 else .5)
        f=max(0,min(1,(3.7-y)/1.0)); return ('capeB'+n,'capeC'+n,min(1,f*.9+.05))
    return w
for s,n in((1,'R'),(-1,'L')):
    bm=bmesh.new(); rows=[]; ny,nz=16,7
    for i in range(ny+1):
        v=i/ny; row=[]
        for j in range(nz+1):
            u=j/nz; z=(.12+u*(.78+.12*v)); y=4.82-v*(2.75-(.35*abs(math.sin(u*9+1))+.25*math.sin(u*4)) *max(0,v-.7)/.3); x=-1.22-.16*v-.07*math.sin(u*math.pi*3+v*2)*(.3+v)
            row.append(bm.verts.new((x,y,z*s)))
        rows.append(row)
    for a,b in zip(rows,rows[1:]):
        for j in range(nz): bm.faces.new((a[j],a[j+1],b[j+1],b[j]))
    r=bmesh.ops.solidify(bm,geom=bm.faces[:],thickness=.035); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); kit._add(kit._xf(bm,(0,0,0),(0,0,0)),'cl','cape'+n,smooth=80,w=capeW(n,s)); box((.14,.13,.85),(-1.2,4.86,.52*s),'br','chest')
# Waffen: Griff rechts im Ursprung, Lauf +X
def W(b):
    if b=='rifle':
        box((1.5,.36,.26),(.5,.1,0),'ar',b,inset=.1); box((.7,.2,.2),(.35,.34,0),'dk',b,top=(.9,.7)); cyl(.075,.075,.5,(.35,.5,0),'st',b,rot=(0,0,90),seg=12); cyl(.06,.06,.02,(.61,.5,0),'gl',b,rot=(0,0,90),seg=12)
        box((1.1,.14,.22),(1.55,.0,0),'dk',b,inset=.12); box((1.3,.07,.24),(1.6,.24,0),'rd',b); cyl(.06,.06,1.7,(1.9,.12,0),'st',b,rot=(0,0,90),seg=12)
        for k in range(4): torus(.1,.03,(1.95+k*.2,.12,0),'gl' if k%2 else 'br',b,rot=(0,0,90),seg=12,ring=6)
        cyl(.11,.09,.3,(2.8,.12,0),'dk',b,rot=(0,0,90),seg=12); box((.16,.42,.16),(.0,-.2,0),'dk',b,rot=(0,0,-16)); box((.24,.46,.18),(.75,-.26,0),'rd',b,rot=(0,0,10),inset=.1); box((.7,.3,.16),(-.5,.05,0),'dk',b,top=(1,.8)); box((.14,.42,.2),(-.86,.0,0),'cb',b)
    if b=='gat':
        box((1.1,.6,.56),(.35,.12,0),'ar',b,inset=.08); box((.5,.24,.44),(.3,.5,0),'rd',b,top=(.8,.7)); cyl(.33,.33,.22,(.98,.12,0),'dk',b,rot=(0,0,90),seg=20)
        for k in range(6): a=k*math.pi/3; cyl(.065,.065,1.75,(1.9,.12+.19*math.cos(a),.19*math.sin(a)),'st',b,rot=(0,0,90),seg=9)
        for x in(1.45,2.1,2.7): torus(.24,.05,(x,.12,0),'br' if x>2.5 else 'dk',b,rot=(0,0,90),seg=20,ring=6)
        cyl(.09,.09,1.8,(1.9,.12,0),'gl',b,rot=(0,0,90),seg=8); box((.16,.42,.18),(0,-.36,0),'dk',b,rot=(0,0,-14)); cyl(.36,.36,.42,(.45,-.38,0),'dk',b,rot=(90,0,0),seg=18); torus(.3,.05,(.45,-.38,.2),'br',b,rot=(90,0,0),seg=18,ring=6); box((.2,.3,.16),(1.15,-.22,0),'cb',b)
        tube([(.2,-.3,.2),(-.1,-.1,.36),(.0,.2,.3)],.07,'br',b,seg=6,sub=4)
    if b=='blade':
        cyl(.075,.075,.8,(0,0,0),'cb',b,rot=(0,0,90),seg=10); sph(.13,(-.45,0,0),'bo',b,u=12,v=8); box((.2,.7,.3),(.42,0,0),'br',b,top=(.8,.7),bot=(.8,.7),inset=.1); box((.5,.34,.2),(.72,0,0),'ar',b,inset=.1)
        bm=bmesh.new(); 
        P=[(.9,.2),(2.9,.3),(3.7,.0),(2.9,-.2),(.9,-.2)]; t=.06
        F=[bm.verts.new((x,y,t if abs(y)<.01 else .012)) for x,y in P]; Bk=[bm.verts.new((x,y,-(t if abs(y)<.01 else .012))) for x,y in P]
        bm.faces.new(F); bm.faces.new(Bk[::-1]); [bm.faces.new((F[i],Bk[i],Bk[(i+1)%5],F[(i+1)%5])) for i in range(5)]; bmesh.ops.recalc_face_normals(bm,faces=bm.faces); kit._add(kit._xf(bm,(0,0,0),(0,0,0)),'st',b)
        for s in(1,-1): box((2.1,.05,.02),(1.95,.02,.05*s),'gl',b); 
        for k in range(9): plate([(-.03,-.07),(.03,-.07),(0,.09)],.12,(1.1+k*.2,.31+.01*k,0),'st',b,rot=(0,0,-12))
for w in('rifle','gat','blade'): W(w)
if __name__=='__main__': finish('ares7',B,size=1024,samples=10,groups=['rifle','gat','blade'])
