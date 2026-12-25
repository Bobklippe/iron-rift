/* ========== ARENA: fog + world ========== */
const BR=300,HV=280,SRB=470,SRO=420,SRC=520,OPC=120,OPR=80,CPR=220;
const warC=document.createElement('canvas');warC.width=400;warC.height=225;const wxc=warC.getContext('2d');
const warTex=new THREE.CanvasTexture(warC);const WAR={value:warTex},WARB={value:new THREE.Vector4(WX(0),WZ(0),W/SC,H/SC)};
function wf(m){if(!m||!m.isMeshStandardMaterial||m.userData.wf)return m;m.userData.wf=1;
 m.onBeforeCompile=sh=>{if(window.HDX)HDX.patch(sh,m);sh.uniforms.uWar=WAR;sh.uniforms.uWarB=WARB;
  sh.vertexShader='varying vec2 vWarP;\n'+sh.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvWarP=(modelMatrix*vec4(transformed,1.0)).xz;');
  sh.fragmentShader='uniform sampler2D uWar;uniform vec4 uWarB;varying vec2 vWarP;\n'+sh.fragmentShader.replace('#include <dithering_fragment>','vec2 wu=(vWarP-uWarB.xy)/uWarB.zw;float rv=texture2D(uWar,vec2(wu.x,1.0-wu.y)).r;gl_FragColor.rgb=min(max(gl_FragColor.rgb,vec3(0.0)),vec3(48.0));if(!(gl_FragColor.r<=48.0&&gl_FragColor.g<=48.0&&gl_FragColor.b<=48.0))gl_FragColor.rgb=vec3(0.0);gl_FragColor.rgb=mix(gl_FragColor.rgb*0.1+vec3(0.014,0.018,0.03),gl_FragColor.rgb,rv);\n#include <dithering_fragment>')};
 m.customProgramCacheKey=()=>'war'+(window.HDX?HDX.key(m):'');m.needsUpdate=true;return m}
const hdOn=()=>!!(window.HDX&&HDX.on),HDI=()=>({dust:0,spores:1,embers:2,ash:3,snow:4}[(L||AMAPS[0]).w]??2);
function wfTree(o){o.traverse(c=>{if(c.material)(Array.isArray(c.material)?c.material:[c.material]).forEach(wf)})}
const ally=(a,b)=>a===b||(a>=0&&b>=0&&G&&G.team[a]===G.team[b]);
const hostile=(a,b)=>!ally(a,b);
// vision sources of the local player (and allies)
function visSrc(){const me=G.me,o=[];for(const p of G.pl)if(p.alive&&ally(p.i,me))o.push({x:p.base[0],y:p.base[1],r:700});
 for(const op of L.ops)if(op.st==='on'&&ally(op.own,me))o.push({x:op.x,y:op.y,r:op.c?650:560});
 for(const tw of G.tw)if(ally(tw.own,me))o.push({x:tw.x,y:tw.y,r:340});return o}
function drawWar(){const c=wxc;c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='source-over';
 if(!G||G.spec){c.fillStyle='#fff';c.fillRect(0,0,400,225);warTex.needsUpdate=true;return}
 c.fillStyle='#000';c.fillRect(0,0,400,225);c.globalCompositeOperation='lighter';const k=400/W;c.setTransform(k,0,0,k,0,0);
 const src=(x,y,r,a)=>{const g=c.createRadialGradient(x,y,r*.55,x,y,r);g.addColorStop(0,`rgba(255,255,255,${a})`);g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.beginPath();c.arc(x,y,r,0,7);c.fill()};
 G.vs=visSrc();for(const s of G.vs)src(s.x,s.y,s.r,1);for(const u of G.un)if(u.alive&&ally(u.own,G.me))src(u.x,u.y,u.hero?HV:170,.6);
 c.setTransform(1,0,0,1,0,0);c.globalCompositeOperation='source-over';warTex.needsUpdate=true}
