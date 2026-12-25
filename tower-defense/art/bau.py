"""Rahmen fuer die Bauwerke der Voelker (Tuerme, Versorgung, Posten, Hauptbasis).
python ktbau.py bild.png gat,roc,...   |   python ktbau.py back a|b     (art/bake.sh ktta ktbau "back a")
Teilnamen: <typ>_b fest, <typ>_t drehbarer Kopf, <typ>_s dreht sich, pl Sockel, l2/l3 Stufenschmuck; Masse wie towers1.py (Sockelradius 2.3, vorne +X)"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import kit; from kit import *; from kit import _add,_xf; from shapes import *
TA=['gat','roc','las','cry','art']; TB=['bar','wal','gen','rep','cmp','rec','dri','op','hq']
def P_(a,r,y): return (r*math.cos(a),y,r*math.sin(a))
def knolle(prof,pos,mat,bone,lob=((3,.06,0),(5,.04,1),(9,.02,2)),seg=40,tw=.35,sub=3,rot=(0,0,0),sc=(1,1,1),sm=60):
    """gewachsener Drehkoerper: Profil weich gezogen, Radius mit Beulen"""
    Q=[V3((r,y,0)) for r,y in prof]; bm=bmesh.new(); rows=[]; n=(len(Q)-1)*sub
    for i in range(n+1):
        r,y,_=cr(Q,min(i/sub,len(Q)-1)); r=max(r,.01); rows.append([bm.verts.new((r*(1+sum(a*math.sin(k*t+p+y*tw*k) for k,a,p in lob))*math.cos(t)*sc[0],y*sc[1],r*(1+sum(a*math.sin(k*t+p+y*tw*k) for k,a,p in lob))*math.sin(t)*sc[2])) for t in(2*math.pi*j/seg for j in range(seg))])
    for A,B in zip(rows,rows[1:]):
        for j in range(seg): bm.faces.new((A[j],B[j],B[(j+1)%seg],A[(j+1)%seg]))
    bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); return _add(_xf(bm,pos,rot),mat,bone,smooth=sm)
def fangring(p,d,R,n,l,r,mat,b,inn=.5,a0=0):
    """Kranz aus Zaehnen um eine Oeffnung mit Achse d"""
    p=V3(p); d=V3((*d,0)[:3]); d/=np.linalg.norm(d); u=np.cross(d,V3((0,0,1))); u=u/np.linalg.norm(u) if np.linalg.norm(u)>.1 else V3((1,0,0)); v=np.cross(d,u)
    for i in range(n): a=a0+2*math.pi*i/n; e=u*math.cos(a)+v*math.sin(a); spike(tuple(p+e*R),tuple(d-e*inn),r,l*(1 if i%2 else .75),mat,b,bend=tuple(-e*l*.25*inn),seg=6)
def reif(p,d,R,r,mat,b,seg=24,rg=6,sc=(1,1,1)): return torus(R,r,tuple(p),mat,b,rot=(0,0,math.degrees(math.atan2(d[1],d[0]))-90),seg=seg,ring=rg,sc=sc)
def zusammen():
    """gleiche Teile (Bauteil, Werkstoff, Glaettung) zu einem Netz vereinen: hunderte Einzelobjekte bremsen Blender aus"""
    D={}; [D.setdefault((o['bone'],o.data.materials[0].name,sm),[]).append(o) for o,sm,w in parts]; parts.clear()
    for (b,m,sm),os_ in D.items():
        bm=bmesh.new(); [bm.from_mesh(o.data) for o in os_]
        for o in os_: me=o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(me)
        _add(bm,m,b,smooth=sm)
def run(mats,F,pre,colr,extra=None,alias=(),size=2048):
    reset(); kit.BEV=.03; kit.AOD=.5; mats(); [kit.MATS.setdefault(a,kit.MATS[b]) for a,b in alias]; shapes_glow(colr); a=sys.argv[1:]; I=Matrix.Identity(4)
    def bau(ts,pl=1):
        if pl and 'pl' in F: F['pl'](); F.get('l2',lambda:0)(); F.get('l3',lambda:0)()
        for t in ts: F[t]()
        zusammen()
    if a[0]=='back':
        bau([t for t in(extra or(TA if a[1]=='a' else TB)) if t in F],a[1]=='a'); N=[]; [N.append(o['bone']) for o,_,_ in parts if o['bone'] not in N]; finish(pre+'t'+a[1],{'root':(None,(0,0,0)),**{k:('root',(0,0,0)) for k in N}},size=size,samples=6,groups=N,margin=.002*2048/size,lod=.36); return
    ts=a[1].split(','); bau(ts); N=[]; [N.append(o['bone']) for o,_,_ in parts if o['bone'] not in N]; inst={}; big='hq' in ts; w=19 if big else 11 if 'op' in ts else 6.6; c=min(len(ts),3) if not big else len(ts); rw=(len(ts)+c-1)//c
    for i,t in enumerate(ts):
        X=Matrix.Translation(Vector(((i//c-(rw-1)/2)*-w*1.05,0,((i%c)-(c-1)/2)*w))) # Kamera schaut von +x
        for k in N:
            if k.split('_')[0]==t or (k in('pl',)+(('l2',) if i%3==1 else ('l2','l3') if i%3==2 else ()) and t in('gat','roc','las','cry','art')): inst.setdefault(k,[]).append(X)
    preview(a[0],inst,cam=tuple(q*(2.15 if big else 1.45 if w>7 else 1)*(1+.18*(rw-1)) for q in(17,11,5)),tgt=(0,4.6 if big else 1.9,0),lens=46 if not big else 44,spp=12,res=(1200,440+190*(rw-1)) if not big else (900,760),mood=1)
def shapes_glow(c):
    import shapes; shapes.PGLOW=c
