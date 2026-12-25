/* Laedt die Schmiede-Modelle (f_<fraktion>.json) und gibt fuer jede Baukasten-Definition das feine Modell heraus.
   Wird von Tower Defense (Arena) und Rostfront gemeinsam benutzt. */
import * as THREE from 'three';
const f2=v=>String(Math.round(Math.round((v||0)*1000)/10+1e-6)/100+0);
/* Schluessel einer Definition: muss zu art/parts.json passen */
export const canon=(d,NM)=>['b','t','g'].map(k=>(d&&d[k]||[]).map(i=>[NM(i[0]),k==='t'?0:Array.isArray(i[1])?i[1].map(f2):String(i[1]).toLowerCase(),(i[2]||[0,0,0]).map(f2),(i[3]||[1,1,1]).map(f2),(i[4]||[0,0,0]).map(f2)].join('|')).join(';')).join('#');
export const hash=s=>{let a=2166136261,b=5381;for(let i=0;i<s.length;i++){const c=s.charCodeAt(i);a=Math.imul(a^c,16777619)>>>0;b=(Math.imul(b,33)^c)>>>0}return a.toString(36)+b.toString(36)};
const gunzip=async u8=>new Uint8Array(await new Response(new Blob([u8]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
async function loadPack(base,fk,pre='f_'){const j=await(await fetch(base+pre+fk+'.json')).json(),s=atob(j.d),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);const b=(await gunzip(u)).buffer,geo=new Map();
 return h=>{if(geo.has(h))return geo.get(h);const m=j.h[h];if(!m){geo.set(h,null);return null}let[o,n,ni,big,lx,ly,lz,sx,sy,sz]=m;const lo=[lx,ly,lz],sc=[sx,sy,sz],q=new Uint16Array(b.slice(o,o+n*6)),P=new Float32Array(n*3);for(let a=0;a<3;a++)for(let i=0;i<n;i++)P[i*3+a]=lo[a]+q[a*n+i]/65535*sc[a];o+=n*6;
  const un=T=>{const S=new T(b,o,n*4),D=new T(n*4);for(let a=0;a<4;a++)for(let i=0;i<n;i++)D[i*4+a]=S[a*n+i];o+=n*4;return D};const N=un(Int8Array),A=un(Uint8Array),B=un(Uint8Array),I=big?new Uint32Array(b.slice(o,o+ni*4)):new Uint16Array(b.slice(o,o+ni*2));
  const g=new THREE.BufferGeometry(),nb=new THREE.InterleavedBuffer(N,4);g.setAttribute('position',new THREE.BufferAttribute(P,3));g.setAttribute('normal',new THREE.InterleavedBufferAttribute(nb,3,0,true));g.setAttribute('fD',new THREE.InterleavedBufferAttribute(nb,1,3,false));g.setAttribute('fA',new THREE.BufferAttribute(A,4,true));g.setAttribute('fB',new THREE.BufferAttribute(B,4,true));g.setIndex(new THREE.BufferAttribute(I,1));g.computeBoundingSphere();g.computeBoundingBox();g.userData.forge=1;geo.set(h,g);return g}}
/* Feintexturen: 4 Lagen (Metall, Chitin, Schuppen, Holz) */
async function detail(base,sz){const im=u=>new Promise((ok,no)=>{const i=new Image();i.onload=()=>ok(i);i.onerror=no;i.crossOrigin='anonymous';i.src=u});const[m,o]=await Promise.all([im(base+'metal_n.webp'),im(base+'d_org.webp')]);const c=document.createElement('canvas');c.width=sz;c.height=sz;const x=c.getContext('2d',{willReadFrequently:true}),D=new Uint8Array(sz*sz*16);
 for(let k=0;k<4;k++){x.clearRect(0,0,sz,sz);if(k)x.drawImage(o,(k-1)*512,0,512,512,0,0,sz,sz);else x.drawImage(m,0,0,sz,sz);D.set(x.getImageData(0,0,sz,sz).data,k*sz*sz*4)}
 const t=new THREE.DataArrayTexture(D,sz,sz,4);t.format=THREE.RGBAFormat;t.wrapS=t.wrapT=THREE.RepeatWrapping;t.minFilter=THREE.LinearMipmapLinearFilter;t.magFilter=THREE.LinearFilter;t.generateMipmaps=true;t.anisotropy=4;t.needsUpdate=true;return t}
const VH='attribute vec4 fA,fB;attribute float fD;varying vec4 vFA,vFB;varying vec3 vFP,vFN;flat varying float vFD;\n',
 VB='#include <project_vertex>\nvFA=fA;vFB=fB;vFD=fD;vFP=position*length(modelMatrix[0].xyz);vFN=normal;',
 FH='precision highp sampler2DArray;uniform sampler2DArray uDet;uniform vec3 uTeam,uTint;uniform float uFT,uGl,uDS,uLf;uniform mat3 normalMatrix;varying vec4 vFA,vFB;varying vec3 vFP,vFN;flat varying float vFD;\n';
const REP=[['#include <map_fragment>',`vec3 fN=normalize(vFN+1e-5),fw=pow(abs(fN),vec3(4.));fw/=fw.x+fw.y+fw.z;float fl=floor(vFD+.5);vec3 fq=vFP*uDS*(fl<.5?.42:fl<1.5?.36:fl<2.5?.95:.4);vec4 fx=texture(uDet,vec3(fq.zy,fl)),fy=texture(uDet,vec3(fq.xz,fl)),fz=texture(uDet,vec3(fq.xy,fl));float fh=fx.b*fw.x+fy.b*fw.y+fz.b*fw.z;
 vec3 fc=vFA.rgb*vFA.rgb;float fg=vFB.a,ft=vFB.b;diffuseColor.rgb=fc*uTint*uLf*mix(.55,1.35,fh)*(1.-step(.01,fg));diffuseColor.rgb=mix(diffuseColor.rgb,uTeam*(.12+.5*fh),ft);diffuseColor.rgb*=mix(.45,1.,vFA.a);`],
 ['#include <roughnessmap_fragment>','float roughnessFactor=clamp(vFB.r+(.5-fh)*.4,.1,1.);'],['#include <metalnessmap_fragment>','float metalnessFactor=vFB.g;'],
 ['#include <normal_fragment_maps>',`{vec2 a=fx.xy*2.-1.,b=fy.xy*2.-1.,d=fz.xy*2.-1.;vec3 on=fN+(vec3(0.,a.y,a.x)*fw.x+vec3(b.x,0.,b.y)*fw.y+vec3(d.xy,0.)*fw.z)*(fl<.5?.5:fl>1.5&&fl<2.5?.6:.85);normal=normalize(normalMatrix*on)*(gl_FrontFacing?1.:-1.);}`],
 ['#include <emissivemap_fragment>','totalEmissiveRadiance=fc*fg*7.*uGl*(.86+.14*sin(uFT*3.+vFP.y*2.+vFP.x))+uTeam*ft*(.28+.4*fh);'],
 ['#include <aomap_fragment>','reflectedLight.indirectDiffuse*=vFA.a;reflectedLight.indirectSpecular*=vFA.a*vFA.a;']];
export async function makeForge(base,o={}){const packs={},wait={},det=await detail(base,o.mobile?256:512),T={value:0},NM=o.name;
 const F={T,has:fk=>!!packs[fk],load:fk=>wait[fk]||(wait[fk]=loadPack(base,fk,o.pre).then(p=>{packs[fk]=p}).catch(e=>{wait[fk]=null;throw e})),
  geo:(fk,def)=>{const p=packs[fk];if(!p||!def)return null;let h=def.__h;if(h===undefined){const s=canon(def,NM);h=s.length<4?'':hash(s);Object.defineProperty(def,'__h',{value:h})}if(!h)return null;const g=p(h);if(g&&!g.userData.lo)g.userData.lo=p(h+'l')||g;return g},
  /* wrap: Nebel-Einbau des jeweiligen Spiels, bekommt das fertige Material */
  mat:(team,p={})=>{const m=new THREE.MeshStandardMaterial({color:0xffffff});const U={uDet:{value:det},uTeam:{value:new THREE.Color(team)},uTint:{value:new THREE.Color(p.tint||'#ffffff')},uFT:T,uGl:{value:p.gl??1},uDS:{value:p.ds??1},uLf:{value:p.lift??1.5}};
   m.userData.ext={key:'forge',U,head:FH,rep:REP,vh:VH,vb:VB};return m},
  /* fuer Spiele ohne eigenes ext-System */
  patch:(sh,m)=>{const e=m.userData.ext;Object.assign(sh.uniforms,e.U);sh.vertexShader=e.vh+sh.vertexShader.replace('#include <project_vertex>',e.vb);let f=sh.fragmentShader;for(const[a,b]of e.rep)f=f.replace(a,b);sh.fragmentShader=e.head+f}};return F}