function visible(x,y){if(!G||G.spec)return true;for(const s of G.vs||[])if(hyp(s.x-x,s.y-y)<s.r*.8)return true;for(const u of G.un)if(u.alive&&ally(u.own,G.me)&&hyp(u.x-x,u.y-y)<(u.hero?HV:170)*.8)return true;return false}
// supply: own base, own outposts, centre (if owned)
function supplied(x,y,own){const p=G.pl[own];if(p.alive&&hyp(x-p.base[0],y-p.base[1])<SRB)return true;for(const o of L.ops)if(o.st==='on'&&o.own===own&&hyp(o.x-x,o.y-y)<(o.c?SRC:SRO))return true;return false}
function zoneOf(x,y,own){const p=G.pl[own];let best=null,bd=1e9;const c=(z,r,cap)=>{const d=hyp(x-z.x,y-z.y);if(d<r&&d<bd){bd=d;best={x:z.x,y:z.y,cap}}};if(p.alive)c({x:p.base[0],y:p.base[1]},SRB,capB(p));for(const o of L.ops)if(o.st==='on'&&o.own===own)c(o,o.c?SRC:SRO,capO(o));return best}
/* Belegung eines Gebiets: Kampftürme zählen aufs Limit, Versorgungsbauten je Sorte einzeln */
function zoneUse(z,own){const u={n:0,k:{}};if(z)for(const t of G.tw)if(t.own===own){const q=zoneOf(t.x,t.y,own);if(q&&q.x===z.x&&q.y===z.y){u.k[t.type]=(u.k[t.type]||0)+1;if(AK.includes(t.type)||t.type==='art')u.n++}}return u}
// free build-site check → '' if ok else reason; k = Gebäudesorte
function siteErr(x,y,own,k){const h=G.pl[own].hero;if(G.pl[own].veh&&G.pl[own].veh.on)return'Im Fahrzeug – erst aussteigen';if(!h.alive)return'Dein Held ist gefallen – bauen geht nur in seiner Nähe';if(hyp(h.x-x,h.y-y)>BR)return'Zu weit vom Helden entfernt – bauen geht nur in seiner Nähe';if(x<45||x>W-45||y<45||y>H-45)return'Zu nah am Kartenrand';if(!supplied(x,y,own))return'Außerhalb deines Versorgungsnetzes (Basis / eigene Außenposten)';
 const wal=k==='wal';for(const tw of G.tw)if(hyp(tw.x-x,tw.y-y)<(wal||tw.type==='wal'?44:58))return'Zu nah an einem anderen Gebäude';
 for(const p of G.pl)if(hyp(p.base[0]-x,p.base[1]-y)<104)return'Zu nah an einer Basis';for(const o of L.ops)if(hyp(o.x-x,o.y-y)<(o.c?145:74))return'Zu nah an einem Außenposten';
 for(const h of L.hz)if(hyp(h.x-x,h.y-y)<h.r+20)return'Gefahrenzone – hier kann nichts stehen';if(L.veins&&L.veins.some(v=>hyp(v.x-x,v.y-y)<50))return'Xenit-Ader – hier passt nur ein Bohrturm';
 const np=L.nearPath(x,y);if(np<(wal?20:40))return'Zu nah an einem Weg – Gebäude brauchen Abstand zur Straße';if(wal&&np>60)return'Ein Bollwerk gehört direkt an den Weg';
 const z=zoneOf(x,y,own);if(z){const u=zoneUse(z,own);if(k&&isSup(k)){if(BD2[k].u&&u.k[k])return'In diesem Gebiet steht schon ein '+BD2[k].n;if(wal&&(u.k.wal||0)>=4)return'Höchstens 4 Bollwerke je Gebiet'}else if(u.n>=z.cap)return`Dieses Gebiet ist voll (${z.cap} Türme) – bau Basis oder Posten aus oder erobere neue`}return''}

