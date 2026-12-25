/* ========== ARENA: render ========== */
const ray=new THREE.Raycaster();const _q=new THREE.Vector3();
let weatherT=0;
/* zwei Modellstufen: fein aus der Nähe, sparsam im Getümmel und auf Übersicht */
function lodSet(o,lo){o.traverse(m=>{const g=m.isMesh&&m.geometry;if(!g)return;const h=g.userData.hi||(g.userData.lo?g:null);if(!h)return;const l=h.userData.lo;l.userData.hi=h;m.geometry=lo?l:h})}
function lodU(u){const z=cam.z*(mobile?1.35:1),lo=z>(u.hero?1.7:u.t.jug?1.25:.8);if(u.lod!==lo){u.lod=lo;lodSet(u.obj,lo)}}
function lodT(tw){const lo=cam.z*(mobile?1.3:1)>1.35;if(tw.lod!==lo||tw.lodo!==tw.obj){tw.lod=lo;tw.lodo=tw.obj;lodSet(tw.obj,lo)}}
function lodB(){const lo=cam.z*(mobile?1.3:1)>1.9;if(L.lodb===lo&&L.lodn===gfxSwap.n)return;L.lodb=lo;L.lodn=gfxSwap.n;for(const b of L.bobj)lodSet(b,lo);for(const o of L.ops)lodSet(o.obj,lo)}
/* Heilstrahl: haengender, pulsierender Faden vom Heiler zum Verletzten, dort steigen gruene Funken auf */
const _h0=new THREE.Vector3(),_h1=new THREE.Vector3(),_h2=new THREE.Vector3(),_h3=new THREE.Vector3();
function healFx(u,q,t){V3(u.x,u.y,u.t.hv?u.t.hv-.2:2.4,_h0);V3(q.x,q.y,eh(q),_h1);const n=mobile?5:8;_h2.copy(_h0);for(let i=1;i<=n;i++){const f=i/n;_h3.lerpVectors(_h0,_h1,f);_h3.y+=Math.sin(f*Math.PI)*(1.2+.25*Math.sin(t*5+u.off));_h3.x+=Math.sin(f*9-t*7)*.16*Math.sin(f*Math.PI);line(_h2,_h3,.09+.07*Math.max(0,Math.sin(f*8-t*9)),'#6affa0',2.2,.75);_h2.copy(_h3)}if(Math.random()<.35)PSA.add(_h1.x+R(-1,1),_h1.y+R(-1,.3),_h1.z+R(-1,1),0,R(1.5,3),0,.6,.3,'#7affb0',2.4)}
function sync(t,dt){li=0;updFX(dt);const me=G.me;
 syncVeh(t);
 for(const u of G.un){const o=u.obj;if(!u.alive){if(u.hero&&o.userData.hda){if(visible(u.x,u.y))HDX.heroDown(u,dt);else o.visible=false}else o.visible=false;continue}u.vis=visible(u.x,u.y);o.visible=u.vis;if(!u.vis)continue;
  if(!u.hero&&u.own<0&&u.code&&!(save.seen||{})['en_'+u.code])tip('en_'+u.code);
  if(!u.hero&&u.own>=0&&hostile(u.own,me)&&!(save.seen||{})['a_fac_'+G.pl[u.own].fac])tip('a_fac_'+G.pl[u.own].fac);
  const fly=u.t.fly,air=flies(u);V3(u.x,u.y,u.t.hv?u.t.hv+Math.sin(t*2+u.off)*.4:air?(u.t.fl?4.8:7)+Math.sin(t*3+u.off)*.6:fly?.8+Math.sin(t*4+u.off)*.3:0,o.position);if(u.hero){const d=o.userData,dx=u.x-(d.px??u.x),dy=u.y-(d.py??u.y),q=hyp(dx,dy);if(q>.4||d.px==null){d.px=u.x;d.py=u.y}if(q>.4&&q<60)u.ma=Math.atan2(dy,dx);if(!u.moving)u.ma=null;if(d.hda){if(!G.pl[u.own].veh.on||!d.ride&&!d.hda.queen)o.rotation.y=-u.a}else aimUnit(o,u.ma??u.a,u.a,u.moving&&u.ma!=null,dt)}else if(o.userData.hdt)aimUnit(o,u.a,u.a,!!u.moving,dt);else{o.rotation.y=-u.a;const d=o.userData;d.bd=u.a;if(d.top&&d.tw){d.tw=0;d.top.rotation.y=0}}
  if(u.gh>0&&!(u.hero&&o.userData.hda&&o.userData.ride&&G.pl[u.own].veh.on)){const v=u.hero&&G.pl[u.own].veh;brlStep(u,v&&v.on&&(VD(G.pl[u.own])||{}).w?null:o.userData.hda?HDX.heroPv(u):o.userData.top||(o.userData.wpn??=o.getObjectByName('wpn')||0),dt,u.t.jug?1.3:u.hero?1:.6)}
  const L2=o.userData.legs||[];const mv=u.moving||u.tg;for(let i=0;i<L2.length;i++)L2[i].rotation.z=mv?Math.sin(u.walk+i*Math.PI*(L2.length>2?.5:1))*(L2.length>2?.35:.45):0;if(o.userData.rl){animRL(o,u.walk,t,mv,u.off);animPose(o,u.a,dt,u.lf,u.t.rng<=40,u.t.fly||o.userData.hov,mv)}
  if(o.userData.wings)o.userData.wings.forEach((w,i)=>w.rotation.x=(i?-1:1)*Math.sin(t*18+u.off)*.6);
  if(o.userData.shield)o.userData.shield.material.opacity=.14+.08*Math.sin(t*4+u.off);
  if(fly){o.traverse(c=>{if(c.name==='ring0')c.rotation.set(t*2+u.off,t,0);else if(c.name==='ring1')c.rotation.set(0,t*3,t*1.5+u.off);else if(c.name==='core')c.rotation.y=t*4});if(Math.random()<.3){V3(u.x,u.y,2,_v);PSA.add(_v.x,_v.y,_v.z,R(-1,1),R(-1,1),R(-1,1),.3,.5,'#fff070',2)}}
  if(!u.hero&&!u.t.jug)for(const p of G.pl){const s=p.sv;if(s&&s.k==='blade'&&hostile(p.i,u.own)&&hyp(u.x-s.x,u.y-s.y)<s.r){u.tor=.4;u.tc=p}}
  if(u.hero){const s=G.pl[u.own].sv;u.tor=s&&s.k==='blade'?1:0;u.svk=s&&s.k!=='veh'?s.k:0;u.svq=u.svk==='spalter'?s.t/SVJ%1:null;if(s&&s.k!=='veh'&&dt>0){s.x=u.x;s.y=u.y;s.a=u.a;if(G.client&&svAr(s.k))svCore(s,dt,svList(u.own));if(s.k==='harfe')svThr(s,svList(u.own));if(G.client&&s.k==='funke'&&(s.tb=(s.tb||0)-dt)<=0){s.tb=.25;svBolt(s,svList(u.own))}if(!(window.HDX&&HDX.on))svOld(s,dt)}}
  if(o.userData.hda)u.hero?HDX.syncHero(u,dt):HDX.syncEnemy(u,dt);else if(o.userData.hdt)HDX.syncTroop(u,dt);lodU(u);if(u.hero){const s=G.pl[u.own].sv;if(s&&s.k!=='veh'&&o.userData.hda&&HDX.on&&dt>0)svShow(u.own,s,u,o,dt)}else if(u.tc)whirled(u,o,u.tc.hero,u.tc.sv,dt,u.t.r);
  if(u.hero){if(G.pl[u.own].fac==='st'||o.userData.hda){if(!o.userData.hda)o.traverse(c=>{if(c.name==='thr')c.scale.setScalar(u.moving?1.4+Math.random()*.4:.8)})}else o.position.y+=Math.abs(Math.sin(u.walk*.5))*.4*(u.moving?1:0)}
  else if(!o.userData.hdt)o.scale.setScalar(u.code==='ju'?1.25:u.t.jug?3.2:u.code==='gh'&&o.userData.hda?1.12:1.45);
  if(u.t.md){if(G.client){u.re=(u.re||0)-dt;if(u.re<=0){u.re=.35;u.pt=patient(u);u.hl=!!u.pt}}if(u.hl&&u.pt&&u.pt.alive)healFx(u,u.pt,t)}
  if(u.buffT>0&&Math.random()<.2)sparks(u.x,u.y,2,1,'#ff9a30',3,.4,.4)}
 placeVeh(t,dt);for(const p of G.pl)if(p.veh)vehShield(p.veh,VD(p),p.veh.on&&p.vo&&p.vo.visible?p.vo:null,SHC[p.fac],dt,()=>{const h=p.hero;let b=null,d=1e9;for(const u of G.un)if(u.alive&&hostile(p.i,u.own)){const q=hyp(u.x-h.x,u.y-h.y);if(q<d){d=q;b=u}}return b&&d<420?Math.atan2(b.y-h.y,b.x-h.x):null});
 if(G.garPend){const me=G.pl[G.me],h=me.hero;if(!h.alive)G.garPend=0;else if(hyp(h.x-me.base[0],h.y-me.base[1])<290){G.garPend=0;garPanel()}}
 // aim laser for my hero
 const h=G.pl[me].hero;if(h.alive&&G.ctl.aim){const w=h.t.w,a=h.a;V3(h.x+Math.cos(a)*20,h.y+Math.sin(a)*20,3,_v);V3(h.x+Math.cos(a)*w.range,h.y+Math.sin(a)*w.range,2,_w);line(_v,_w,.04,'#ff5a4a',1,.16);flash(_w,.35,'#ff5a4a',.05,.8)}
 for(const o of L.ops)if(o.st==='on'){o.parts.tur.rotation.y=-o.ang-o.parts.tur.parent.rotation.y;if(visible(o.x,o.y))brlStep(o,o.parts.tur,dt)}
 for(const p of G.pl){const n=L.bobj[p.i].userData.hq;if(n){n.a.visible=(p.bl||0)>=1;n.d.visible=(p.bl||0)>=3}}
 for(const p of G.pl)if(p.alive&&p.ang!=null){const tu=L.bobj[p.i].getObjectByName('tur');if(tu){tu.rotation.y=-p.ang-tu.parent.rotation.y;if(p.gh>0&&visible(p.base[0],p.base[1]))brlStep(p,tu,dt,1.3)}}
 for(const tw of G.tw){tw.vis=visible(tw.x,tw.y);tw.obj.visible=tw.vis;if(!tw.vis)continue;if(isSup(tw.type)){if(tw.hdH)HDX.syncTower(tw,dt);supAnim(tw,t);lodT(tw);continue}{const gun=tw.type!=='dri'&&tw.type!=='bar'&&tw.type!=='cry';if(gun){towerAim(tw,dt);if(tw.type==='las'){tw.gh=tw.heat;tw.gc=DT[tw.ty].c;tw.gq=1}brlStep(tw,towerTips(tw),dt,1.2)}else tw.tur.rotation.y=-tw.ang}if(tw.type!=='dri'||tw.hdH){if(tw.hdH)HDX.syncTower(tw,dt);else towerKick(tw)}lodT(tw);{const k=tw.type==='cry'&&!tw.hdH&&tw.tur.children[0];if(k&&k.name==='spinK')k.rotation.y=t*.5}if(tw.spinO)tw.spinO.rotation[tw.spAx||(tw.type==='cry'||tw.fac==='lu'?'y':'x')]=tw.spin*(tw.type==='gat'&&tw.mf>0?6:1);
  if(tw.mf>0){_v.copy(brlTip(towerTips(tw),tw.gi||0));flash(_v,1.4,DT[tw.ty].c,.06,3)}
  if(tw.beam){const c=DT[tw.ty].c,w=.12+tw.heat*.25+(tw.br===1?.12:0);_v.copy(brlTip(towerTips(tw),0));let a=_v.clone();for(const b of tw.beam){V3(b.x,b.y,eh(b),_w);line(a,_w,w,c,3,.9);line(a,_w,w*.35,'#ffffff',2,1);a=_w.clone()}
   if(Math.random()<.5)flash(_w,1.2+tw.heat,c,.08,3)}}
 for(const p of G.pr){const f=clamp(p.tr/(p.tot||1),0,1),hh=lerp(p.h0,1.5,f)+Math.sin(f*Math.PI)*(p.arc||6);V3(p.x,p.y,hh,p.o.position);p.o.rotation.y=-p.a;if(p.arc){p.o.rotation.z=-p.tr*.06;for(let q=0;q<2;q++)PSA.add(p.o.position.x+R(-.3,.3),p.o.position.y+R(-.2,.5),p.o.position.z+R(-.3,.3),R(-1,1),R(1,4),R(-1,1),R(.18,.4),R(.5,1.1),p.ac?p.ac[q]:q?'#ff7a20':'#b050ff',2.2,-3,1.2)}p.o.visible=visible(p.x,p.y);if(!p.o.visible)continue;V3(p.x,p.y,hh,_v);PSN.add(_v.x,_v.y,_v.z,R(-.3,.3),R(.2,.8),R(-.3,.3),.8,.7,'#6a6058',1,0,1.6);PSA.add(_v.x,_v.y,_v.z,0,0,0,.12,.9,p.c||'#ff9a30',2.5)}
 drawShots();for(const f of G.fx){const a=f.l/f.m;if(f.k==='tr'){_v.set(WX(f.a[0]),f.a[2],WZ(f.a[1]));_w.set(WX(f.b[0]),f.b[2],WZ(f.b[1]));line(_v,_w,f.w*(f.w>.3?a:1),f.c,3,a)}
  else if(f.k==='ring'&&!f.done){f.done=1;V3(f.x,f.y,1,_v);for(let k=0;k<40;k++){const an=k/40*6.28,s=f.r/SC*2.2;PSA.add(_v.x,_v.y,_v.z,Math.cos(an)*s,.3,Math.sin(an)*s,.45,.8,f.c,2)}}}
 for(const s of G.strikes){V3(s.x,s.y,0,_v);if(s.l>0){const a=clamp(1-s.l/.8,0,1);_w.copy(_v);_w.y+=90;line(_w,_v,.2+a*1.6,'#ffb070',3,.5+a*.5);if(Math.random()<.6)PSA.add(_v.x+R(-11,11),_v.y+.5,_v.z+R(-11,11),0,2,0,.3,.6,'#ff8040',2)}}
 for(const f of flashes)if(f.s.visible){f.l-=dt;if(f.l<=0){f.s.visible=false;continue}const a=f.l/f.m;f.s.scale.setScalar(f.z*(1.6-a*.6));f.s.material.opacity=a}
 for(const p of PL){p.t-=dt;p.l.intensity=p.t>0?p.i*p.t/p.m:0}
 for(let i=li;i<lines.length;i++)lines[i].visible=false}
