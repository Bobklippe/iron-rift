"""Trennt die vereinfachten Netze in eine eigene Datei: Handys laden nur name_lod.json. python lodsplit.py ktva ktvb"""
import json,sys,os
H=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','hd')
for n in sys.argv[1:]:
    p=os.path.join(H,n+'.json'); D=json.load(open(p)); M=D['meshes']; L={k[:-4]:v for k,v in M.items() if k.endswith('_lod')}
    if not L: print(n,'schon getrennt'); continue
    for suf,m in(('_lod',L),('',{k:v for k,v in M.items() if not k.endswith('_lod') and v['n']})): D['meshes']={k:v for k,v in m.items() if v['n']}; q=os.path.join(H,n+suf+'.json'); json.dump(D,open(q,'w'),separators=(',',':')); print(q,os.path.getsize(q)//1024,'KB')