/* ---------- level ---------- */
let L=null,G=null,lvlG=null;
const alb=document.createElement('canvas');alb.width=Math.round((W+2*MX)*AS);alb.height=Math.round((H+2*MY)*AS);const ax=alb.getContext('2d');ax.setTransform(AS,0,0,AS,MX*AS,MY*AS);
const emC=document.createElement('canvas');emC.width=TW;emC.height=TH;const ex=emC.getContext('2d');
const miniBg=document.createElement('canvas');miniBg.width=320;miniBg.height=180;
const albTex=new THREE.CanvasTexture(alb);albTex.colorSpace=THREE.SRGBColorSpace;albTex.anisotropy=renderer.capabilities.getMaxAnisotropy();
const emTex=new THREE.CanvasTexture(emC);emTex.colorSpace=THREE.SRGBColorSpace;
const terrMat=wf(new THREE.MeshStandardMaterial({map:albTex,emissiveMap:emTex,emissive:0xffffff,emissiveIntensity:1.4,roughness:.93,metalness:.04}));terrMat.userData.terr=1;
let albDirty=0;
function blur(a,w,h,r){const t=new Float32Array(a.length);for(let y=0;y<h;y++){let acc=0;for(let x=-r;x<w;x++){if(x+r<w)acc+=a[y*w+x+r];if(x-r-1>=0)acc-=a[y*w+x-r-1];if(x>=0)t[y*w+x]=acc/(2*r+1)}}for(let x=0;x<w;x++){let acc=0;for(let y=-r;y<h;y++){if(y+r<h)acc+=t[(y+r)*w+x];if(y-r-1>=0)acc-=t[(y-r-1)*w+x];if(y>=0)a[y*w+x]=acc/(2*r+1)}}}
function buildArena(mi){const D=AMAPS[mi];L={...D,i:mi};
 L.edges=EDGES.map(e=>({...e,p:buildPath(e.pts)}));L.all=L.edges.map(e=>e.p);
 const samp=[];for(const p of L.all)for(let j=0;j<p.pts.length;j+=2)samp.push(p.pts[j]);
 const nearPath=(x,y)=>{let d=1e9;for(const q of samp){const e=(q[0]-x)**2+(q[1]-y)**2;if(e<d)d=e}return Math.sqrt(d)};L.nearPath=nearPath;
 // outposts: beside each junction, mid of junction→centre, at each canyon midpoint (contested), and the centre
 L.ops=[];const side=(p,t,dd,s)=>{const[x,y,a]=posOn(p,t*p.total);return[x-Math.sin(a)*dd*s,y+Math.cos(a)*dd*s]};
 const addOp=(x,y,nm,ex={})=>L.ops.push({id:L.ops.length,x,y,st:'site',own:-1,hp:0,max:1200,hit:0,cd:0,ang:0,name:nm,...ex});
 const best=(x0,y0)=>{let b=null,bs=-1e9;for(let r=95;r<=150;r+=11)for(let k=0;k<24;k++){const a=k/24*6.28,x=x0+Math.cos(a)*r,y=y0+Math.sin(a)*r;if(x<90||x>W-90||y<90||y>H-90)continue;const sc=Math.min(nearPath(x,y),75)-r*.05-hyp(x-HIVE.x,y-HIVE.y)*.001;if(sc>bs){bs=sc;b=[x,y]}}return b};
 [0,1,2,3].forEach(i=>{const[x1,y1]=best(...NODES[5+i]);addOp(x1,y1,'Gabelposten',{bo:'scr'});const e2=L.edges[i*6+1],[mx,my]=posOn(e2.p,e2.p.total*.5);const[x2,y2]=best(mx,my);addOp(x2,y2,'Vorposten',{bo:'trp'})});
 for(const n of[9,10,11,12]){const[x,y]=best(...NODES[n]);addOp(x,y,NN[n],{fl:1,bo:n%2?'rep':'rad'})}
 L.cen={id:L.ops.length,c:1,x:HIVE.x,y:HIVE.y,st:'hive',own:-1,hp:0,max:3200,hit:0,cd:0,ang:0,name:'Zentrum'};L.ops.push(L.cen);
 L.ops.forEach((o,k)=>{if(!o.c)o.name+=' '+'ABCDEFGHIJKL'[k]});
 // Xenit veins: one in each base zone, one beside each Vorposten, a rich one beside each canyon post (contested)
 L.veins=[];const vp=(x0,y0,r0,r1,rich)=>{let b=null,bs=-1e9;for(let r=r0;r<=r1;r+=12)for(let k=0;k<36;k++){const a=k/36*6.283,x=x0+Math.cos(a)*r,y=y0+Math.sin(a)*r;if(x<110||x>W-110||y<110||y>H-110)continue;const np=nearPath(x,y);if(np<75)continue;
  if(L.ops.some(o=>hyp(o.x-x,o.y-y)<90)||BASES.some(q=>hyp(q[0]-x,q[1]-y)<150)||L.veins.some(v=>hyp(v.x-x,v.y-y)<200))continue;const sc=-Math.abs(np-105)-hyp(x-HIVE.x,y-HIVE.y)*.02;if(sc>bs){bs=sc;b=[x,y]}}if(b)L.veins.push({id:L.veins.length,x:b[0],y:b[1],rich:rich?1:0,dr:null})};
 BASES.forEach(q=>vp(q[0],q[1],230,360,0));L.ops.forEach(o=>{if(o.fl)vp(o.x,o.y,110,230,1);else if(!o.c&&o.name.startsWith('Vorposten'))vp(o.x,o.y,110,250,0)});
 // hazards inside the canyons (flank edges)
 L.hz=[];L.edges.forEach((e,k)=>{if(e.k!=='flank')return;const p=e.p,t=e.pts.length>4?.55:.5;const[x,y]=posOn(p,t*p.total);const r=40,poly=[];for(let q=0;q<20;q++){const a=q/20*6.28;poly.push([x+Math.cos(a)*r*(.8+.35*vn(q*.7,k,3)),y+Math.sin(a)*r*(.8+.35*vn(q*.7,k+9,3))])}L.hz.push({x,y,r,k:D.hz,poly})});
 const mc=document.createElement('canvas');mc.width=TW;mc.height=TH;const m=mc.getContext('2d');m.setTransform(1/CS,0,0,1/CS,MX/CS,MY/CS);m.lineCap=m.lineJoin='round';
 for(const e of L.edges){const wd=e.k==='lane'?180:e.k==='flank'?110:130;for(let k=0;k<12;k++){m.lineWidth=wd-k*wd/14;m.strokeStyle=e.k==='flank'?'rgba(255,255,255,.16)':'rgba(255,255,255,.12)';m.beginPath();e.p.pts.forEach((q,j)=>j?m.lineTo(q[0],q[1]):m.moveTo(q[0],q[1]));m.stroke()}}
 for(const b of BASES)for(let k=0;k<6;k++){m.fillStyle='rgba(255,255,255,.2)';m.beginPath();m.arc(b[0],b[1],130-k*12,0,7);m.fill()}
 for(let k=0;k<8;k++){m.fillStyle='rgba(255,255,255,.2)';m.beginPath();m.arc(HIVE.x,HIVE.y,260-k*20,0,7);m.fill()}
 for(const o of L.ops)if(!o.c)for(let k=0;k<5;k++){m.fillStyle='rgba(255,255,255,.18)';m.beginPath();m.arc(o.x,o.y,80-k*10,0,7);m.fill()}
 const md=m.getImageData(0,0,TW,TH).data,S=D.seed,pal={lo:hex(D.pal.lo),hi:hex(D.pal.hi),cl:hex(D.pal.cl),fl:hex(D.pal.fl)};
 const mask=new Float32Array(TW*TH);for(let j=0;j<TW*TH;j++)mask[j]=md[j*4+3]/255;for(let p=0;p<3;p++)blur(mask,TW,TH,3);
 for(let y=0;y<TH;y++)for(let x=0;x<TW;x++){const j=y*TW+x,mm=mask[j],wx=x*CS-MX,wy=y*CS-MY,ed=Math.min(wx,W-wx,wy,H-wy);
  // symmetric noise: sample in the SW quadrant frame so all four players get the same terrain
  const qx=wx>W/2?W-wx:wx,qy=wy<H/2?H-wy:wy;
  const n=fbm(qx/170,qy/170,S),rg=fbm(qx/340,qy/340,S+9,4),dc=hyp(wx-HIVE.x,wy-HIVE.y);
  let h=.25+n*.36+sm(.47,.53,rg)*.42+sm(.62,.66,rg)*.2+(1-sm(-60,110,ed))*.45+(1-sm(-200,-40,ed))*fbm(wx/90,wy/90,S+3,3)*.5-mm*.95+(1-sm(150,420,dc))*.15;
  heights[j]=lerp(h,.05+fbm(qx/60,qy/60,S+4,3)*.08,sm(.5,.95,mm))}
 const img=new ImageData(TW,TH),px=img.data,lx=-.55,ly=-.65,lz=.45,k=8.7;
 for(let y=0;y<TH;y++)for(let x=0;x<TW;x++){const j=y*TW+x,h=heights[j];
  const ddx=heights[j+(x<TW-1?1:0)]-heights[j-(x>0?1:0)],ddy=heights[j+(y<TH-1?TW:0)]-heights[j-(y>0?TW:0)];
  const nx=-ddx*k,ny=-ddy*k,nl=Math.sqrt(nx*nx+ny*ny+1),dot=(nx*lx+ny*ly+lz)/nl,sl=Math.sqrt(ddx*ddx+ddy*ddy)*k;
  let c=mix(pal.lo,pal.hi,clamp(h*1.25,0,1));c=mix(c,pal.cl,clamp(sl*.9,0,.85));c=mix(c,pal.fl,sm(.5,.92,mask[j])*.85);
  const gr=(hash(x,y,S)-.5)*.1+(fbm(x/5,y/5,S+2,2)-.5)*.25,strata=Math.sin(h*70+fbm(x/24,y/24,S,2)*6)*.09*clamp(sl,0,1);
  const sh=clamp(.78+(dot-.55)*.35+gr+strata,.2,1.4);px[j*4]=clamp(c[0]*sh,0,255);px[j*4+1]=clamp(c[1]*sh,0,255);px[j*4+2]=clamp(c[2]*sh,0,255);px[j*4+3]=255}
 const tc=document.createElement('canvas');tc.width=TW;tc.height=TH;tc.getContext('2d').putImageData(img,0,0);
 ax.setTransform(AS,0,0,AS,MX*AS,MY*AS);ax.imageSmoothingQuality='high';ax.drawImage(tc,-MX,-MY,W+2*MX,H+2*MY);
 ax.save();ax.lineCap='round';ax.strokeStyle='rgba(0,0,0,.16)';ax.lineWidth=5;ax.setLineDash([3,7]);
 for(const p of L.all)for(const off of[-13,13]){ax.beginPath();p.pts.forEach((q,j)=>{const a=p.pts[Math.min(j+1,p.pts.length-1)],z=p.pts[Math.max(j-1,0)],an=Math.atan2(a[1]-z[1],a[0]-z[0]),X=q[0]-Math.sin(an)*off,Y=q[1]+Math.cos(an)*off;j?ax.lineTo(X,Y):ax.moveTo(X,Y)});ax.stroke()}ax.restore();
 // organic creep around the hive
 {const g=ax.createRadialGradient(HIVE.x,HIVE.y,40,HIVE.x,HIVE.y,330);g.addColorStop(0,D.alien?'rgba(90,30,120,.75)':'rgba(70,20,16,.7)');g.addColorStop(1,'rgba(0,0,0,0)');ax.fillStyle=g;ax.beginPath();ax.arc(HIVE.x,HIVE.y,330,0,7);ax.fill();
  for(let q=0;q<26;q++){const a=q/26*6.28+R(-.1,.1);ax.strokeStyle=D.alien?'rgba(160,80,220,.35)':'rgba(150,40,20,.35)';ax.lineWidth=R(3,7);ax.beginPath();ax.moveTo(HIVE.x,HIVE.y);let x=HIVE.x,y=HIVE.y,an=a;for(let s=0;s<9;s++){an+=R(-.4,.4);x+=Math.cos(an)*30;y+=Math.sin(an)*30;ax.lineTo(x,y)}ax.stroke()}}
 ex.setTransform(1,0,0,1,0,0);ex.fillStyle='#000';ex.fillRect(0,0,TW,TH);ex.setTransform(1/CS,0,0,1/CS,MX/CS,MY/CS);
 for(const h of L.hz){const lv=h.k==='lava';for(const c of[ax,ex]){c.save();c.beginPath();h.poly.forEach(([x,y],k)=>k?c.lineTo(x,y):c.moveTo(x,y));c.closePath();const g=c.createRadialGradient(h.x,h.y,2,h.x,h.y,h.r*1.1);
  g.addColorStop(0,lv?'#ffe070':'#d8ff70');g.addColorStop(.45,lv?'#ff6010':'#6ad020');g.addColorStop(1,lv?'#5a0c00':'#1e4a10');c.fillStyle=g;c.fill();c.clip();c.fillStyle=lv?'rgba(30,8,4,.75)':'rgba(10,30,6,.7)';
  for(let k=0;k<8;k++){const a=k*2.4,d=h.r*.6;c.beginPath();c.ellipse(h.x+Math.cos(a)*d,h.y+Math.sin(a*1.3)*d*.8,h.r*.22,h.r*.13,a,0,7);c.fill()}c.restore()}}
 albTex.needsUpdate=true;emTex.needsUpdate=true;
 {const mb=miniBg.getContext('2d');mb.drawImage(alb,MX*AS,MY*AS,W*AS,H*AS,0,0,320,180);const k=320/W;mb.lineWidth=2;for(const p of L.all){mb.strokeStyle='rgba(255,220,180,.4)';mb.beginPath();p.pts.forEach((q,j)=>j?mb.lineTo(q[0]*k,q[1]*k):mb.moveTo(q[0]*k,q[1]*k));mb.stroke()}mb.setLineDash([])}
 L.np=nearPath;L.base=BASES[0];L.keep=[...BASES.map(b=>[b[0],b[1],165]),[HIVE.x,HIVE.y,190]];build3D(D,S,nearPath);if(window.HDX)HDX.level(HDI(),L,D);if(window.HDX)hiveHD();if(window.HDX)for(let i=0;i<4;i++)baseHD(i)}
