"""Geschwungene Formen fuer Fahrzeuge: gezogene Ruempfe, anliegende Panzerschalen, Klingen, Turbinen, Duesen"""
from kit import *
from kit import _add,_xf
def cr(P,t):
    """Catmull-Rom durch P, t in 0..len-1"""
    n=len(P); i=min(int(t),n-2); f=t-i; g=lambda k:P[k] if 0<=k<n else (2*P[0]-P[1] if k<0 else 2*P[-1]-P[-2])
    a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); return .5*((2*b)+(c-a)*f+(2*a-5*b+4*c-d)*f*f+(3*b-a-3*c+d)*f**3)
V3=lambda p:np.array(p,float)
def _grid(A,B,mat,bone,smooth):
    """Zwei gleich grosse Punktraster (aussen/innen) zu einer geschlossenen Schale"""
    bm=bmesh.new(); nu,nv=len(A)-1,len(A[0])-1; a=[[bm.verts.new(p) for p in r] for r in A]; b=[[bm.verts.new(p) for p in r] for r in B]
    for i in range(nu):
        for j in range(nv): bm.faces.new((a[i][j],a[i+1][j],a[i+1][j+1],a[i][j+1])); bm.faces.new((b[i][j],b[i][j+1],b[i+1][j+1],b[i+1][j]))
    for i in range(nu): bm.faces.new((a[i][0],b[i][0],b[i+1][0],a[i+1][0])); bm.faces.new((a[i][nv],a[i+1][nv],b[i+1][nv],b[i][nv]))
    for j in range(nv): bm.faces.new((a[0][j],a[0][j+1],b[0][j+1],b[0][j])); bm.faces.new((a[nu][j],b[nu][j],b[nu][j+1],a[nu][j+1]))
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.004); bmesh.ops.dissolve_degenerate(bm,edges=bm.edges,dist=.003); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    return _add(_xf(bm,(0,0,0),(0,0,0)),mat,bone,smooth=smooth)
class Hull:
    """Rumpf aus Querschnitten: secs=[(x,[(z,y),...])] halbes Profil von oben Mitte nach unten Mitte"""
    def __init__(s,secs,off=(0,0,0)):
        s.P=[np.array([[x+off[0],y+off[1],z] for z,y in pr],float) for x,pr in secs]; s.n=len(secs); s.m=len(secs[0][1]); s.oz=off[2]
    def S(s,u,v,sd=1):
        u=min(max(u,0),s.n-1); v=min(max(v,0),s.m-1); r=cr(s.P,u); j=min(int(v),s.m-2); p=r[j]+(r[j+1]-r[j])*(v-j); p=p.copy(); p[2]=max(p[2],0)*sd+s.oz; return p
    def N(s,u,v,sd=1):
        e=.04; a=s.S(u+e,v,sd)-s.S(u-e,v,sd); b=s.S(u,v+e*3,sd)-s.S(u,v-e*3,sd); n=np.cross(a,b); l=np.linalg.norm(n)
        if l<1e-7: return np.array([0,1.,0])
        n/=l; c=cr(s.P,min(max(u,0),s.n-1)).mean(0); c[2]=s.oz; p=s.S(u,v,sd); return n if np.dot(n,p-c)>0 else -n
    def body(s,mat,bone,sub=4,smooth=28):
        bm=bmesh.new(); rows=[]
        for i in range((s.n-1)*sub+1):
            r=cr(s.P,i/sub); R=[p*np.array([1,1,1]) for p in r]; L=[p*np.array([1,1,-1]) for p in r[1:-1]][::-1]; row=[]
            for p in R+L: q=p.copy(); q[2]+=s.oz; row.append(bm.verts.new(q))
            rows.append(row)
        k=len(rows[0])
        for A,B in zip(rows,rows[1:]):
            for j in range(k): bm.faces.new((A[j],A[(j+1)%k],B[(j+1)%k],B[j]))
        bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.004); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return _add(_xf(bm,(0,0,0),(0,0,0)),mat,bone,smooth=smooth)
    def plate(s,u0,u1,v0,v1,mat,bone,th=.12,off=.02,nu=6,skew=0,skew1=None,both=True,flare=0):
        """Panzerschale, die dem Rumpf folgt. skew: schraege Vorder-/Hinterkante, flare: hintere Kante hebt ab"""
        vs=sorted({v0,v1,*[k for k in range(int(v0)+1,int(math.ceil(v1)))],(v0+v1)/2}); sk1=skew if skew1 is None else skew1
        for sd in ((1,-1) if both else (1,)):
            A=[];B=[]
            for i in range(nu+1):
                ra=[];rb=[]
                for v in vs:
                    f=(v-v0)/(v1-v0); a=u0+skew*f; b=u1+sk1*f; u=a+(b-a)*i/nu; p,n=s.S(u,v,sd),s.N(u,v,sd); o=off+flare*(1-i/nu)**2; ra.append(p+n*(o+th)); rb.append(p+n*(o-.04))
                A.append(ra);B.append(rb)
            _grid(A,B,mat,bone,30)
    def rivets(s,u0,u1,v,n,bone,r=.045,o=.14,both=True,skew=0,mat='st'):
        for sd in ((1,-1) if both else (1,)):
            for i in range(n): u=u0+(u1-u0)*i/max(1,n-1); p=s.S(u,v+skew*i,sd)+s.N(u,v+skew*i,sd)*o; sph(r,tuple(p),mat,bone,u=7,v=5)
    def vent(s,u,v0,v1,n,bone,du=.09,o=.12,both=True,mat='gl',frame=True,skew=0):
        """Lueftungsschlitze, darunter gluehend"""
        if frame: s.plate(u-du*.7,u+du*(n-.3),v0-.06,v1+.06,'cb',bone,th=.03,off=o-.02,nu=3,both=both,skew=skew)
        for k in range(n): s.plate(u+k*du,u+k*du+du*.42,v0,v1,mat if k%2==0 else 'gm',bone,th=.035 if k%2==0 else .07,off=o,nu=1,both=both,skew=skew)
    def trim(s,u,v0,v1,bone,w=.07,th=.06,o=.12,mat='gm',skew=0,both=True): s.plate(u-w/2,u+w/2,v0,v1,mat,bone,th=th,off=o,nu=1,skew=skew,both=both)
