/* ERZEUGT von src/mkshield.py aus index.html, nicht von Hand aendern */
import * as THREE from 'three';
const clamp=(x,a,b)=>Math.max(a,Math.min(b,x));
export function shieldKit(mobile){
/* Schild als Energieblase: schillert, Blitze zucken, helle Wellen laufen durch, Treffer stauchen und dehnen sie */
const SHN=4,shGeo=new THREE.SphereGeometry(1,mobile?36:56,mobile?24:38);
const VSV=`uniform float t,bk;uniform vec4 H[4],q;uniform float K[4];varying vec3 vN,vP,vO;
vec3 df(vec3 n){float s=.013*sin(n.x*5.+t*2.1)+.013*sin(n.y*6.-t*1.7+n.z*4.)+.01*sin(n.z*7.+t*2.6);
 for(int i=0;i<4;i++){float a=H[i].w;if(a<1.8){float d=acos(clamp(dot(n,H[i].xyz),-1.,1.));s+=K[i]*(-.2*exp(-d*d*5.)*exp(-a*5.)+.05*sin(d*9.-a*15.)*exp(-a*2.4-d*.6)*smoothstep(0.,.07,a));}}
 vec3 p=n*(1.+s);float m=dot(p,q.xyz);vec3 l=q.xyz*m;return(l*(1.+q.w)+(p-l)*(1.-.5*q.w))*(1.+bk*.3);}
void main(){vec3 n=normalize(position),a=normalize(abs(n.y)<.95?cross(n,vec3(0,1,0)):cross(n,vec3(1,0,0))),b=cross(n,a),p=df(n),pa=df(normalize(n+a*.05)),pb=df(normalize(n+b*.05));
 vec3 g=cross(pa-p,pb-p);g*=sign(dot(g,n)+1e-9);vN=normalMatrix*g;vO=n;vec4 m=modelViewMatrix*vec4(p,1.);vP=m.xyz;gl_Position=projectionMatrix*m;}`;
const VSF=`uniform float t,bk,fm,pw,a;uniform vec3 c;uniform vec4 H[4];uniform float K[4];varying vec3 vN,vP,vO;
float h1(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float ns(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);vec2 e=vec2(0.,1.);return mix(mix(mix(h1(i),h1(i+e.yxx),f.x),mix(h1(i+e.xyx),h1(i+e.yyx),f.x),f.y),mix(mix(h1(i+e.xxy),h1(i+e.yxy),f.x),mix(h1(i+e.xyy),h1(i+e.yyy),f.x),f.y),f.z);}
void main(){vec3 o=normalize(vO),N=normalize(vN+1e-6),V=normalize(-vP+1e-6);float f=1.-clamp(abs(dot(N,V)),0.,1.),rim=f*f*sqrt(f+1e-4);
 float ds=ns(o*4.+3.),ed=0.;if(fm<1.){float k=(o.y*.5+.5)*.72+ds*.28,z=fm*1.12-k;if(z<0.)discard;ed+=exp(-z*22.)*(1.-fm);}if(bk>0.){float z=ds*1.1-bk;if(z<0.)discard;ed+=exp(-z*14.)*.9;}
 vec3 wp=vec3(ns(o*5.+t*.9),ns(o*5.+7.-t*.8),ns(o*5.+13.+t))-.5;float sw=ns(o*2.+vec3(t*.18,-t*.12,0.));
 float v=ns(o*2.4+20.+wp*1.25+vec3(0.,t*.3,0.)),ln=pow(max(1.-abs(2.*v-1.),0.),30.),gt=smoothstep(.5,.74,ns(o*1.7+vec3(floor(t*10.)*.73,0.,floor(t*7.)*.41)));
 float wv=pow(.5+.5*sin(o.y*3.6+o.x*1.4+sw*5.-t*2.3),9.),rg=0.,sp=0.;
 for(int i=0;i<4;i++){float g=H[i].w;if(g<1.8){float d=acos(clamp(dot(o,H[i].xyz),-1.,1.)),r=(d-g*2.7)*5.;rg+=K[i]*exp(-r*r)*exp(-g*1.9);sp+=K[i]*exp(-d*d*8.)*exp(-g*6.);}}
 float bo=ln*(gt+rg*1.5+sp*3.+(1.-pw)*.25),wr=smoothstep(.35,.05,pw);vec3 ir=.5+.5*cos(6.2832*(vec3(0.,.33,.67)+f*1.3+sw*.9)),cc=mix(c,vec3(1.,.1,.03),wr*(.82+.18*sin(t*17.))),b=mix(cc,cc*.45+ir*.75,.38*(1.-.85*wr));
 float e=rim*1.15+.05+wv*(.1+.3*f)+rg*.75+sp*.9;vec3 col=(b*e*(1.-wr*.3)+(cc*.6+.4*(1.-.7*wr))*(bo*1.7+sp*.7+rg*.25+ed*1.6))*a;float bf=gl_FrontFacing?1.:.42,fd=1.-bk*bk;
 gl_FragColor=vec4(clamp(col*bf*fd,0.,5.),clamp((rim*.32+.035+wv*.06+rg*.12)*a*bf*fd,0.,.6));}`;
/* Schild-Gegenstuecke der anderen Voelker, Schluessel = Schildfarbe. Kh'tar: wabernde Sporenwolke, Treffer reissen Loecher hinein, die wieder zuwachsen */
/* gemeinsamer Kopf: Fbm, Treffer (ho Loch/Glut, rg Welle) und Auf-/Abbau */
const VSH=VSF.slice(0,VSF.indexOf('void main()'))+`float fb(vec3 p){return ns(p)*.55+ns(p*2.1+4.)*.3+ns(p*4.3+9.)*.15;}
vec2 hit(vec3 o,float sp,float ti){vec2 r=vec2(0.);for(int i=0;i<4;i++){float g=H[i].w;if(g<1.8){float a_=acos(clamp(dot(o,H[i].xyz),-1.,1.)),q_=(a_-g*sp)*6.;r+=K[i]*vec2(exp(-a_*a_*(ti+g*9.))*exp(-g*2.2),exp(-q_*q_)*exp(-g*2.2));}}return r;}
float sg(vec2 p,vec2 a_,vec2 b_){vec2 q_=p-a_,d=b_-a_;return length(q_-d*clamp(dot(q_,d)/dot(d,d),0.,1.));}
`;
const VSX={'#7dff3a':VSH+`void main(){vec3 o=normalize(vO),N=normalize(vN+1e-6),V=normalize(-vP+1e-6);float f=1.-clamp(abs(dot(N,V)),0.,1.),wr=smoothstep(.35,.05,pw);
 float an=t*.22;vec3 r=vec3(o.x*cos(an)-o.z*sin(an),o.y,o.x*sin(an)+o.z*cos(an));vec3 w=vec3(ns(r*2.2+t*.25),ns(r*2.2+5.-t*.2),ns(r*2.2+11.))-.5;float d=fb(r*2.3+w*1.7+vec3(0.,-t*.28,0.)),fil=pow(max(1.-abs(2.*fb(r*3.1+w*2.3+20.)-1.),0.),7.);
 float ho=0.,rg=0.;for(int i=0;i<4;i++){float g=H[i].w;if(g<1.8){float a_=acos(clamp(dot(o,H[i].xyz),-1.,1.)),q_=(a_-g*1.5)*6.;ho+=K[i]*exp(-a_*a_*(7.+g*9.))*exp(-g*2.2);rg+=K[i]*exp(-q_*q_)*exp(-g*2.4);}}
 float cl_=smoothstep(.36,.74,d),e=(.26+.5*f)*(.08+1.0*cl_)*(1.-smoothstep(.22,.92,f))*smoothstep(-.95,-.1,o.y+.35)*(1.-clamp(ho*1.3,0.,.95)),ed=0.;
 if(fm<1.){float z=fm*1.35-d-.2*(o.y*.5+.5);e*=smoothstep(0.,.18,z);ed=exp(-abs(z)*16.)*(1.-fm);}if(bk>0.){e*=smoothstep(bk-.15,bk+.1,d)*(1.-bk);}
 vec2 g2=vec2(atan(r.z,r.x+1e-4)*9.,o.y*11.+t*.55);vec2 id=floor(g2);float h_=h1(vec3(id,3.)),sp=smoothstep(.16,.02,length(fract(g2)-vec2(.3+.4*h_,.5)))*step(.72,h_)*(.5+.5*sin(t*4.+h_*40.));
 vec3 cd=mix(vec3(.035,.05,.018),vec3(.13,.16,.06),cl_),cc=mix(cd,vec3(.55,.12,.02),wr*(.75+.25*sin(t*15.)));vec3 col=cc*e*.95+(c*(1.-smoothstep(.5,.95,f))*(fil*.03+sp*.7*(1.-ho)+rg*.6+ed*.5)+vec3(1.,1.,.55)*ho*.35)*(1.-bk);float bf=gl_FrontFacing?1.:.5;
 gl_FragColor=vec4(clamp(col*a*bf,0.,4.),clamp(e*.95*a*bf,0.,.5));}`,
/* Skarr: Glutbann. Zuengelnder Rauch mit brennenden Runen, die um das Tier kreisen; Treffer lassen sie auflodern */
'#ff8a2a':VSH+`void main(){vec3 o=normalize(vO),N=normalize(vN+1e-6),V=normalize(-vP+1e-6);float f=1.-clamp(abs(dot(N,V)),0.,1.),wr=smoothstep(.35,.05,pw);vec2 ht=hit(o,2.,6.);
 float an=atan(o.z,o.x),fl=fb(vec3(o.x*3.,o.y*2.4-t*1.1,o.z*3.)+(vec3(ns(o*4.+t*.6),ns(o*4.+7.),ns(o*4.+3.-t*.5))-.5)*1.4),tg=pow(max(1.-abs(2.*fl-1.),0.),5.);
 float ru=0.,rb=0.;for(int k=0;k<2;k++){float s_=k==0?1.:-1.,n_=k==0?15.:11.,la=k==0?.10:.52,w_=k==0?.115:.10,u=(an+t*.16*s_)/6.2832*n_,id=floor(u);vec2 p=vec2(fract(u)-.5,(o.y-la-.02*sin(t*1.3+id))/w_*.5);p.x*=1.1;float h=h1(vec3(id+40.,s_*3.,1.)),h2=h1(vec3(id,5.,s_));
  float d=sg(p,vec2(-.1,-.38),vec2(-.1,.38));d=min(d,sg(p,vec2(-.1,.36-.3*h),vec2(.2,.12-.2*h2)));d=min(d,sg(p,vec2(-.1,-.2+.2*h2),vec2(.2,h>.5?.12-.2*h2:-.34)));if(h2>.6)d=min(d,sg(p,vec2(-.26,.3),vec2(.02,.1)));
  float lv=.55+.45*sin(t*2.6+id*2.1);ru+=smoothstep(.065,.03,d)*(.5+.5*lv+ht.x*2.);rb+=exp(-d*9.)*(.25+.3*lv+ht.x);}
 float e=(.10+.5*f*f)*(.35+.9*fl)*smoothstep(-.7,.1,o.y+.2)*(1.-.5*ht.x),ed=0.;if(fm<1.){float z=fm*1.3-(o.y*.5+.5)*.8-fl*.35;e*=smoothstep(0.,.15,z);ru*=smoothstep(0.,.1,z);rb*=smoothstep(0.,.1,z);ed=exp(-abs(z)*14.)*(1.-fm);}if(bk>0.){float z=fl*1.2-bk;e*=smoothstep(-.1,.1,z);ru*=1.-bk;rb*=1.-bk;ed+=exp(-abs(z)*12.)*.8;}
 vec3 ho=mix(c,vec3(1.,.1,.02),wr*(.7+.3*sin(t*16.)));vec3 col=vec3(.07,.03,.05)*e+ho*(tg*(.05+.35*f*f)*smoothstep(.95,-.4,o.y)+ht.y*.7+ed*1.5)+mix(ho,vec3(1.,.85,.5),.45)*ru*(.5+.5*f)+ho*rb*.26+vec3(1.,.7,.3)*ht.x*.7;float bf=gl_FrontFacing?1.:.42;
 gl_FragColor=vec4(clamp(col*a*bf,0.,5.),clamp((e*.55+ru*.25)*a*bf,0.,.55));}`,
/* Arachnae: Seidenkokon. Gesponnenes Radnetz mit Tautropfen; Treffer reissen Loecher, die Faeden zucken und werden neu gesponnen */
'#a860ff':VSH+`void main(){vec3 o=normalize(vO),N=normalize(vN+1e-6),V=normalize(-vP+1e-6);float f=1.-clamp(abs(dot(N,V)),0.,1.),wr=smoothstep(.35,.05,pw);vec2 ht=hit(o,2.4,9.);vec3 w=(vec3(ns(o*3.+t*.2),ns(o*3.+5.),ns(o*3.+9.-t*.2))-.5)*.05+ht.y*.035;vec3 p=normalize(o+w);
 float th=acos(clamp(p.y,-1.,1.)),ps=atan(p.z,p.x),n_=12.,u=ps/6.2832*n_,c_=fract(u)-.5,id=floor(u);float sa=th+(.25-c_*c_)*-.42*smoothstep(.1,.8,th),v=sa*5.6+.4*h1(vec3(mod(id,n_),2.,7.));
 float wu=fwidth(c_)+1e-4,wv=fwidth(sa*5.6)+1e-4;if(wu>.4)wu=.02;float rd=smoothstep(wu*1.7+.012,wu*.5,.5-abs(c_))*smoothstep(.02,.12,th),cr=smoothstep(wv*1.7+.03,wv*.5,.5-abs(fract(v)-.5));float ln=max(rd*1.1,cr*.8);
 vec2 dc=vec2(c_*sin(th)*2.6,fract(v+.5)-.5);float h_=h1(vec3(mod(id,n_),floor(v+.5),4.)),dw=smoothstep(.13,.03,length(dc-vec2((h_-.5)*2.4*sin(th),0.)))*step(.62,h_)*(.5+.5*sin(t*2.6+h_*50.));
 float hz=fb(p*2.6+vec3(0.,t*.12,0.)),ho=smoothstep(.22,.55,ht.x+ns(o*9.)*.15),e=.02+.26*f*f+.08*hz*f,ed=0.;ln*=1.-ho;dw*=1.-ho;e*=1.-.8*ho;ed=smoothstep(.25,.0,abs(ht.x+ns(o*9.)*.15-.34))*step(.05,ht.x)*.8;
 if(fm<1.){float z=fm*3.5-th;ln*=step(0.,z);dw*=step(0.,z);e*=smoothstep(0.,.3,z);ed+=exp(-abs(z)*9.)*(1.-fm)*(.4+ln);}if(bk>0.){float z=ns(o*6.)*1.15-bk;ln*=step(0.,z);dw*=1.-bk;e*=1.-bk;ed+=exp(-abs(z)*16.)*.5*(1.-bk);}
 vec3 si=vec3(.80,.74,.95),cc=mix(c,vec3(1.,.12,.2),wr*(.7+.3*sin(t*16.)));vec3 col=mix(cc,si,.25)*e*.8+mix(si,cc,.35+.4*f)*ln*(.12+.42*f+ht.y*1.5)+vec3(1.,.9,1.)*dw*(.9+f)+cc*(ht.y*.45+ed*1.2);float bf=gl_FrontFacing?1.:.4;
 gl_FragColor=vec4(clamp(col*a*bf,0.,4.),clamp((e*.5+ln*.3)*a*bf,0.,.5));}`,
/* Lumen: Federkranz. Schuppen aus Licht wie Engelsgefieder, Lichtringe steigen auf; Treffer lassen die Federn aufleuchten und davonfliegen */
'#ffd84a':VSH+`float fe(vec2 g,out float id){float m=0.;id=0.;float r0=floor(g.y);for(int k=1;k>=0;k--){float r=r0+float(k),cx=g.x+.5*mod(r,2.),q=floor(cx);vec2 p=vec2(cx-q-.5,g.y-r);float w=.56*sqrt(max(0.,1.-pow(abs(p.y-.35)/1.35,2.)));float s=smoothstep(.0,.1,w-abs(p.x))*step(-.98,p.y)*step(p.y,1.);if(s>0.&&p.y<1.){float ed=smoothstep(.17,.02,w-abs(p.x)),rh=smoothstep(.05,.0,abs(p.x))*.6;m=max(ed,rh)*(.45+.55*smoothstep(1.,-.6,p.y));id=h1(vec3(q,r,3.));if(k==1)break;}}return m;}
void main(){vec3 o=normalize(vO),N=normalize(vN+1e-6),V=normalize(-vP+1e-6);float f=1.-clamp(abs(dot(N,V)),0.,1.),wr=smoothstep(.35,.05,pw);vec2 ht=hit(o,2.2,7.);float th=acos(clamp(o.y,-1.,1.)),ps=atan(o.z,o.x);
 float n_=14.,id;vec2 g=vec2(ps/6.2832*n_,-th*3.7);float m=fe(g,id)*smoothstep(.12,.5,th)*smoothstep(3.1,2.3,th),sh=.5+.5*sin(t*1.8+id*6.3+th*3.);
 float rg=0.;for(int k=0;k<2;k++){float y=fract(t*.16+float(k)*.5)*2.3-1.15,d=(o.y-y)*(22.-6.*float(k));rg+=exp(-d*d)*smoothstep(1.15,.7,abs(y));}float ry=pow(.5+.5*sin(ps*9.+t*.5),24.)*smoothstep(-.2,.9,o.y);
 float e=.012+.36*f*f*f,fw=0.,ho=smoothstep(.3,.7,ht.x+id*.25);m*=1.-ho;if(fm<1.){float z=fm*1.25-(o.y*.5+.5)-id*.2;m*=smoothstep(0.,.1,z);e*=smoothstep(0.,.2,z);fw+=exp(-abs(z)*12.)*(1.-fm);}if(bk>0.){float z=id*1.1-bk;m*=smoothstep(-.02,.1,z);e*=1.-bk;fw+=exp(-abs(z)*14.)*.7*(1.-bk);}
 vec3 cc=mix(c,vec3(1.,.16,.05),wr*(.75+.25*sin(t*16.))),wh=vec3(1.,.95,.82);vec3 col=cc*e+mix(cc,wh,.35)*m*(.045+.09*sh+.5*f*f+ht.y*1.2+ht.x*1.4)+mix(cc,wh,.6)*(rg*(.14+.6*f)+ry*.10*(.4+f)+fw*.9)+cc*ht.y*.5+wh*ht.x*.6;float bf=gl_FrontFacing?1.:.4;
 gl_FragColor=vec4(clamp(col*a*bf,0.,5.),clamp((e*.3+m*.07+rg*.05)*a*bf,0.,.4));}`};
const _sB=new THREE.Box3(),_sV=new THREE.Vector3();
function vsMesh(c,a){const m=new THREE.Mesh(shGeo,new THREE.ShaderMaterial({uniforms:{t:{value:0},bk:{value:0},fm:{value:0},pw:{value:1},a:{value:a},c:{value:new THREE.Color(c)},q:{value:new THREE.Vector4(1,0,0,0)},H:{value:[0,1,2,3].map(()=>new THREE.Vector4(0,1,0,9))},K:{value:[0,0,0,0]}},vertexShader:VSV,fragmentShader:VSX[c]||VSF,transparent:true,depthWrite:false,side:THREE.DoubleSide,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor}));m.material.forceSinglePass=true;m.renderOrder=6;m.castShadow=m.receiveShadow=false;m.frustumCulled=false;m.name='vshield';return m}
/* Mitte und Radius aus dem Modell: [Höhe über Modellnullpunkt, Radius] */
function shFit(o){const u=o.userData;if(u.shf)return u.shf;const rz=o.rotation.clone(),p=o.position.clone();o.rotation.set(0,0,0);o.position.set(0,0,0);o.updateMatrixWorld(true);_sB.makeEmpty();const b=new THREE.Box3();o.traverse(c=>{if(!c.isMesh||!c.visible||c.isInstancedMesh||c.material.blending===THREE.AdditiveBlending||c.material.transparent)return;if(!c.geometry.boundingBox)c.geometry.computeBoundingBox();b.copy(c.geometry.boundingBox).applyMatrix4(c.matrixWorld);if(!b.isEmpty()&&isFinite(b.max.x))_sB.union(b)});
 o.rotation.copy(rz);o.position.copy(p);o.updateMatrixWorld(true);if(_sB.isEmpty())return u.shf=[2,4];if(u.seat&&!u.hdv)_sB.max.y=Math.max(_sB.max.y,u.seat+6.5);_sB.getSize(_sV);const hx=Math.max(Math.abs(_sB.min.x),Math.abs(_sB.max.x)),hz=Math.max(Math.abs(_sB.min.z),Math.abs(_sB.max.z)),hy=_sV.y/2;return u.shf=[_sB.min.y+hy*.92,clamp(Math.sqrt(hx*hx+hy*hy*.5+hz*hz*.35)*.98,2.5,14)]}
return{SHN,vsMesh,shFit}}