function mergeStatic(grp,par){grp.updateMatrixWorld(true);const by=new Map();
 grp.traverse(o=>{if(!o.isMesh)return;const g=o.geometry.index?o.geometry.toNonIndexed():o.geometry.clone();g.applyMatrix4(o.matrixWorld);for(const k of Object.keys(g.attributes))if(!['position','normal','uv'].includes(k))g.deleteAttribute(k);if(!g.attributes.uv||!g.attributes.normal)return;if(!by.has(o.material))by.set(o.material,[]);by.get(o.material).push(g)});
 for(const[mat,gs]of by){const mg=mergeGeometries(gs);gs.forEach(g=>g.dispose());if(!mg)continue;const m=new THREE.Mesh(mg,mat);m.castShadow=m.receiveShadow=true;m.name='deco';par.add(m)}}
const beamMat=c=>new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(1.4),transparent:true,opacity:.3,blending:THREE.AdditiveBlending,depthWrite:false,toneMapped:false,side:THREE.DoubleSide});
const beamGeo=new THREE.CylinderGeometry(.5,1.2,34,14,1,true);
function opColor(o){return o.st==='on'?(o.own>=0?OWNC[o.own]:'#5ae0ff'):o.st==='ruin'?'#ff3030':o.st==='hive'?NPCC:'#ffa040'}
function setOpVis(o){const p=o.parts,hd=hdOn();if(hd&&p.hd&&p.old&&!o.c){const own=o.st==='on'&&o.own>=0&&G&&G.pl[o.own]?G.pl[o.own].fac:'st',q=own==='st'?p.hd:p.old,z=own==='st'?p.old:p.hd;z.bt.visible=false;p.bt=q.bt;p.tur=q.tur;p.flag=own==='st'?null:p.flag0||(p.flag0=p.flag);p.hdst=own==='st'}else{p.hdst=false;if(p.flag0)p.flag=p.flag0}
 if(o.st==='on')styleOp(o);p.beam.scale.x=p.beam.scale.z=(o.c?(hd?1.3:3):hd?.4:1);if(p.site)p.site.visible=o.st==='site';p.bt.visible=o.st==='on';p.ruin.visible=o.st==='ruin';if(p.hive)p.hive.visible=o.st==='hive';p.beam.material.color.copy(col(opColor(o))).multiplyScalar(1.4);if(p.flag)p.flag.material=FMAT(o.own)}