def fin(ca,cb,th,mat,bone,bulge=(0,0,0),nu=14,nv=4,edge=.2,both=False,smooth=32,tipth=.4):
    """Klinge/Finne zwischen zwei Kurven, zu den Raendern hin scharf"""
    a0=[V3(p) for p in ca]; b0=[V3(p) for p in cb]; bl=V3(bulge)
    for sd in ((1,-1) if both else (1,)):
        m=np.array([1,1,sd]); P=[]
        for i in range(nu+1):
            u=i/nu; a=cr(a0,u*(len(a0)-1)); b=cr(b0,u*(len(b0)-1)); P.append([a+(b-a)*(j/nv)+bl*math.sin(math.pi*j/nv) for j in range(nv+1)])
        A=[];B=[]
        for i in range(nu+1):
            ra=[];rb=[]
            for j in range(nv+1):
                d=P[min(i+1,nu)][j]-P[max(i-1,0)][j]; e=P[i][min(j+1,nv)]-P[i][max(j-1,0)]; n=np.cross(d,e); l=np.linalg.norm(n); n=n/l if l>1e-6 else V3((0,1,0))
                t=th/2*(edge+(1-edge)*math.sin(math.pi*j/nv)**.7)*(1-(1-tipth)*i/nu); ra.append((P[i][j]+n*t)*m); rb.append((P[i][j]-n*t)*m)
            A.append(ra);B.append(rb)
        _grid(A,B,mat,bone,smooth)
def spike(p,d,r,l,mat,bone,bend=(0,0,0),seg=8):
    p=V3(p); d=V3(d)/np.linalg.norm(d); b=V3(bend); tube([p,p+d*l*.5+b*.35,p+d*l+b],r,mat,bone,seg=seg,r2=.012,sub=4)
def nozzle(pos,r,l,bone,rot=(0,0,90),mat='dk',core=True):
    """Triebwerksduese, Oeffnung zeigt nach lokal +y (rot (0,0,90) = nach hinten)"""
    lathe([(r*.7,-l),(r*1.0,-l*.75),(r*1.02,-l*.35),(r*.82,-l*.1),(r*1.05,l*.25),(r*1.0,l*.27),(r*.72,-.02*l),(r*.6,-l*.1)],pos,mat,bone,rot=rot,seg=22,smooth=30)
    lathe([(r*1.07,-l*.62),(r*1.12,-l*.56),(r*1.12,-l*.46),(r*1.07,-l*.4)],pos,'br',bone,rot=rot,seg=22)
    if core: lathe([(r*.72,-.03*l),(r*.72,.0),(r*.3,l*.12),(.01,l*.22)],pos,'gl',bone,rot=rot,seg=18)
