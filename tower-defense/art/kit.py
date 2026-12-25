"""Blender-Baukasten fuer Iron Rift: Teile bauen, Texturen backen, Spieldatei schreiben.
Koordinaten wie im Spiel: +X vorne, +Y oben, +Z rechts. Blender intern: (x, -z, y).
Start: python art/ares7.py  (braucht `pip install bpy`)"""
import bpy, bmesh, math, json, base64, os, sys, time
import numpy as np
from mathutils import Matrix, Vector, Euler, Quaternion
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','hd')
C=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))   # Spiel -> Blender
parts=[]; MATS={}

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    import addon_utils; addon_utils.enable('cycles')
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.use_denoising=False
    parts.clear(); MATS.clear()

def srgb(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return [x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c]

def material(name,color,metal,rough,wear='#8a8d92',wearAmt=.5,grime=.5,emis=0,paint=0,panel=0,bump=.25,organic=0,seed=0,vein='#4a0c0a',cell=7,dust='#1a0f09',chitin=0,alt='#000000',scaly=0):
    """Prozedurales Material mit Kantenverschleiss, Schmutz in Ritzen und Laufspuren."""
    m=bpy.data.materials.new(name); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links; N.clear()
    n=lambda ty,**k:[setattr(x:=N.new(ty),a,b) for a,b in k.items()] and x or N.new(ty)
    def node(ty,**k):
        x=N.new(ty)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def math_(op,a,b=None,clamp=False):
        x=node('ShaderNodeMath',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: L.new(v,x.inputs[i])
        return x.outputs[0]
    def mix(f,a,b):
        x=node('ShaderNodeMix',data_type='RGBA')
        for i,v in ((0,f),(6,a),(7,b)):
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            elif isinstance(v,(list,tuple)): x.inputs[i].default_value=(*v[:3],1)
            else: L.new(v,x.inputs[i])
        return x.outputs[2]
    def ramp(v,a,b):
        x=node('ShaderNodeMapRange',interpolation_type='SMOOTHSTEP'); x.inputs[1].default_value=a; x.inputs[2].default_value=b; L.new(v,x.inputs[0]); return x.outputs[0]
    pos=node('ShaderNodeTexCoord').outputs['Object']
    def noise(sc,det=4,rough_=.55,stretch=None):
        mp=node('ShaderNodeMapping'); L.new(pos,mp.inputs[0]); mp.inputs[1].default_value=(seed*3.1,seed*1.7,seed)
        if stretch: mp.inputs[3].default_value=stretch
        x=node('ShaderNodeTexNoise'); L.new(mp.outputs[0],x.inputs['Vector']); x.inputs['Scale'].default_value=sc; x.inputs['Detail'].default_value=det; x.inputs['Roughness'].default_value=rough_
        return x.outputs[0]
    n1=noise(2.2); n2=noise(11,5,.65); n3=noise(5,4,.6,(1,1,.18))
    bev=node('ShaderNodeBevel',samples=6); bev.inputs[0].default_value=BEV
    geo=node('ShaderNodeNewGeometry')
    dot=node('ShaderNodeVectorMath',operation='DOT_PRODUCT'); L.new(bev.outputs[0],dot.inputs[0]); L.new(geo.outputs['Normal'],dot.inputs[1])
    edge=ramp(math_('SUBTRACT',1,dot.outputs['Value']),.01,.12)
    wearM=math_('MULTIPLY',ramp(math_('ADD',math_('MULTIPLY',edge,.62),math_('MULTIPLY',n2,.55)),.5,.74),wearAmt,True)
    ao=node('ShaderNodeAmbientOcclusion',samples=8); ao.inputs['Distance'].default_value=AOD
    aoV=ao.outputs['AO']; cav=math_('SUBTRACT',1,ramp(aoV,.25,.95))
    dirt=math_('MULTIPLY',math_('ADD',cav,math_('MULTIPLY',ramp(n3,.5,.75),.55)),grime,True)
    base=srgb(color)
    v=math_('ADD',.72,math_('MULTIPLY',n1,.56))
    col=node('ShaderNodeVectorMath',operation='SCALE'); col.inputs[0].default_value=base; L.new(v,col.inputs[3]); col=col.outputs[0]
    skh=None
    if organic==2: # Haut: feine verzweigte Adern, fleckige Durchblutung, Poren und Falten
        w1=noise(1.7,3,.5); ds=node('ShaderNodeVectorMath',operation='ADD'); L.new(pos,ds.inputs[0]); cm=node('ShaderNodeCombineXYZ'); [L.new(noise(2.6+.7*i,2,.5),cm.inputs[i]) for i in range(3)]; L.new(cm.outputs[0],ds.inputs[1])
        a_=node('ShaderNodeTexNoise'); L.new(ds.outputs[0],a_.inputs['Vector']); a_.inputs['Scale'].default_value=cell; a_.inputs['Detail'].default_value=3; rd=math_('ABSOLUTE',math_('SUBTRACT',a_.outputs[0],.5)); vn=math_('MULTIPLY',math_('SUBTRACT',1,ramp(rd,.004,.03)),ramp(w1,.42,.6))
        col=mix(math_('MULTIPLY',ramp(n1,.45,.75),.45),col,srgb(alt)); col=mix(math_('MULTIPLY',vn,.7),col,srgb(vein)); fo=noise(7,3,.6,(1,1,4.5)); skh=math_('ADD',math_('MULTIPLY',vn,.5),math_('MULTIPLY',fo,.7))
    elif organic:   # Fleisch: Adern
        vo=node('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); L.new(pos,vo.inputs['Vector']); vo.inputs['Scale'].default_value=cell
        col=mix(math_('SUBTRACT',1,ramp(vo.outputs[0],0,.12)),col,srgb(vein))
    pit=None
    if chitin: # Chitin: Farbverlauf zwischen zwei Schillertoenen, feine Poren, gewachsene Wuelste
        vp=node('ShaderNodeTexVoronoi',feature='SMOOTH_F1'); L.new(pos,vp.inputs['Vector']); vp.inputs['Scale'].default_value=cell; pit=ramp(vp.outputs[0],.05,.42)
        wv=node('ShaderNodeTexWave',wave_type='BANDS'); mp=node('ShaderNodeMapping'); L.new(pos,mp.inputs[0]); mp.inputs[2].default_value=(.3,.25,.2); L.new(mp.outputs[0],wv.inputs['Vector']); wv.inputs['Scale'].default_value=1.1; wv.inputs['Distortion'].default_value=7; wv.inputs['Detail'].default_value=3
        col=mix(ramp(math_('ADD',math_('MULTIPLY',n1,.75),math_('MULTIPLY',wv.outputs[1],.3)),.4,.72),col,srgb(alt)); col=mix(math_('MULTIPLY',math_('SUBTRACT',1,pit),.55*chitin),col,[.002,.003,.003])
    sch=None
    if scaly: # Echsenhaut: gewoelbte Schuppen mit dunklen Fugen, Flecken in zweiter Farbe
        dn=node('ShaderNodeVectorMath',operation='ADD'); L.new(pos,dn.inputs[0]); cq=node('ShaderNodeCombineXYZ'); [L.new(math_('MULTIPLY',noise(3.1+.8*i,2,.5),.22),cq.inputs[i]) for i in range(3)]; L.new(cq.outputs[0],dn.inputs[1])
        ve=node('ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); L.new(dn.outputs[0],ve.inputs['Vector']); ve.inputs['Scale'].default_value=cell; vc=node('ShaderNodeTexVoronoi'); L.new(dn.outputs[0],vc.inputs['Vector']); vc.inputs['Scale'].default_value=cell; sch=ramp(ve.outputs[0],.0,.2)
        sx=node('ShaderNodeSeparateXYZ'); L.new(vc.outputs['Color'],sx.inputs[0]); col=mix(ramp(math_('ADD',math_('MULTIPLY',n1,.8),math_('MULTIPLY',sx.outputs[0],.22)),.42,.62),col,srgb(alt)); col=mix(math_('MULTIPLY',sx.outputs[1],.3),col,srgb(vein)); col=mix(math_('MULTIPLY',math_('SUBTRACT',1,sch),.8*scaly),col,srgb(dust))
    col=mix(wearM,col,srgb(wear)); col=mix(math_('MULTIPLY',dirt,.85),col,srgb(dust)); col=mix(math_('MULTIPLY',cav,.45),col,[0,0,0])
    rg=math_('ADD',rough,math_('MULTIPLY',math_('SUBTRACT',n2,.5),.35)); rg=math_('ADD',rg,math_('MULTIPLY',dirt,.35)); rg=math_('SUBTRACT',rg,math_('MULTIPLY',wearM,.18),True)
    mt=math_('ADD',math_('MULTIPLY',metal,math_('SUBTRACT',1,math_('MULTIPLY',dirt,.8))),math_('MULTIPLY',wearM,.8 if not organic else 0),True)
    # Hoehe: Kratzer, Dellen, Plattenfugen
    h=math_('ADD',math_('MULTIPLY',n2,.25),math_('MULTIPLY',n1,.35))
    if skh is not None: h=math_('ADD',h,skh)
    if sch is not None: h=math_('ADD',h,math_('MULTIPLY',sch,1.1*scaly))
    if pit is not None: h=math_('ADD',h,math_('ADD',math_('MULTIPLY',pit,.8*chitin),math_('MULTIPLY',wv.outputs[1],.5*chitin)))
    if panel:
        br=node('ShaderNodeTexBrick'); mp=node('ShaderNodeMapping'); L.new(pos,mp.inputs[0]); mp.inputs[2].default_value=(math.pi/2,0,.5); L.new(mp.outputs[0],br.inputs['Vector'])
        br.inputs['Scale'].default_value=panel; br.inputs['Mortar Size'].default_value=.012; br.inputs['Mortar Smooth'].default_value=.2
        h=math_('SUBTRACT',h,math_('MULTIPLY',br.outputs['Fac'],.9)); col=mix(math_('MULTIPLY',br.outputs['Fac'],.6),col,[.004,.003,.003])
    bp=node('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump; bp.inputs['Distance'].default_value=BEV*1.2; L.new(h,bp.inputs['Height']); L.new(bev.outputs[0],bp.inputs['Normal'])
    out=node('ShaderNodeOutputMaterial'); em=node('ShaderNodeEmission'); pr=node('ShaderNodeBsdfDiffuse'); L.new(bp.outputs[0],pr.inputs['Normal'])
    cx=node('ShaderNodeCombineXYZ')
    L.new(math_('POWER',aoV,1.15),cx.inputs[0]); L.new(rg,cx.inputs[1]); L.new(mt,cx.inputs[2])
    ex=node('ShaderNodeCombineXYZ'); ex.inputs[0].default_value=emis
    L.new(math_('MULTIPLY',paint,math_('SUBTRACT',1,math_('MAXIMUM',wearM,math_('MULTIPLY',dirt,.7)))),ex.inputs[1])
    m['_']=0; MATS[name]=(m,dict(alb=col,orm=cx.outputs[0],emi=ex.outputs[0]),em,pr,out)
    return name

# ---------- Formen ----------
def _add(bm,mat,bone,smooth=35,w=None):
    me=bpy.data.meshes.new('p'); bm.to_mesh(me); bm.free()
    o=bpy.data.objects.new('p',me); bpy.context.scene.collection.objects.link(o)
    me.materials.append(MATS[mat][0]); o['bone']=bone if isinstance(bone,str) else json.dumps(bone); parts.append((o,smooth,w)); return o
def _xf(bm,pos,rot):
    M=C@Matrix.Translation(Vector(pos))@Euler([math.radians(a) for a in rot],'XYZ').to_matrix().to_4x4()
    bm.transform(M); return bm
def box(sz,pos,mat,bone,rot=(0,0,0),top=(1,1),bot=(1,1),shift=(0,0),inset=0,cut=None,**k):
    """Quader mit verjuengtem Deckel/Boden, optional eingelassenes Feld"""
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:
        a=top if v.co.y>0 else bot; v.co.x=v.co.x*sz[0]*a[0]+(shift[0] if v.co.y>0 else 0); v.co.z=v.co.z*sz[2]*a[1]+(shift[1] if v.co.y>0 else 0); v.co.y*=sz[1]
    if inset:
        bm.normal_update(); fs=[f for f in bm.faces if max(abs(f.normal.x),abs(f.normal.z))>.8]
        r=bmesh.ops.inset_individual(bm,faces=fs,thickness=min(sz)*inset,depth=-min(sz)*inset*.45)
    return _add(_xf(bm,pos,rot),mat,bone,**k)
def cyl(r1,r2,h,pos,mat,bone,rot=(0,0,0),seg=16,cap=True,**k):
    bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=cap,segments=seg,radius1=r1,radius2=max(r2,1e-4),depth=h); bm.transform(Matrix.Rotation(-math.pi/2,4,'X')); return _add(_xf(bm,pos,rot),mat,bone,**k)
def sph(r,pos,mat,bone,rot=(0,0,0),sc=(1,1,1),u=18,v=12,half=None,**k):
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=u,v_segments=v,radius=r); bm.transform(Matrix.Rotation(-math.pi/2,4,'X'))
    if half is not None:
        g=bm.verts[:]+bm.edges[:]+bm.faces[:]; res=bmesh.ops.bisect_plane(bm,geom=g,plane_co=(0,half*r,0),plane_no=(0,-1,0),clear_outer=True)
        ed=[e for e in res['geom_cut'] if isinstance(e,bmesh.types.BMEdge)]; ex=bmesh.ops.extrude_edge_only(bm,edges=ed); 
        vs=[x for x in ex['geom'] if isinstance(x,bmesh.types.BMVert)]
        for x in vs: x.co.x*=.86; x.co.z*=.86
        ed2=[x for x in ex['geom'] if isinstance(x,bmesh.types.BMEdge) and x.is_boundary]; bmesh.ops.contextual_create(bm,geom=ed2)
    bm.transform(Matrix.Diagonal((*sc,1))); return _add(_xf(bm,pos,rot),mat,bone,**k)
def torus(R,r,pos,mat,bone,rot=(0,0,0),seg=24,ring=8,arc=360,sc=(1,1,1),**k):
    bm=bmesh.new(); n=seg if arc>=360 else seg+1; V=[]
    for i in range(n):
        a=math.radians(arc)*i/seg; V.append([bm.verts.new(((R+r*math.cos(b))*math.cos(a),r*math.sin(b),(R+r*math.cos(b))*math.sin(a))) for b in (2*math.pi*j/ring for j in range(ring))])
    for i in range(seg):
        A,B=V[i],V[(i+1)%n]
        for j in range(ring): bm.faces.new((A[j],A[(j+1)%ring],B[(j+1)%ring],B[j]))
    if arc<360: bm.faces.new(V[0]); bm.faces.new(V[-1][::-1])
    bm.transform(Matrix.Diagonal((*sc,1))); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return _add(_xf(bm,pos,rot),mat,bone,**k)
def tube(pts,r,mat,bone,seg=8,r2=None,sub=6,**k):
    """Schlauch/Horn entlang einer Kurve (Catmull-Rom)"""
    P=[Vector(p) for p in pts]; Q=[P[0]*2-P[1]]+P+[P[-1]*2-P[-2]]; S=[]
    for i in range(1,len(Q)-2):
        for j in range(sub):
            t=j/sub; a,b,c,d=Q[i-1:i+3]; S.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    S.append(P[-1]); bm=bmesh.new(); prev=None; up=Vector((.13,.97,.2)).normalized(); rows=[]
    for i,s in enumerate(S):
        d=(S[min(i+1,len(S)-1)]-S[max(i-1,0)]).normalized(); x=d.cross(up); x=x.normalized() if x.length>1e-4 else Vector((1,0,0)); y=d.cross(x); up=-y if False else up
        f=i/(len(S)-1); rr=r+((r2 if r2 is not None else r)-r)*f; rows.append([bm.verts.new(s+(x*math.cos(a)+y*math.sin(a))*rr) for a in (2*math.pi*j/seg for j in range(seg))])
    for A,B in zip(rows,rows[1:]):
        for j in range(seg): bm.faces.new((A[j],A[(j+1)%seg],B[(j+1)%seg],B[j]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    return _add(_xf(bm,(0,0,0),(0,0,0)),mat,bone,**k)
def lathe(prof,pos,mat,bone,rot=(0,0,0),sc=(1,1,1),seg=24,sq=2,**k):
    """Drehkoerper, sq>2 = eckiger (Superellipse)"""
    bm=bmesh.new(); rows=[]
    for r,y in prof:
        row=[]
        for j in range(seg):
            a=2*math.pi*j/seg; c,s=math.cos(a),math.sin(a); q=(abs(c)**sq+abs(s)**sq)**(-1/sq); row.append(bm.verts.new((r*q*c,y,r*q*s)))
        rows.append(row)
    for A,B in zip(rows,rows[1:]):
        for j in range(seg): bm.faces.new((A[j],B[j],B[(j+1)%seg],A[(j+1)%seg]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); bm.transform(Matrix.Diagonal((*sc,1))); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return _add(_xf(bm,pos,rot),mat,bone,**k)
def plate(poly,th,pos,mat,bone,rot=(0,0,0),bow=0,**k):
    """Platte aus Umriss (Liste [z,y]), Dicke in x, bow = Woelbung nach vorne"""
    bm=bmesh.new(); F=[bm.verts.new((th/2,y,z)) for z,y in poly]; B=[bm.verts.new((-th/2,y,z)) for z,y in poly]; n=len(poly)
    f=bm.faces.new(F); bm.faces.new(B[::-1])
    for i in range(n): bm.faces.new((F[i],B[i],B[(i+1)%n],F[(i+1)%n]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if bow:
        zs=[p[0] for p in poly]; zc=(min(zs)+max(zs))/2; zw=(max(zs)-min(zs))/2
        r=bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,zc),plane_no=(0,0,1))
        for v in bm.verts: v.co.x+=bow*(1-((v.co.z-zc)/zw)**2)
    return _add(_xf(bm,pos,rot),mat,bone,**k)
def surf(f,nu,nv,th,mat,bone,**k):
    """Duenne gewoelbte Flaeche (Stoff, Fluegel, Schale): f(u,v)->(x,y,z), u,v in 0..1"""
    bm=bmesh.new(); P=[[Vector(f(i/nu,j/nv)) for j in range(nv+1)] for i in range(nu+1)]; N=[]
    for i in range(nu+1):
        r=[]
        for j in range(nv+1):
            a=P[min(i+1,nu)][j]-P[max(i-1,0)][j]; b=P[i][min(j+1,nv)]-P[i][max(j-1,0)]; n=a.cross(b); r.append(n.normalized() if n.length>1e-6 else Vector((0,1,0)))
        N.append(r)
    A=[[bm.verts.new(P[i][j]+N[i][j]*th/2) for j in range(nv+1)] for i in range(nu+1)]; B=[[bm.verts.new(P[i][j]-N[i][j]*th/2) for j in range(nv+1)] for i in range(nu+1)]
    for i in range(nu):
        for j in range(nv): bm.faces.new((A[i][j],A[i+1][j],A[i+1][j+1],A[i][j+1])); bm.faces.new((B[i][j],B[i][j+1],B[i+1][j+1],B[i+1][j]))
    for i in range(nu): bm.faces.new((A[i][0],B[i][0],B[i+1][0],A[i+1][0])); bm.faces.new((A[i][nv],A[i+1][nv],B[i+1][nv],B[i][nv]))
    for j in range(nv): bm.faces.new((A[0][j],A[0][j+1],B[0][j+1],B[0][j])); bm.faces.new((A[nu][j],B[nu][j],B[nu][j+1],A[nu][j+1]))
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return _add(_xf(bm,(0,0,0),(0,0,0)),mat,bone,**k)
def ring(n,f,a0=0):
    """n-mal im Kreis: f(winkel, cos, sin, grad)"""
    for i in range(n): a=a0+2*math.pi*i/n; f(a,math.cos(a),math.sin(a),-math.degrees(a))
def bolts(pts,r,mat,bone,axis='x'):
    for p in pts: cyl(r,r*.8,r*1.1,p,mat,bone,rot={'x':(0,0,-90),'z':(90,0,0),'y':(0,0,0)}[axis],seg=6)

# ---------- Zusammenfuegen, UV, Backen ----------
BEV=.03; AOD=.6
GLP=()
def finish(name,bones,size=1024,samples=12,margin=.004,groups=None,lod=0,variants='',scale=1,full=1):
    """bones: {name:(parent,(x,y,z))}. groups: Knochen -> eigenes Teilnetz (z. B. Waffen)"""
    t0=time.time(); bn=list(bones)
    off={g:np.array([(i+1)*24.,0,0]) for i,g in enumerate(groups or [])} # Einzelteile auseinanderruecken, damit sie sich beim Backen nicht verschatten
    for o,sm,w in parts:
        if o['bone'] in off:
            for v in o.data.vertices: v.co.x+=off[o['bone']][0]
    for o,sm,w in parts: # Varianten (o['var']): eigene Koerper auf gemeinsamem Skelett und gemeinsamer Textur; Gewichte vor dem Auseinanderruecken
        if variants: a=o.data.attributes.new('vr','INT','POINT'); a.data.foreach_set('value',[variants.index(o['var'])]*len(o.data.vertices))
    for o,sm,w in parts:
        me=o.data; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm,faces=bm.faces); bm.to_mesh(me); bm.free()
        bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active=o; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(sm))
        A=me.attributes; ia=A.new('bi','INT','POINT'); gid=o['bone']; b1=me.attributes.new('b1','INT','POINT'); bw=me.attributes.new('bw','FLOAT','POINT')
        nv=len(me.vertices)
        if w: # w(x,y,z)->(knochenA,knochenB,anteilB)
            for i,v in enumerate(me.vertices):
                a,b,f=w(v.co.x,v.co.z,-v.co.y); me.attributes['bi'].data[i].value=bn.index(a); me.attributes['b1'].data[i].value=bn.index(b); me.attributes['bw'].data[i].value=f
        else:
            me.attributes['bi'].data.foreach_set('value',[bn.index(gid)]*nv); me.attributes['b1'].data.foreach_set('value',[bn.index(gid)]*nv)
    bpy.ops.object.select_all(action='DESELECT')
    for o,_,_ in parts:
        o.select_set(True)
        if variants:
            for v in o.data.vertices: v.co.x+=40*variants.index(o['var'])
    bpy.context.view_layer.objects.active=parts[0][0]; bpy.ops.object.join(); o=bpy.context.object
    gs=[i for i,x in enumerate(o.material_slots) if x.material and x.material.name in GLP] # reine Leuchtflaechen teilen sich ein Texturfeld: spart Platz, kein Ausbluten auf Nachbarn
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    if gs:
        bpy.ops.mesh.select_all(action='DESELECT'); bpy.ops.object.mode_set(mode='OBJECT')
        for p in o.data.polygons: p.select=p.material_index not in gs
        bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(60),island_margin=margin,area_weight=0,scale_to_bounds=False)
    bpy.ops.object.mode_set(mode='OBJECT'); me=o.data
    if gs:
        uv=me.uv_layers.active.data
        for p in me.polygons:
            for k,l in enumerate(p.loop_indices):
                if p.material_index in gs: a=k/len(p.loop_indices)*2*math.pi; uv[l].uv=(.98+.009*math.cos(a),.98+.009*math.sin(a))
                else: q=uv[l].uv; uv[l].uv=(q[0]*.955,q[1]*.955)
    used=[m for m in MATS.values() if m[0].name in [s.material.name for s in o.material_slots]]
    s=bpy.context.scene; s.render.bake.margin=max(4,size//128); s.cycles.samples=samples
    nodes=[]
    for m,_,_,_,_ in used: x=m.node_tree.nodes.new('ShaderNodeTexImage'); m.node_tree.nodes.active=x; nodes.append(x)
    def bake(kind):
        im=bpy.data.images.new(name+'_'+kind,size,size,float_buffer=True); im.colorspace_settings.name='Non-Color'
        for (m,src,em,pr,out),x in zip(used,nodes):
            x.image=im; L=m.node_tree.links
            if kind=='nrm': L.new(pr.outputs[0],out.inputs[0])
            else: L.new(src[kind],em.inputs[0]); L.new(em.outputs[0],out.inputs[0])
        bpy.ops.object.bake(type='NORMAL' if kind=='nrm' else 'EMIT'); a=np.empty(size*size*4,np.float32); im.pixels.foreach_get(a); a=a.reshape(size,size,4)[:,:,:3]
        if kind=='alb': a=np.where(a<=.0031308,a*12.92,1.055*np.clip(a,1e-6,None)**(1/2.4)-.055)
        save(name+'_'+kind,a,size if kind!='emi' else size//2); print('  ',kind,round(time.time()-t0,1),'s')
    for k in ('alb','nrm','orm','emi'): bake(k)
    if off:
        bi=np.zeros(len(me.vertices),np.int32); me.attributes['bi'].data.foreach_get('value',bi); co=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
        for g,d in off.items(): co[bi==bn.index(g)]-=d
        me.vertices.foreach_set('co',co.ravel()); me.update()
    if variants or scale!=1:
        co=np.zeros(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
        if variants: vr=np.zeros(len(me.vertices),np.int32); me.attributes['vr'].data.foreach_get('value',vr); co[:,0]-=40*vr
        me.vertices.foreach_set('co',(co*scale).ravel()); me.update()
    D=dict(name=name,bones=[[b,(bn.index(p) if p else -1),[round(c*scale,4) for c in q]] for b,(p,q) in bones.items()],meshes={})
    if variants: # je Variante einzeln schreiben und vereinfachen (Grenzen zuerst fuer alle gemeinsam)
        P=co*scale; lo=P.min(0)-.02; hi=P.max(0)+.02; D['lo']=[float(lo[0]),float(lo[2]),float(-hi[1])]; D['hi']=[float(hi[0]),float(hi[2]),float(-lo[1])]
        for i,k in enumerate(variants):
            q=o.copy(); q.data=o.data.copy(); bpy.context.scene.collection.objects.link(q); bm=bmesh.new(); bm.from_mesh(q.data); L=bm.verts.layers.int['vr']; bmesh.ops.delete(bm,geom=[v for v in bm.verts if v[L]!=i],context='VERTS'); bm.to_mesh(q.data); bm.free(); q.data.update()
            D2=dict(D,meshes={})
            for r_,suf in (((1,'_ref'),) if full<1 else ())+((full,''),(lod/full,'_lod')): # _ref: Vorlage fuer fixlod, fliegt danach raus
                if r_ and r_<1: bpy.ops.object.select_all(action='DESELECT'); q.select_set(True); bpy.context.view_layer.objects.active=q; md=q.modifiers.new('d','DECIMATE'); md.ratio=r_; bpy.ops.object.modifier_apply(modifier='d')
                if r_: write(q,D2,bn,[],suf); D['meshes'][k+suf]=D2['meshes']['body'+suf]
        json.dump(D,open(os.path.join(OUT,name+'.json'),'w'),separators=(',',':')); print(name,'fertig',round(time.time()-t0,1),'s'); return o
    write(o,D,bn,groups or [],'')
    if lod:
        md=o.modifiers.new('d','DECIMATE'); md.ratio=lod; bpy.ops.object.modifier_apply(modifier='d'); write(o,D,bn,groups or [],'_lod')
    json.dump(D,open(os.path.join(OUT,name+'.json'),'w'),separators=(',',':')); print(name,'fertig',round(time.time()-t0,1),'s',os.path.getsize(os.path.join(OUT,name+'.json'))//1024,'KB'); return o

def write(o,D,bn,grp,suf):
    me=o.data
    me.calc_loop_triangles(); nl=len(me.loops); co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get('co',co); co=co.reshape(-1,3)
    vi=np.empty(nl,np.int32); me.loops.foreach_get('vertex_index',vi); no=np.array([c.vector[:] for c in me.corner_normals],np.float32); uv=np.empty(nl*2,np.float32); me.uv_layers.active.data.foreach_get('uv',uv); uv=uv.reshape(-1,2)
    g=lambda k,t:(lambda a:(me.attributes[k].data.foreach_get('value',a),a)[1])(np.empty(len(me.vertices),t))
    b0,b1,bw=g('bi',np.int32),g('b1',np.int32),g('bw',np.float32)
    P=np.stack([co[vi][:,0],co[vi][:,2],-co[vi][:,1]],1); Nn=np.stack([no[:,0],no[:,2],-no[:,1]],1)
    tri=np.empty(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('loops',tri)
    key=np.concatenate([np.round(P*2000),np.round(Nn*60),np.round(uv*4096),b0[vi][:,None],b1[vi][:,None]],1).astype(np.int32); 
    enc=lambda a:base64.b64encode(a.tobytes()).decode()
    lo=P.min(0); hi=P.max(0); D.setdefault('lo',lo.tolist()); D.setdefault('hi',hi.tolist()); lo=np.array(D['lo'],np.float32); hi=np.array(D['hi'],np.float32); P=np.clip(P,lo,hi)
    tb=b0[vi[tri.reshape(-1,3)[:,0]]]
    for gname in ['body']+grp:
        sel=~np.isin(tb,[bn.index(x) for x in grp]) if gname=='body' else tb==bn.index(gname)
        if not sel.any(): continue
        T=tri.reshape(-1,3)[sel].ravel(); _,first,inv=np.unique(key[T],axis=0,return_index=True,return_inverse=True); L_=T[first]; inv=inv.ravel()
        q=np.round((P[L_]-lo)/(hi-lo)*65535).astype(np.uint16); nn=np.round(np.clip(Nn[L_],-1,1)*127).astype(np.int8); u=np.round(np.clip(uv[L_],0,1)*65535).astype(np.uint16)
        w1=np.round(bw[vi[L_]]*255).astype(np.uint8); sk=np.stack([b0[vi[L_]],b1[vi[L_]],255-w1,w1],1).astype(np.uint8)
        D['meshes'][gname+suf]=dict(n=len(L_),p=enc(q),nr=enc(nn),uv=enc(u),sk=enc(sk),ix=enc(inv.astype(np.uint16 if len(L_)<65536 else np.uint32)),tris=len(T)//3)
        print('  ',gname+suf,'verts',len(L_),'tris',len(T)//3)

def save(fn,a,size=None):
    a=np.clip(a,0,1); h=a.shape[0]
    if size and size!=h: k=h//size; a=a.reshape(size,k,size,k,3).mean((1,3)); h=size
    im=bpy.data.images.new('s',h,h); im.colorspace_settings.name='Non-Color'; b=np.ones((h,h,4),np.float32); b[:,:,:3]=a; im.pixels.foreach_set(b.ravel())
    im.filepath_raw=os.path.join(OUT,fn+'.webp'); im.file_format='WEBP'; im.save(quality=90 if fn.endswith('nrm') else 84)
