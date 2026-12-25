
/* ========== ARENA: weitere Gebäude, Ausbau, Forschung ========== */
/* Name, Zeichen, Kurztext, u = nur einmal je Gebiet */
const BD2={art:{n:'Fernartillerie',i:'☄',d:'Beschießt Bodentruppen und feindliche Gebäude über riesige Entfernung. Zu langsam für die Nahverteidigung, trifft keine Flieger.'},
 wal:{n:'Bollwerk',i:'⛊',d:'Dicker Klotz direkt am Weg. Feinde beißen sich daran fest, während deine Türme schießen. Höchstens 4 je Gebiet.'},
 gen:{n:'Schildgenerator',i:'◉',u:1,d:'Alle Gebäude im Umkreis nehmen viel weniger Schaden.'},
 rep:{n:'Reparaturwerk',i:'✚',u:1,d:'Repariert Gebäude und heilt Truppen und Helden im Umkreis.'},
 cmp:{n:'Truppenlager',i:'⚑',u:1,d:'Schickt alle 20 Sekunden einen eigenen Trupp los, direkt von hier aus.'},
 rec:{n:'Recycler',i:'⛭',u:1,d:'Bringt laufend Schrott.'}};
const SK2=['wal','gen','rep','cmp','rec'],BKS=[...AK,'art',...SK2],isSup=k=>SK2.includes(k),SUPR=210;
const supV=(tw,a)=>a[tw.lvl-1]*(1+.08*(tw.mk||0));
const genV=tw=>Math.min(.55,supV(tw,[.25,.34,.42])),repV=tw=>supV(tw,[9,15,23]),recV=tw=>supV(tw,[1.2,2,3]),cmpN=tw=>tw.lvl+1;
const supTx=tw=>({gen:`Schaden an Gebäuden −${Math.round(genV(tw)*100)} %`,rep:`Repariert ${repV(tw).toFixed(0)}/s, heilt ${(repV(tw)*.45).toFixed(0)}/s`,rec:`+${recV(tw).toFixed(1)} Schrott/s`,cmp:`${cmpN(tw)} Kämpfer alle 20 s`,wal:'Hält Feinde auf'})[tw.type]||'';
/* Kosten: Stufe 2 und 3, Spezialisierung, danach fünf Verstärkungen */
const MKX=5,upCost=(tw,br)=>{const c=AT[tw.type].cost;return Math.round(br!=null?c*1.8:tw.lvl<3?c*(tw.lvl===1?.75:1.1):c*(1+.45*(tw.mk||0)))};
const canMk=tw=>tw.lvl>=3&&(tw.br!=null||isSup(tw.type))&&(tw.mk||0)<MKX;
/* Basis und Außenposten */
const BLC=[[220,0],[380,0],[620,5],[950,10]],OLC=[140,260];
const baseMax=p=>3000+600*(p.bl||0),opMax=o=>Math.round((o.c?3200:o.bs?1200:1200)*[1,1.45,2][o.lv||0]);
const capB=p=>9+2*(p.bl||0),capO=o=>(o.c?9:5)+2*(o.lv||0);
function baseUp(p){const l=p.bl||0,c=BLC[l];if(!c||!p.alive||p.scrap<c[0]||(p.xen||0)<c[1])return false;p.scrap-=c[0];p.xen-=c[1];p.bl=l+1;p.max=baseMax(p);p.hp=Math.min(p.max,p.hp+600);gainXP(p.i,40);fxUp(p.base[0],p.base[1],p.i,14);say(p.i,'Basis auf Stufe '+(p.bl+1)+' ausgebaut!');return true}
function opUp(p,o){const c=OLC[o.lv||0];if(!c||o.st!=='on'||o.own!==p.i||p.scrap<c)return false;p.scrap-=c;const f=o.hp/o.max;o.lv=(o.lv||0)+1;o.max=opMax(o);o.hp=Math.max(o.hp,o.max*Math.max(f,.6));gainXP(p.i,20);fxUp(o.x,o.y,p.i,8);return true}
function fxUp(x,y,pi,r){if(NETFX)netEv(['f',Math.round(x),Math.round(y),pi]);if(!visible(x,y))return;V3(x,y,1,_v);for(let k=0;k<46;k++){const a=k/46*6.28;PSA.add(_v.x+Math.cos(a)*r*.5,_v.y,_v.z+Math.sin(a)*r*.5,Math.cos(a)*2,R(5,13),Math.sin(a)*2,.8,.7,OWNC[pi],2.2)}flash(_v,r*.8,OWNC[pi],.4,2);if(pi===G.me)sfx('build')}
/* Truppenforschung */
const RSD={h:{n:'Panzerung',t:'+10 % Leben für alle Truppen',c:[90,170,260,360,480],x:0},w:{n:'Waffen',t:'+10 % Schaden für alle Truppen',c:[90,170,260,360,480],x:0},n:{n:'Truppgröße',t:'+1 Kämpfer je Trupp',c:[260,480],x:3},e:{n:'Elite',t:'+1 Elitekämpfer je Trupp',c:[240,420,640],x:3}};
const EL={st:'Schildträger-Elite',kt:'Wächter des Brutstocks',sk:'Dornen-Berserker',ar:'Matriarchen-Wache',lu:'Klingenherold'};
const rsF=(p,s)=>{const r=p.rs;s.hp*=1+.1*r.h;s.dmg*=1+.1*r.w;if(s.heal)s.heal*=1+.1*r.w;return s};
const eStats=(fk,tl)=>{const s=uStats(fk,tl);return{...s,n:EL[fk],hp:s.hp*2.2,dmg:s.dmg*1.7,r:13,b:s.b+7,gd:1,el:1}};
function research(p,k){const D=Object.hasOwn(RSD,k)&&RSD[k];if(!D)return false;const l=p.rs[k],c=D.c[l];if(c==null||p.scrap<c||(p.xen||0)<D.x)return false;p.scrap-=c;p.xen-=D.x;p.rs[k]++;gainXP(p.i,20);return true}
/* laufende Wirkung */
const inR=(a,b,r)=>hyp(a.x-b.x,a.y-b.y)<r;
function shieldOf(s){if(G.endP)return 0;let v=0;for(const t of G.gens||[])if(t.on&&t.hp>0&&t!==s.ref&&ally(t.own,s.own)&&inR(t,s,SUPR+s.r*.5)){const q=genV(t);if(q>v){v=q;t.act=.5}}return v}
const popN=i=>{let n=0;for(const u of G.un)if(u.own===i&&u.alive&&!u.hero&&u.mode==='path')n++;return n};
/* nächster Weg und die Richtung, die von der eigenen Basis wegführt */
function laneAt(tw){if(tw.ln)return tw.ln;let b=null,bd=1e9;const B=G.pl[tw.own].base;L.edges.forEach((e,i)=>{const p=e.p;for(let j=0;j<p.pts.length;j+=3){const q=p.pts[j],d=hyp(q[0]-tw.x,q[1]-tw.y)+(e.k==='lane'?0:25);if(d<bd){bd=d;const A=NODES[EDGES[i].a],Z=NODES[EDGES[i].b],fa=hyp(A[0]-B[0],A[1]-B[1]),fz=hyp(Z[0]-B[0],Z[1]-B[1]),dir=fz>=fa?1:-1;b={e:i,dir,d:dir>0?p.len[j]:p.total-p.len[j],from:dir>0?EDGES[i].a:EDGES[i].b}}}});return tw.ln=b}
function updSup(tw,dt){tw.act=Math.max(0,(tw.act||0)-dt);if(!tw.on||tw.type==='wal')return;const p=G.pl[tw.own];
 if(tw.type==='rec'){tw.acc=(tw.acc||0)+recV(tw)*dt;if(tw.acc>=5){const n=Math.floor(tw.acc);tw.acc-=n;p.scrap+=n;ftx(tw.own,{x:tw.x,y:tw.y,h:8,s:'+'+n,c:'#ffc15a',l:1})}return}
 if(tw.type==='rep'){tw.cd-=dt;if(tw.cd>0)return;tw.cd=.5;const v=repV(tw)*.5;let n=0;for(const t of G.tw)if(t!==tw&&ally(t.own,tw.own)&&t.hp<t.max&&inR(t,tw,SUPR)){t.hp=Math.min(t.max,t.hp+v);n++}
  for(const o of L.ops)if(o.st==='on'&&ally(o.own,tw.own)&&o.hp<o.max&&inR(o,tw,SUPR+40)){o.hp=Math.min(o.max,o.hp+v);n++}for(const q of G.pl)if(q.alive&&ally(q.i,tw.own)&&q.hp<q.max&&!G.endP&&hyp(q.base[0]-tw.x,q.base[1]-tw.y)<SUPR+60){q.hp=Math.min(q.max,q.hp+v);n++}
  for(const u of G.un)if(u.alive&&u.own>=0&&ally(u.own,tw.own)&&u.hp<u.max&&inR(u,tw,SUPR)){u.hp=Math.min(u.max,u.hp+v*.45);n++}if(n)tw.act=.7;return}
 if(tw.type==='cmp'){tw.sq=(tw.sq??6)-dt;if(tw.sq>0)return;tw.sq=20;if(popN(tw.own)>=(mobile?34:44))return;const l=laneAt(tw);if(!l)return;const esc=1+Math.max(0,G.t-240)/220;for(let k=0;k<cmpN(tw);k++){const st=rsF(p,uStats(p.fac,p.tl));st.hp*=esc*(1+.06*(tw.mk||0));st.dmg*=Math.sqrt(esc);const u=mkUnit(tw.own,st,tw.x,tw.y,{});u.e=l.e;u.dir=l.dir;u.d=Math.max(0,l.d-k*12);u.from=l.from;u.free=1}tw.act=1}}