def turbine(pos,R,bone,rot=(0,0,0),n=9,mat='ar',ring_='st',h=.42):
    """Hubturbine: Mantelring, geschwungene Schaufeln vor gluehendem Kern"""
    M=Matrix.Translation(Vector(pos))@Euler([math.radians(a) for a in rot],'XYZ').to_matrix().to_4x4(); W=lambda x,y,z:tuple(M@Vector((x,y,z)))
    lathe([(R*.86,-h),(R*1.0,-h*.9),(R*1.12,-h*.1),(R*1.1,h*.55),(R*1.0,h*.8),(R*.9,h*.6),(R*.85,0),(R*.84,-h*.8)],pos,mat,bone,rot=rot,seg=32,smooth=30)
    torus(R*1.0,R*.045,W(0,h*.72,0),ring_,bone,rot=rot,seg=32,ring=6); torus(R*.9,R*.04,W(0,-h*.95,0),'gl',bone,rot=rot,seg=28,ring=5)
    cyl(R*.84,R*.84,.05,W(0,-h*.35,0),'gl',bone,rot=rot,seg=28)
    lathe([(R*.3,-h*.4),(R*.31,h*.3),(R*.2,h*.62),(R*.06,h*.78)],pos,mat,bone,rot=rot,seg=16); sph(R*.09,W(0,h*.78,0),'gl',bone,u=10,v=7)
    for k in range(n):
        a=2*math.pi*k/n; q=lambda r,da,y:W(r*R*math.cos(a+da),y,r*R*math.sin(a+da)); fin([q(.25,0,h*.3),q(.55,.12,h*.25),q(.88,.34,h*.12)],[q(.25,.3,-h*.05),q(.55,.52,-h*.1),q(.88,.78,-h*.12)],.05,'dk',bone,nu=5,nv=2,edge=.6)
def bigskull(pos,s,b,mat='bo',pitch=0,horns=True,jaw=True):
    """Grosser Totenkopf mit Jochbogen, Zaehnen und Hoernern, Blick +X"""
    R=Matrix.Rotation(math.radians(pitch),4,'Z'); P=lambda x,y,z:tuple(Vector(pos)+R.to_3x3()@Vector((x*s,y*s,z*s))); rz=(0,0,pitch)
    sph(.62*s,P(-.12,.18,0),mat,b,rot=rz,sc=(1.15,.9,.92),u=26,v=18)
    fin([P(.3,.36,-.46),P(.5,.42,-.25),P(.55,.33,0),P(.5,.42,.25),P(.3,.36,.46)],[P(.22,.18,-.5),P(.5,.25,-.28),P(.57,.12,0),P(.5,.25,.28),P(.22,.18,.5)],.18*s,mat,b,nu=12,nv=3,edge=.5,tipth=1)
    box((.5*s,.42*s,.56*s),P(.3,-.18,0),mat,b,rot=rz,bot=(.95,.72),top=(1,1.1)); plate([(-.07*s,-.1*s),(.07*s,-.1*s),(0,.13*s)],.06*s,P(.57,-.02,0),'cb',b,rot=rz)
    for z in(1,-1):
        sph(.17*s,P(.47,.12,.25*z),'cb',b,rot=rz,sc=(.8,.85,1.1),u=14,v=10); sph(.085*s,P(.57,.12,.24*z),'gl',b,u=12,v=8)
        tube([P(.44,-.08,.3*z),P(.24,-.1,.45*z),P(-.1,.0,.5*z)],.085*s,mat,b,seg=7,sub=4)
        if horns: tube([P(-.1,.5,.42*z),P(-.2,.85,.85*z),P(.25,1.15,1.1*z),P(.85,1.1,.95*z)],.17*s,mat,b,seg=10,r2=.012,sub=6); torus(.19*s,.035*s,P(-.12,.58,.5*z),'br',b,rot=(50*z,0,0),seg=14,ring=6)
    for k in range(-3,4): box((.07*s,.15*s,.062*s),P(.555-.012*abs(k),-.42,k*.078),mat,b,rot=rz,bot=(.8,.7))
    if jaw:
        fin([P(-.1,-.35,-.5),P(.35,-.58,-.36),P(.58,-.62,0),P(.35,-.58,.36),P(-.1,-.35,.5)],[P(-.1,-.55,-.46),P(.32,-.8,-.32),P(.55,-.86,0),P(.32,-.8,.32),P(-.1,-.55,.46)],.14*s,mat,b,nu=12,nv=3,edge=.6,tipth=1)
        for k in range(-3,4): box((.06*s,.13*s,.058*s),P(.545-.014*abs(k),-.585,k*.074),mat,b,rot=rz,top=(.8,.7))