function syncLevel(t,dt){lodB();
 terrMat.emissiveIntensity=1.3+Math.sin(t*2)*.3;
 L.hz.forEach((h,i)=>{L.hzL[i].intensity=(hdOn()?.16:1)*(h.k==='lava'?220:160)*(1+Math.sin(t*3+i)*.2);if(Math.random()<.2){V3(h.x+R(-h.r,h.r)*.6,h.y+R(-h.r,h.r)*.6,.4,_v);PSA.add(_v.x,_v.y,_v.z,0,R(1,3),0,.9,R(.3,.6),h.k==='lava'?'#ffa040':'#b0ff60',2)}});
 const c=L.cen;if(c.st==='hive'){const hv=c.parts.hive,s=1+Math.sin(t*2.2)*.04*(1+(1-c.hp/c.max)*2);const ne=c.parts.nest;if(ne&&!L.alien)hv.scale.set(1,1,1);else hv.scale.set(s,1/s,s);if(ne){const q=ne.userData.s;if(L.alien){q.rotation.y=Math.sin(t*.7)*.07;q.scale.y=1+Math.sin(t*1.1)*.05}else q.rotation.y=t*.25}hv.getObjectByName('heart').rotation.y=t;c.parts.light.intensity=(260+Math.sin(t*4)*80)*(ne?.38:1);if(Math.random()<.4){V3(c.x+R(-60,60),c.y+R(-60,60),R(2,10),_v);PSA.add(_v.x,_v.y,_v.z,0,R(1,4),0,1.2,R(.4,.9),L.alien?'#c060ff':'#ff4020',2)}}
 else c.parts.light.intensity=c.st==='on'?120:0;
 for(const o of L.ops)o.parts.beam.material.opacity=(hdOn()?.35:1)*(o.st==='site'?.2:.3)+Math.sin(t*2+o.id)*.07;
 if(G)for(const p of G.pl){const bs=L.bobj[p.i].getObjectByName('bshield');bs.visible=p.alive&&!L.bobj[p.i].userData.hd;if(!p.alive&&L.bobj[p.i].userData.hd)for(const n of['hdsh','hdbase']){const q=L.bobj[p.i].getObjectByName(n);if(q)q.visible=false}bs.material.opacity=.04+.14*p.hp/p.max}
 if(hdOn()){if(albDirty&&t-(syncLevel.lt||0)>.3){albTex.needsUpdate=true;albDirty=0;syncLevel.lt=t}return}
 weatherT+=dt;const wc={dust:'#c09070',spores:'#a0ff60',embers:'#ff7020',ash:'#b0a8a0',snow:'#e0f4ff'}[L.w];const n=mobile?2:4;
 for(let k=0;k<n;k++){const vy=L.w==='snow'?-3:L.w==='embers'?2.5:-.4;PSA.add(cam.tx+R(-85,85)*cam.z,R(2,22),cam.tz+R(-50,50)*cam.z,R(-1,1)+(L.w==='snow'?-1.5:1),vy,R(-1,1),5,R(.15,.35),wc,L.w==='embers'?1.6:.6)}
 if(albDirty&&t-(syncLevel.lt||0)>.3){albTex.needsUpdate=true;albDirty=0;syncLevel.lt=t}}