const FMC={};const FMAT=own=>{const k=own<0?'n':own;return FMC[k]||(FMC[k]=emi(own<0?0x806060:new THREE.Color(OWNC[own]).getHex(),1.7))};
function mkOpObj(o){const g=piv(lvlG,WX(o.x),gy(o.x,o.y),WZ(o.y));
  P(Cy(5,5.8,1.6,6),MT.conc,0,-.2,0,g);
  const site=piv(g,0,0,0);for(let k=0;k<4;k++){const c=P(Cy(.15,.15,3,4),MT.rust,Math.cos(k*1.57)*3,1.5,Math.sin(k*1.57)*3,site);c.rotation.z=k%2?.25:-.25}P(Bx(2,1,2),MT.rust,0,.6,0,site);P(Sp(.4,8,6),MT.eOr,0,1.4,0,site);
  const bt=piv(g,0,0,0);for(let k=0;k<6;k++){const a=k/6*6.28,w=P(Bx(.5,1.8,3.6),MT.olive,Math.cos(a)*4.2,1,Math.sin(a)*4.2,bt);w.rotation.y=-a}
  P(Cy(1.8,2.2,2.4,8),MT.steel,0,1.4,0,bt);const tur=piv(bt,0,2.9,0);P(Bx(1.4,.8,1.2),MT.gun,0,.3,0,tur);for(const z of[.25,-.25])P(Bx(1.8,.18,.18),MT.steel,1.1,.4,z,tur);
  P(Cy(.08,.1,6,5),MT.gun,-1.6,3,1.6,bt);const fl=P(Bx(.08,1,1.6),FMAT(-1),-1.6,5.4,2.5,bt);
  const ruin=piv(g,0,0,0);for(let k=0;k<5;k++){const a=k*1.3,w=P(Bx(.5,.8,2),MT.dk,Math.cos(a)*3.8,.4,Math.sin(a)*3.8,ruin);w.rotation.set(R(-.3,.3),-a,R(-.3,.3))}
  const beam=new THREE.Mesh(beamGeo,beamMat('#ffa040'));beam.position.y=17;beam.renderOrder=4;g.add(beam);
  o.obj=g;o.parts={site,bt,ruin,beam,tur,flag:fl};wfTree(g);setOpVis(o)}
