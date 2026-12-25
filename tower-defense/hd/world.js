/* Neue Optik: Materialien, Licht, Boden, Dunst, Kontaktschatten, Explosionen, Bildnachbearbeitung */
import * as THREE from 'three';
import {ShaderPass} from 'three/addons/postprocessing/ShaderPass.js';
const V=THREE.Vector3;
export function makeWorld(c,T){
 const{renderer,scene,camera,composer,bloom,hemi,sun,mobile}=c;
 const U={uHT:{value:0},uNoise:{value:T.noise},uMetal:{value:T.metal},uGC:{value:T.gc},uGN:{value:T.gn},uRC:{value:T.rc},uRN:{value:T.rn},uAO:{value:null},uAOB:{value:new THREE.Vector4()},uMist:{value:new THREE.Color('#c07a4a')},uMistA:{value:.5},uRimC:{value:new THREE.Color('#ffb884')},uLM:{value:null},uLMI:{value:2.3},uLT:{value:new V(1.22,1,.8)},uKeep:{value:.36},uGain:{value:1.32},uLC:{value:0},uRT:{value:new V(.62,.5,.42)},uDT:{value:new V(.6,.42,.3)},uDW:{value:0},uPud:{value:new THREE.Vector2(-1,-1)},uGlowC:{value:new THREE.Color(0)},uWetR:{value:new THREE.Vector2(2.2,5)},uCl:{value:new V(1.1,1.1,1.1)}};
 const lmC=document.createElement('canvas');lmC.width=400;lmC.height=Math.round(400*c.TH/c.TW);const lmX=lmC.getContext('2d'),lmT=new THREE.CanvasTexture(lmC);lmT.flipY=false;lmT.generateMipmaps=false;lmT.minFilter=THREE.LinearFilter;U.uLM.value=lmT;
 const HEADV='varying vec3 vHP;varying vec3 vHN;varying vec3 vHO;varying vec3 vHOn;\n';
 const VERT='#include <project_vertex>\nvec4 hp0=vec4(transformed,1.);vec3 hn0=objectNormal;\n#ifdef USE_INSTANCING\nhp0=instanceMatrix*hp0;hn0=mat3(instanceMatrix)*hn0;\n#endif\nvHP=(modelMatrix*hp0).xyz;vHN=mat3(modelMatrix)*hn0;vHO=position*length(modelMatrix[0].xyz);vHOn=normal;';
 const COMMON=HEADV+'uniform float uHT;uniform sampler2D uNoise;uniform vec3 uMist;uniform float uMistA;uniform vec3 uRimC,uCl;uniform sampler2D uLM;uniform vec4 uAOB;uniform float uLMI;\n';
 /* Wolkenschatten + Bodendunst, danach erst Kriegsnebel */
 const END=(rim)=>`#include <opaque_fragment>
 {vec3 vd=normalize(cameraPosition-vHP);${rim?`float rf=pow(1.-clamp(dot(normalize(vHN),vd),0.,1.),3.);gl_FragColor.rgb+=uRimC*rf*float(${rim})*(.35+.65*clamp(vHN.y+.4,0.,1.));`:''}
 float cn=texture2D(uNoise,vHP.xz*.0055+uHT*vec2(.006,.0035)).g;gl_FragColor.rgb*=mix(vec3(.66),uCl,smoothstep(.36,.62,cn));
 vec3 lm=texture2D(uLM,(vHP.xz-uAOB.xy)/uAOB.zw).rgb;gl_FragColor.rgb+=lm*lm*uLMI*(diffuseColor.rgb+.012)*(${rim?'1.15-.5*vHN.y':'1.'});
 float mn=texture2D(uNoise,vHP.xz*.012+uHT*vec2(.011,.004)).r*.6+texture2D(uNoise,vHP.xz*.031-uHT*vec2(.009,-.013)).b*.4;
 float ma=exp(-max(vHP.y-.2,0.)*.5)*(1.-.7*min(1.,dot(lm,vec3(.5))))*smoothstep(.34,.72,mn)*uMistA;gl_FragColor.rgb=mix(gl_FragColor.rgb,(uMist+lm*.5)*mix(.55,1.,cn),ma);}`;
 const TERR=[
 ['#include <map_fragment>',`#include <map_fragment>
 vec3 hN=normalize(vHN);vec4 hn1=texture2D(uGN,vHP.xz*.082),hn2=texture2D(uGN,vHP.zx*.0293+.37);float hb=smoothstep(.42,.6,texture2D(uNoise,vHP.xz*.021).b);
 vec4 gN=mix(hn1,hn2,hb*.75);vec3 gC=mix(texture2D(uGC,vHP.xz*.082).rgb,texture2D(uGC,vHP.zx*.0293+.37).rgb,hb*.75);
 vec2 wS=pow(abs(hN.xz),vec2(3.));wS/=(wS.x+wS.y+1e-4);vec4 rX=texture2D(uRN,vHP.zy*vec2(.05,.066)),rZ=texture2D(uRN,vHP.xy*vec2(.05,.066));vec3 rC=texture2D(uRC,vHP.zy*vec2(.05,.066)).rgb*wS.x+texture2D(uRC,vHP.xy*vec2(.05,.066)).rgb*wS.y;float rH=rX.b*wS.x+rZ.b*wS.y;
 float rk=smoothstep(.07,.24,(1.-hN.y)+(rH-gN.b)*.22);vec3 hc=mix(gC*1.75,rC*1.9,rk);vec3 mc=diffuseColor.rgb;
 float wet=smoothstep(uWetR.x,uWetR.y,mc.r/(mc.g+.004))*smoothstep(.035,.1,mc.r);wet=max(wet,smoothstep(1.7,3.,mc.g/(mc.r+.004))*smoothstep(.03,.1,mc.g)*step(uWetR.x,5.));float pud=uPud.x<0.?0.:smoothstep(uPud.x,uPud.y,gN.b)*(1.-rk);
 mc/=1.+uLC*dot(mc,vec3(.35,.5,.15));vec3 lum=vec3(dot(mc,vec3(.35,.5,.15)));mc=mix(mc,mix(lum*uLT,mc,uKeep),1.-wet);diffuseColor.rgb=mc*mix(hc,vec3(.9),wet*.7)*uGain;
 vec2 au=(vHP.xz-uAOB.xy)/uAOB.zw;vec2 tAk=texture2D(uAO,au).rg;float tAO=tAk.r;diffuseColor.rgb*=mix(.36,1.08,tAO);
 /* Schichten im Fels, abgewetzte Kanten, Staub in Mulden, grosse Farbflaechen */
 float sb=texture2D(uNoise,vec2(vHP.y*.085+rH*.03,.31+(vHP.x-vHP.z)*.0035)).g,mv=texture2D(uNoise,vHP.xz*.0043+.61).r,eg=smoothstep(.56,.8,tAk.g+(gN.b-.5)*.16);
 diffuseColor.rgb*=mix(1.,mix(.66,1.26,smoothstep(.36,.64,sb)),rk*.85*(1.-wet));diffuseColor.rgb*=mix(vec3(.84,.9,1.),vec3(1.14,1.04,.92),smoothstep(.36,.64,mv));diffuseColor.rgb*=1.+eg*.42*(1.-wet);diffuseColor.rgb*=1.-.22*smoothstep(.44,.2,tAk.g);`],
 ['#include <roughnessmap_fragment>','float roughnessFactor=mix(mix(.98,.7,smoothstep(.5,.85,gN.b)),mix(.95,.62,rH),rk);roughnessFactor=mix(roughnessFactor,.16,wet);roughnessFactor=mix(roughnessFactor,.07,pud);'],
 ['#include <emissivemap_fragment>',`#include <emissivemap_fragment>
 {float gl=smoothstep(.2,.02,gN.b)*(1.-rk)*smoothstep(.44,.62,texture2D(uNoise,vHP.xz*.017+.3).r);float pu=.65+.35*sin(uHT*1.3+texture2D(uNoise,vHP.xz*.03).g*22.);totalEmissiveRadiance+=uGlowC*uGlowC*gl*gl*pu*5.;}`],
 ['#include <normal_fragment_maps>',`{vec3 wn=hN;vec2 g=(gN.xy*2.-1.)*(1.-wet*.6)*(1.-pud*.85);wn+=vec3(g.x,0.,g.y)*(1.-rk)*.62;vec2 a=rX.xy*2.-1.,b=rZ.xy*2.-1.;wn+=(vec3(0.,a.y,a.x)*wS.x+vec3(b.x,b.y,0.)*wS.y)*rk*1.15;normal=normalize((viewMatrix*vec4(normalize(wn),0.)).xyz);}`]];
 const ROCK=[['#include <map_fragment>',`#include <map_fragment>
 vec3 hN=normalize(vHN);vec3 w3=pow(abs(hN),vec3(3.));w3/=w3.x+w3.y+w3.z;vec4 rX=texture2D(uRN,vHP.zy*.13),rY=texture2D(uRN,vHP.xz*.13),rZ=texture2D(uRN,vHP.xy*.13);vec3 rC=texture2D(uRC,vHP.zy*.13).rgb*w3.x+texture2D(uRC,vHP.xz*.13).rgb*w3.y+texture2D(uRC,vHP.xy*.13).rgb*w3.z;float rH=rX.b*w3.x+rY.b*w3.y+rZ.b*w3.z;
 float du=smoothstep(.55,.95,hN.y+(rH-.5)*.3);diffuseColor.rgb*=mix(rC*uRT,mix(texture2D(uGC,vHP.xz*.12).rgb,vec3(1.),uDW)*uDT,du*.8);`],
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
 /* Fluessigkeiten: 0 Lava, 1 Saeure, 2 Wasser, 3 Kryo */
 const LIQ=[['#include <map_fragment>',`vec2 lq=vHP.xz*.055;float lt=uHT*.022;vec2 w1=vec2(texture2D(uNoise,lq*.6+lt).g,texture2D(uNoise,lq*.6-lt+.4).g)-.5;float la=texture2D(uNoise,lq+w1*.55+vec2(lt,-lt*.6)).r,lb=texture2D(uNoise,lq*2.3+w1*.9-vec2(lt*1.4,lt)).b,lc=texture2D(uNoise,lq*5.+w1*2.+lt*2.).r;
  float hot=0.;vec3 le=vec3(0.);
  if(uK<.5){float cr=smoothstep(.44,.6,la*.62+lb*.38);hot=1.-cr;float vein=1.-smoothstep(.0,.07,abs(la*.6+lb*.4-.5));diffuseColor.rgb=mix(vec3(.05,.02,.014),vec3(.09,.05,.045),lc);le=mix(vec3(1.5,.16,.01),vec3(3.6,1.15,.12),smoothstep(.45,.95,hot*(.6+.6*lc)))*hot+vec3(1.9,.3,.02)*vein*cr;}
  else if(uK<1.5){float s=smoothstep(.35,.65,la*.6+lb*.4);diffuseColor.rgb=mix(vec3(.05,.16,.01),vec3(.32,.6,.04),s);float bu=smoothstep(.66,.72,lc+.12*sin(uHT*2.+la*30.));diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.7,.9,.25),bu*.6);le=vec3(.07,.2,.008)*(s*s*1.2+bu*.7);hot=s;}
  else if(uK<2.5){diffuseColor.rgb=mix(vec3(.012,.018,.026),vec3(.03,.04,.05),la);}
  else{float s=smoothstep(.4,.62,la*.6+lb*.4);diffuseColor.rgb=mix(vec3(.02,.12,.2),vec3(.16,.42,.55),s);float fl=smoothstep(.56,.6,texture2D(uNoise,lq*.8+w1*.1+lt*.35).r);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.75,.88,.95),fl);le=vec3(.006,.12,.24)*(1.-fl)*(.4+s);hot=fl;}`],
  ['#include <roughnessmap_fragment>','float roughnessFactor=uK<.5?mix(.85,.5,hot):uK>2.5?mix(.06,.8,hot):.05;'],['#include <metalnessmap_fragment>','float metalnessFactor=0.;'],
  ['#include <normal_fragment_maps>','{vec2 r=(vec2(texture2D(uNoise,lq*3.+uHT*.05).r,texture2D(uNoise,lq*3.4-uHT*.045).g)-.5)*(uK<.5?.9:uK<2.5&&uK>1.5?.5:.32)+(vec2(la,lb)-.5)*.3;normal=normalize((viewMatrix*vec4(normalize(vec3(r.x,1.,r.y)),0.)).xyz);}'],
  ['#include <emissivemap_fragment>','totalEmissiveRadiance=le;']];
 const kind=m=>m.userData.rock?'rock':m.userData.ext?'ext':m.userData.terr?'terr':m.userData.liq?'liq':m.transparent||m.emissiveIntensity>1.9&&m.color.r<.01?'soft':'gen';
 function patch(sh,m,on){const k=kind(m);Object.assign(sh.uniforms,U);if(k==='ext'&&m.userData.ext.vh){const e=m.userData.ext;sh.vertexShader=e.vh+sh.vertexShader.replace('#include <project_vertex>',e.vb)}if(k==='ext')Object.assign(sh.uniforms,m.userData.ext.U);if(!on){/* Fahrzeuge fahren auch in den Einsaetzen mit alter Kulisse: nur Glut und Lack einsetzen */if(k==='ext'){const e=m.userData.ext;let f=sh.fragmentShader;for(const[a,b]of e.rep)f=f.replace(a,b);sh.fragmentShader=e.head+f}return}sh.vertexShader=HEADV+sh.vertexShader.replace('#include <project_vertex>',VERT);let f=sh.fragmentShader,h=COMMON;
  if(k==='ext'){const e=m.userData.ext;Object.assign(sh.uniforms,e.U);h+=e.head;for(const[a,b]of e.rep)f=f.replace(a,b);f=f.replace('#include <opaque_fragment>',END(m.userData.rim??.55))}
  else if(k==='terr'){h+='uniform sampler2D uGC,uGN,uRC,uRN,uAO;uniform vec3 uLT,uGlowC;uniform vec2 uPud,uWetR;uniform float uKeep,uGain,uLC;\n';for(const[a,b]of TERR)f=f.replace(a,b);f=f.replace('#include <opaque_fragment>',END(0))}
  else if(k==='rock'){h+='uniform sampler2D uGC,uRC,uRN;uniform vec3 uRT,uDT;uniform float uDW;\n';for(const[a,b]of ROCK)f=f.replace(a,b);f=f.replace('#include <opaque_fragment>',END('.12'))}
  else if(k==='liq'){h+='uniform float uK;\n';sh.uniforms.uK=m.userData.liq;for(const[a,b]of LIQ)f=f.replace(a,b);f=f.replace('#include <opaque_fragment>',END(0))}
  else if(k==='gen'){if(m.userData.sway)sh.vertexShader='uniform float uHT;\n'+sh.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\n#ifdef USE_INSTANCING\n{vec3 ip=instanceMatrix[3].xyz;float q=position.y*position.y;transformed.xz+=vec2(sin(uHT*1.9+ip.x*.33+ip.z*.21),cos(uHT*1.4+ip.x*.19-ip.z*.27))*.1*q;}\n#endif');h+='uniform sampler2D uMetal;uniform mat3 normalMatrix;\n#define nMat normalMatrix\n';for(const[a,b]of GEN)f=f.replace(a,b);f=f.replace('#include <opaque_fragment>',END('.3'))}
  sh.fragmentShader=h+f}
 const keyOf=m=>{const k=kind(m);return'hd-'+(m.userData.sway?'sway':k==='ext'?m.userData.ext.key+(m.userData.rim??''):k)};

 /* Himmel als Lichtquelle (Spiegelungen + Umgebungslicht) */
 const envs=new Map();function mkEnv(lt){const s=new THREE.Scene(),m=new THREE.ShaderMaterial({side:THREE.BackSide,depthWrite:false,uniforms:{a:{value:new THREE.Color(lt.zen)},b:{value:new THREE.Color(lt.hor)},g:{value:new THREE.Color(lt.gnd)},s:{value:new THREE.Color(lt.sunC)},d:{value:new V(...lt.dir).normalize()}},vertexShader:'varying vec3 p;void main(){p=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
  fragmentShader:'uniform vec3 a,b,g,s,d;varying vec3 p;void main(){vec3 n=normalize(p);float h=n.y;vec3 c=h>0.?mix(b,a,pow(h,.45)):mix(b*.5,g,pow(-h,.35));c+=b*1.4*exp(-abs(h)*9.);float k=max(dot(n,d),0.);c+=s*(pow(k,5.)*.7+pow(k,60.)*5.+smoothstep(.985,.995,k)*22.);float st=step(.93,fract(n.x*3.+n.z*2.))*step(.1,h)*step(h,.5);c+=vec3(.35,.5,.8)*st*.35;gl_FragColor=vec4(c,1.);}'});
  s.add(new THREE.Mesh(new THREE.SphereGeometry(50,48,24),m));const g=new THREE.PMREMGenerator(renderer),t=g.fromScene(s,.01).texture;g.dispose();envs.set(lt,t);return t}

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
 const grade=new ShaderPass({uniforms:{tDiffuse:{value:null},px:{value:new THREE.Vector2()},t:{value:0},hurt:{value:0},sh:{value:new V(-.006,.006,.022)},tn:{value:new V(1,1,1)},sat:{value:1.1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
  fragmentShader:'uniform sampler2D tDiffuse;uniform vec2 px;uniform float t,hurt,sat;uniform vec3 sh,tn;varying vec2 u;void main(){vec3 c=texture2D(tDiffuse,u).rgb;vec3 b=(texture2D(tDiffuse,u+vec2(px.x,0.)).rgb+texture2D(tDiffuse,u-vec2(px.x,0.)).rgb+texture2D(tDiffuse,u+vec2(0.,px.y)).rgb+texture2D(tDiffuse,u-vec2(0.,px.y)).rgb)*.25;c=clamp(c+(c-b)*.42,0.,1.);float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,sat)*tn;c+=(1.-smoothstep(0.,.42,l))*sh;c=mix(c,c*c*(3.-2.*c),.28);vec2 q=u-.5;float v=dot(q,q);c*=1.-v*.75;c=mix(c,vec3(.45,.0,.0),hurt*smoothstep(.12,.5,v)*.7);float n=fract(sin(dot(u*vec2(913.,717.)+t,vec2(12.98,78.2)))*43758.5);c+=(n-.5)*.018;gl_FragColor=vec4(c,1.);}'});
 grade.enabled=false;composer.addPass(grade);
 const old={bs:bloom.strength,br:bloom.radius,bt:bloom.threshold,ex:renderer.toneMappingExposure,sm:sun.shadow.mapSize.x,hi:hemi.intensity};
 const setSamples=n=>{for(const r of[composer.renderTarget1,composer.renderTarget2])if(r.samples!==n){r.samples=n;r.dispose()}};
 const setShadow=n=>{if(sun.shadow.mapSize.x!==n){sun.shadow.mapSize.set(n,n);if(sun.shadow.map){sun.shadow.map.dispose();sun.shadow.map=null}}};
 let hemI=.28;
 /* Sparsamer Bildaufbau (Tower Defense): Szene einmal mit Kantenglaettung, Leuchten in halber Aufloesung, dann Leuchten + Tonwert + Farbstimmung + Schaerfe in EINEM Durchgang auf den Schirm.
    Rechnet dasselbe wie Composer (Leuchten zurueckmischen, OutputPass, grade), spart aber zwei Vollbild-Durchgaenge samt Kantenglaettungs-Abgleich. */
 let fin=null;const fq=new THREE.Mesh(new THREE.PlaneGeometry(2,2)),fcam=new THREE.OrthographicCamera(-1,1,1,-1,0,1);fq.frustumCulled=false;
 function render(){const R=renderer,rb=composer.readBuffer,B=bloom,oc=B._oldClearColor,g=grade.uniforms;
  if(!fin){fin=new THREE.ShaderMaterial({uniforms:{...g,tDiffuse:{value:null},tB:{value:null},toneMappingExposure:{value:1}},depthTest:false,depthWrite:false,toneMapped:false,vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
   fragmentShader:'uniform sampler2D tDiffuse,tB;uniform vec2 px;uniform float t,hurt,sat;uniform vec3 sh,tn;varying vec2 u;\n#include <tonemapping_pars_fragment>\nvec3 sf(vec3 X){X=min(max(X,vec3(0.)),vec3(48.));if(!(X.r<=48.&&X.g<=48.&&X.b<=48.))X=vec3(0.);return X;}vec3 T(vec2 p,vec3 b){return sRGBTransferOETF(vec4(ACESFilmicToneMapping(sf(texture2D(tDiffuse,p).rgb+b)),1.)).rgb;}void main(){vec3 bl=texture2D(tB,u).rgb;vec3 c=T(u,bl);vec3 b=(T(u+vec2(px.x,0.),bl)+T(u-vec2(px.x,0.),bl)+T(u+vec2(0.,px.y),bl)+T(u-vec2(0.,px.y),bl))*.25;'+grade.material.fragmentShader.split('*.25;')[1]});fq.material=fin;
   for(const r of[B.renderTargetBright,...B.renderTargetsHorizontal,...B.renderTargetsVertical]){r.depthBuffer=false;r.dispose()}}
  R.setRenderTarget(rb);R.clear();R.render(scene,camera);
  R.getClearColor(oc);const oa=R.getClearAlpha(),au=R.autoClear,q=(m,to)=>{B.fsQuad.material=m;R.setRenderTarget(to);R.clear(true,false,false);B.fsQuad.render(R)};R.autoClear=false;R.setClearColor(B.clearColor,0);
  B.highPassUniforms.tDiffuse.value=rb.texture;B.highPassUniforms.luminosityThreshold.value=B.threshold;q(B.materialHighPassFilter,B.renderTargetBright);let I=B.renderTargetBright;
  for(let i=0;i<B.nMips;i++){const m=B.separableBlurMaterials[i],h=B.renderTargetsHorizontal[i],w=B.renderTargetsVertical[i],n=m.uniforms;n.colorTexture.value=I.texture;n.direction.value=B.constructor.BlurDirectionX;q(m,h);n.colorTexture.value=h.texture;n.direction.value=B.constructor.BlurDirectionY;q(m,w);I=w}
  const C=B.compositeMaterial.uniforms;C.bloomStrength.value=B.strength;C.bloomRadius.value=B.radius;C.bloomTintColors.value=B.bloomTintColors;q(B.compositeMaterial,B.renderTargetsHorizontal[0]);
  R.setClearColor(oc,oa);R.autoClear=au;fin.uniforms.tDiffuse.value=rb.texture;fin.uniforms.tB.value=B.renderTargetsHorizontal[0].texture;fin.uniforms.toneMappingExposure.value=R.toneMappingExposure;R.setRenderTarget(null);R.render(fq,fcam)}
 /* Werte des Einsatzes in die Shader */
 function theme(T){for(const k in T.u){const v=T.u[k],o=U[k];if(typeof v==='string')o.value.set(v);else if(Array.isArray(v))o.value.set(...v);else o.value=v}const g=grade.uniforms;g.sh.value.set(...T.gr.sh);g.tn.value.set(...T.gr.tn);g.sat.value=T.gr.sat;mkWx(T.wx);storm=T.storm?6:0;flick=T.id==='lava'?1:T.id==='ruin'?.5:.2}
 /* Lichtkarte: farbiger Schein von Lava, Feuern, Schildern usw. auf Boden und Figuren */
 function glows(a){const w=lmC.width,h=lmC.height,sx=w/(c.W+2*c.MX),sy=h/(c.H+2*c.MY);lmX.globalCompositeOperation='source-over';lmX.fillStyle='#000';lmX.fillRect(0,0,w,h);lmX.globalCompositeOperation='lighter';for(const[x,y,r,col,k=1]of a){if(!r)continue;const X=(x+c.MX)*sx,Y=(y+c.MY)*sy,q=r*sx,g=lmX.createRadialGradient(X,Y,0,X,Y,q);const C=new THREE.Color(col),f=(A)=>`rgba(${C.getStyle().match(/[\d.]+/g).slice(0,3).join()},${A*k})`;g.addColorStop(0,f(.95));g.addColorStop(.3,f(.55));g.addColorStop(.65,f(.16));g.addColorStop(1,f(0));lmX.fillStyle=g;lmX.beginPath();lmX.arc(X,Y,q,0,7);lmX.fill()}lmT.needsUpdate=true}
 /* Wetter auf der Grafikkarte: ein Zeichenaufruf fuer Regen, Schnee, Funken, Sporen, Staub */
 let wx=null,storm=0,flick=0,flash_=0;function mkWx(o){if(wx){scene.remove(wx);wx.geometry.dispose();wx.material.dispose();wx=null}if(!o)return;const n=Math.round(o.n*(mobile?.42:1)),g=new THREE.InstancedBufferGeometry(),q=new THREE.PlaneGeometry(1,1);g.index=q.index;g.setAttribute('position',q.attributes.position);g.setAttribute('uv',q.attributes.uv);const s=new Float32Array(n*4);for(let i=0;i<n*4;i++)s[i]=Math.random();g.setAttribute('sd',new THREE.InstancedBufferAttribute(s,4));g.instanceCount=n;
  const m=new THREE.ShaderMaterial({transparent:true,depthWrite:false,blending:o.add?THREE.AdditiveBlending:THREE.NormalBlending,uniforms:{t:{value:0},C:{value:new V()},v:{value:new V(...o.v)},s:{value:new THREE.Vector2(...o.s)},c:{value:new THREE.Color(o.c).multiplyScalar(o.add||1)},a:{value:o.a},w:{value:o.w||0},r:{value:o.rain?1:0},k:{value:1}},
   vertexShader:'attribute vec4 sd;uniform float t,w,r,k;uniform vec3 C,v;uniform vec2 s;varying vec2 u;varying float f;void main(){u=uv;vec3 B=vec3(150.,42.,110.)*vec3(k,1.,k);vec3 p=sd.xyz*B+v*t*(.7+.6*sd.w)+vec3(sin(t*.9+sd.w*40.),cos(t*.7+sd.x*30.)*.5,cos(t*.8+sd.y*50.))*w;p=mod(p-C,B)-B*.5+C;vec4 m=viewMatrix*vec4(p,1.);vec2 q=position.xy;if(r>.5){vec2 d=normalize((viewMatrix*vec4(v,0.)).xy+1e-5);m.xy+=d*q.y*s.y+vec2(-d.y,d.x)*q.x*s.x*sqrt(k);}else m.xy+=q*s*(.5+1.1*sd.w)*sqrt(k)*2.;vec3 e=abs((p-C)/B);f=(1.-smoothstep(.34,.5,max(e.x,max(e.y,e.z))))*(.35+.65*sd.w);gl_Position=projectionMatrix*m;}',
   fragmentShader:'uniform vec3 c;uniform float a,r;varying vec2 u;varying float f;void main(){float d=r>.5?(1.-abs(u.x*2.-1.))*smoothstep(0.,.3,u.y)*smoothstep(1.,.6,u.y):smoothstep(1.,.1,length(u*2.-1.));gl_FragColor=vec4(c,a*f*d);}'});wx=new THREE.Mesh(g,m);wx.frustumCulled=false;wx.renderOrder=6;scene.add(wx)}
 function weather(t,dt,x,y,z,k,snd){if(wx){const u=wx.material.uniforms;u.t.value=t%4000;u.C.value.set(x,y+16,z);u.k.value=Math.max(1,k*1.15)}U.uLMI.value=2.3*(1+flick*(.12*Math.sin(t*7.3)+.1*Math.sin(t*12.1+1)+.05*Math.sin(t*23)));if(storm>0){storm-=dt;if(storm<=0){storm=9+Math.random()*16;flash_=1;setTimeout(()=>snd&&snd(),500+Math.random()*1400)}if(flash_>0){flash_-=dt*2.4;const q=Math.max(0,flash_);hemi.intensity=hemI+q*q*(q>.55&&q<.7?.3:1)*2.6;if(flash_<=0)hemi.intensity=hemI}}}
 let sunI=0;
 function enable(on,q,lt){grade.enabled=on;blobs.visible=on;for(const f of FB)f.o.visible=false;for(const w of RW)w.m.visible=false;
  if(on){scene.environment=envs.get(lt)||mkEnv(lt);bloom.strength=.55;bloom.radius=.6;bloom.threshold=1.0;renderer.toneMappingExposure=lt.ex||1.12;hemi.intensity=hemI=lt.hemi||.28;setSamples(q==='hoch'?4:2);setShadow(q==='hoch'?(mobile?2048:4096):(mobile?1536:2048));sun.color.set(lt.sunC);sun.intensity=lt.sunI}
  else{mkWx(null);storm=0;scene.environment=null;bloom.strength=old.bs;bloom.radius=old.br;bloom.threshold=old.bt;renderer.toneMappingExposure=old.ex;hemi.intensity=old.hi;setSamples(0);setShadow(old.sm)}}
 function ao(heights,TW,TH,box){const n=TW*TH,h=Float32Array.from(heights),b1=Float32Array.from(heights),b2=Float32Array.from(heights);c.blur(b1,TW,TH,4);c.blur(b2,TW,TH,14);const d=new Uint8Array(n*2);for(let i=0;i<n;i++){d[i*2+1]=Math.max(0,Math.min(255,127+(h[i]-b1[i])*340));const v=1-Math.max(0,(b1[i]-h[i])*7)-Math.max(0,(b2[i]-h[i])*2.6)+Math.max(0,(h[i]-b1[i])*3);d[i*2]=Math.max(0,Math.min(255,(v*.86)*255))}if(U.uAO.value)U.uAO.value.dispose();const t=new THREE.DataTexture(d,TW,TH,THREE.RGFormat);t.minFilter=t.magFilter=THREE.LinearFilter;t.unpackAlignment=1;t.needsUpdate=true;U.uAO.value=t;U.uAOB.value.set(...box)}
 function frame(t,dt,list){U.uHT.value=t;const r=composer.renderTarget1;grade.uniforms.px.value.set(1/r.width,1/r.height);grade.uniforms.t.value=t%7;grade.uniforms.hurt.value=Math.max(0,grade.uniforms.hurt.value-dt*1.6);bn=0;for(const[x,y,rr]of list)blob(x,y,rr);blobs.count=bn;blobs.instanceMatrix.needsUpdate=true;
  for(const f of FB){if(!f.o.visible)continue;f.l+=dt/f.d;if(f.l>=1){f.o.visible=false;continue}f.o.position.y+=f.vy*dt*(1-f.l);f.o.quaternion.copy(camera.quaternion);f.o.rotateZ(f.rot);f.o.scale.setScalar(f.r*2.1*(.45+.75*Math.pow(f.l,.35)));f.m.uniforms.l.value=f.l}
  for(const w of RW){if(!w.m.visible)continue;w.l+=dt/w.d;if(w.l>=1){w.m.visible=false;continue}w.m.scale.setScalar(w.r*Math.pow(w.l,.5));w.m.material.uniforms.a.value=(1-w.l)*(1-w.l)}}
 return{U,patch,keyOf,enable,render,ao,frame,boom,fire,wave,grade,envMap:lt=>envs.get(lt)||mkEnv(lt),theme,glows,weather,setTex:(a,b,d,e)=>{U.uGC.value=a;U.uGN.value=b;U.uRC.value=d;U.uRN.value=e}}}

/* Kulisse aus Blender-Teilen: in Kacheln zusammengefasst, damit nur Sichtbares gezeichnet wird */
export function placeProps(M,mat,rock,merge,list,lite){const g=new THREE.Group(),cells=new Map(),m=new THREE.Matrix4(),q=new THREE.Quaternion(),p=new V(),s=new V(),tl=new THREE.Quaternion();
 for(const o of list){const sz=Array.isArray(o.s)?Math.max(...o.s):o.s,src=/^(rock|slab)/.test(o.k)&&(lite||sz<.9)&&M.geo[o.k+'_lod']||M.geo[o.k];if(!src)continue;const k=(/^(rock|slab)/.test(o.k)?'r':'p')+(o.x/42|0)+'_'+(o.z/42|0);const c=new THREE.BufferGeometry();for(const a of['position','normal','uv'])c.setAttribute(a,src.attributes[a].clone());c.setIndex(src.index.clone());q.setFromEuler(new THREE.Euler(0,o.r||0,0));if(o.n){tl.setFromUnitVectors(new V(0,1,0),o.n);q.premultiply(tl)}const sc=Array.isArray(o.s)?o.s:[o.s,o.s,o.s];m.compose(p.set(o.x,o.y,o.z),q,s.set(...sc));c.applyMatrix4(m);if(!cells.has(k))cells.set(k,[]);cells.get(k).push(c)}
 for(const[k,a]of cells){const G=merge(a);a.forEach(x=>x.dispose());if(!G)continue;const o=new THREE.Mesh(G,k[0]==='r'?rock:mat);o.castShadow=o.receiveShadow=true;g.add(o)}return g}