/* overlay */
function toScr(x,y,h){V3(x,y,h,_q).project(camera);return[(_q.x+1)/2*innerWidth,(1-_q.y)/2*innerHeight,_q.z]}
function glyph(g,x,y,r){ox.beginPath();
 if(g==='o'){ox.arc(x,y,r*.55,0,7);ox.moveTo(x+r*.2,y);ox.arc(x,y,r*.2,0,7)}
 else if(g==='t'){ox.moveTo(x+r*.6,y);ox.lineTo(x-r*.45,y-r*.5);ox.lineTo(x-r*.45,y+r*.5);ox.closePath()}
 else if(g==='s'){ox.rect(x-r*.45,y-r*.45,r*.9,r*.9)}
 else if(g==='h'){for(let k=0;k<6;k++){const a=k/6*6.28;ox[k?'lineTo':'moveTo'](x+Math.cos(a)*r*.58,y+Math.sin(a)*r*.58)}ox.closePath()}
 else if(g==='w'){ox.moveTo(x-r*.7,y-r*.25);ox.lineTo(x,y+r*.4);ox.lineTo(x+r*.7,y-r*.25);ox.lineTo(x,y+r*.05);ox.closePath()}
 else{for(let k=0;k<10;k++){const a=k/10*6.28-1.57,rr=k%2?r*.28:r*.64;ox[k?'lineTo':'moveTo'](x+Math.cos(a)*rr,y+Math.sin(a)*rr)}ox.closePath()}
 ox.fill('evenodd')}
