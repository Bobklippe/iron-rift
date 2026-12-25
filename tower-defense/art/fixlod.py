"""Fernmodelle: Beim Vereinfachen koennen Knochen-Nummern gemittelt werden (Punkt zwischen 1 und 7 landet bei 4).
Jeder Punkt, dessen Knochenpaar bei den naechsten Punkten des feinen Modells nicht vorkommt, bekommt deren Gewichte.
Aufruf nach dem Backen: python art/fixlod.py [name ...]   (nur numpy noetig)"""
import json,base64,sys,glob,os,numpy as np
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','hd')
try:
    import bpy; from mathutils.kdtree import KDTree # viel schneller, wenn Blender da ist
except Exception: KDTree=None
names=sys.argv[1:] or [os.path.basename(f)[:-5] for f in glob.glob(H+'/*.json')]
for nm in sorted(names):
    f=f'{H}/{nm}.json'; d=json.load(open(f))
    if not isinstance(d,dict) or 'bones' not in d or not isinstance(d.get('meshes'),dict): continue
    ms=d['meshes']; ch=0
    for k in [k for k in ms if k+'_ref' in ms or k.endswith('_lod') and k[:-4] in ms]:
        def rd(m): return np.frombuffer(base64.b64decode(m['p']),np.uint16).reshape(-1,3).astype(np.float32),np.frombuffer(base64.b64decode(m['sk']),np.uint8).reshape(-1,4)
        b=k[:-4] if k.endswith('_lod') else k; P,K=rd(ms.get(b+'_ref') or ms[b]); p,s=rd(ms[k]); s=s.copy(); sc=(np.array(d['hi'])-np.array(d['lo']))/65535; P=P*sc; p=p*sc; bad=0
        use=lambda r:{int(r[0])} if r[3]<13 else {int(r[1])} if r[2]<13 else {int(r[0]),int(r[1])}
        if KDTree:
            T=KDTree(len(P)); [T.insert(v,i) for i,v in enumerate(P.tolist())]; T.balance()
            for j,v in enumerate(p.tolist()):
                u=use(s[j]); nn=[q[1] for q in T.find_n(v,12)]; al=set()
                for q in nn: al|=use(K[q])
                if not u<=al: s[j]=K[nn[0]]; bad+=1
        for i in range(0,0 if KDTree else len(p),400):
            D=((p[i:i+400,None]-P[None])**2).sum(2); N=np.argpartition(D,12,1)[:,:12]
            for j,nn in enumerate(N):
                u=use(s[i+j]); al=set()
                for q in nn: al|=use(K[q])
                if not u<=al: s[i+j]=K[nn[np.argmin(D[j][nn])]]; bad+=1
        if bad: ms[k]['sk']=base64.b64encode(s.tobytes()).decode(); ch=1
        print(nm,k,len(p),'Punkte, korrigiert',bad)
    for k in [k for k in ms if k.endswith('_ref')]: del ms[k]; ch=1
    if ch: json.dump(d,open(f,'w'),separators=(',',':'))
