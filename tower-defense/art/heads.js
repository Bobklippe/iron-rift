// node art/heads.js : traegt die Entwuerfe aus src/a0_heads.js in art/parts.json ein
const fs=require('fs'),D=__dirname+'/';const{THD,HIVED}=new Function(fs.readFileSync(D+'../src/a0_heads.js','utf8')+';return{THD,HIVED}')();
const f=fs.readFileSync(D+'../hd/forge.js','utf8'),pick=(a,b)=>f.slice(f.indexOf(a),f.indexOf(b)).replace(/export /g,'');const{canon,hash}=new Function(pick('const f2=','const gunzip')+';return{canon,hash}')();
const J=JSON.parse(fs.readFileSync(D+'parts.json'));for(const h in J)if(J[h].keys[0].startsWith('ar:th')||J[h].keys[0].startsWith('ar:hive'))delete J[h];
const nz=d=>{const o={};for(const k of['b','t','g'])o[k]=(d[k]||[]).map(i=>[i[0],i[1],i[2]||[0,0,0],i[3]||[1,1,1],i[4]||[0,0,0]]);return o};let n=0;
const add=(fk,key,cat,d,x)=>{J[hash(canon(d,q=>q))]={fk,cat,keys:['ar:'+key],def:nz(d),g:'td',...x};n++};
for(const k in THD)for(const t in THD[k])add(k,'th'+k+t,'u',THD[k][t]);for(const k in HIVED)add(k,'hive'+k,'b',HIVED[k],{bud:16000});
fs.writeFileSync(D+'parts.json',JSON.stringify(J));console.log(n,'Koepfe eingetragen,',Object.keys(J).length,'Teile');
