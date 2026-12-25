"""Behemoth: Brutkoloss der Vael. Bleicher Gorillaleib unter aufgebrochenem Eis-Chitin, Brutwaben auf dem Ruecken,
senkrecht gespaltenes Maul, Hornkrone. Skelett wie zuvor (juggClips/juggStrikes passen)
python jugg.py bild.png [a|f|b|s]  |  art/bake.sh jugg jugg back"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from nabau import *; from kit import parts
def bmats():
    mats(); material('hf','#8f879e',0,.3,wearAmt=0,grime=.55,bump=1.0,organic=1,seed=9,cell=6,vein='#53305e',dust='#1c1020'); kit.BEV=.04; kit.AOD=.7
B={'root':(None,(0,0,0)),'hips':('root',(-1.7,2.7,0)),'spine':('hips',(-.7,3.2,0)),'chest':('spine',(.6,3.7,0)),'neck':('chest',(1.9,3.7,0)),'head':('neck',(2.5,3.5,0)),'jaw':('head',(2.7,3.0,0)),'tail1':('hips',(-2.4,2.6,0)),'tail2':('tail1',(-3.4,2.2,0)),'tail3':('tail2',(-4.4,2.1,0))}
for s,n in((1,'R'),(-1,'L')):
    B['armU'+n]=('chest',(.95,3.7,1.75*s)); B['armL'+n]=('armU'+n,(.7,2.0,2.45*s)); B['hand'+n]=('armL'+n,(1.35,.5,2.3*s)); B['thigh'+n]=('hips',(-1.7,2.5,1.05*s)); B['shin'+n]=('thigh'+n,(-1.15,1.4,1.4*s)); B['foot'+n]=('shin'+n,(-1.75,.38,1.4*s))
def bw(x,y,z):
    if x>1.6: return('chest','neck',min(1,(x-1.6)/.6))
    if x>-.3: return('spine','chest',min(1,(x+.3)/.9))
    if x>-1.5: return('hips','spine',min(1,(x+1.5)/1.1))
    return('hips','tail1',min(1,max(0,(-2.1-x)/.7)))
def weich(n0,w=bw):
    """alle seit n0 gebauten Teile biegen sich mit dem Rumpf"""
    for i in range(n0,len(parts)): o,sm,_=parts[i]; parts[i]=(o,sm,w)
def rumpf():
    n0=len(parts); b='hips'
    H=Hull([E(-3.1,2.65,.45,.45,.5),E(-2.6,2.75,1.0,.85,1.05),E(-1.7,3.0,1.45,1.15,1.45,.05),E(-.7,3.3,1.75,1.2,1.6,.1),E(.3,3.6,1.95,1.45,1.85,.12),E(1.2,3.75,1.7,1.5,1.75,.08),E(2.0,3.7,1.15,1.1,1.2),E(2.6,3.6,.7,.7,.8)]); H.body('hf',b,sub=4)
    # aufgebrochener Rueckenpanzer: dunkle Schalen am Rand, in der Mitte klafft die Wabe
    for i in range(6): u=.55+i*.95; H.plate(u-.42,u+.62,1.55,3.3,'c2' if i%2 else 'ch',b,th=.2,off=.1,nu=5,flare=.38,skew=.18); frill(H,u-.32,1.8,2.9,2,b,1.0,off=.5,r=.17)
    for i in range(5): u=1.0+i*1.0; H.plate(u-.2,u+.16,0,1.5,'ch',b,th=.24,off=.12,nu=4,flare=.1); H.trim(u+.16,0,1.5,b,w=.12,th=.14,o=.34,mat='c2')
    # Brutwaben: pralle Saecke mit dunklen Larven darin, gross in der Mitte
    for i,u in enumerate((.6,1.5,2.5,3.5,4.5)):
        for k,v in enumerate((0,1.05)):
            for s in (S2 if v else (1,)):
                p=H.S(u+.25*(k==1),v,s); N=H.N(u+.25*(k==1),v,s); r=(.62 if k==0 else .46)*(1-.09*abs(i-2)); c=p+N*r*.55; sph(r,tuple(c),'gl',b,sc=(.95,1.12,.95),u=15,v=10); a=c+N*r*.62+V3((r*.28,0,0)); sph(r*.42,tuple(a),'dk',b,sc=(1.2,.8,.7),u=8,v=6); sph(r*.24,tuple(a+V3((r*.5,-r*.05,0))),'dk',b,u=7,v=5)
                for g in range(4): e=g*1.5708+.6; q=V3((math.cos(e),0,math.sin(e))); tube([tuple(p+q*r*1.02),tuple(c+q*r*1.0+N*r*.25),tuple(c+q*r*.5+N*r*1.0)],.08,'fl',b,seg=5,r2=.025,sub=3)
    ridge(H,.35,5.2,5,b,1.9,r=.24)
    for i,(u,s,l) in enumerate(((1.2,1,2.1),(1.9,-1,2.5),(3.0,1,2.8),(3.9,-1,2.6),(4.8,1,2.0),(4.6,-1,1.6),(2.3,1,1.7))): p=H.S(u,1.5,s); spike(tuple(p),(-.55,1,.75*s),.34,l,'ic' if i%2==0 else 'bn',b,bend=(-.35,.1,0),seg=6 if i%2==0 else 9)
    # Bauch: Rippen stehen unter der Haut, Leuchtadern, Naht
    ribs(H,.8,5.6,[4.0,4.7,5.4],b,mat='bn',th=.13,off=.0,w=.08); [glowseam(H,1.0+.95*i,3.45,4.6,b,w=.1,n=4,o=.05) for i in range(5)]
    weich(n0)
def kopf():
    b='head'; K=Hull([E(1.7,3.65,.7,.65,.75),E(2.3,3.85,.95,.8,1.0,.05),E(3.0,3.9,.95,.8,1.1,.05),E(3.6,3.7,.7,.65,.9),E(4.0,3.45,.35,.4,.5)]); K.body('hf',b); K.plate(.3,2.7,0,1.3,'c2',b,th=.17,off=.08,nu=10,flare=.12); K.trim(2.68,0,1.35,b,w=.14,th=.14,o=.2,mat='ch'); ridge(K,.7,2.6,4,b,.75,r=.13)
    for s in S2: # Augentraube unter dem Schild
        for k,(x,y,z,r) in enumerate(((3.55,3.98,.55,.17),(3.15,4.02,.88,.15),(3.72,3.62,.62,.12),(2.75,3.95,1.02,.12),(3.35,3.6,.98,.12),(2.95,3.6,1.1,.09))): sph(r*1.35,(x,y,z*s),'dk',b,u=12,v=8); sph(r,(x+r*.4,y+r*.1,(z+r*.45)*s),'gl',b,u=12,v=8)
        # Hornkrone: zwei Rammhoerner und drei Zacken
        tube([(2.3,4.25,.75*s),(2.45,4.8,1.75*s),(3.4,5.0,2.4*s),(4.5,4.65,2.1*s),(5.1,4.1,1.5*s)],.42,'bn',b,seg=12,r2=.02,sub=7); [torus(.4-.05*k,.06,(2.33+.1*k,4.42+.17*k,(1.05+.33*k)*s),'fl',b,rot=(70,30*s,0),seg=16,ring=5) for k in range(3)]
        for k in range(3): tube([(2.35-.3*k,4.55-.05*k,(.25+.27*k)*s),(1.75-.3*k,5.5-.2*k,(.45+.45*k)*s),(1.95-.35*k,6.5-.5*k,(.4+.65*k)*s)],.2-.02*k,'bn',b,seg=9,r2=.012,sub=6)
        # gespaltenes Maul: Fleischlappen am Oberkopf
        fin([(3.85,3.6,.18*s),(4.05,3.1,.62*s),(3.6,2.6,.95*s)],[(3.5,3.5,.7*s),(3.4,3.05,1.0*s),(3.1,2.7,1.05*s)],.24,'fl',b,nu=11,nv=5)
        for k in range(6): t=k/5; spike((3.95-.32*t*t,3.45-.85*t,(.24+.66*t)*s),(.55,-.55,-.75*s),.085,.62+.22*math.sin(t*3.1),'bn',b,seg=7)
        # Unterkiefer in zwei Haelften, klappt mit dem Kiefer auf
        b2='jaw'; tube([(2.3,3.05,.75*s),(2.9,2.6,1.0*s),(3.6,2.35,.75*s),(4.15,2.45,.28*s)],.3,'hf',b2,seg=12,r2=.13,sub=6); fin([(2.4,3.0,1.0*s),(3.0,2.55,1.28*s),(3.7,2.3,.95*s)],[(2.5,2.65,.85*s),(3.05,2.2,1.05*s),(3.8,2.12,.6*s)],.14,'c2',b2,nu=11,nv=4)
        for k in range(6): t=k/5; spike((2.95+1.15*t,2.62-.2*t+.12*t*t,(.95-.65*t)*s),(.2,1,-.3*s),.09,.6+.4*t*(k%2),'bn',b2,seg=7)
        mandible((3.3,2.55,1.05),1.35,b2,s,r=.19); [tube([(2.7+.35*k,2.45,.9*s),(2.75+.35*k,1.8,(1.0-.1*k)*s),(3.0+.35*k,1.35-.1*k,(.85-.1*k)*s)],.075,'fl',b2,seg=7,r2=.02) for k in range(3)]
    sph(.55,(3.0,3.0,0),'gl',b,sc=(1.25,.65,1.0),u=16,v=11); tube([(2.7,2.75,0),(3.5,2.75,.05),(4.2,2.95,-.1),(4.6,2.7,.1)],.17,'fl','jaw',seg=9,r2=.03,sub=6)
    # Nackenkragen aus Fleisch und Knochen
    for i in range(9): a=-.35+i*(math.pi+.7)/8; c,q=math.cos(a),math.sin(a); tube([(2.0,3.7+1.05*q,1.1*c),(1.55,3.75+1.55*q,1.6*c),(1.0,3.8+1.95*q,2.0*c)],.17,'c2' if i%2 else 'fl','neck',seg=8,r2=.03,sub=5)
def arme():
    for s,n in((1,'R'),(-1,'L')):
        U,L,H='armU'+n,'armL'+n,'hand'+n
        sph(1.0,(.95,3.65,1.8*s),'hf',U,sc=(1.05,1.05,.88),u=20,v=14); tube([(.95,3.75,1.75*s),(.85,2.9,2.35*s),(.7,2.0,2.45*s)],.8,'hf',U,seg=16,r2=.55,sub=5)
        for k in range(3): surf(lambda u,v,k=k,s=s:(.95+(1.08+.16*u)*math.cos(v*3.6-.25)*.95,4.42-.5*k-.66*u+.3*(1-abs(2*v-1))-.26*u*u*abs(math.sin(v*math.pi*3.5+k)),s*(1.98+.24*k+(.8+.34*u)*math.sin(v*3.6-.25))),5,21,.15,'c2' if k%2==0 else 'ch',U)
        for k in range(4): spike((1.15-.42*k,4.45-.14*k,(2.25+.16*k)*s),(-.25,.85,.75*s),.21,1.6-.26*k,'ic' if k%2 else 'bn',U,bend=(-.15,.1,0),seg=6 if k%2 else 9)
        for k in range(3): sph(.17,(1.55-.2*k,2.95-.35*k,(2.5+.1*k)*s),'gl',U,u=11,v=8)
        # Unterarm: gewaltige Keule, Sensenklinge am Ellbogen, Sehnen
        tube([(.7,2.0,2.45*s),(1.0,1.35,2.52*s),(1.35,.5,2.3*s)],.66,'hf',L,seg=16,r2=.78,sub=5); sph(.55,(.62,1.98,2.5*s),'ch',L,u=15,v=11)
        fin([(.3,2.2,2.6*s),(-.7,2.9,2.95*s),(-1.7,3.0,3.05*s),(-2.5,2.4,2.95*s)],[(.55,1.35,2.7*s),(-.35,1.95,2.95*s),(-1.4,2.35,3.05*s),(-2.45,2.3,2.95*s)],.2,'bn',L,nu=16,nv=5,tipth=.12)
        for k in range(3): surf(lambda u,v,k=k,s=s:(.82+.24*k+.2*u+(.84+.1*k)*math.cos(v*4.2-.55),1.92-.42*k-.5*u-.2*u*u*abs(math.sin(v*math.pi*3.5+k*1.3)),s*(2.42-.03*k)+s*(.84+.1*k+.12*u)*math.sin(v*4.2-.55)),4,20,.14,'ch' if k%2 else 'c2',L)
        for k in range(4): spike((.35+.2*k,1.75-.33*k,(3.2+.03*k)*s),(-.35,.25,1*s),.13,.7,'bn',L)
        [tube([(.95+.12*k,2.0,(1.95+.05*k)*s),(1.45+.1*k,1.4,(1.85+.1*k)*s),(1.7,.8,(1.95+.1*k)*s)],.08,'fl',L,seg=7) for k in range(3)]; sac((1.0,1.2,3.15*s),.3,L,rib=2)
        sph(.86,(1.5,.62,2.3*s),'c2',H,sc=(1.08,.8,1.02),u=18,v=12)
        for k in range(4): z=(2.3+(-.6+k*.4))*s; tube([(1.95,.85,z),(2.5,.66,z),(2.62,.18,z),(2.2,.04,z)],.25,'ch',H,seg=10,r2=.12,sub=4); spike((2.42,.62,z),(.9,.25,0),.14,.62,'bn',H); spike((2.3,.12,z),(-.8,-.1,0),.1,.4,'bn',H)
        T,S_,F='thigh'+n,'shin'+n,'foot'+n
        sph(.88,(-1.65,2.4,1.1*s),'hf',T,sc=(1.08,1.15,.85),u=18,v=13); tube([(-1.65,2.4,1.15*s),(-1.3,1.9,1.4*s),(-1.15,1.4,1.4*s)],.66,'hf',T,seg=14,r2=.45,sub=4); surf(lambda u,v,s=s:(-1.55+.35*u+.86*math.cos(v*3.4-.2),3.05-1.2*u-.25*u*u*abs(math.sin(v*math.pi*3)),s*(1.27+.12*u+.72*math.sin(v*3.4-.2))),5,15,.14,'c2',T); [spike((-1.55-.3*k,2.9-.4*k,1.95*s),(-.6,.6,.8*s),.14,.85,'bn',T) for k in range(3)]
        tube([(-1.15,1.4,1.4*s),(-1.55,.95,1.42*s),(-1.75,.38,1.4*s)],.47,'fl',S_,seg=13,r2=.36,sub=4); surf(lambda u,v,s=s:(-1.2-.45*u+.56*math.cos(v*4-.4),1.55-1.05*u,s*(1.4+.56*math.sin(v*4-.4))),5,11,.12,'ch',S_); spike((-1.0,1.45,1.45*s),(.7,.5,.2*s),.18,.8,'bn',S_)
        sph(.5,(-1.65,.34,1.4*s),'c2',F,sc=(1.3,.7,1.05),u=15,v=10); [tube([(-1.35,.38,1.4*s+z),(-.9,.32,1.4*s+z*1.5),(-.6,.04,1.4*s+z*1.8)],.18,'bn',F,seg=8,r2=.02,sub=4) for z in(-.3,0,.3)]
        # verkuemmerte Greifarme an der Brust
        for k in range(2): tube([(1.8-.5*k,2.7,.55*s),(2.35-.5*k,2.0-.1*k,1.05*s),(2.75-.45*k,1.75-.1*k,.55*s)],.13,'hf','chest',seg=8,r2=.06,sub=5); [spike((2.75-.45*k,1.75-.1*k,.55*s),(.6,-.5,(.6*g-.3)*s),.045,.4,'bn','chest') for g in range(3)]
def schwanz():
    w=lambda x,y,z:('tail1','tail2',min(1,max(0,(-2.9-x)/.8))) if x>-3.9 else ('tail2','tail3',min(1,(-3.9-x)/.7))
    n0=len(parts); q=[(-2.4,2.6,0),(-3.4,2.2,0),(-4.4,2.1,0),(-5.4,2.6,0)]; tube(q,.85,'hf','tail1',seg=15,r2=.24,sub=6); weich(n0,w)
    for i in range(6):
        x=-2.7-i*.48; y=2.6-.12*i+(.05*i*i-.05 if i>2 else 0)*.35; r=.88-.1*i; b='tail1' if x>-3.3 else 'tail2' if x>-4.3 else 'tail3'
        surf(lambda u,v,x=x,y=y,r=r:(x-.55*u,y+(r+.14*u)*math.sin(v*math.pi),(r+.14*u)*math.cos(v*math.pi)),3,12,.12,'ch' if i%2 else 'c2',b); spike((x-.2,y+r,0),(-.5,1,0),.16,1.15-.1*i,'ic' if i%2 else 'bn',b,seg=6); [sph(.1,(x-.3,y-.1,(r+.02)*s),'gl',b,u=9,v=7) for s in S2]
    sph(.55,(-5.5,2.65,0),'c2','tail3',u=16,v=11); [spike((-5.5,2.65,0),d,.21,1.5,'bn','tail3') for d in((-1,.3,0),(-.45,.2,1),(-.45,.2,-1),(-.3,1,0),(-.5,-.8,0),(-.7,.8,.7),(-.7,.8,-.7))]
if __name__=='__main__':
    import shapes; reset(); bmats(); shapes.PGLOW=(1,.1,.5,1); rumpf(); kopf(); arme(); schwanz(); a=sys.argv[1:]
    if a[0]=='back': finish('jugg',B,size=2048,samples=6,lod=.35)
    else: preview(a[0],{b:[Matrix()] for b in B},cam={'a':(13,8,13),'f':(18,5,4),'b':(-13,9,11),'s':(2,5,20)}[a[1] if len(a)>1 else 'a'],tgt=(-.3,2.9,0),lens=50,spp=12,mood=1)