// threat badges: hostile groups that are heading for my territory but are not visible yet
function drawBadges(){G.badges=[];if(G.spec||cam.z>2.2)return;const W2=innerWidth,H2=innerHeight,me=G.pl[G.me];if(!me.alive)return;const grp={};
 for(const u of G.un){if(!u.alive||u.vis||u.hero||u.mode!=='path'||!hostile(u.own,G.me))continue;const d=hyp(u.x-me.base[0],u.y-me.base[1]);if(d>1500)continue;
  const kk=u.own+'_'+u.e,g=grp[kk]||(grp[kk]={x:0,y:0,n:0,c:{},own:u.own});g.x+=u.x;g.y+=u.y;g.n++;const ck=u.code||'f'+u.own;g.c[ck]=(g.c[ck]||0)+1;g.t=g.t||{};g.t[ck]=u.t}
 const mini=rectOf('mini'),cx=W2/2,cy=H2/2;
 for(const g of Object.values(grp)){let[x,y,z]=toScr(g.x/g.n,g.y/g.n,4);const l=44,r=W2-44,tp=110,bt=H2-130;if(z>1){x=cx-(x-cx)*10;y=cy-(y-cy)*10}
  let edge=false;if(x<l||x>r||y<tp||y>bt){edge=true;const dx=x-cx,dy=y-cy;let s=1e9;if(dx<0)s=Math.min(s,(l-cx)/dx);if(dx>0)s=Math.min(s,(r-cx)/dx);if(dy<0)s=Math.min(s,(tp-cy)/dy);if(dy>0)s=Math.min(s,(bt-cy)/dy);x=cx+dx*s;y=cy+dy*s}
  const ks=Object.entries(g.c).sort((a,b)=>b[1]-a[1]).slice(0,2),n=ks.length,gap=44;let x0=clamp(x-(n-1)*gap/2,30,W2-30-(n-1)*gap);if(mini.width&&x0<mini.right+26&&x0+(n-1)*gap>mini.left-26&&y<mini.bottom+30)x0=mini.right+30;
  if(edge){const a=Math.atan2(y-cy,x-cx),ex2=x+Math.cos(a)*30,ey2=y+Math.sin(a)*30;ox.fillStyle=g.own<0?NPCC:OWNC[g.own];ox.beginPath();ox.moveTo(ex2+Math.cos(a)*11,ey2+Math.sin(a)*11);ox.lineTo(ex2+Math.cos(a+2.4)*10,ey2+Math.sin(a+2.4)*10);ox.lineTo(ex2+Math.cos(a-2.4)*10,ey2+Math.sin(a-2.4)*10);ox.fill()}
  ks.forEach(([ck,m],j)=>{const T=g.t[ck],bx=x0+j*gap,cl=T.wk?DT[T.wk].c:'#888';ox.fillStyle='rgba(12,10,14,.9)';ox.beginPath();ox.arc(bx,y,18,0,7);ox.fill();ox.lineWidth=3.5;ox.strokeStyle=cl;ox.stroke();ox.lineWidth=2;ox.strokeStyle=g.own<0?NPCC:OWNC[g.own];ox.beginPath();ox.arc(bx,y,22,0,7);ox.stroke();ox.fillStyle='#fff';glyph(T.g||'o',bx,y,16);
   ox.font='700 13px Chakra Petch,sans-serif';ox.textAlign='center';const s=String(m),w=ox.measureText(s).width+10;ox.fillStyle=cl;ox.fillRect(bx-w/2,y+14,w,16);ox.fillStyle='#000';ox.fillText(s,bx,y+27);
   const who=g.own<0?L.nat:G.pl[g.own].name+' ('+FA[G.pl[g.own].fac].n+')';G.badges.push({x:bx,y,r:22,info:`${m}× ${T.n} von ${who} – schwach gegen ${T.wk?DT[T.wk].n:'–'}${T.rs?', widersteht '+DT[T.rs].n:''}.`})})}}
