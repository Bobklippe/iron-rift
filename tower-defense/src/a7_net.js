/* ========== ARENA: online multiplayer ==========
 Der Gastgeber rechnet das ganze Gefecht. Mitspieler schicken nur Eingaben (Twin-Stick) und Befehle
 über ihre Presence und bekommen ~12× pro Sekunde den Spielstand kompakt zurück (Presence, max. 4 KiB). */
let NETFX=false;
const NET={lobby:null,avail:null,room:null,role:null,code:'',slots:null,peerSlot:{},lastSeen:{},myCmds:[],seq:0,ack:0,started:false,hostPeer:null,myPeer:null,games:[],
 rel:[],cos:[],evSeq:0,lastEv:0,sendT:0,page:0,pages:1,lastTick:0,tick:0,um:new Map(),tm:new Map(),inT:0,inLast:'',hostMap:0,hostMode:'ffa'};
const EK=Object.keys(ET),TK=['gat','roc','las','cry','bar','dri','art','wal','gen','rep','cmp','rec'];
const myNick=()=>String(save.nick||'').slice(0,16)||'Spieler';
function escH(t){return String(t).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function netEv(e,rel){if(!NETFX)return;if(rel){NET.rel.push([++NET.evSeq,performance.now(),e]);if(NET.rel.length>120)NET.rel.splice(0,NET.rel.length-120)}else{NET.cos.push(e);if(NET.cos.length>200)NET.cos.splice(0,NET.cos.length-200)}}
// ---------- local test room (?mockroom: two tabs of the same browser) ----------
function mockRoom(){const ch=new BroadcastChannel('ia-mock');const me=Math.random().toString(36).slice(2,10);const rooms={};
 function mk(name){const peers=new Map();let pres={};const lst=new Set();const pe=(id,pr)=>({peer:id,by:null,isMe:id===me,sameTab:id===me,kind:'viewer',guest:false,presence:pr,updatedAt:Date.now()});
  const fire=()=>{const arr=[...peers.entries()].map(([id,pr])=>pe(id,pr));for(const f of lst)f({peers:arr,joined:[],left:[],updated:arr})};
  ch.addEventListener('message',e=>{const d=e.data;if(d.room!==name)return;if(d.t==='p'){peers.set(d.id,d.pres);fire()}else if(d.t==='bye'){peers.delete(d.id);fire()}else if(d.t==='hello')ch.postMessage({room:name,t:'p',id:me,pres})});
  peers.set(me,pres);const api={name,presence(patch){const old=pres;pres={...pres};for(const k in patch){if(patch[k]===null)delete pres[k];else pres[k]=patch[k]}if(new TextEncoder().encode(JSON.stringify(pres)).length>4096){window.__presBig=(window.__presBig||0)+1;pres=old;return Promise.reject({code:'invalid_argument',message:'presence > 4 KiB'})}peers.set(me,pres);ch.postMessage({room:name,t:'p',id:me,pres});fire();return Promise.resolve()},
   peers(){return[...peers.entries()].map(([id,pr])=>pe(id,pr))},onPeers(f){lst.add(f);setTimeout(fire,0);return()=>lst.delete(f)},connected(){return true},onConnection(f){setTimeout(()=>f(true),0);return()=>{}},
   leave(){ch.postMessage({room:name,t:'bye',id:me});lst.clear();delete rooms[name];return Promise.resolve()},join(n){return Promise.resolve(rooms[n]||(rooms[n]=mk(n)))}};
  ch.postMessage({room:name,t:'hello',id:me});addEventListener('pagehide',()=>ch.postMessage({room:name,t:'bye',id:me}));return api}
 return mk('lobby')}
async function netInit(){try{if(/mockroom/.test(location.search))NET.lobby=mockRoom();else if(window.claude&&typeof window.claude.use==='function')NET.lobby=await window.claude.use('room')}catch(_){NET.lobby=null}
 NET.avail=!!NET.lobby;if(NET.lobby){NET.lobby.onPeers(()=>{NET.games=NET.lobby.peers().filter(q=>q.presence&&q.presence.g&&!q.isMe&&typeof q.presence.g.c==='string').map(q=>({...q.presence.g,peer:q.peer}));netMenuUI();if(!G&&!NET.role&&$('lobby').classList.contains('show'))renderNet()},()=>{NET.avail=false;renderNet()})}
 netMenuUI();renderNet()}
// ---------- lobby ----------
function slotView(){return NET.slots.map((q,i)=>({k:q.k,n:q.n||'',f:q.f||LB.slots[i].fac,peer:q.peer||''}))}
async function netHost(){if(!NET.lobby)return;const code=Math.random().toString(36).slice(2,6);NET.code=code;NET.role='lobbyhost';
 try{NET.room=await NET.lobby.join('ia-'+code)}catch(e){NET.role=null;toast('Konnte kein Online-Spiel eröffnen.');renderNet();return}
 NET.slots=[{k:'h',peer:'me',n:myNick()},{k:'o'},{k:'ai'},{k:'ai'}];NET.room.onPeers(netHostPeers);netPushLobby();renderLobby()}
async function netJoin(code){if(!NET.lobby)return;NET.code=String(code).slice(0,8);NET.role='lobbyclient';try{NET.room=await NET.lobby.join('ia-'+NET.code)}catch(e){NET.role=null;toast('Beitritt fehlgeschlagen.');renderNet();return}
 NET.room.presence({j:{n:myNick(),f:LB.slots[0].fac}}).catch(()=>{});NET.room.onPeers(netClientPeers);lobby()}
async function netLeave(){try{if(NET.room)await NET.room.leave()}catch(_){}try{NET.lobby&&NET.lobby.presence({g:null})}catch(_){}
 Object.assign(NET,{role:null,room:null,code:'',slots:null,peerSlot:{},lastSeen:{},myCmds:[],seq:0,ack:0,started:false,hostPeer:null,rel:[],cos:[],lastEv:0,lastTick:0,um:new Map(),tm:new Map()});NETFX=false;renderNet()}
function netPushLobby(){if(!NET.room||!NET.slots)return;const st=NET.started?NET.startCfg:0;
 NET.room.presence({h:{m:LB.map,g:LB.mode,s:slotView(),st}}).catch(()=>{});
 const hum=NET.slots.filter(q=>q.k==='h').length,max=NET.slots.filter(q=>q.k!=='ai').length;
 NET.lobby.presence({g:NET.started?null:{c:NET.code,n:myNick(),m:AMAPS[LB.map].n,cnt:hum,max}}).catch(()=>{})}
function netHostPeers(){if(!NET.room||!NET.slots)return;const ps=NET.room.peers(),here=new Set(ps.map(q=>q.peer));let ch=false;
 for(const q of ps){if(q.isMe&&q.sameTab){NET.myPeer=q.peer;continue}const pr=q.presence||{},j=pr.j;if(!j||typeof j!=='object')continue;let i=NET.slots.findIndex(x=>x.peer===q.peer);
  if(i<0&&!NET.started){i=NET.slots.findIndex(x=>x.k==='o');if(i>=0){Object.assign(NET.slots[i],{k:'h',peer:q.peer});ch=true}}
  if(i<0)continue;const sl=NET.slots[i];
  if(!NET.started){const n=String(j.n||'Spieler').slice(0,16),f=FA[j.f]?j.f:LB.slots[i].fac;if(sl.n!==n||LB.slots[i].fac!==f){sl.n=n;LB.slots[i].fac=f;ch=true}}
  else if(G&&G.net){const pi=NET.peerSlot[q.peer];if(pi==null)continue;const p=G.pl[pi];if(!p||p.ai)continue;
   const a=pr.i;if(Array.isArray(a)&&a.length>=6){const n=(v,l)=>typeof v==='number'&&isFinite(v)?clamp(v,-l,l):0;p.ctl.mx=n(a[0],1);p.ctl.my=n(a[1],1);p.ctl.ax=n(a[2],1e4);p.ctl.ay=n(a[3],1e4);p.ctl.fire=!!a[4];p.ctl.aim=!!a[5]}
   if(Array.isArray(pr.c))for(const c of pr.c){if(!c||typeof c!=='object'||!(c.q>(NET.lastSeen[q.peer]||0)))continue;NET.lastSeen[q.peer]=c.q;try{doAct(pi,String(c.n),Array.isArray(c.a)?c.a:[])}catch(_){}}}}
 for(const sl of NET.slots)if(sl.k==='h'&&sl.peer!=='me'&&!here.has(sl.peer)){
  if(NET.started){const pi=NET.peerSlot[sl.peer];if(G&&pi!=null&&G.pl[pi]&&!G.pl[pi].ai){G.pl[pi].ai=true;toast(`${sl.n} hat das Spiel verlassen – die KI übernimmt.`,4000);NETFX=G.pl.some(p=>p.rc&&!p.ai)}}
  else{Object.assign(sl,{k:'o',peer:'',n:''});ch=true}}
 if(ch){netPushLobby();renderLobby()}}
function netClientPeers(){if(!NET.room)return;const ps=NET.room.peers();const host=ps.find(q=>q.presence&&q.presence.h&&!q.isMe);const me=ps.find(q=>q.isMe&&q.sameTab);if(me)NET.myPeer=me.peer;
 if(!host){if(NET.hostPeer){if(G&&G.net&&!G.over){G.over=true;toast('Verbindung zum Gastgeber verloren.',5000);setTimeout(()=>endScreen(false,true),900)}else if(!G){toast('Der Gastgeber hat das Spiel geschlossen.');netLeave();renderLobby()}}return}
 NET.hostPeer=host.peer;const h=host.presence.h;
 if(!NET.started){if(Array.isArray(h.s))NET.slots=h.s.slice(0,4).map(q=>({k:q&&q.k==='h'?'h':q&&q.k==='o'?'o':'ai',n:String(q&&q.n||'').slice(0,16),f:FA[q&&q.f]?q.f:'st',peer:String(q&&q.peer||'')}));
  if(AMAPS[h.m])NET.hostMap=h.m;if(['ffa','team','coop'].includes(h.g))NET.hostMode=h.g;
  if(h.st&&typeof h.st==='object'&&Array.isArray(h.st.slots)){const mi=h.st.peers?h.st.peers.indexOf(NET.myPeer):-1;if(mi<0){toast('Das Spiel wurde ohne dich gestartet.');netLeave();renderLobby();return}
   NET.started=true;NET.role='client';const cfg={map:AMAPS[h.st.map]?h.st.map:0,mode:['ffa','team','coop'].includes(h.st.mode)?h.st.mode:'ffa',slots:h.st.slots.slice(0,4).map(q=>({fac:FA[q.fac]?q.fac:'st',hum:!!q.hum,n:String(q.n||'').slice(0,16)})),me:mi,net:1};
   newArena(cfg);G.client=1;return}
  renderLobby();return}
 if(G&&G.client){const pr=host.presence;if(typeof pr.s==='string')netApply(pr);
  if(pr.a&&NET.myPeer){const ak=+pr.a[NET.myPeer]||0;if(ak>NET.ack){NET.ack=ak;NET.myCmds=NET.myCmds.filter(c=>c.q>ak);NET.room.presence({c:NET.myCmds.slice(-20)}).catch(()=>{})}}}}
function netStart(){if(NET.role!=='lobbyhost')return;if(NET.slots.some(q=>q.k==='o')){toast('Es fehlen noch Mitspieler – oder stell die offenen Plätze auf KI.');return}
 const slots=NET.slots.map((q,i)=>({fac:LB.slots[i].fac,hum:q.k==='h',n:q.k==='h'?(q.peer==='me'?myNick():q.n):FA[LB.slots[i].fac].n})),peers=NET.slots.map(q=>q.peer==='me'?(NET.myPeer||'host'):q.peer||'');
 NET.peerSlot={};peers.forEach((p,i)=>{if(p&&i)NET.peerSlot[p]=i});NET.startCfg={map:LB.map,mode:LB.mode,slots,peers};NET.started=true;NET.role='host';netPushLobby();
 save.ar=LB;persist();newArena({map:LB.map,mode:LB.mode,slots,me:0,net:slots.some((s,i)=>i&&s.hum)?1:0});NETFX=G.pl.some(p=>p.rc);NET.sendT=0}
function netClientSend(c){c.q=++NET.seq;NET.myCmds.push(c);if(NET.room)NET.room.presence({c:NET.myCmds.slice(-20)}).catch(()=>{})}
function netInput(now){if(!NET.room||now-NET.inT<50)return;const c=G.ctl,r=v=>Math.round(v*100)/100,a=[r(c.mx),r(c.my),r(c.ax),r(c.ay),c.fire?1:0,c.aim?1:0],s=a.join();if(s===NET.inLast&&now-NET.inT<400)return;NET.inT=now;NET.inLast=s;NET.room.presence({i:a}).catch(()=>{})}
// ---------- commands (host applies them for the sending player) ----------
function act(n,a=[]){if(!G||G.over)return false;if(G.client){netClientSend({n,a});return true}return doAct(G.me,n,a)}
function doAct(pi,n,a){const p=G.pl[pi];if(!p||(!p.alive&&n!=='rs'))return false;const num=v=>typeof v==='number'&&isFinite(v),h=p.hero;
 switch(n){
  case'mv':if(!num(a[0])||!num(a[1])||!h.alive)return false;h.hx=clamp(a[0],30,W-30);h.hy=clamp(a[1],30,H-30);h.order=1;h.tg=null;return true;
  case'dr':return!!(num(a[0])&&L.veins[a[0]]&&buildDrill(pi,a[0]));
  case'bd':return!!(BKS.includes(a[2])&&num(a[0])&&num(a[1])&&build(pi,a[0],a[1],a[2]));
  case'up':{const tw=G.tw.find(t=>t.id===a[0]&&t.own===pi);return!!tw&&upTower(tw,a[1]==null?undefined:(a[1]?1:0))}
  case'sl':{const tw=G.tw.find(t=>t.id===a[0]&&t.own===pi);if(!tw)return false;sellTower(tw);return true}
  case'cl':{const o=L.ops[a[0]];if(!o||!(o.st==='site'||o.st==='ruin')||!h.alive)return false;const c=o.c?CPR:o.st==='site'?OPC:OPR;if(p.scrap<c)return false;
   if(hyp(h.x-o.x,h.y-o.y)<130)return claimOp(o,pi);p.pend=o;h.hx=o.x+(h.x-o.x)*.1;h.hy=o.y+(h.y-o.y)*.1;h.order=1;h.tg=null;return true}
  case'sp':{const k=a[0];if(!(k>=0&&k<NODES.length))return false;if(a[1]==null||typeof a[1]!=='object'){delete p.split[k];return true}const o={};for(const e of outE(k)){const v=a[1][e];if(num(v))o[e]=clamp(v,0,100)}p.split[k]=o;return true}
  case'sx':{p.split={};const s=a[0]&&typeof a[0]==='object'?a[0]:{};for(const k in s){const nn=+k;if(!(nn>=0&&nn<NODES.length)||!s[k]||typeof s[k]!=='object')continue;const o={};for(const e of outE(nn)){const v=s[k][e];if(num(v))o[e]=clamp(v,0,100)}p.split[nn]=o}return true}
  case'fo':{if(a[0]==null){p.focus=null;return true}const s=structs().find(s=>s.k===a[0]&&(s.k==='tw'?s.ref.id===a[1]:s.k==='op'?L.ops.indexOf(s.ref)===a[1]:s.ref.i===a[1]));if(s&&hostile(pi,s.own)){p.focus=s;return true}return false}
  case'bl':return baseUp(p);
  case'ol':{const o=L.ops[a[0]|0];return!!o&&opUp(p,o)}
  case'rh':return research(p,String(a[0]));
  case'or':return num(a[0])&&num(a[1])&&orbital(p,a[0],a[1]);
  case'ab':return ability(p);
  case'hw':return setHW(p,String(a[0]));
  case'tp':return num(a[0])&&num(a[1])&&teleport(p,a[0],a[1]);
  case'ln':return['a','s','m','f'].includes(a[0])&&learn(p,a[0],a[1]===0||a[1]===1?a[1]:undefined);
  case'tl':return troopUp(p);
  case'vb':return vehBuy(p);
  case'vg':return num(a[0])&&vehPick(p,a[0]|0);
  case'vt':return vehToggle(p);
  case'rs':{const q=spawnPts(pi)[a[0]|0];if(!q||h.alive||h.rt>0||!p.alive)return false;respawn(p,q);return true}}
 return false}
const focusKey=s=>s?[s.k,s.k==='tw'?s.ref.id:s.k==='op'?L.ops.indexOf(s.ref):s.ref.i]:[null];
// ---------- snapshot (host) ----------
function b64(u8,n){let s='';for(let i=0;i<n;i++)s+=String.fromCharCode(u8[i]);return btoa(s)}
function unb64(str){const s=atob(str),u=new Uint8Array(s.length);for(let i=0;i<s.length;i++)u[i]=s.charCodeAt(i);return u}
const encBuf=new ArrayBuffer(24576),encDV=new DataView(encBuf),encU8=new Uint8Array(encBuf);
const TAU=Math.PI*2,angB=a=>(((a%TAU)+TAU)%TAU)/TAU*256;
function encSnap(page,pages){const d=encDV;let o=0;const w8=v=>{d.setUint8(o,clamp(Math.round(v)||0,0,255));o+=1},w16=v=>{d.setUint16(o,clamp(Math.round(v)||0,0,65535));o+=2},w32=v=>{d.setUint32(o,v>>>0);o+=4};
 w32(++NET.tick);w16(G.t*20);w8((G.over?1:0)|(G.endP?2:0));w8(G.winP==null?255:G.winP);w8(page|(pages<<4));w8(G.pl.length);w8(L.ops.length);
 for(const p of G.pl){const h=p.hero,st=p.st;w16(p.scrap);w8(p.xen||0);w16(p.hp);w8((p.alive?1:0)|(h.alive?2:0)|(p.ai?4:0)|(h.ready?8:0));w8(p.tl);w8(h.lvl);w8(p.pts);w8(sk(p,'a')|(sk(p,'s')<<3));w8(sk(p,'m')|(sk(p,'f')<<3)|((p.fk&&p.fk.a?1:0)<<5)|((p.fk&&p.fk.s?1:0)<<6)|((p.fk&&p.fk.m?1:0)<<7));w16(h.xp);w8(h.alive?0:Math.min(255,Math.max(0,h.rt)));w8(Math.max(0,h.rw||0));
  w8(p.abCd*4);w8(p.orbCd);w8((p.tpCd||0)*4);w8(p.sqT*10);w16(st.kills);w8(st.tb);w8(st.td);w8(st.op);w8(st.bd);w8(st.deaths);w16(Math.min(65535,st.xp));w8((p.place||0)|(Math.max(0,(HWA[p.fac]||[]).indexOf(p.hw))<<3)|(p.sv?32:0));w8(p.rs.h|(p.rs.w<<3)|(p.rs.n<<6));w8(p.rs.e|((p.bl||0)<<2));{const v=p.veh,V=VD(p);w8(v.lvl|(v.on?8:0)|(v.own<<4));w8(V?clamp(v.hp/V.hull,0,1)*255:0);w8(V&&V.sh?clamp(v.sh/V.sh,0,1)*255:0);w8(Math.min(255,v.cd*4))}}
 for(const q of L.ops){w8((q.st==='site'?0:q.st==='on'?1:q.st==='ruin'?2:3)|((q.own+1)<<2)|(q.bs?32:0)|((q.lv||0)<<6));w8(q.max?q.hp/q.max*255:0);w8(angB(q.ang||0));w16(q.max);if(q.bs)w8(G.pl.findIndex(p=>p.base[0]===q.x&&p.base[1]===q.y))}
 for(const p of G.pl)w8(angB(p.ang||0));
 const T=G.tw.filter((t,i)=>i%pages===page);w8(T.length);
 for(const t of T){w16(t.id);w16(t.x*10);w16(t.y*10);w16(t.own|((TK.indexOf(t.type)&7)<<2)|(TK.indexOf(t.type)>>3<<11)|((t.mk||0)<<12)|((t.lvl-1)<<5)|((t.br==null?0:t.br+1)<<7)|(t.on?512:0)|(t.nf?1024:0));t.nf=0;w8(t.hp/t.max*255);w8(angB(t.ang));w8(t.heat*255);w16(t.bt&&t.bt.alive?t.bt.id:0)}
 const U=G.un.filter((u,i)=>u.alive&&i%pages===page);w16(U.length);
 for(const u of U){const kind=u.hero?0:u.own<0?10+EK.indexOf(u.code):u.t.jug?2:u.t.cls==='fl'?4:u.t.cls==='md'?5:u.mode==='guard'?3:u.t.el?6:1;w16(u.id);w8(kind);w8((u.own+1)|(u.moving?8:0)|(u.buffT>0?16:0)|(u.slow>0?32:0)|(u.mode==='hero'&&!u.hero?64:0));
  w16(u.x*10);w16(u.y*10);w8(u.hp/u.max*255);w8(angB(u.a));w8(u.e<0?255:u.e)}
 return b64(encU8,o)}
/* Mitspieler: Schuss aus dem Lauf des Schützen zeichnen, den man selbst sieht */
function cMz(kd,id,x1,y1,x2,y2,c){let m=null;const a=Math.atan2(y2-y1,x2-x1);if(kd===6){const tw=NET.tm.get(id);if(tw&&tw.vis)m=[tw];if(m){tw.pt=clamp(Math.atan2(gy(x2,y2)+1.5-tw.top-1.6,Math.max(3,hyp(x2-x1,y2-y1)/10)),-.26,.42);return towerMz(tw)}return null}
 if(kd===7){let o=null;for(const q of L.ops)if(q.st==='on'&&hyp(q.x-x1,q.y-y1)<3)o=q;for(const p of G.pl)if(p.alive&&hyp(p.x-x1,p.y-y1)<3)o=o||p;return o?(o.ang=a,fortMz(o,o.parts?o.own:o.i)):null}
 if(kd!==1&&kd!==2&&kd!==4)return null;const u=kd===4?G.un.find(q=>q.hero&&q.alive&&hyp(q.x-x1,q.y-y1)<45):NET.um.get(id);if(!u||!u.alive||!u.vis)return null;u.a=a;m=unitMz(u,a,u.moving);if(m)unitHot(u,m,c);return m}
function netHostSend(now){if(!NET.room||!NETFX||now-NET.sendT<80)return;NET.sendT=now;
 NET.rel=NET.rel.filter(e=>now-e[1]<1500);const rel=NET.rel.map(e=>[e[0],...e[2]]);
 let cos=NET.cos;NET.cos=[];if(cos.length>45){const ch=e=>e[0]==='t'||e[0]==='v'&&e[7]!==7,keep=cos.filter(e=>!ch(e)),tr=cos.filter(ch);cos=keep.concat(tr.filter((e,i)=>i%Math.ceil(tr.length/Math.max(1,45-keep.length))===0)).slice(-60)}
 const a={};for(const k in NET.lastSeen)a[k]=NET.lastSeen[k];const hl=JSON.stringify({h:{m:LB.map,g:LB.mode,s:slotView(),st:NET.startCfg}}).length;const LIM=4000-hl-JSON.stringify(a).length-60;
 let pages=NET.pages||1;NET.page=((NET.page||0)+1)%pages;let s=encSnap(NET.page,pages);
 while(s.length>LIM*.72&&pages<8){pages++;NET.page=0;NET.tick--;s=encSnap(0,pages)}if(pages>1&&s.length<LIM*.3)pages--;NET.pages=pages;
 let e=JSON.stringify(rel),c=JSON.stringify(cos);while(s.length+e.length+c.length>LIM&&cos.length){cos.splice(0,Math.ceil(cos.length/3)+1);c=JSON.stringify(cos)}
 while(s.length+e.length+c.length>LIM&&rel.length){rel.shift();e=JSON.stringify(rel)}
 NET.room.presence({s,e:rel,x:cos,a}).catch(()=>{})}
// ---------- snapshot (guest) ----------
function cUnit(id,kind,own){let u;
 if(kind===0){u=G.pl[own].hero;NET.um.delete(u.id);u.id=id;NET.um.set(id,u);return u}
 let t;if(kind>=10){const code=EK[kind-10]||EK[0],T0=ET[code];t={...T0,hp:T0.hp,dmg:T0.atk,b:T0.b,rate:.8,ty:null,m:T0.m||code}}
 else{const p=G.pl[own]||G.pl[0];t=kind===2?jugStats(p.fac,p.tl):kind===4||kind===5?cStats(p.fac,p.tl,kind===4?'fl':'md'):kind===6?eStats(p.fac,p.tl):uStats(p.fac,p.tl);if(kind===3)t.gd=1}
 u=mkUnit(own,t,0,0,kind===3?{mode:'guard'}:kind>=10?{code:EK[kind-10]||EK[0]}:{});u.id=id;NET.um.set(id,u);u.fresh=1;return u}
const mkSp=(c,m)=>{let s=0;for(let k=0;k<(m||0);k++)s+=Math.round(c*(1+.45*k));return s};
function cTower(id,x,y,pk){const own=pk&3,type=TK[((pk>>2)&7)|(((pk>>11)&1)<<3)]||'gat',p=G.pl[own];const tw={id,own,fac:p.fac,type,x,y,gry:gy(x,y),lvl:((pk>>5)&3)+1,br:((pk>>7)&3)?((pk>>7)&3)-1:null,mk:(pk>>12)&7,ang:-1.57,cd:0,mf:0,heat:0,spin:0,re:0,tg:null,on:!!(pk&512),hit:0};
 tw.ty=type==='art'?FA[p.fac].ty.roc:FA[p.fac].ty[type]||'E';tw.max=tStats(tw).max;tw.hp=tw.max;const c=AT[type].cost;tw.spent=c+(tw.lvl>=2?Math.round(c*.75):0)+(tw.lvl>=3?Math.round(c*1.1):0)+(tw.br!=null?Math.round(c*1.8):0)+mkSp(c,tw.mk);if(type==='dri'){const v=L.veins.find(v=>hyp(v.x-x,v.y-y)<8);if(v){tw.vein=v.id;v.dr=tw;tw.max=v.rich?520:420}}makeTower(tw);G.tw.push(tw);NET.tm.set(id,tw);return tw}
function cElim(p){p.alive=0;const b=L.bobj[p.i];b.getObjectByName('core').visible=false;b.getObjectByName('ruin').visible=true;for(let k=0;k<6;k++)setTimeout(()=>G&&boom(p.base[0]+R(-60,60),p.base[1]+R(-60,60),60,'#ffb040',3),k*150);G.shake=1.2;sfx('big');
 p.hero.alive=0;p.hero.obj.visible=false;if(p.i===G.me&&!G.spec){G.spec=1;setTimeout(()=>{if(G&&!G.over)endScreen(false,true)},1800)}}
function netApply(pr){let u8;try{u8=unb64(pr.s)}catch(_){return}const d=new DataView(u8.buffer);let o=0;const r8=()=>d.getUint8(o++),r16=()=>{const v=d.getUint16(o);o+=2;return v},r32=()=>{const v=d.getUint32(o);o+=4;return v};
 try{const tk=r32();if(tk<=NET.lastTick)return;NET.lastTick=tk;const now=performance.now();
 const t=r16()/20,fl=r8(),winP=r8(),pg=r8(),pages=pg>>4||1,np=r8(),nops=r8();G.t=t;if(fl&2&&!G.endP)G.endP=1;
 for(let i=0;i<np;i++){const p=G.pl[i],h=p.hero;p.scrap=r16();p.xen=r8();p.hp=r16();const f=r8();const lvl0=h.lvl,sk0=JSON.stringify(p.sk);p.tl=r8();h.lvl=r8();p.pts=r8();const s1=r8(),s2=r8();p.sk={a:s1&7,s:(s1>>3)&7,m:s2&7,f:(s2>>3)&3};p.fk={a:(s2>>5)&1,s:(s2>>6)&1,m:(s2>>7)&1};h.xp=r16();h.rt=r8();h.rw=r8();
  p.abCd=r8()/4;p.orbCd=r8();p.tpCd=r8()/4;p.sqT=r8()/10;const st=p.st;st.kills=r16();st.tb=r8();st.td=r8();st.op=r8();st.bd=r8();st.deaths=r8();st.xp=r16();{const b=r8();p.place=b&7;const w=(HWA[p.fac]||[])[(b>>3)&3];if(w&&w!==hwOf(p)){p.hw=w;hwApply(p)}if(!(b&32)&&p.sv&&p.sv.t>.6)svStop(p,p.sv.t>p.sv.T*.8)}{const a=r8(),b=r8();p.rs={h:a&7,w:(a>>3)&7,n:a>>6,e:b&3};const l=(b>>2)&7;if(l!==p.bl){p.bl=l;p.max=baseMax(p)}}{const vb=r8(),vh=r8(),vs=r8(),vc=r8(),v=p.veh,ch=v.lvl!==(vb&7)||v.on!==((vb&8)?1:0);v.lvl=vb&7;v.own=(vb>>4)&7;v.on=(vb&8)?1:0;const V=VD(p);v.hp=V?vh/255*V.hull:0;v.sh=V&&V.sh?vs/255*V.sh:0;v.cd=vc/4;if(ch){h.t=heroStats(p);h.max=h.t.hp}}p.ai=!!(f&4);
  if(lvl0!==h.lvl||sk0!==JSON.stringify(p.sk)){h.t=heroStats(p);h.max=h.t.hp}
  if(p.alive&&!(f&1))cElim(p);
  const ha=!!(f&2);if(ha&&!h.alive){h.alive=1;h.obj.visible=true;h.snap=1;h.ready=0;if(i===G.me){$('resp').style.display='none';G.resp=0;cam.ox=cam.oz=0}}else if(!ha&&h.alive){h.alive=0;h.obj.visible=false}
  h.ready=!!(f&8);if(i===G.me&&!ha&&h.ready&&!G.resp&&p.alive)showResp()}
 for(let i=0;i<nops;i++){const b=r8(),hp=r8()/255,an=r8()/256*TAU,mx=r16();let bs=-1;if(b&32)bs=r8();let q=L.ops[i];
  if(!q){if(bs<0)continue;const p=G.pl[bs]||G.pl[0];q={id:L.ops.length,x:p.base[0],y:p.base[1],st:'ruin',own:-1,hp:0,max:1200,hit:0,cd:0,ang:0,name:'Basis-Ruine '+p.name,bs:1};L.ops.push(q);mkOpObj(q);setOpVis(q)}
  q.lv=b>>6;const st=['site','on','ruin','hive'][b&3],own=((b>>2)&7)-1;if(q.st!==st||q.own!==own){const was=q.st;q.st=st;q.own=own;setOpVis(q);if(q.c&&was==='hive'&&st!=='hive'){boom(q.x,q.y,140,'#c060ff',4);G.shake=1.5;sfx('big')}}q.max=mx||q.max;q.hp=hp*q.max;q.ang=an}
 for(const p of G.pl)p.ang=r8()/256*TAU;
 const nt=r8(),seenT=new Set();
 for(let i=0;i<nt;i++){const id=r16(),x=r16()/10,y=r16()/10,pk=r16(),hp=r8()/255,an=r8()/256*TAU,heat=r8()/255,bt=r16();let tw=NET.tm.get(id);
  if(!tw)tw=cTower(id,x,y,pk);else{const lv=((pk>>5)&3)+1,br=((pk>>7)&3)?((pk>>7)&3)-1:null,mk=(pk>>12)&7;if(lv!==tw.lvl||br!==tw.br||mk!==(tw.mk||0)){tw.lvl=lv;tw.br=br;tw.mk=mk;tw.max=tStats(tw).max;const c=AT[tw.type].cost;tw.spent=c+(lv>=2?Math.round(c*.75):0)+(lv>=3?Math.round(c*1.1):0)+(br!=null?Math.round(c*1.8):0)+mkSp(c,mk);makeTower(tw);if(tw.own===G.me){sfx('build');fxBuild(tw)}}}
  tw.on=!!(pk&512);if(pk&1024){tw.mf=.06;tw.lf=performance.now()/1000;if(tw.vis&&tw.type!=='bar'&&tw.type!=='cry'&&tw.type!=='dri'&&!isSup(tw.type))towerHot(tw,towerMz(tw),tStats(tw).rate)}tw.hp=hp*tw.max;tw.ang=an;tw.heat=heat;const bu=bt?NET.um.get(bt):null;tw.bt=bu&&bu.alive?bu:null;tw.seenT=now;seenT.add(id)}
 const nu=r16();
 for(let i=0;i<nu;i++){const id=r16(),kind=r8(),fb=r8(),x=r16()/10,y=r16()/10,hp=r8()/255,an=r8()/256*TAU,e=r8();const own=(fb&7)-1;let u=NET.um.get(id);
  if(!u||(kind===0&&u!==G.pl[own].hero)){u=cUnit(id,kind,own)}
  if(u.fresh||u.snap){u.x=x;u.y=y;u.a=an;u.fresh=0;u.snap=0}u.nx=x;u.ny=y;u.na=an;u.hp=hp*u.max;u.moving=!!(fb&8);u.buffT=fb&16?1:0;u.e=e===255?-1:e;u.seenT=now;if(kind!==0){u.alive=1;if(fb&64)u.mode='hero'}}
 const ttl=Math.max(900,pages*200+700);
 for(const tw of G.tw.slice())if(now-(tw.seenT||now)>ttl){G.tw=G.tw.filter(q=>q!==tw);entG.remove(tw.obj);NET.tm.delete(tw.id)}
 for(const u of G.un.slice())if(!u.hero&&now-(u.seenT||now)>ttl){u.alive=0;entG.remove(u.obj);NET.um.delete(u.id)}
 G.un=G.un.filter(u=>u.alive||u.hero);
 if(Array.isArray(pr.e))for(const ev of pr.e){if(!Array.isArray(ev)||!(ev[0]>NET.lastEv))continue;NET.lastEv=ev[0];try{netPlay(ev.slice(1))}catch(_){}}
 if(Array.isArray(pr.x))for(const ev of pr.x.slice(0,80)){if(Array.isArray(ev))try{netPlay(ev)}catch(_){}}
 if(fl&1&&!G.over){G.over=true;closePop();const win=winP===7||(winP<4&&ally(winP,G.me));setTimeout(()=>endScreen(win,false),1200)}
 }catch(err){console.warn('snapshot',err)}}
let sfxT=0;
function netPlay(e){const k=e[0],n=v=>+v||0,col=c=>'#'+String(c).replace(/[^0-9a-f]/gi,'').slice(0,6);
 if(k==='k'){const u=NET.um.get(e[1]);if(!u)return;if(e[2]!==0&&visible(u.x,u.y)){uGore(u);const bio=u.t.bio,bc=bio==='g'?'#6aff3a':'#ff3020';gore(u.x,u.y,u.t.r*(u.hero?2:1.3),bio,flies(u)?7:1.5,u.own===-1||bio?bc:'#ffe070')}
  if(u.hero){u.alive=0;u.obj.visible=false;if(u.own===G.me){toast(FA[G.pl[G.me].fac].hero+' ist gefallen – gleich wählst du, wo er zurückkehrt.',4000);G.shake=.6}}else{u.alive=0;entG.remove(u.obj);NET.um.delete(u.id);G.un=G.un.filter(q=>q!==u)}}
 else if(k==='K'){const tw=NET.tm.get(e[1]);if(!tw)return;G.tw=G.tw.filter(q=>q!==tw);entG.remove(tw.obj);NET.tm.delete(tw.id);if(e[2]!==0)boom(tw.x,tw.y,40,'#ff8a3a',3);if(G.sel&&G.sel.ref===tw)closePop()}
 else if(k==='m'){if(e[1]===G.me)toast(String(e[2]).slice(0,200),Math.min(8000,n(e[3])||2800))}
 else if(k==='h'){if(e[1]===G.me&&cxById(String(e[2])))tip(String(e[2]))}
 else if(k==='x'){if(e[1]===G.me)G.tx.push({x:n(e[2]),y:n(e[3]),h:8,s:String(e[4]).slice(0,40),c:col(e[5]),l:1.4})}
 else if(k==='t'){const x1=n(e[1]),y1=n(e[2]),x2=n(e[3]),y2=n(e[4]),kd=n(e[6]);let c=col(e[5]);if(!visible(x1,y1)&&!visible(x2,y2))return;if(kd===7){for(const q of L.ops)if(q.st==='on'&&hyp(q.x-x1,q.y-y1)<3)c=OWNC[q.own];for(const p of G.pl)if(p.alive&&hyp(p.base[0]-x1,p.base[1]-y1)<3)c=OWNC[p.i]}if(kd===5&&e[5]==='b8ff30')acidTrail(x1,y1,9,x2,y2);
  if(kd===0){sparks(x2,y2,1.5,4,c,5,.25,.35);return}const W2=[0,.06,.12,.15,.2,.35,.07,.1][kd]||.08,Lf=[0,.07,.07,.12,.14,.3,.05,.06][kd]||.08,h1=[0,1.8,3,2,3,3,4,6][kd]||2,mz=cMz(kd,n(e[8]),x1,y1,x2,y2,c)||ab(x1,y1,h1),p1=new THREE.Vector3(WX(mz[0]),mz[2],WZ(mz[1]));
  G.fx.push({k:'tr',a:mz,b:ab(x2,y2,2),l:Lf,m:Lf,c,w:W2});if(e[7]!=null&&e[7]>=0)factFx(FKF[e[7]],p1,V3(x2,y2,2),kd>=5);const nw=performance.now();if(nw-sfxT>60){sfxT=nw;sfx(c==='#ff3bd0'||kd===5?'beam':'gat')}}
 else if(k==='v'){const x1=n(e[1]),y1=n(e[2]),x2=n(e[4]),y2=n(e[5]),kd=SHK[n(e[7])];if(!kd||shots.length>90||!visible(x1,y1)&&!visible(x2,y2))return;const c=col(e[8]);const vo=n(e[10]);if(e[10]!=null&&G.pl[vo])vehHot(vo,kd==='sh'?1.5:.35);shotFx(kd,x1,y1,clamp(n(e[3]),0,20),x2,y2,clamp(n(e[6]),0,20),c,null,clamp(n(e[9])||1,.3,3));V3(x1,y1,n(e[3]),_v);flash(_v,kd==='sh'?4:1.5,c,.08,3);const nw=performance.now();if(nw-sfxT>60){sfxT=nw;sfx(kd==='sh'?'rai':kd==='pu'||kd==='zz'?'beam':'gat')}}
 else if(k==='b')boom(n(e[1]),n(e[2]),clamp(n(e[3]),1,200),col(e[4]),n(e[5])||1.5);
 else if(k==='r'){G.fx.push({k:'ring',x:n(e[1]),y:n(e[2]),r:clamp(n(e[3]),10,400),l:.5,m:.5,c:col(e[4])})}
 else if(k==='w'){const x=n(e[1]),y=n(e[2]),a=n(e[3]);if(!visible(x,y))return;const hu=G.pl[n(e[5])]&&G.pl[n(e[5])].hero;if(hu&&hu.alive&&hu.obj.userData.hda&&hu.obj.userData.hda.queen&&!hu.obj.userData.hda.ml){HDX.heroFire(hu,null);if(e[4]===2){hu.obj.userData.hda.muzzle(_v);const q=hu.a,fl=hu.obj.userData.hda.lord==='sk';for(let i=0;i<6;i++){const b=q+R(-.25,.25),s=R(28,40);PSA.add(_v.x,_v.y,_v.z,Math.cos(b)*s,R(-.5,1.5),Math.sin(b)*s,R(.25,.4),R(.6,1.2),fl?i%2?'#ff7a1a':'#ffd040':i%2?'#7ad018':'#d8ff70',2.2,0,1.2)}sfx(fl?'las':'splat')}return}if(e[4]===1&&hu&&hu.alive&&hu.obj.userData.hda){hu.a=a;HDX.heroFire(hu,null)}else if(e[4]===1){V3(x+Math.cos(a)*30,y+Math.sin(a)*30,2,_v);for(let q=0;q<18;q++){const b=a+R(-1.2,1.2);PSA.add(_v.x,_v.y,_v.z,Math.cos(b)*14,R(1,5),Math.sin(b)*14,.3,.6,'#b8ff30',2.5)}sfx('hit')}
  else if(e[4]===2){V3(x+Math.cos(a)*22,y+Math.sin(a)*22,3,_v);for(let q=0;q<6;q++){const b=a+R(-.25,.25),s=R(28,40);PSA.add(_v.x,_v.y,_v.z,Math.cos(b)*s,R(-.5,1.5),Math.sin(b)*s,R(.25,.4),R(.6,1.2),q%2?'#ff7a1a':'#ffd040',2.2,0,1.2)}sfx('las')}}
 else if(k==='p'){const x=n(e[1]),y=n(e[2]),tx=n(e[3]),ty=n(e[4]);G.pr.push({x,y,h0:6,a:Math.atan2(ty-y,tx-x)+R(-.5,.5),v:180,tx,ty,l:4,tr:0,tot:hyp(tx-x,ty-y),...prLook(e[5]!=null&&G.pl[n(e[5])]?G.pl[n(e[5])].fac:''),cl:1});if(visible(x,y))sfx('roc')}
 else if(k==='s'){G.strikes.push({x:n(e[1]),y:n(e[2]),l:clamp(n(e[3])||.8,.1,3),own:-1,cl:1,k:e[4]?.5:0})}
 else if(k==='S'){const p=G.pl[n(e[1])],w=p&&(HWA[p.fac]||[])[n(e[2])]||'veh';if(p&&p.hero){const s=svNew(w,0,1,'E');s.r=clamp(n(e[3]),20,300);s.len=clamp(n(e[4]),40,900);s.w=clamp(n(e[5]),4,120);s.T=clamp(n(e[6])/10,.5,15);svStart(p,s)}}
 else if(k==='z'){const x=n(e[1]),y=n(e[2]);if(visible(x,y))sparks(x,y,3,30,OWNC[e[3]]||'#fff',10,.5,.7)}
 else if(k==='c'||k==='f'){const x=n(e[1]),y=n(e[2]);if(k==='c')for(const o of L.ops)if(hyp(o.x-x,o.y-y)<5)o.sh=30;if(!visible(x,y))return;V3(x,y,1.5,_v);for(let q=0;q<30;q++){const a=q/30*6.28;PSA.add(_v.x,_v.y,_v.z,Math.cos(a)*(k==='c'?12:8),R(1,5),Math.sin(a)*(k==='c'?12:8),.6,.6,OWNC[e[3]]||'#fff',2)}flash(_v,6,OWNC[e[3]]||'#fff',.3,2)}}
// guest frame: interpolate, predict own hero, run cosmetic effects
function clientStep(dt){for(const p of G.pl)if(p.sv){p.sv.t+=dt;if(p.sv.t>p.sv.T+1)svStop(p,1)}G.t+=dt*0;veinVis(dt);const c=G.ctl,me=G.pl[G.me].hero;
 for(const u of G.un){if(!u.alive||u.nx==null)continue;const ox=u.x,oy=u.y;
  if(u===me){const sv=G.pl[G.me].sv,sp=u.t.sp*(sv?SVD[sv.k].mv||1:1),mv=Math.abs(c.mx)+Math.abs(c.my)>.15;if(mv){const l=Math.min(1,hyp(c.mx,c.my)),d=Math.max(1,hyp(c.mx,c.my));u.x=clamp(u.x+c.mx/d*l*sp*dt,40,W-40);u.y=clamp(u.y+c.my/d*l*sp*dt,40,H-40);u.order=0}heroInert(u,ox,oy,dt);
   const err=hyp(u.nx-u.x,u.ny-u.y);if(err>160){u.x=u.nx;u.y=u.ny}else{const k=Math.min(1,dt*(mv?2.5:8));u.x+=(u.nx-u.x)*k;u.y+=(u.ny-u.y)*k}
   if(c.aim&&!sv)u.a=Math.atan2(c.ay,c.ax);else if(mv&&!sv)u.a=Math.atan2(c.my,c.mx);else{let da=((u.na-u.a+Math.PI*3)%TAU)-Math.PI;u.a+=da*Math.min(1,dt*10)}
   u.moving=mv||u.moving;if(u.order&&hyp(u.hx-u.x,u.hy-u.y)<25)u.order=0}
  else{const k=Math.min(1,dt*9);u.x+=(u.nx-u.x)*k;u.y+=(u.ny-u.y)*k;let da=((u.na-u.a+Math.PI*3)%TAU)-Math.PI;u.a+=da*k}
  u.walk+=hyp(u.x-ox,u.y-oy)*.15}
 for(const tw of G.tw){tw.mf=Math.max(0,tw.mf-dt);tw.spin+=dt*(2+tw.lvl);if(tw.type==='las'&&tw.bt&&tw.on){tw.beam=[tw.bt]}else tw.beam=null}
 for(const p of G.pr){p.l-=dt;const want=Math.atan2(p.ty-p.y,p.tx-p.x);let da=((want-p.a+Math.PI*3)%TAU)-Math.PI;p.a+=clamp(da,-dt*7,dt*7);p.v=Math.min(520,p.v+dt*700);const st=p.v*dt;p.x+=Math.cos(p.a)*st;p.y+=Math.sin(p.a)*st;p.tr+=st;
  if(hyp(p.tx-p.x,p.ty-p.y)<12||p.l<0){p.dead=1;entG.remove(p.o);(p.pl||rocketPool).push(p.o)}}G.pr=G.pr.filter(p=>!p.dead);
 for(const s of G.strikes){s.l-=dt;if(s.l<=0&&!s.done){s.done=1;G.shake=s.k?.6:1;ax.fillStyle='rgba(0,0,0,.4)';ax.beginPath();ax.arc(s.x,s.y,70,0,7);ax.fill();albDirty=1}}G.strikes=G.strikes.filter(s=>s.l>-.4);
 stepShots(dt);for(const f of G.fx)f.l-=dt;G.fx=G.fx.filter(f=>f.l>0);for(const t of G.tx){t.l-=dt;t.h+=dt*4}G.tx=G.tx.filter(t=>t.l>0);G.shake=Math.max(0,G.shake-dt*2)}
// ---------- lobby / menu UI ----------
function netMenuUI(){const el=$('mnG');if(!el)return;if(!NET.avail){el.innerHTML='';return}
 el.innerHTML=NET.games.length?'<h3 style="margin:14px 0 6px">Gerade online</h3>'+NET.games.map(g=>`<button class="ng" data-c="${escH(g.c)}"><b>${escH(g.n)}</b> · ${escH(g.m||'')} <small>${+g.cnt||1}/${+g.max||2} Spieler – Beitreten ▸</small></button>`).join(''):'';
 el.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>netJoin(b.dataset.c))}