def piston(a,b_,r,bone,k=.55):
    """Hydraulikzylinder von a nach b"""
    a,b2=V3(a),V3(b_); m=a+(b2-a)*k; tube([a,(a+m)/2,m],r,'dk',bone,seg=10,sub=1); tube([m,(m+b2)/2,b2],r*.58,'st',bone,seg=9,sub=1); 
    for p in(a,b2): sph(r*1.25,tuple(p),'gm',bone,u=10,v=8)
    sph(r*1.12,tuple(m),'br',bone,u=10,v=8)
def cable(pts,r,bone,mat='cb'): tube(pts,r,mat,bone,seg=6,sub=5)

PGLOW=(1,.05,.01,1)
# ---------- Schnelle Vorschau (Cycles, ohne Backen) ----------
def preview(fn,inst,cam=(17,17,17),tgt=(0,2.4,0),res=(900,620),spp=24,lens=60,mood=0):
    """inst: {knochen:[Matrix(Spielkoordinaten),...]}; nicht genannte Teile bleiben weg"""
    for name,(m,src,em,pr,out) in MATS.items():
        t=m.node_tree; p=t.nodes.new('ShaderNodeBsdfPrincipled'); t.links.new(src['alb'],p.inputs['Base Color']); sp=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(src['orm'],sp.inputs[0]); t.links.new(sp.outputs[1],p.inputs['Roughness']); t.links.new(sp.outputs[2],p.inputs['Metallic'])
        s2=t.nodes.new('ShaderNodeSeparateXYZ'); t.links.new(src['emi'],s2.inputs[0]); mu=t.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=2.6 if mood else 7; t.links.new(s2.outputs[0],mu.inputs[0]); p.inputs['Emission Color'].default_value=PGLOW; t.links.new(mu.outputs[0],p.inputs['Emission Strength']); t.links.new(pr.inputs['Normal'].links[0].from_socket,p.inputs['Normal']); t.links.new(p.outputs[0],out.inputs[0])
    s=bpy.context.scene; col=s.collection; Ci=C.inverted()
    for o,sm,w in list(parts):
        me=o.data
        for f in me.polygons: f.use_smooth=True
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(sm))
        L=inst.get(o['bone'],[])
        for k,M in enumerate(L): q=bpy.data.objects.new('i',me); q.matrix_world=C@M@Ci; col.objects.link(q)
        o.hide_render=True
    bm=bmesh.new(); bmesh.ops.create_grid(bm,size=60,x_segments=1,y_segments=1); me=bpy.data.meshes.new('g'); bm.to_mesh(me); g=bpy.data.objects.new('g',me); col.objects.link(g); mt=bpy.data.materials.new('g'); mt.use_nodes=True; mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.022,.02,.024,1) if mood else (.13,.065,.04,1); mt.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.95; me.materials.append(mt)
    w=bpy.data.worlds.new('w'); s.world=w; w.use_nodes=True; bg=w.node_tree.nodes['Background']; bg.inputs[0].default_value=(.05,.075,.1,1) if mood else (.35,.42,.55,1); bg.inputs[1].default_value=.4 if mood else .75
    for d,e,c_,sz in ((((9,11,-3),3.4,(1,.86,.7),.1),((-9,7,-7),6.5,(.35,.75,1),.12),((-6,3,11),2.6,(1,.25,.12),.2)) if mood else (((-9,14,-8),4.2,(1,.82,.62),.06),((10,5,-9),1.1,(.5,.7,1),.3))):
        l=bpy.data.lights.new('s','SUN'); l.energy=e; l.color=c_; l.angle=sz; lo=bpy.data.objects.new('s',l); q=(C@Vector((*d,1)).to_3d().to_4d()).to_3d(); lo.rotation_euler=q.to_track_quat('Z','Y').to_euler(); col.objects.link(lo)
    ca=bpy.data.cameras.new('c'); ca.lens=lens; co=bpy.data.objects.new('c',ca); col.objects.link(co); s.camera=co; p=(C@Vector((*cam,1))).to_3d(); t_=(C@Vector((*tgt,1))).to_3d(); co.location=p; co.rotation_euler=(p-t_).to_track_quat('Z','Y').to_euler()
    s.render.resolution_x,s.render.resolution_y=res; s.cycles.samples=spp; s.cycles.max_bounces=3; s.view_settings.view_transform='AgX'; s.view_settings.exposure=.5; s.render.filepath=fn; s.render.image_settings.file_format='PNG'; s.cycles.use_denoising=True
    try: bpy.ops.render.render(write_still=True)
    except Exception as e: s.cycles.use_denoising=False; bpy.ops.render.render(write_still=True)
    print('tris',{b:sum(sum(len(f.vertices)-2 for f in o.data.polygons) for o,_,_ in parts if o['bone']==b) for b in {o['bone'] for o,_,_ in parts}})
