/* Neue Optik: Materialien, Licht, Boden, Dunst, Kontaktschatten, Explosionen, Bildnachbearbeitung */
import * as THREE from 'three';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
const V=THREE.Vector3;
export function makeWorld(c,T){
 const{renderer,scene,camera,composer,bloom,hemi,sun,mobile}=c;
 const U={uHT:{value:0},uNoise:{value:T.noise},uMetal:{value:T.metal},uGC:{value:T.gc},uGN:{value:T.gn},uRC:{value:T.rc},uRN:{value:T.rn},uAO:{value:null},uAOB:{value:new THREE.Vector4()},uMist:{value:new THREE.Color('#c07a4a')},uMistA:{value:.5},uRimC:{value:new THREE.Color('#ffb884')}};
 const HEADV='varying vec3 vHP;varying vec3 vHN;varying vec3 vHO;varying vec3 vHOn;\n';
 const VERT='#include <project_vertex>\nvHP=(modelMatrix*vec4(transformed,1.0)).xyz;vHN=mat3(modelMatrix)*objectNormal;vHO=position*length(modelMatrix[0].xyz);vHOn=normal;';
 const COMMON=HEADV+'uniform float uHT;uniform sampler2D uNoise;uniform vec3 uMist;uniform float uMistA;uniform vec3 uRimC;\n';
 /* Wolkenschatten + Bodendunst, danach erst Kriegsnebel */
 const END=(rim)=>`#include <opaque_fragment>
 {vec3 vd=normalize(cameraPosition-vHP);${rim?`float rf=pow(1.-clamp(dot(normalize(vHN),vd),0.,1.),3.);gl_FragColor.rgb+=uRimC*rf*${rim}*(.35+.65*clamp(vHN.y+.4,0.,1.));`:''}
 float cn=texture2D(uNoise,vHP.xz*.0055+uHT*vec2(.006,.0035)).g;gl_FragColor.rgb*=mix(.66,1.1,smoothstep(.36,.62,cn));
 float mn=texture2D(uNoise,vHP.xz*.012+uHT*vec2(.011,.004)).r*.6+texture2D(uNoise,vHP.xz*.031-uHT*vec2(.009,-.013)).b*.4;
 float ma=exp(-max(vHP.y-.2,0.)*.5)*smoothstep(.34,.72,mn)*uMistA;gl_FragColor.rgb=mix(gl_FragColor.rgb,uMist*mix(.55,1.,cn),ma);}`;
 const TERR=[
 ['#include <map_fragment>',`#include <map_fragment>
 vec3 hN=normalize(vHN);vec4 hn1=texture2D(uGN,vHP.xz*.082),hn2=texture2D(uGN,vHP.zx*.0293+.37);float hb=smoothstep(.42,.6,texture2D(uNoise,vHP.xz*.021).b);
 vec4 gN=mix(hn1,hn2,hb*.75);vec3 gC=mix(texture2D(uGC,vHP.xz*.082).rgb,texture2D(uGC,vHP.zx*.0293+.37).rgb,hb*.75);
 vec2 wS=pow(abs(hN.xz),vec2(3.));wS/=(wS.x+wS.y+1e-4);vec4 rX=texture2D(uRN,vHP.zy*vec2(.05,.066)),rZ=texture2D(uRN,vHP.xy*vec2(.05,.066));vec3 rC=texture2D(uRC,vHP.zy*vec2(.05,.066)).rgb*wS.x+texture2D(uRC,vHP.xy*vec2(.05,.066)).rgb*wS.y;float rH=rX.b*wS.x+rZ.b*wS.y;
 float rk=smoothstep(.07,.24,(1.-hN.y)+(rH-gN.b)*.22);vec3 hc=mix(gC*1.75,rC*1.9,rk);vec3 mc=diffuseColor.rgb;
 float wet=smoothstep(2.2,5.,mc.r/(mc.g+.004))*smoothstep(.035,.1,mc.r);wet=max(wet,smoothstep(1.7,3.,mc.g/(mc.r+.004))*smoothstep(.03,.1,mc.g));
 vec3 lum=vec3(dot(mc,vec3(.35,.5,.15)));mc=mix(mc,mix(lum*vec3(1.22,1.,.8),mc,.36),1.-wet);diffuseColor.rgb=mc*mix(hc,vec3(.9),wet*.7)*1.32;
 vec2 au=(vHP.xz-uAOB.xy)/uAOB.zw;float tAO=texture2D(uAO,au).r;diffuseColor.rgb*=mix(.36,1.08,tAO);`],
 ['#include <roughnessmap_fragment>','float roughnessFactor=mix(mix(.98,.7,smoothstep(.5,.85,gN.b)),mix(.95,.62,rH),rk);roughnessFactor=mix(roughnessFactor,.16,wet);'],
 ['#include <normal_fragment_maps>',`{vec3 wn=hN;vec2 g=(gN.xy*2.-1.)*(1.-wet*.6);wn+=vec3(g.x,0.,g.y)*(1.-rk)*.62;vec2 a=rX.xy*2.-1.,b=rZ.xy*2.-1.;wn+=(vec3(0.,a.y,a.x)*wS.x+vec3(b.x,b.y,0.)*wS.y)*rk*1.15;normal=normalize((viewMatrix*vec4(normalize(wn),0.)).xyz);}`]];
 const ROCK=[['#include <map_fragment>',`#include <map_fragment>
 vec3 hN=normalize(vHN);vec3 w3=pow(abs(hN),vec3(3.));w3/=w3.x+w3.y+w3.z;vec4 rX=texture2D(uRN,vHP.zy*.13),rY=texture2D(uRN,vHP.xz*.13),rZ=texture2D(uRN,vHP.xy*.13);vec3 rC=texture2D(uRC,vHP.zy*.13).rgb*w3.x+texture2D(uRC,vHP.xz*.13).rgb*w3.y+texture2D(uRC,vHP.xy*.13).rgb*w3.z;float rH=rX.b*w3.x+rY.b*w3.y+rZ.b*w3.z;
 float du=smoothstep(.55,.95,hN.y+(rH-.5)*.3);diffuseColor.rgb=mix(rC*vec3(.62,.5,.42),texture2D(uGC,vHP.xz*.12).rgb*vec3(.6,.42,.3),du*.8);`],
  ['#include <roughnessmap_fragment>','float roughnessFactor=mix(.95,.6,rH);'],['#include <metalnessmap_fragment>','float metalnessFactor=0.;'],
  ['#include <normal_fragment_maps>','{vec2 a=rX.xy*2.-1.,q=rY.xy*2.-1.,b=rZ.xy*2.-1.;normal=normalize((viewMatrix*vec4(normalize(hN+(vec3(0.,a.y,a.x)*w3.x+vec3(q.x,0.,q.y)*w3.y+vec3(b.x,b.y,0.)*w3.z)*.9),0.)).xyz);}']];
 const GEN=[
 ['#include <map_fragment>',`#include <map_fragment>
 vec3 oN=normalize(vHOn),oW=pow(abs(oN),vec3(4.));oW/=oW.x+oW.y+oW.z;vec3 oq=vHO*.34;vec4 dX=texture2D(uMetal,oq.zy),dY=texture2D(uMetal,oq.xz),dZ=texture2D(uMetal,oq.xy);float dH=dX.b*oW.x+dY.b*oW.y+dZ.b*oW.z;
 float gr=texture2D(uNoise,oq.xy*.31+oq.zz*.17).r;diffuseColor.rgb*=mix(.62,1.28,smoothstep(.3,.75,dH))*mix(.72,1.12,smoothstep(.3,.65,gr))*mix(.62,1.,smoothstep(-.6,.5,vHN.y));`],
 ['#include <roughnessmap_fragment>','float roughnessFactor=clamp(roughness+(.55-dH)*.7+(gr-.5)*.35,.12,1.);'],
 ['#include <normal_fragment_maps>',`#include <normal_fragment_maps>
 #ifndef FLAT_SHADED
 {vec2 x=dX.xy*2.-1.,y=dY.xy*2.-1.,z=dZ.xy*2.-1.;vec3 on=oN+(vec3(0.,x.y,x.x)*oW.x+vec3(y.x,0.,y.y)*oW.y+vec3(z.xy,0.)*oW.z)*.55;normal=normalize(nMat*on)*(gl_FrontFacing?1.:-1.);
 #ifndef DOUBLE_SIDED
 normal=normalize(nMat*on);
 #endif
 }
 #endif`]];
 const kind=m=>m.userData.rock?'rock':m.userData.ext?'ext':m.userData.terr?'terr':m.transparent||m.emissiveIntensity>1.9&&m.color.r<.01?'soft':'gen';
 function patch(sh,m,on){const k=kind(m);Object.assign(sh.uniforms,U);if(k==='ext')Object.assign(sh.uniforms,m.userData.ext.U);if(!on){/* Fahrzeuge fahren auch in den Einsaetzen mit alter Kulisse: nur Glut und Lack einsetzen */if(k==='ext'){const e=m.userData.ext;let f=sh.fragmentShader;for(const[a,b]of e.rep)f=f.replace(a,b);sh.fragmentShader=e.head+f}return}sh.vertexShader=HEADV+sh.vertexShader.replace('#include <project_vertex>',VERT);let f=sh.fragmentShader,h=COMMON;
  if(k==='ext'){const e=m.userData.ext;Object.assign(sh.uniforms,e.U);h+=e.head;for(const[a,b]of e.rep)f=f.replace(a,b);f=f.replace('#include <opaque_fragment>',END(m.userData.rim??.55))}
  else if(k==='terr'){h+='uniform sampler2D uGC,uGN,uRC,uRN,uAO;uniform vec4 uAOB;\n';for(const[a,b]of TERR)f=f.replace(a,b);f=f.replace('#include <opaque_fragment>',END(0))}
  else if(k==='rock'){h+='uniform sampler2D uGC,uRC,uRN;\n';for(const[a,b]of ROCK)f=f.replace(a,b);f=f.replace('#include <opaque_fragment>',END('.12'))}
  else if(k==='gen'){h+='uniform sampler2D uMetal;uniform mat3 normalMatrix;\n#define nMat normalMatrix\n';for(const[a,b]of GEN)f=f.replace(a,b);f=f.replace('#include <opaque_fragment>',END('.3'))}
  sh.fragmentShader=h+f}
 const keyOf=m=>{const k=kind(m);return'hd-'+(k==='ext'?m.userData.ext.key+(m.userData.rim??''):k)};

 /* Himmel als Lichtquelle (Spiegelungen + Umgebungslicht) */
 let env=null;function mkEnv(lt){const s=new THREE.Scene(),m=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{a:{value:new THREE.Color(lt.zen)},b:{value:new THREE.Color(lt.hor)},g:{value:new THREE.Color(lt.gnd)},s:{value:new THREE.Color(lt.sunC)},d:{value:new V(...lt.dir).normalize()}},vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'uniform vec3 a,b,g,s,d;varying vec3 p;void main(){vec3 n=normalize(p);float h=n.y;vec3 c=h>0.?mix(b,a,pow(h,.45)):mix(b*.5,g,pow(-h,.35));c+=b*1.4*exp(-abs(h)*9.);float k=max(dot(n,d),0.);c+=s*(pow(k,5.)*.7+pow(k,60.)*5.+smoothstep(.985,.995,k)*22.);float st=step(.93,fract(n.x*3.+n.z*2.))*step(.1,h)*step(h,.5);c+=vec3(.35,.5,.8)*st*.35;gl_FragColor=vec4(c,1.);}'});
  s.add(new THREE.Mesh(new THREE.SphereGeometry(50,48,24),m));const g=new THREE.PMREMGenerator(renderer),t=g.fromScene(s,.01).texture;g.dispose();return t}

 /* Kontaktschatten unter Einheiten und Gebaeuden */
 const bc=document.createElement('canvas');bc.width=bc.height=64;{const x=bc.getContext('2d'),g=x.createRadialGradient(32,32,2,32,32,31);g.addColorStop(0,'rgba(0,0,0,.85)');g.addColorStop(.45,'rgba(0,0,0,.5)');g.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=g;x.fillRect(0,0,64,64)}
 const blobs=new THREE.InstancedMesh(new THREE.PlaneGeometry(1,1).rotateX(-Math.PI/2),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(bc),transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4}),260);blobs.frustumCulled=false;blobs.count=0;blobs.renderOrder=1;blobs.visible=false;scene.add(blobs);
 const _o=new THREE.Object3D(),_n=new V(),UP=new V(0,1,0);let bn=0;
 const blob=(x,y,r)=>{if(bn>=260)return;const e=8,gx=(c.gy(x+e,y)-c.gy(x-e,y))/(2*e)*10,gz=(c.gy(x,y+e)-c.gy(x,y-e))/(2*e)*10;_n.set(-gx,1,-gz).normalize();_o.position.set(c.WX(x),c.gy(x,y)+.12,c.WZ(y));_o.quaternion.setFromUnitVectors(UP,_n);_o.scale.set(r*2,1,r*2);_o.updateMatrix();blobs.setMatrixAt(bn++,_o.matrix)};

 /* Feuerbaelle: Rauschen, das von weissglut zu Rauch abkuehlt */
 const FB=[],fg=new THREE.PlaneGeometry(1,1);for(let i=0;i<(mobile?14:26);i++){const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:{n:{value:T.noise},l:{value:0},s:{value:Math.random()*9},t:{value:new THREE.Color()}},vertexShader:'varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'uniform sampler2D n;uniform float l,s;uniform vec3 t;varying vec2 u;void main(){float r=length(u);vec2 q=u*.22+s;float a=texture2D(n,q+vec2(0.,-l*.12)).r,b=texture2D(n,q*2.7+vec2(l*.1,-l*.3)).b;float d=1.-r*(1.05+.0*l)+(a-.5)*1.5+(b-.5)*.8;float th=mix(-.15,.75,l*l);float k=smoothstep(th,th+.35,d)*smoothstep(1.,.72,r);float heat=clamp((1.-l*1.55)+(d-.7)*.7,0.,1.);vec3 f=mix(vec3(.035,.028,.025),t*1.6,smoothstep(.05,.45,heat));f=mix(f,vec3(6.,3.6,1.5),smoothstep(.5,1.,heat));float al=k*mix(1.,.55,l);gl_FragColor=vec4(f*al,al*mix(.75,1.,l));}'});const o=new THREE.Mesh(fg,m);o.visible=false;o.renderOrder=4;scene.add(o);FB.push({o,m,l:0,d:1,r:1,vy:0})}
 let fi=0;const fire=(p,r,d,col,vy=2)=>{const f=FB[fi++%FB.length];f.o.visible=true;f.o.position.copy(p);f.l=0;f.d=d;f.r=r;f.vy=vy;f.m.uniforms.s.value=Math.random()*9;f.m.uniforms.t.value.set(col);f.rot=Math.random()*6.28};
 /* Druckwelle */
 const RW=[];for(let i=0;i<8;i++){const m=new THREE.Mesh(new THREE.RingGeometry(.72,1,56).rotateX(-Math.PI/2),new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:THREE.AdditiveBlending,side:THREE.DoubleSide,uniforms:{a:{value:0},c:{value:new THREE.Color()}},vertexShader:'varying float r;void main(){r=length(position.xz);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'uniform float a;uniform vec3 c;varying float r;void main(){float k=smoothstep(.72,.97,r)*smoothstep(1.,.97,r);gl_FragColor=vec4(c*k*a,1.);}'}));m.visible=false;m.renderOrder=3;scene.add(m);RW.push({m,l:0,d:.4,r:1})}
 let ri=0;const wave=(p,r,col,d=.45)=>{const w=RW[ri++%RW.length];w.m.visible=true;w.m.position.copy(p);w.l=0;w.d=d;w.r=r;w.m.material.uniforms.c.value.set(col).multiplyScalar(1.6)};
 function boom(p,r,col){const s=Math.max(1.2,Math.min(9,r*.11)),q=new V();fire(p,s*1.5,.55+s*.07,col,3);if(s>2){for(let i=0;i<Math.min(5,s);i++){q.set(p.x+(Math.random()-.5)*s*1.2,p.y+Math.random()*s*.5,p.z+(Math.random()-.5)*s*1.2);fire(q,s*(.7+Math.random()*.6),.7+Math.random()*.7,col,2+Math.random()*3)}wave(p,s*2.6,col);for(let i=0;i<(mobile?6:14);i++)c.PSN.add(p.x,p.y+.3,p.z,c.R(-1,1)*s*3,c.R(2,5)+s*1.6,c.R(-1,1)*s*3,c.R(.6,1.2),c.R(.2,.5),'#2a1c14',1,24);for(let i=0;i<(mobile?6:12);i++)c.PSA.add(p.x,p.y+.3,p.z,c.R(-1,1)*s*4.5,c.R(2,6)+s*1.8,c.R(-1,1)*s*4.5,c.R(.3,.8),c.R(.18,.4),'#ffb050',3,20)}}

 /* Bildnachbearbeitung: Farbstimmung, Schaerfe, Randabdunklung, Korn */
 const grade=new ShaderPass({uniforms:{tDiffuse:{value:null},px:{value:new THREE.Vector2()},t:{value:0},hurt:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader:'uniform sampler2D tDiffuse;uniform vec2 px;uniform float t,hurt;varying vec2 u;void main(){vec3 c=texture2D(tDiffuse,u).rgb;vec3 b=(texture2D(tDiffuse,u+vec2(px.x,0.)).rgb+texture2D(tDiffuse,u-vec2(px.x,0.)).rgb+texture2D(tDiffuse,u+vec2(0.,px.y)).rgb+texture2D(tDiffuse,u-vec2(0.,px.y)).rgb)*.25;c=clamp(c+(c-b)*.42,0.,1.);float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.1);c+=(1.-smoothstep(0.,.42,l))*vec3(-.006,.006,.022);c=mix(c,c*c*(3.-2.*c),.28);vec2 q=u-.5;float v=dot(q,q);c*=1.-v*.75;c=mix(c,vec3(.45,.0,.0),hurt*smoothstep(.12,.5,v)*.7);float n=fract(sin(dot(u*vec2(913.,717.)+t,vec2(12.98,78.2)))*43758.5);c+=(n-.5)*.018;gl_FragColor=vec4(c,1.);}'});
 grade.enabled=false;composer.addPass(grade);
 const old={bs:bloom.strength,br:bloom.radius,bt:bloom.threshold,ex:renderer.toneMappingExposure,sm:sun.shadow.mapSize.x,hi:hemi.intensity};
 const setSamples=n=>{for(const r of[composer.renderTarget1,composer.renderTarget2])if(r.samples!==n){r.samples=n;r.dispose()}};
 const setShadow=n=>{if(sun.shadow.mapSize.x!==n){sun.shadow.mapSize.set(n,n);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}}};
 let sunI=0;
 function enable(on,q,lt){grade.enabled=on;blobs.visible=on;for(const f of FB)f.o.visible=false;for(const w of RW)w.m.visible=false;
  if(on){if(!env)env=mkEnv(lt);scene.environment=env;bloom.strength=.55;bloom.radius=.6;bloom.threshold=1.0;renderer.toneMappingExposure=1.12;hemi.intensity=.28;setSamples(q==='hoch'?4:2);setShadow(q==='hoch'?(mobile?2048:4096):(mobile?1536:2048));sun.color.set(lt.sunC);sun.intensity=lt.sunI}
  else{scene.environment=null;bloom.strength=old.bs;bloom.radius=old.br;bloom.threshold=old.bt;renderer.toneMappingExposure=old.ex;hemi.intensity=old.hi;setSamples(0);setShadow(old.sm)}}
 function ao(heights,TW,TH,box){const n=TW*TH,h=Float32Array.from(heights),b1=Float32Array.from(heights),b2=Float32Array.from(heights);c.blur(b1,TW,TH,4);c.blur(b2,TW,TH,14);const d=new Uint8Array(n);for(let i=0;i<n;i++){const v=1-Math.max(0,(b1[i]-h[i])*7)-Math.max(0,(b2[i]-h[i])*2.6)+Math.max(0,(h[i]-b1[i])*3);d[i]=Math.max(0,Math.min(255,(v*.86)*255))}if(U.uAO.value)U.uAO.value.dispose();const t=new THREE.DataTexture(d,TW,TH,THREE.RedFormat);t.minFilter=t.magFilter=THREE.LinearFilter;t.unpackAlignment=1;t.needsUpdate=true;U.uAO.value=t;U.uAOB.value.set(...box)}
 function frame(t,dt,list){U.uHT.value=t;const r=composer.renderTarget1;grade.uniforms.px.value.set(1/r.width,1/r.height);grade.uniforms.t.value=t%7;grade.uniforms.hurt.value=Math.max(0,grade.uniforms.hurt.value-dt*1.6);bn=0;for(const[x,y,rr]of list)blob(x,y,rr);blobs.count=bn;blobs.instanceMatrix.needsUpdate=true;
  for(const f of FB){if(!f.o.visible)continue;f.l+=dt/f.d;if(f.l>=1){f.o.visible=false;continue}f.o.position.y+=f.vy*dt*(1-f.l);f.o.quaternion.copy(camera.quaternion);f.o.rotateZ(f.rot);f.o.scale.setScalar(f.r*2.1*(.45+.75*Math.pow(f.l,.35)));f.m.uniforms.l.value=f.l}
  for(const w of RW){if(!w.m.visible)continue;w.l+=dt/w.d;if(w.l>=1){w.m.visible=false;continue}w.m.scale.setScalar(w.r*Math.pow(w.l,.5));w.m.material.uniforms.a.value=(1-w.l)*(1-w.l)}}
 return{U,patch,keyOf,enable,ao,frame,boom,fire,wave,grade,envMap:lt=>env||(env=mkEnv(lt))}}

/* Kulisse aus Blender-Teilen: in Kacheln zusammengefasst, damit nur Sichtbares gezeichnet wird */
export function placeProps(M,mat,rock,merge,list,lite){const g=new THREE.Group(),cells=new Map(),m=new THREE.Matrix4(),q=new THREE.Quaternion(),p=new V(),s=new V(),tl=new THREE.Quaternion();
 for(const o of list){const sz=Array.isArray(o.s)?Math.max(...o.s):o.s,src=/^(rock|slab)/.test(o.k)&&(lite||sz<.9)&&M.geo[o.k+'_lod']||M.geo[o.k];if(!src)continue;const k=(/^(rock|slab)/.test(o.k)?'r':'p')+(o.x/42|0)+'_'+(o.z/42|0);const c=new THREE.BufferGeometry();for(const a of['position','normal','uv'])c.setAttribute(a,src.attributes[a].clone());c.setIndex(src.index.clone());q.setFromEuler(new THREE.Euler(0,o.r||0,0));if(o.n){tl.setFromUnitVectors(new V(0,1,0),o.n);q.premultiply(tl)}const sc=Array.isArray(o.s)?o.s:[o.s,o.s,o.s];m.compose(p.set(o.x,o.y,o.z),q,s.set(...sc));c.applyMatrix4(m);if(!cells.has(k))cells.set(k,[]);cells.get(k).push(c)}
 for(const[k,a]of cells){const G=merge(a);a.forEach(x=>x.dispose());if(!G)continue;const o=new THREE.Mesh(G,k[0]==='r'?rock:mat);o.castShadow=o.receiveShadow=true;g.add(o)}return g}