function drawOv(){const d=ODP;ox.setTransform(d,0,0,d,0,0);ox.clearRect(0,0,innerWidth,innerHeight);if(!G)return;
 const bar=(x,y,w,f,c)=>{ox.fillStyle='rgba(0,0,0,.65)';ox.fillRect(x-w/2-1,y-1,w+2,5);ox.fillStyle=c;ox.fillRect(x-w/2,y,w*clamp(f,0,1),3)};
 const k=clamp(innerHeight/700,.6,1.3)/Math.max(.6,cam.z),on=(x,y,z)=>z<1&&x>-60&&x<innerWidth+60&&y>-60&&y<innerHeight+60,far=cam.z>2.2;
 if(!far)for(const p of G.pl){const v=p.veh,h=p.hero;if(!v||!v.on||!h.alive||!h.vis)continue;const V=VD(p),[x,y,z]=toScr(h.x,h.y,13);if(!on(x,y,z))continue;bar(x,y,44*k,v.hp/V.hull,'#ffcf4a');if(V.sh)bar(x,y-5,44*k,v.sh/V.sh,'#9ae8ff')}
 if(!far)for(const u of G.un){if(!u.alive||!u.vis)continue;if(u.hp>=u.max&&!u.hero)continue;const[x,y,z]=toScr(u.x,u.y,u.hero?8:(flies(u)?9:u.t.r*.18+2.6));if(!on(x,y,z))continue;bar(x,y,(u.hero?44:20)*k,u.hp/u.max,u.own<0?NPCC:OWNC[u.own])}
 const mo=MARKOPT(),zo=cam.z>1.45;if(mo!=='aus'||far)for(const u of G.un){if(!u.alive||!u.vis||u.hero)continue;const foe=hostile(u.own,G.me);if(!zo&&!foe&&mo!=='klar')continue;const[x,y,z]=toScr(u.x,u.y,flies(u)?9:u.t.r*.18+2.6);if(!on(x,y,z))continue;const c=u.own<0?NPCC:OWNC[u.own];
  if(zo||mo==='klar')markDot(x,y-6,c,foe,u.t.jug?5.5:3.4);if(foe&&!zo&&u.t.wk){const w=u.hp<u.max?10*k+5:0;ox.fillStyle='rgba(0,0,0,.6)';ox.beginPath();ox.arc(x-w,y+1.5,3.6,0,7);ox.fill();ox.fillStyle=DT[u.t.wk].c;ox.beginPath();ox.arc(x-w,y+1.5,2.4,0,7);ox.fill()}}
 ox.textAlign='center';
 for(const u of G.un)if(u.hero&&u.alive&&u.vis){const[x,y,z]=toScr(u.x,u.y,far?2:11);if(!on(x,y,z))continue;ox.font='700 12px Chakra Petch,sans-serif';ox.fillStyle=OWNC[u.own];ox.fillText((u.own===G.me?'▼ ':'')+FA[G.pl[u.own].fac].hero,x,y-(far?8:4))}
 for(const o of L.ops){const[x,y,z]=toScr(o.x,o.y,o.c?16:9);if(!on(x,y,z))continue;
  if(o.st==='on'||o.st==='hive'){if(o.hp<o.max||o.st==='hive')bar(x,y,(o.c?110:54)*k,o.hp/o.max,o.st==='hive'?NPCC:OWNC[o.own]);if(o.st==='hive'&&!far){ox.font='700 13px Chakra Petch,sans-serif';ox.fillStyle='#e0c0ff';ox.fillText('Hauptlager: '+L.nat,x,y-8)}}
  else if(!far||o.c){ox.font=`700 ${Math.round(13*Math.min(1.15,k))}px Chakra Petch,sans-serif`;const c=o.c?CPR:o.st==='site'?OPC:OPR,s=o.st==='site'?`${OPB[o.bo]?OPB[o.bo].i:'⬢'} ${o.name} · ${c}`:`✖ ${o.name} zerstört · ${c}`,w=ox.measureText(s).width+14;ox.fillStyle='rgba(0,0,0,.72)';ox.fillRect(x-w/2,y-17,w,22);ox.fillStyle=o.st==='site'?'#ffc15a':'#ff6a5a';ox.fillText(s,x,y-1)}}
 for(const p of G.pl){if(!p.alive)continue;const[x,y,z]=toScr(p.base[0],p.base[1],14);if(!on(x,y,z))continue;bar(x,y,90*k,p.hp/p.max,OWNC[p.i]);ox.font='700 13px Chakra Petch,sans-serif';ox.fillStyle=OWNC[p.i];ox.fillText((p.i===G.me?'Du':p.name)+' · '+FA[p.fac].n,x,y-6)}
 if(!far)for(const tw of G.tw){if(!tw.vis)continue;const[x,y,z]=toScr(tw.x,tw.y,10);if(!on(x,y,z))continue;if(tw.hp<tw.max)bar(x,y+8,30*k,tw.hp/tw.max,OWNC[tw.own]);if(!tw.on){ox.fillStyle='rgba(150,10,10,.9)';ox.beginPath();ox.arc(x,y,11,0,7);ox.fill();ox.fillStyle='#fff';ox.font='700 13px sans-serif';ox.fillText('⚡',x,y+5)}}
 // focus marker + junction split markers of my network
 const me=G.pl[G.me];if(me.focus&&sAlive(me.focus)){const[x,y,z]=toScr(me.focus.x,me.focus.y,12);if(on(x,y,z)){ox.strokeStyle='#ff3a2a';ox.lineWidth=3;const r=16+Math.sin(G.t*6)*3;ox.beginPath();ox.arc(x,y,r,0,7);ox.moveTo(x-r-6,y);ox.lineTo(x+r+6,y);ox.moveTo(x,y-r-6);ox.lineTo(x,y+r+6);ox.stroke();ox.fillStyle='#ff6a5a';ox.font='700 12px Chakra Petch,sans-serif';ox.fillText('ANGRIFFSZIEL',x,y-r-10)}}
 for(const n in me.split){const[nx,ny]=NODES[n];const[x,y,z]=toScr(nx,ny,3);if(!on(x,y,z))continue;ox.fillStyle='rgba(0,0,0,.6)';ox.beginPath();ox.arc(x,y,9,0,7);ox.fill();ox.fillStyle=OWNC[G.me];ox.font='700 12px sans-serif';ox.fillText('⑂',x,y+4)}
 ox.font=`700 ${Math.round(15*Math.min(1.2,k))}px Chakra Petch,sans-serif`;
 for(const t of G.tx){const[x,y]=toScr(t.x,t.y,t.h);ox.globalAlpha=clamp(t.l*2,0,1);ox.fillStyle='#000';ox.fillText(t.s,x+1,y+1);ox.fillStyle=t.c;ox.fillText(t.s,x,y)}ox.globalAlpha=1;
 drawBadges();drawSticks();
 if(G.orbMode){ox.fillStyle='rgba(255,90,40,.08)';ox.fillRect(0,0,innerWidth,innerHeight)}}