function renderNet(){const el=$('lbN');if(!el)return;
 if(NET.avail===null){el.innerHTML='<p class="sub" style="font-size:14px">Verbinde mit dem Online-Kanal …</p>';return}
 if(!NET.avail){el.innerHTML='<p class="sub" style="font-size:14px">Online-Mehrspieler läuft nur im Artefakt auf claude.ai, wenn du angemeldet bist. Deinen Kumpel lädst du über „Teilen“ per E-Mail ein.</p>';return}
 const nick=`<label class="nk">Dein Name <input id="nkI" maxlength="16" value="${escH(save.nick||'')}" placeholder="Spieler"></label>`;
 if(!NET.role){el.innerHTML=`<div class="row">${nick}<button id="nHost" style="border-color:var(--cy)">Online-Spiel eröffnen</button></div>`+(NET.games.length?`<div class="row" style="margin-top:6px">${NET.games.map(g=>`<button class="ng" data-c="${escH(g.c)}"><b>${escH(g.n)}</b> · ${escH(g.m||'')} <small>${+g.cnt||1}/${+g.max||2} – Beitreten</small></button>`).join('')}</div>`:'<p class="sub" style="font-size:13px;margin:6px 0 0">Noch kein offenes Spiel. Eröffne eins – dein Kumpel öffnet dasselbe Artefakt und tippt auf „Beitreten“.</p>');
  $('nHost').onclick=netHost;el.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>netJoin(b.dataset.c))}
 else{const host=NET.role==='lobbyhost',open=(NET.slots||[]).filter(q=>q.k==='o').length;
  el.innerHTML=`<div class="row">${nick}<span class="sub" style="margin:0;font-size:14px">${host?`Du bist Gastgeber · Code <b>${escH(NET.code)}</b>${open?` · warte auf ${open} Mitspieler`:' · alle da!'}`:'Verbunden · Der Gastgeber wählt Karte und Modus und startet.'}</span><button id="nLeave">Verlassen</button></div>`;
  $('nLeave').onclick=()=>{netLeave();renderLobby()}}
 const ni=$('nkI');if(ni)ni.onchange=()=>{save.nick=ni.value.trim().slice(0,16);persist();if(NET.role==='lobbyclient')NET.room.presence({j:{n:myNick(),f:NET.myFac||LB.slots[0].fac}}).catch(()=>{});else if(NET.role==='lobbyhost'){NET.slots[0].n=myNick();netPushLobby();renderLobby()}}}
setTimeout(netInit,0);