/* Fernartillerie: erst Truppen, dann Gebäude in Reichweite */
function updArt(tw,s,dt){tw.re-=dt;const ok=t=>t&&(t.k?sAlive(t):t.alive&&!flies(t))&&hyp(t.x-tw.x,t.y-tw.y)<s.range+(t.k?t.r:0);if(tw.re<=0||!ok(tw.at)){tw.re=.4;let b=null,bv=-1;for(const v of G.un)if(v.alive&&hostile(tw.own,v.own)&&!flies(v)){const d=hyp(v.x-tw.x,v.y-tw.y);if(d>s.range||d<AT.art.min)continue;let n=v.t.jug?4:1;if(tw.cd<.6)for(const w of G.un)if(w.alive&&w!==v&&hostile(tw.own,w.own)&&hyp(w.x-v.x,w.y-v.y)<s.splash)n++;if(n>bv){bv=n;b=v}}
   if(!b){let bd=1e9;for(const q of G.S||[])if(hostile(tw.own,q.own)){const d=hyp(q.x-tw.x,q.y-tw.y);if(d<s.range+q.r&&d<bd){bd=d;b=q}}}tw.at=b}
 const e=tw.at;if(!e)return;const want=Math.atan2(e.y-tw.y,e.x-tw.x);tw.ang=turnA(tw.ang,want,dt*2.2);tw.pt=.42;if(tw.cd>0||Math.abs(wrapA(want-tw.ang))>.1)return;tw.cd=s.rate;tw.mf=.09;tw.nf=1;tw.lf=performance.now()/1000;
 const mz=tw.vis?towerMz(tw):muzzle(tw,26,tw.top+2.4);if(tw.vis){towerHot(tw,mz,s.rate);sfx('rai')}const D=hyp(e.x-tw.x,e.y-tw.y);G.pr.push({x:mz[0],y:mz[1],h0:mz[2]-gy(mz[0],mz[1]),a:tw.ang,v:230,tg:e.k?null:e,tx:e.x,ty:e.y,dt2:s.ty,dmg:s.dmg,sp:s.splash,own:tw.own,fs:0,air:0,l:5,tr:0,tot:D,hk:2.2,...prLook(tw.fac),arc:14+D*.03});if(NETFX)netEv(['p',Math.round(mz[0]),Math.round(mz[1]),Math.round(e.x),Math.round(e.y),tw.own])}