function build3D(D,S,nearPath){
 if(lvlG){scene.remove(lvlG);lvlG.traverse(o=>{if(o.geometry&&!Object.values(GC).includes(o.geometry)&&o.geometry!==beamGeo)o.geometry.dispose()})}
 lvlG=new THREE.Group();scene.add(lvlG);
 const lt=D.lt;hemi.color.setHex(lt.sky);hemi.groundColor.setHex(lt.gr);sun.color.setHex(lt.sun);sun.intensity=lt.si*1.25;scene.fog=new THREE.Fog(lt.fog,100,300);scene.background=new THREE.Color(lt.fog);
 const tg=new THREE.PlaneGeometry(W/SC+2*MX/SC,H/SC+2*MY/SC,mobile?300:440,mobile?175:255);tg.rotateX(-Math.PI/2);const pa=tg.attributes.position;
 for(let i=0;i<pa.count;i++)pa.setY(i,hB(pa.getX(i)*SC+W/2,pa.getZ(i)*SC+H/2)*HS);tg.computeVertexNormals();
 const terr=new THREE.Mesh(tg,terrMat);terr.receiveShadow=true;terr.castShadow=true;lvlG.add(terr);L.terr=terr;
 const under=new THREE.Mesh(new THREE.PlaneGeometry(1400,900),wf(new THREE.MeshStandardMaterial({color:new THREE.Color(D.pal.lo).multiplyScalar(.4),roughness:1})));under.rotation.x=-Math.PI/2;under.position.y=-.5;lvlG.add(under);
 const rnd=(()=>{let s=S*999;return()=>(s=Math.imul(s,16807)%2147483647,(s&0xffffff)/0x1000000)})();
 const free=(x,y,r)=>nearPath(x,y)>r+40&&!L.ops.some(o=>hyp(o.x-x,o.y-y)<r+(o.c?260:70))&&BASES.every(b=>hyp(x-b[0],y-b[1])>r+260);
 const rockM=std(new THREE.Color(D.pal.hi).multiplyScalar(.7),.1,.85,{flatShading:true});L.padM=rockM;const dg=new THREE.Group();
 // decor placed in one quadrant and mirrored → fair sight lines
 const put=(fn)=>{for(let q=0;q<4;q++)fn(q)};
 for(let n=0;n<70;n++){const x0=rnd()*W/2,y0=H/2+rnd()*H/2,r=.4+rnd()*1.6,rot=rnd()*6,sx=1+rnd()*.3,sy=.6+rnd()*.3;put(q=>{const[x,y]=mir([x0,y0],q);if(!free(x,y,r*10))return;const g=new THREE.DodecahedronGeometry(r,0),p=g.attributes.position;for(let k=0;k<p.count;k++)p.setXYZ(k,p.getX(k)*sx,p.getY(k)*sy,p.getZ(k)*sx);g.computeVertexNormals();const o=P(g,rockM,WX(x),gy(x,y)+r*.2,WZ(y),dg);o.rotation.y=rot})}
 for(let n=0;n<12;n++){const x0=rnd()*W/2,y0=H/2+rnd()*H/2,w=2+rnd()*5,nn=3+(rnd()*3|0),hs=[...Array(nn)].map(()=>1.5+rnd()*4),rot=rnd()*3;put(q=>{const[x,y]=mir([x0,y0],q);if(!free(x,y,45))return;const g=piv(dg,WX(x),gy(x,y)-.5,WZ(y));g.rotation.y=rot;
  hs.forEach((hh,k)=>P(Bx(+(w/nn).toFixed(2),+hh.toFixed(1),.6),MT.conc,-w/2+k*w/nn,hh/2,0,g))})}
 for(let n=0;n<6;n++){const x0=rnd()*W/2,y0=H/2+rnd()*H/2,rot=rnd()*6;put(q=>{const[x,y]=mir([x0,y0],q);if(!free(x,y,30))return;const g=piv(dg,WX(x),gy(x,y),WZ(y));g.rotation.set(.15,rot,.1);P(Bx(4.4,1.3,2.6),MT.rust,0,.5,0,g);P(Cy(.9,1,.8),MT.dk,-.3,1.5,0,g);const b=P(Cy(.15,.15,3),MT.dk,1.4,1.5,0,g);b.rotation.z=1.3})}
 const crysM=new THREE.MeshStandardMaterial({color:0x9ad8ee,emissive:0x2a8ab0,emissiveIntensity:.8,roughness:.1,metalness:.2,flatShading:true});
 if(D.w==='snow')for(let n=0;n<40;n++){const x0=rnd()*W/2,y0=H/2+rnd()*H/2;put(q=>{const[x,y]=mir([x0,y0],q);if(!free(x,y,15))return;const g=piv(dg,WX(x),gy(x,y),WZ(y));for(let k=0;k<3;k++){const c=P(Co(.35,2+k*.8,5),crysM,k*.5-.5,1,(k%2)-.5,g);c.rotation.set(k*.3-.3,0,.2-k*.2)}})}
 if(D.alien)for(let n=0;n<25;n++){const x0=rnd()*W/2,y0=H/2+rnd()*H/2;put(q=>{const[x,y]=mir([x0,y0],q);if(!free(x,y,15))return;const g=piv(dg,WX(x),gy(x,y),WZ(y));for(let k=0;k<3;k++){const s=.4+k*.2,o=P(Sp(s,8,6),MT.purp2,k*.7-.7,s*.6,(k%2)*.8-.4,g);o.scale.y=1.3;P(Sp(.15,6,4),MT.eGr,o.position.x,s*1.4,o.position.z,g)}})}
 else for(let n=0;n<18;n++){const x0=rnd()*W/2,y0=H/2+rnd()*H/2;put(q=>{const[x,y]=mir([x0,y0],q);if(!free(x,y,20))return;const g=piv(dg,WX(x),gy(x,y),WZ(y));for(let k=0;k<4;k++){const c=P(Cy(.12,.12,2.2,4),MT.rust,k*.6-.9,1,0,g);c.rotation.z=k%2?.4:-.3}P(Sp(.5,6,4),MT.flesh,0,.3,0,g)})}
 mergeStatic(dg,lvlG);
 // outposts + centre
 for(const o of L.ops){const g=piv(lvlG,WX(o.x),gy(o.x,o.y),WZ(o.y));
  if(o.c){P(Cy(14,16,2.4,10),MT.conc,0,-.6,0,g);
   const hive=piv(g,0,0,0);const nat=L.alien;const mA=nat?MT.purp:MT.cyb,mB=nat?MT.chit:MT.flesh,mE=nat?MT.ePu:MT.eRed;
   const core=P(Sp(5,20,14),mA,0,5,0,hive);core.scale.set(1,1.15,1);for(let k=0;k<8;k++){const a=k/8*6.28,t=P(Co(1.2,9,6),mB,Math.cos(a)*7,3,Math.sin(a)*7,hive);t.rotation.set(Math.sin(a)*.5,0,-Math.cos(a)*.5)}
   for(let k=0;k<5;k++){const a=k/5*6.28+.3;P(Sp(1.6,10,8),mB,Math.cos(a)*9.5,1,Math.sin(a)*9.5,hive)}const eye=P(Sp(2.2,16,10),mE,0,10.5,0,hive);eye.name='heart';
   for(let k=0;k<12;k++){const a=k/12*6.28;P(Sp(.5,6,4),mE,Math.cos(a)*5.2,4.6,Math.sin(a)*5.2,hive)}
   const bt=piv(g,0,0,0);for(let k=0;k<8;k++){const a=k/8*6.28,w=P(Bx(.8,3,6),MT.gun,Math.cos(a)*10,1.5,Math.sin(a)*10,bt);w.rotation.y=-a}P(Cy(4,5,5,8),MT.steel,0,2.5,0,bt);P(Cy(2.5,3,3,8),MT.dk,0,6,0,bt);
   const tur=piv(bt,0,7.6,0);P(Bx(3,1.4,2.4),MT.gun,0,.6,0,tur);for(const z of[.6,-.6])P(Bx(4,.35,.35),MT.steel,2.4,.7,z,tur);const flag=P(Cy(.15,.15,12,5),MT.gun,-3,6,3,bt);const fl=P(Bx(.1,1.8,3),FMAT(-1),-3,11,4.6,bt);
   const ruin=piv(g,0,0,0);for(let k=0;k<9;k++){const a=k*.7,w=P(Bx(.9,1.5,4),MT.dk,Math.cos(a)*8,.6,Math.sin(a)*8,ruin);w.rotation.set(R(-.3,.3),-a,R(-.3,.3))}
   const beam=new THREE.Mesh(beamGeo,beamMat(NPCC));beam.scale.set(3,1.4,3);beam.position.y=24;beam.renderOrder=4;g.add(beam);
   const l=new THREE.PointLight(nat?0xb040ff:0xff3020,300,60,1.4);l.position.y=12;g.add(l);
   o.obj=g;o.parts={hive,bt,ruin,beam,tur,flag:fl,light:l};setOpVis(o);continue}
  lvlG.remove(g);mkOpObj(o)}
 L.hzL=L.hz.map(h=>{const l=new THREE.PointLight(h.k==='lava'?0xff5010:0x80ff30,0,30,1.4);V3(h.x,h.y,3,l.position);lvlG.add(l);return l});
 // bases (one per corner)
 L.bobj=BASES.map((bp,i)=>{const b=piv(lvlG,WX(bp[0]),gy(bp[0],bp[1]),WZ(bp[1]));P(Cy(7,8,2,6),MT.conc,0,-.2,0,b);
  const fm=FMAT(i);for(let k=0;k<6;k++){const a=k/6*Math.PI*2;P(Cy(.9,1.1,3.6,8),MT.gun,Math.cos(a)*6.6,1.6,Math.sin(a)*6.6,b);P(Sp(.35,8,6),fm,Math.cos(a)*6.6,3.6,Math.sin(a)*6.6,b);
   const w=P(Bx(.6,1.6,6.4),MT.dk,Math.cos(a+.52)*5.8,1.4,Math.sin(a+.52)*5.8,b);w.rotation.y=-(a+.52)}
  const core=piv(b,0,0,0,'core');P(Cy(3.8,4.4,2.4,12),MT.steel,0,1.6,0,core);P(new THREE.SphereGeometry(3.4,24,12,0,Math.PI*2,0,Math.PI/2),MT.white,0,2.8,0,core);
  const tur=piv(core,0,5.8,0,'tur');P(Bx(2.2,1,1.8),MT.gun,0,0,0,tur);for(const z of[.45,-.45])P(Bx(2.8,.25,.25),MT.steel,1.6,.1,z,tur);
  P(Cy(.08,.12,7,5),MT.gun,2.5,5,-2.5,core);P(Bx(.1,1.4,2.2),fm,2.5,8,-1.3,core).name='flag';
  const ruin=piv(b,0,0,0,'ruin');for(let k=0;k<7;k++){const a=k*.9,w=P(Bx(.8,1.2,3),MT.dk,Math.cos(a)*4,.5,Math.sin(a)*4,ruin);w.rotation.set(R(-.4,.4),-a,R(-.4,.4))}ruin.visible=false;
  const shd=new THREE.Mesh(new THREE.SphereGeometry(9,32,16,0,Math.PI*2,0,Math.PI/2),new THREE.MeshStandardMaterial({color:0x0a1830,emissive:new THREE.Color(OWNC[i]),emissiveIntensity:.35,transparent:true,opacity:.1,depthWrite:false,side:THREE.DoubleSide}));shd.name='bshield';b.add(shd);
  const bl=new THREE.PointLight(new THREE.Color(OWNC[i]).getHex(),90,40,1.5);bl.position.set(0,8,0);b.add(bl);return b});
 // range ring + move marker + ghost
 const rr=new THREE.Group();const rm=new THREE.Mesh(new THREE.RingGeometry(.97,1,72),new THREE.MeshBasicMaterial({color:0x5ae0ff,transparent:true,opacity:.8,depthTest:false,side:THREE.DoubleSide}));const rf=new THREE.Mesh(new THREE.CircleGeometry(1,72),new THREE.MeshBasicMaterial({color:0x5ae0ff,transparent:true,opacity:.08,depthTest:false,side:THREE.DoubleSide}));
 rr.add(rm,rf);rr.rotation.x=-Math.PI/2;rr.renderOrder=6;rm.renderOrder=rf.renderOrder=6;rr.visible=false;lvlG.add(rr);L.ring=rr;
 const mk=new THREE.Mesh(new THREE.RingGeometry(.8,1.1,32),new THREE.MeshBasicMaterial({color:new THREE.Color(0x5ae0ff).multiplyScalar(2),transparent:true,depthTest:false,toneMapped:false}));mk.rotation.x=-Math.PI/2;mk.visible=false;mk.renderOrder=6;lvlG.add(mk);L.mark=mk;
 const fk=new THREE.Mesh(new THREE.RingGeometry(1.6,2.2,6),new THREE.MeshBasicMaterial({color:new THREE.Color(0xff3a2a).multiplyScalar(2),transparent:true,depthTest:false,toneMapped:false,side:THREE.DoubleSide}));fk.rotation.x=-Math.PI/2;fk.visible=false;fk.renderOrder=6;lvlG.add(fk);L.fmark=fk;
 wfTree(lvlG)}