function drawMini(){const c=$('mini'),w=c.clientWidth,h=c.clientHeight;if(!w)return;const d=devicePixelRatio;if(c.width!==Math.round(w*d)){c.width=Math.round(w*d);c.height=Math.round(h*d)}const x=c.getContext('2d');x.setTransform(d,0,0,d,0,0);
 x.globalCompositeOperation='source-over';x.drawImage(miniBg,0,0,w,h);x.globalCompositeOperation='multiply';x.drawImage(warC,0,0,w,h);x.globalCompositeOperation='source-over';const k=w/W;
 x.lineWidth=1;x.setLineDash([3,3]);x.strokeStyle='rgba(90,224,255,.5)';const me=G.pl[G.me];if(me.alive){x.beginPath();x.arc(me.base[0]*k,me.base[1]*k,SRB*k,0,7);x.stroke()}for(const o of L.ops)if(o.st==='on'&&o.own===G.me){x.beginPath();x.arc(o.x*k,o.y*k,(o.c?SRC:SRO)*k,0,7);x.stroke()}x.setLineDash([]);
 for(const o of L.ops){x.fillStyle=o.st==='on'?OWNC[o.own]:o.st==='ruin'?'#ff4a3a':o.st==='hive'?NPCC:'#ffa040';const s=o.c?11:6;x.fillRect(o.x*k-s/2,o.y*k-s/2,s,s)}
 for(const tw of G.tw)if(tw.vis){x.fillStyle=OWNC[tw.own];x.fillRect(tw.x*k-2,tw.y*k-2,4,4)}
 for(const u of G.un)if(u.alive&&u.vis&&!u.hero){x.fillStyle=u.own<0?NPCC:OWNC[u.own];x.fillRect(u.x*k-1.2,u.y*k-1.2,2.4,2.4)}
 for(const p of G.pl){x.fillStyle=p.alive?OWNC[p.i]:'#444';x.beginPath();x.arc(p.base[0]*k,p.base[1]*k,5,0,7);x.fill();if(!p.alive){x.strokeStyle='#f44';x.beginPath();x.moveTo(p.base[0]*k-5,p.base[1]*k-5);x.lineTo(p.base[0]*k+5,p.base[1]*k+5);x.stroke()}}
 for(const u of G.un)if(u.hero&&u.alive&&(u.vis||u.own===G.me)){x.fillStyle=u.own===G.me?'#fff':OWNC[u.own];x.strokeStyle='#000';x.beginPath();x.arc(u.x*k,u.y*k,u.own===G.me?4:3,0,7);x.fill();x.stroke()}
 const cs=[[0,0],[innerWidth,0],[innerWidth,innerHeight],[0,innerHeight]].map(([sx,sy])=>{ray.setFromCamera({x:sx/innerWidth*2-1,y:-(sy/innerHeight)*2+1},camera);const o=ray.ray.origin,dd=ray.ray.direction;if(dd.y>=-.01)return null;const t=(4-o.y)/dd.y;return[(o.x+dd.x*t)*SC+W/2,(o.z+dd.z*t)*SC+H/2]});
 if(cs.every(Boolean)){x.strokeStyle='rgba(255,255,255,.75)';x.beginPath();cs.forEach((p,i)=>x[i?'lineTo':'moveTo'](p[0]*k,p[1]*k));x.closePath();x.stroke()}}