/* KI: Unterstützung, Ausbau und Forschung. true = Geld ausgegeben oder angespart */
function aiGrow(p,myTw,myOps){if(G.t<70)return false;const guns=myTw.filter(t=>AK.includes(t.type)).length,S=p.scrap,h=p.hero;
 if(guns>=4&&S>=AT.rec.cost+20&&h.alive&&!(p.veh&&p.veh.on)){const order=['rec','cmp','gen','rep','art','wal'];const z0=[{x:p.base[0],y:p.base[1],r:SRB},...myOps.map(o=>({x:o.x,y:o.y,r:o.c?SRC:SRO}))].filter(z=>hyp(z.x-h.x,z.y-h.y)<BR+120);
  for(const k of order){if(S<AT[k].cost+30)continue;const have=myTw.filter(t=>t.type===k).length;if(k==='art'&&have>=1+Math.floor(guns/6))continue;if(k==='wal'&&(have>=2||Math.random()<.6))continue;for(const z of z0){if(BD2[k].u&&myTw.some(t=>t.type===k&&hyp(t.x-z.x,t.y-z.y)<z.r))continue;const q=bestSpot(p.i,k,z.x,z.y,26);if(q){build(p.i,q[0],q[1],k);return true}}}}
 const r=Math.random();if(guns>=4&&r<.3){const c=BLC[p.bl||0];if(c&&S>c[0]+110&&(p.xen||0)>=c[1])return baseUp(p)}
 if(r<.5){const o=myOps.filter(o=>OLC[o.lv||0]&&S>OLC[o.lv||0]+110).sort((a,b)=>(a.lv||0)-(b.lv||0))[0];if(o)return opUp(p,o)}
 if(r<.85){const k=['h','w','e','n'].filter(k=>{const c=RSD[k].c[p.rs[k]];return c!=null&&S>c+110&&(p.xen||0)>=RSD[k].x}).sort((a,b)=>RSD[a].c[p.rs[a]]-RSD[b].c[p.rs[b]])[0];if(k)return research(p,k)}
 const m=myTw.filter(t=>canMk(t)&&S>upCost(t)+150).sort((a,b)=>(a.mk||0)-(b.mk||0))[0];if(m)return upTower(m);return false}
/* bester erlaubter Platz um (x,y): Türme nah an den Weg, Bollwerk direkt daran, Versorgung nach hinten */
function spotScore(own,k,x,y,np){const B=G.pl[own].base,f=hyp(x-HIVE.x,y-HIVE.y);if(k==='wal')return-Math.abs(np-26)*1.5-f*.02;if(isSup(k))return Math.min(np,130)*.25+f*.03;let c=0;for(const t of G.tw)if(t.own===own&&hyp(t.x-x,t.y-y)<130)c++;return(k==='art'?-Math.abs(np-120)*.2:-Math.abs(np-58)*.7)-c*7-f*.02+Math.min(20,hB(x,y)*12)}
function bestSpot(own,k,cx,cy,n=36){let b=null,bs=-1e9;for(let q=0;q<n;q++){const a=q*2.4,r=40+(q+Math.random())/n*(BR-50),x=cx+Math.cos(a)*r,y=cy+Math.sin(a)*r;if(siteErr(x,y,own,k))continue;const s=spotScore(own,k,x,y,L.nearPath(x,y))-r*.06;if(s>bs){bs=s;b=[x,y]}}return b}