/* Basis & Außenposten im Rostfront-Stil der Besitzer-Fraktion */
function styleBase(i,fk){const b=L.bobj[i],core=b.getObjectByName('core');if(!core||core.userData.fk===fk)return;b.userData.hq=null;{const n=hdOn()&&(fk==='st'||HDX.BD.hasF(fk,'hq'))&&HDX.BD.fhq(fk);if(n){core.clear();core.userData.fk=fk;core.add(n);b.userData.hq=n.userData;const y=fk==='st'?3:2.5;P(Cy(.08,.12,7,5),MT.gun,-6.6,y,6.6,core);P(Bx(.1,1.4,2.2),FMAT(i),-6.6,y+3,7.7,core).name='flag';return}}const hq=rtsBld(fk,'hq',OWNC[i],7.4);if(!hq)return;core.clear();core.userData.fk=fk;core.add(hq);
 const tur=new THREE.Group();tur.name='tur';core.add(tur);if(hq.userData.tur){tur.add(hq.userData.tur);hq.userData.tur.position.set(0,hq.userData.top,0);hq.userData.tur.scale.setScalar(hq.userData.k)}
 P(Cy(.08,.12,7,5),MT.gun,6.2,hq.userData.h*.35,-6.2,core);P(Bx(.1,1.4,2.2),FMAT(i),6.2,hq.userData.h*.35+3,-5,core).name='flag';wfTree(core)}