const SHC={st:'#3aa8ff',kt:'#7dff3a',sk:'#ff8a2a',ar:'#a860ff',lu:'#ffd84a'};
function syncVeh(t){for(const p of G.pl){const v=p.veh,h=p.hero;if(!v||!h)continue;const vis=visible(h.x,h.y),want=v.on&&v.lvl&&h.alive,key=want?p.fac+v.lvl:'';
 if(p.vk!==key){if(p.vo){entG.remove(p.vo);p.vo=null}if(key){p.vo=vehModelF(p.fac,v.lvl,OWNC[p.i]);entG.add(p.vo)}p.vk=key}
 if(!p.vo)continue;p.vo.visible=vis;p.vo.userData.h=h}}
function placeVeh(t,dt){for(const p of G.pl){const o=p.vo,h=p.hero;if(!o||!o.visible)continue;if(o.userData.hdv){HDX.syncVeh(o,h,p.veh,G,dt,t);if(o.userData.beast&&o.userData.seat){if(h.obj.userData.hda)h.obj.userData.mount=o.userData.yaw;else rideUnit(h.obj,o.userData.yaw,h.a,dt)}if(o.userData.seat&&!o.userData.tur&&h.obj.userData.hda&&h.gh>0)brlStep(h,HDX.heroPv(h),dt,1);if(o.userData.tur&&p.veh.gh>0)brlStep(p.veh,o.userData.tur,dt,1.3);continue}V3(h.x,h.y,0,o.position);o.position.y+=(o.userData.rtsv?0:(p.fac==='lu'?2:p.fac==='st'?1:0))+Math.sin(t*3)*.2;{const u=o.userData,dx=h.x-(u.px??h.x),dy=h.y-(u.py??h.y),d=hyp(dx,dy);if(u.ma==null)u.ma=h.a;if(d>.4&&d<60){const want=Math.atan2(dy,dx),da=((want-u.ma+Math.PI*3)%TAU)-Math.PI;u.ma+=da*.25}if(d>.4||u.px==null){u.px=h.x;u.py=h.y}const tu=o.getObjectByName('tur');if(tu&&tu.children.length&&(VD(p)||{}).w){const bd=vehBody(o,u.ma,h.a);o.rotation.y=-bd;tu.rotation.y=-(h.a-bd)}else o.rotation.y=-u.ma}if(o.userData.rtsv)animVeh(o,t,h.moving);if(p.veh.gh>0&&(VD(p)||{}).w)brlStep(p.veh,o.getObjectByName('tur'),dt,1.3);
 const st=o.userData.seat;if(st&&h.obj.visible){h.obj.position.y=o.position.y+st;rideUnit(h.obj,o.userData.ma,h.a,dt)}else h.obj.visible=false;
 o.traverse(c=>{if(c.name&&c.name[0]==='v'&&c.name[1]==='l'){const i=+c.name.slice(2);c.rotation.z=h.moving?Math.sin(t*12+i*1.7)*.35:0}else if(c.name==='spin')c.rotation.y=t*2})}}