function styleOp(o){if(!o.parts||!o.parts.bt||o.own<0||o.parts.hdst)return;const fk=G&&G.pl[o.own]&&G.pl[o.own].fac;if(!fk||o.parts.bf===fk+o.own)return;if(hdOn()&&(o.c&&fk==='st'||HDX.BD.hasF(fk,'op'))){const n=o.c?HDX.BD.fhq(fk):HDX.BD.fop(fk),bt=o.parts.bt,fl=o.parts.flag;if(n){o.parts.bf=fk+o.own;bt.clear();if(o.c){n.scale.setScalar(1.55);n.userData.d.visible=n.userData.a.visible=true;bt.add(n);o.parts.tur=n.getObjectByName('tur')}else{bt.add(n.bt);o.parts.tur=n.tur}if(o.parts.old)o.parts.old.tur=o.parts.tur;const fx=o.c?11.5:3.9;P(Cy(.08,.1,6,5),MT.gun,-fx,3,fx,bt);if(fl){fl.position.set(-fx,5.4,fx+.9);bt.add(fl)}return}}const dp=o.c?rtsBld(fk,'hq',OWNC[o.own],11):rtsBld(fk,'depot',OWNC[o.own],4.6);if(!dp)return;o.parts.bf=fk+o.own;
 const bt=o.parts.bt,tur=o.parts.tur,fl=o.parts.flag;bt.clear();bt.add(dp);const ty=dp.userData.h*.75;if(o.c&&dp.userData.tur){tur.clear();const q=dp.userData.tur;tur.add(q);q.position.set(0,0,0);q.scale.setScalar(dp.userData.k)}tur.position.y=ty;bt.add(tur);const fx=o.c?9:3.4;if(fl){fl.position.set(-fx,ty+2.4,fx);bt.add(fl)}P(Cy(.08,.1,6,5),MT.gun,-fx,ty,fx,bt);wfTree(bt)}
/* neue Grafik: Hauptlager, Fundament der Basen */
const HRTC=emi(0x9a40ff,1.5),HRTA=emi(0xff2e90,1.3);
function hiveHD(){const o=L&&L.cen;if(!o||!o.parts)return;const hv=o.parts.hive,k=L.alien?'ali':'cyb',F=window.FORGE;let n=hv.getObjectByName('hdhv');if(n){hv.remove(n);n=null}
 const ne=hdOn()&&HDX.BD.nest(k);if(hdOn())HDX.BD.cenRock(o.obj,true);else o.obj.children[0].visible=true,o.obj.getObjectByName('hdck')&&(o.obj.getObjectByName('hdck').visible=false);o.parts.nest=ne||null;o.parts.light.color.set(ne?(L.alien?0xff3c96:0xa050ff):L.alien?0xb040ff:0xff3020);
 if(ne){n=ne;n.name='hdhv';hv.add(n)}else if(hdOn()&&F&&F.on&&F.has(k)){n=new THREE.Group();n.name='hdhv';n.add(rNode('hive'+k,rJ(HIVED[k]),rMats(k,NPCC)));hv.add(n);wfTree(n)}
 for(const q of hv.children)if(q!==n)q.visible=!n;const h=hv.getObjectByName('heart');h.visible=true;h.userData.m??=h.material;h.material=ne?(L.alien?HRTA:HRTC):h.userData.m;h.scale.setScalar(n?.72:1);h.position.y=n?12.4:10.5}
function ringC(m){const h=hdOn();if(m.userData.hd!==h){m.userData.hd=h;m.emissiveIntensity=h?.75:3}return m}
function baseHD(i){const b=L.bobj[i],on=hdOn(),st=on&&G&&G.pl[i]&&G.pl[i].fac==='st',core=b.getObjectByName('core'),ruin=b.getObjectByName('ruin'),sh=b.getObjectByName('bshield');
 b.children.forEach((q,j)=>{if(q.isMesh&&q!==sh&&j>0&&q.name!=='hdrk')q.visible=!on});if(window.HDX)HDX.arenaBase(b,on,st,OWNC[i],!!b.userData.hq);core.children.forEach(q=>q.visible=!!b.userData.hq||!st||q.name==='tur');b.userData.st=st;b.userData.hd=on}
