/* ========== ARENA: codex / tutorial ========== */
const CX=[
 {id:'a_intro',c:'Arena',t:'Arena: Kampf um den Planeten',w:'KORA',x:'Vier Fraktionen landen gleichzeitig auf derselben Welt. In der Mitte liegt das Hauptlager der Einheimischen – es schickt Wellen über alle Wege zu euren Basen. Wer das Lager vernichtet, übernimmt das Zentrum. Ziel: Als Letzter mit stehender Basis übrig bleiben.'},
 {id:'a_lanes',c:'Arena',t:'Wegenetz & Schluchten',w:'Kommandantin Vahn',x:'Von jeder Basis führt eine Hauptstraße zur Gabelung und weiter ins Zentrum. Von der Gabelung und der Basis zweigen Flankenschluchten zu den Nachbarn ab – Abkürzungen ohne Umweg über die Mitte. Aber: Wer seine Truppen über die Flanke schickt, fehlt in der Mitte, und in den Schluchten brodeln Lava oder Gift.'},
 {id:'a_xenv',c:'Ressourcen',t:'Xenit-Adern',w:'KORA',x:'Das türkise Leuchten ist Xenit. Jede Basis hat eine Ader in ihrem Versorgungsnetz, eine weitere liegt beim Vorposten – und an jedem Schluchtposten eine reiche Ader, die schneller fördert und um die alle kämpfen. Halte den Finger auf die Ader gedrückt (Rechtsklick am PC) und bau einen Bohrturm.'},
 {id:'a_veh',c:'Held',t:'Fahrzeuge',w:'KORA',x:'Der FZG-Knopf (Taste V) ruft dein Fahrzeug, nochmal drücken = aussteigen. Das Fahrzeug fängt den Schaden ab. Bei den beiden leichten bleibt die Handwaffe aktiv, ab dem dritten feuert die Fahrzeugwaffe, das schwerste hat zusätzlich ein Flächengeschütz. Bauen geht nur zu Fuß. Zerstört → 25 s Reparatur. Stahlbund: Hover-Bike bis schwerer Mechpanzer „Totenkönig“ · Kh\'tar: Aasfliege bis Schwarmmutter · Skarr: Sumpfraptor bis Gor\'Moth mit Kampfturm · Arachnae: Springspinne bis Brutwagen · Lumen-Chor: Knochengleiter bis Totenschiff.'},
 {id:'a_garage',c:'Basis',t:'Garage',w:'KORA',x:'Halte auf deine Basis gedrückt (Rechtsklick) → „Garage“ (Taste G). Dort schaltest du Fahrzeuge frei und wechselst sie, dein Held muss vor Ort sein. Je leichter, desto schneller und wendiger, aber auch empfindlicher. Je schwerer, desto mehr hält es aus und desto träger reagiert es. Geparkte Fahrzeuge werden repariert.'},
 {id:'a_shield',c:'Held',t:'Energieschild',w:'KORA',x:'Das zweite und das schwerste Fahrzeug tragen eine Energieblase, die Treffer vor der Panzerung abfängt. Auch deine Fußtruppen (und die deiner Verbündeten) in der Blase sind geschützt und werden langsam geheilt, ihre Treffer zehren aber am selben Schild. Wird sie rot, bricht sie bald zusammen. Fünf Sekunden ohne Treffer, und sie lädt wieder auf. Ganz gefallen kommt der leichte Schild nach 5 Sekunden zurück, der schwere nach 12.'},
 {id:'a_xen',c:'Ressourcen',t:'Xenit-Bohrturm',w:'KORA',x:'Der Bohrturm fördert ständig Xenit ✦ (reiche Ader schneller). Xenit bezahlt die Turm-Spezialisierungen (6 ✦) und deine Truppenstufen ab 4 (4 ✦). Bohrtürme sind Gebäude: gegnerische Truppen und Helden greifen sie an, Gegner können sie als Angriffsziel markieren. Dein Held repariert sie. Ohne Versorgung (Außenposten verloren) steht der Bohrer still.'},
 {id:'a_rel',c:'Ressourcen',t:'Relikte',w:'KORA',x:'Relikte ⟡ bekommst du am Ende jeder Arena-Runde: 3 für den Sieg, 2 für Platz 2, sonst 1 – plus 1 für jeden Bohrturm, der bis zum Schluss steht. Ausgeben kannst du sie in der Kampagne (Bastion → Relikt-Kammer) für Lackierungen. Rein optisch, kein Vorteil im Kampf.'},
 {id:'a_ctx',c:'Steuerung',t:'Gedrückt halten = Befehlsmenü',w:'KORA',x:'Finger auf eine Stelle der Karte legen und kurz halten (am PC: Rechtsklick) öffnet das Befehlsmenü. Je nach Ort: Turm hier bauen · Held hierhin · Abzweigung einstellen (an Knotenpunkten) · feindliches Gebäude als Angriffsziel markieren · Außenposten errichten · Orbitalschlag. Kurz tippen auf eigene Türme oder Außenposten öffnet deren Menü.'},
 {id:'a_stick',c:'Steuerung',t:'Twin-Stick: Held direkt steuern',w:'Waffenmeisterin Okonkwo',x:'Daumen unten links = Laufen. Daumen unten rechts = Zielen und Feuern, der rote Ziellaser zeigt die Schussrichtung. Am PC: WASD laufen, Maus zielen, linke Maustaste feuern. Mit Gamepad: linker Stick laufen, rechter Stick zielen, Trigger feuern, A = Spezialfähigkeit. Lässt du los, kämpft dein Held von selbst weiter.'},
 {id:'a_zoom',c:'Steuerung',t:'Zoom & Übersicht',w:'KORA',x:'Zwei Finger auseinander/zusammen (Mausrad) zoomen – raus bis zur ganzen Karte. Der Zoom bleibt, bis du mit zwei Fingern gleichzeitig kurz tippst oder ⊙ drückst: dann springt die Kamera auf den Standardabstand zurück. Ein Finger ziehen = umschauen. Minikarte antippen = Held dorthin schicken.'},
 {id:'a_troops',c:'Arena',t:'Truppenstrom',w:'Kommandantin Vahn',x:'Alle 16 Sekunden verlässt ein Trupp deine Basis und folgt dem Wegenetz. Mit der Zeit werden die Trupps größer und zäher – die Schlacht eskaliert. Truppen kämpfen gegen alles Feindliche, reißen feindliche Türme, Außenposten und Basen ein. Im Menü TRUPPEN rüstest du sie auf (mehr Leben und Schaden) und siehst, wohin sie laufen.'},
 {id:'a_split',c:'Arena',t:'Abzweigungen einstellen',w:'KORA',x:'An jedem Knotenpunkt (Basis, Gabelung, Zentrum, Schlucht) kannst du festlegen, wie viel Prozent der ankommenden Truppen in welche Richtung weiterlaufen. So zwackst du an jeder Abzweigung einen Teil ab, um mehrere Gegner gleichzeitig unter Druck zu setzen. Eingestellte Knoten tragen das Zeichen ⑂.'},
 {id:'a_focus',c:'Arena',t:'Angriffsziel',w:'Kommandantin Vahn',x:'Markierst du ein feindliches Gebäude als Angriffsziel, lassen alle deine laufenden Truppen in der Nähe alles stehen und liegen und reißen es ein. Das Ziel wird rot markiert. Danach laufen sie ihren Weg weiter.'},
 {id:'a_hive',c:'Arena',t:'Das Hauptlager',w:'KORA',x:'Das Lager der Einheimischen in der Mitte ist schwer gepanzert und schießt zurück. Solange es steht, schickt es alle 24 Sekunden eine Welle auf jede Basis. Wer ihm den letzten Treffer verpasst, übernimmt das Zentrum: großes Versorgungsnetz, viel Einkommen – und alle anderen haben nun ein neues Ziel.'},
 {id:'a_centre',c:'Arena',t:'Das Zentrum halten',w:'Kommandantin Vahn',x:'Das Zentrum bringt +3 Schrott pro Sekunde und ein großes Baugebiet. Aber es kann fallen: Schaffen es die anderen, es einzureißen, wird es zur Ruine – und wer als Erster mit seinem Helden dort ist, baut es für sich wieder auf.'},
 {id:'a_op',c:'Arena',t:'Außenposten',w:'Kommandantin Vahn',x:'Außenposten erweitern dein Versorgungsnetz (nur dort kannst du Türme bauen), decken den Nebel auf und bringen +1,2 Schrott pro Sekunde. Dein Held muss dafür vor Ort sein. Die Schluchtposten liegen zwischen zwei Basen – die Nachbarn werden sie dir streitig machen. Steht dein Held daneben, repariert er sie. Jeder Typ hat einen eigenen Bonus: '+Object.values(OPB).map(b=>b.i+' '+b.n+' – '+b.a).join('. ')+'.'},
 {id:'a_def',c:'Arena',t:'Basis unter Beschuss',w:'KORA',x:'Fällt deine Basis, bist du raus – deine Türme und Truppen verschwinden. Die Basis schießt selbst und heilt sich langsam. Hol deinen Helden zurück, setz einen Orbitalschlag und stell die passenden Türme an die Zufahrten.'},
 {id:'a_waves',c:'Arena',t:'Wellen & Schadensarten',w:'KORA',x:'Jede Einheit trägt einen farbigen Ring für ihre Schwäche (×1,8 Schaden) und einen äußeren Ring in der Farbe ihres Besitzers. GELB Kinetik · ROT Feuer · MAGENTA Energie · EISBLAU Kryo · GRÜN Toxin. Toxin macht das Ziel kurz verwundbar (+30 %). Jede Fraktion hat andere Schadensarten – bau, was gegen die Gegner hilft, die gerade kommen.'},
 {id:'a_fly',c:'Arena',t:'Flieger',w:'Kommandantin Vahn',x:'Jeder zweite Trupp bringt zwei Flieger mit: Abfangjäger, Libelle, Flugechse, Spinnendrohne oder Lichtschwinge. Sie sind schnell, Raketentürme und Lava erreichen sie nicht. Alle anderen Türme, Truppen und dein Held schon. Sie halten wenig aus.'},
 {id:'a_med',c:'Arena',t:'Heiler',w:'Kommandantin Vahn',x:'Die übrigen Trupps begleitet ein Heiler: Kampfpriester, Leuchtkäfer, Knochenschamane, Seidenpflegerin oder Lichtweber. Er greift nicht an, sondern flickt den am schwersten Verletzten in seiner Nähe, auch deinen Helden. Schalte feindliche Heiler zuerst aus!'},
 {id:'a_jug',c:'Arena',t:'Juggernauts',w:'Kommandantin Vahn',x:'Ab der vierten Minute schickt jede Fraktion mit jedem dritten Trupp einen Juggernaut los: Belagerungs-Mech, Brutkoloss, Kriegsechse, Brutmutter oder Sternenkern. Langsam, riesig, und er geht gezielt auf Türme und Basen los – vierfacher Gebäudeschaden. Fang ihn früh ab!'},
 {id:'a_endp',c:'Arena',t:'Endphase',w:'KORA',x:'Nach 12 Minuten bricht das Schildnetz des Planeten zusammen: Basen heilen sich nicht mehr und nehmen doppelten Schaden. Nach 20 Minuten gewinnt, wessen Basis am besten erhalten ist.'},
 {id:'a_hazard',c:'Arena',t:'Gefahrenzonen',w:'KORA',x:'In den Schluchten brodeln Lava oder Gift. Bodentruppen nehmen Schaden, Gift macht sie zusätzlich verwundbar. Der Preis für die Abkürzung.'},
 {id:'a_skill',c:'Steuerung',t:'Heldenstufen & Skilltree',w:'Waffenmeisterin Okonkwo',x:'Dein Held sammelt Erfahrung: für jeden Abschuss, jeden gebauten und zerstörten Turm, eroberte Außenposten, ausgelöschte Basen und das Hauptlager. Jede Stufe bringt einen Skillpunkt. Vier Äste: Angriff, Überleben und Taktik mit je vier Stufen, dazu ein Fraktions-Ast, der deine Spezialfähigkeit verstärkt. Auf der dritten Stufe von Angriff, Überleben und Taktik musst du dich für eine von zwei Abzweigungen entscheiden – die andere ist dann für dieses Gefecht gesperrt. Bis Stufe 12 gibt es nur 11 Punkte, also kannst du nicht alles lernen. Öffnen: Knopf SKILLS am Heldenporträt oder Taste K.'},
 {id:'a_resp',c:'Steuerung',t:'Respawn',w:'KORA',x:'Fällt dein Held, dauert es eine Weile, bis er zurückkehrt – je höher seine Stufe, desto länger (bis 60 s). Danach wählst du, wo er erscheint: in der Basis oder an einem deiner Außenposten, im Zentrum oder auf den Ruinen einer ausgelöschten Basis, die du übernommen hast. Ohne Held kannst du nicht bauen!'},
 ...Object.keys(SVD).map(k=>({id:'sv_'+k,c:'Steuerung',t:SVD[k].n,w:'KORA',x:SVD[k].d+' Skilltree und Heldenstufen machen die Salve länger und stärker.'})),
 {id:'a_hw',c:'Steuerung',t:'Handwaffe wechseln',w:'Waffenmeisterin Okonkwo',x:'ARES-7, Königin Ixa und Häuptling Grath wechseln an der eigenen Basis die Handwaffe: Basis gedrückt halten und auswählen. ARES-7: Strahlgewehr für Distanz, Rotationskanone für mittlere Distanz, Plasmaklinge für den Nahkampf (mit 35 % mehr Leben). Ixa: Sensenklauen für den Nahkampf (jeder Treffer heilt sie), Dornenwerfer für Distanz (durchschlägt zwei Gegner), Säureschlund als kurzer Kegel, der verlangsamt. Grath: Drachenschlund als Flammenkegel, Knochenspalter für den Nahkampf (trifft breit, 25 % mehr Leben), Schädelmörser für Distanz mit Flächenschaden. Jede Waffe hat ihre eigene Salve.'},
 {id:'a_abil',c:'Steuerung',t:'Spezialfähigkeit & Orbitalschlag',w:'KORA',x:'Jeder Held hat eine eigene Spezialfähigkeit (Knopf am Heldenporträt, Taste Q, Gamepad A). Mit dem Skill Teleport springt der Held an einen sichtbaren Ort (Knopf SPRUNG, Taste F). Der Orbitalschlag (Knopf ORBITAL, dann Ziel antippen) trifft Einheiten und Gebäude der Gegner – alle 55 Sekunden. Ab Heldenstufe 4, 7 und 10 folgt je ein weiterer Einschlag. Auch die Waffensalve von ARES-7 wird mit den Stufen länger und stärker.'},
 ...FK.map(k=>({id:'a_fac_'+k,c:'Fraktionen',t:FA[k].n+' – '+FA[k].r,w:'KORA',fk:k})),
 {id:'en_sc',c:'Einheimische',t:'Cyborg-Drohne',w:'KORA',k:'sc',x:'Billige Fußtruppen des Kollektivs. Kommen in Massen. Ring ROT – Feuer räumt sie ab.'},
 {id:'en_gh',c:'Einheimische',t:'Kollektiv-Ghul',w:'KORA',k:'gh',x:'Halb Leiche, halb Maschine. Ring GRÜN – Toxin zersetzt das tote Fleisch.'},
 {id:'en_br',c:'Einheimische',t:'Brecher-Cyborg',w:'KORA',k:'br',x:'Gepanzerter Koloss mit Zwillingskanonen auf Distanz. Kugeln prallen ab. Ring MAGENTA – Energie schneidet durch.'},
 {id:'en_ru',c:'Einheimische',t:'Vael-Jäger',w:'KORA',k:'ru',x:'Rasend schnelle Läufer. Ring EISBLAU – Kälte macht sie träge. Feuer prallt ab.'},
 {id:'en_sh',c:'Einheimische',t:'Psi-Wächter',w:'KORA',k:'sh',x:'Psi-Schild lenkt Energie ab. Ring GELB – Projektile schlagen durch.'},
 {id:'en_fl',c:'Einheimische',t:'Schwarmflieger',w:'KORA',k:'fl',x:'Fliegt. Nur Türme und Truppen mit Luftabwehr treffen. Ring GELB.'},
 ...AK.map(k=>({id:'a_tw_'+k,c:'Türme',t:{gat:'Schnellfeuer-Turm',roc:'Flächen-Turm',las:'Strahl-Turm',cry:'Puls-Turm',bar:'Kaserne'}[k],w:'Waffenmeisterin Okonkwo',ak:k}))
];
const AKD={gat:'Schnelles Einzelfeuer, trifft auch Flieger.',roc:'Geschosse mit Flächenschaden gegen Bodentruppen. Trifft keine Flieger.',las:'Dauerstrahl, heizt sich auf. Trifft Flieger.',cry:'Pulsiert, verlangsamt alles in Reichweite, auch Flieger.',bar:'Bildet Wächter aus, die Feinde in der Nähe abfangen. Gefallene kommen nach 10 s nach.'};
function cxText(e){if(e.fk){const F=FA[e.fk];return`${F.d} Anführer: ${F.lead}. Held: ${F.hero} (${HWF[e.fk].n}, Spezial: ${ABL[e.fk].n} – ${ABL[e.fk].d}). Truppe: ${F.u.n}, Schwäche ${DT[F.u.wk].n}. Türme: ${AK.map(k=>F.tn[k]+' ('+DT[F.ty[k]].n+')').join(', ')}. STÄRKE: ${F.perk} SCHWÄCHE: ${F.weak}`}
 if(e.ak)return AKD[e.ak]+' Jede Fraktion hat ihre eigene Version: '+FK.map(f=>FA[f].tn[e.ak]+' ('+DT[FA[f].ty[e.ak]].n+')').join(', ')+'. Ab Stufe 3: Ausbau Überladung (+70 % Schaden) oder Präzision (+20 % Reichweite, schnellere Feuerrate).';return e.x}
const cxById=id=>CX.find(e=>e.id===id);
const tipQ=[];let tipOpen=false;
function tip(...ids){if(window.__sim)return;save.seen=save.seen||{};for(const id of ids){if(!cxById(id)||save.seen[id]||save.noTips)continue;save.seen[id]=1;tipQ.push(id)}persist();if(!tipOpen)nextTip()}
function nextTip(){const id=tipQ.shift();if(!id){tipOpen=false;$('tip').style.display='none';return}tipOpen=true;const e=cxById(id);
 $('tipW').textContent=e.w;$('tipT').textContent=e.t;$('tipX').textContent=cxText(e);const ck=e.k?DT[ET[e.k].wk]:e.fk?{c:FA[e.fk].c,n:FA[e.fk].r}:null;$('tipK').innerHTML=ck?`<span style="border-color:${ck.c};color:${ck.c}">${e.k?'Schwäche: ':''}${ck.n}</span>`:'';$('tip').style.display='flex';$('tipN').textContent=tipQ.length?'Weiter ('+tipQ.length+')':'Verstanden'}
$('tipN').onclick=nextTip;$('tipS').onclick=()=>{save.noTips=1;persist();tipQ.length=0;nextTip();toast('Tipps aus – alles bleibt im Archiv nachlesbar.')};
function codex(){show('codex');$('cxQ').value='';renderCodex()}
function renderCodex(){const q=$('cxQ').value.trim().toLowerCase();const cats=[...new Set(CX.map(e=>e.c))];
 $('cxL').innerHTML=cats.map(c=>{const es=CX.filter(e=>e.c===c&&(!q||(e.t+' '+cxText(e)+' '+c).toLowerCase().includes(q)));if(!es.length)return'';return`<h3>${c}</h3>`+es.map(e=>`<button class="cxi" data-id="${e.id}">${e.k?`<i style="background:${DT[ET[e.k].wk].c}"></i>`:e.fk?`<i style="background:${FA[e.fk].c}"></i>`:''}${e.t}${save.seen&&save.seen[e.id]?'':' <small>neu</small>'}</button>`).join('')}).join('')||'<p class="sub">Nichts gefunden.</p>';
 $('cxL').querySelectorAll('.cxi').forEach(b=>b.onclick=()=>{const e=cxById(b.dataset.id);$('cxV').innerHTML=`<small style="color:#b9a998">${e.w}</small><h3 style="margin:4px 0 8px">${e.t}</h3><p style="margin:0">${cxText(e)}</p>`;$('cxL').querySelectorAll('.cxi').forEach(x=>x.classList.toggle('sel',x===b))})}
$('cxQ').oninput=renderCodex;$('bCodex').onclick=codex;$('cxBack').onclick=()=>{if(G&&!G.over){hideAll();G.pause=false;$('bPau').textContent='❚❚'}else menu()};
$('cxTips').onclick=()=>{save.noTips=0;save.seen={};persist();toast('Tipps sind wieder an.')};
$('bHelp').onclick=()=>{if(!G)return;if(!G.net)G.pause=true;$('bPau').textContent='▶';codex()};

/* ========== ARENA: loop ========== */
let last=performance.now(),miniT=0,warT=0;
function frame(now){const t=now/1000;let dt=Math.min(.05,(now-last)/1000);last=now;
 if(G&&G.client){pollPad();keysToCtl();netInput(now);clientStep(dt)}
 else if(G&&((!G.pause&&!tipOpen)||G.net)&&!(G.over&&G.ended&&!G.net)){pollPad();keysToCtl();for(let i=0;i<(G.net?1:G.spd);i++)update(dt);if(G&&G.net)netHostSend(now)}
 if(!G){cam.tx=Math.sin(t*.05)*90;cam.tz=Math.cos(t*.037)*35;cam.z=1.3;cam.ox=cam.oz=0}
 else{const h=G.pl[G.me].hero,b=G.pl[G.me].base,zf=clamp((cam.z-1.3)/1.5,0,1),tx=lerp(WX(h.alive?h.x:b[0]),0,zf),tz=lerp(WZ(h.alive?h.y:b[1]),0,zf),f=Math.min(1,dt*4);cam.tx+=(tx-cam.tx)*f;cam.tz+=(tz-cam.tz)*f;
  if(cam.peekT>0)cam.peekT-=dt;else if(cam.z<1.6&&!G.spec){const q=Math.exp(-dt*2.5);cam.ox*=q;cam.oz*=q}const lim=140*cam.z+(cam.z>1.6||G.spec?2000:0);cam.ox=clamp(cam.ox,-lim,lim);cam.oz=clamp(cam.oz,-lim*.65,lim*.65)}
 const sh=G&&SHAKEOPT()?G.shake:0;placeCam();if(sh){camera.position.x+=R(-sh,sh);camera.position.z+=R(-sh,sh)}
 const pdt=G&&!G.net&&!G.pause&&!tipOpen?dt*G.spd:dt;
 if(L&&!window.__sim){syncLevel(t,pdt);if(G)sync(t,pdt);else{for(let i=0;i<lines.length;i++)lines[i].visible=false}
  if(G&&L.mark.visible){L.mark.scale.setScalar(1+Math.sin(t*6)*.15);const h=G.pl[G.me].hero;if(!h.order&&!G.pl[G.me].pend)L.mark.visible=false}
  if(G){const f=G.pl[G.me].focus;L.fmark.visible=!!(f&&sAlive(f));if(L.fmark.visible){V3(f.x,f.y,1,L.fmark.position);L.fmark.scale.setScalar(f.r/SC*1.1*(1+Math.sin(t*5)*.06));L.fmark.rotation.z=t}}
  if(t-warT>.08){warT=t;if(G)drawWar();else drawWar()}}
 if(!window.__sim){PSA.update(pdt);PSN.update(pdt);if(window.HDX)HDX.frame(t,pdt,G,L);composer.render();drawOv();if(G){updHudLive();if(t-miniT>.12){miniT=t;drawMini()}}}
 requestAnimationFrame(frame)}

/* ========== ARENA: UI ========== */
function hideAll(){document.querySelectorAll('.screen').forEach(s=>s.classList.remove('show'));closePop()}
function show(id){hideAll();$(id).classList.add('show')}
function toast(s,ms=2800){const t=$('toast');t.textContent=s;t.style.opacity=1;clearTimeout(toast.h);toast.h=setTimeout(()=>t.style.opacity=0,ms)}
function updHud(){if(!G)return;const p=G.pl[G.me];$('hS').textContent=p.scrap;$('hX').textContent=p.xen||0;$('hL').textContent=Math.max(0,Math.ceil(p.hp));$('hT').textContent=p.tl+1;
 $('pstrip').innerHTML=G.pl.map(q=>`<div class="ps" style="--c:${OWNC[q.i]};opacity:${q.alive?1:.4}"><b>${q.i===G.me?'Du':q.name}</b><small>${FA[q.fac].n}${G.mode==='team'?' · Team '+(G.team[q.i]+1):''}</small><div class="bar"><i style="width:${q.hp/q.max*100}%;background:${OWNC[q.i]}"></i></div>${q.alive?'':'<em>✖</em>'}</div>`).join('');
 if($('pop').style.display==='block'&&G.sel)refreshPop()}
let hudT=0;
function updHudLive(){const p=G.pl[G.me];if(p.veh){const v=p.veh;$('veh').style.display=v.lvl?'':'none';$('vhT').textContent=v.on?'aus':v.cd>0?Math.ceil(v.cd)+' s':'rufen';$('veh').classList.toggle('on',!!v.on)}if(performance.now()-hudT>400){hudT=performance.now();updHud()}
 $('orbT').textContent=p.orbCd>0?Math.ceil(p.orbCd)+'s':'bereit';$('orb').classList.toggle('on',G.orbMode);$('orb').disabled=p.orbCd>0||!p.alive;
 const h=p.hero;$('hN').textContent=FA[p.fac].hero;$('hLv').textContent=h.alive?'Stufe '+h.lvl:'Rückkehr '+Math.ceil(h.rt)+'s';$('hHp').style.width=(h.alive?h.hp/h.max*100:0)+'%';$('abil').firstChild.textContent=HWA[p.fac]?(svKindA(p)==='veh'&&p.fac!=='st'?p.fac==='kt'?'SÄURE':'SCHÄDEL':SVD[svKindA(p)].b):ABL[p.fac].n.split(' ').pop().toUpperCase().slice(0,9);$('abT').textContent=p.sv?'aktiv':p.abCd>0?Math.ceil(p.abCd)+'s':'bereit';$('abil').disabled=p.abCd>0||!h.alive;
 $('trT').textContent=Math.ceil(p.sqT)+'s';$('bSk').textContent='SKILLS'+(p.pts?' +'+p.pts:'');$('bSk').classList.toggle('on',p.pts>0);
 const tp=has3(p,'m',0);$('tele').style.display=tp?'':'none';if(tp){$('teT').textContent=p.tpCd>0?Math.ceil(p.tpCd)+'s':'bereit';$('tele').disabled=p.tpCd>0||!h.alive;$('tele').classList.toggle('on',!!G.tpMode)}
 $('hXp').style.width=(h.xp/(80+h.lvl*70)*100)+'%';if(G.resp){const r=$('resp');r.querySelector('small').textContent='Automatisch in die Basis in '+Math.ceil(h.rw||0)+' s'}}
function showResp(){G.resp=1;const pts=spawnPts(G.me),r=$('resp');r.innerHTML='<b>Wo soll '+FA[G.pl[G.me].fac].hero+' erscheinen?</b><div class="row">'+pts.map((q,i)=>`<button data-i="${i}">${q.n}</button>`).join('')+'</div><small></small>';r.style.display='block';
 r.querySelectorAll('button').forEach(b=>b.onclick=()=>{const q=spawnPts(G.me)[+b.dataset.i];if(q){if(G.client){act('rs',[+b.dataset.i]);r.style.display='none'}else respawn(G.pl[G.me],q);cam.ox=cam.oz=0}});tip('a_resp')}
function skillScreen(){if(!G||G.over)return;if(!G.net)G.pause=true;$('bPau').textContent='▶';show('skill');renderSkill();tip('a_skill')}
function renderSkill(){const p=G.pl[G.me],h=p.hero;$('skH').textContent=`${FA[p.fac].hero} · Stufe ${h.lvl} · ${p.pts} Skillpunkt${p.pts===1?'':'e'} frei · Stufe 3 jedes Asts: eine von zwei Abzweigungen wählen`;
 const nb=(b,i,n,f)=>{const lv=sk(p,b.k),ch=fkOfS(p,b.k),have=lv>i&&(f==null||ch===f),lost=f!=null&&lv>2&&ch!==f,can=lv===i&&p.pts>0;return`<button class="sn ${have?'have':''} ${lost?'lost':''}" data-b="${b.k}" ${f!=null?`data-f="${f}"`:''} ${can?'':'disabled'}><b>${n[0]}</b><small>${n[1]}</small></button>`};
 const BR=SKT.concat([{k:'f',n:ABL[p.fac].n,c:FA[p.fac].c,s:SKF[p.fac]}]);
 $('skT').innerHTML=BR.map(b=>`<div class="br" style="--c:${b.c}"><h3>${b.n} <em>${sk(p,b.k)}/${skMax(b.k)}</em></h3>${b.s.map((n,i)=>(i?'<i></i>':'')+(Array.isArray(n[0])?`<div class="fork">${nb(b,i,n[0],0)}${nb(b,i,n[1],1)}</div>`:nb(b,i,n))).join('')}</div>`).join('');
 $('skT').querySelectorAll('.sn').forEach(x=>x.onclick=()=>{const f=x.dataset.f!=null?+x.dataset.f:undefined;if(act('ln',f==null?[x.dataset.b]:[x.dataset.b,f])){sfx('build');if(G.client){x.disabled=true;setTimeout(()=>{if($('skill').classList.contains('show'))renderSkill()},450)}else renderSkill()}});
 const st=p.st;$('skS').innerHTML=`Abschüsse ${st.kills} · Türme gebaut ${st.tb} · Türme zerstört ${st.td} · Außenposten ${st.op} · Basen ausgelöscht ${st.bd} · Tode ${st.deaths} · Erfahrung ${st.xp}`+(save.stats?`<br>Gesamt (alle Gefechte): ${save.stats.games} Gefechte · ${save.stats.wins} Siege · ${save.stats.kills} Abschüsse · ${save.stats.td} Türme zerstört · ${save.stats.bd} Basen ausgelöscht`:'')}
$('skX').onclick=()=>{hideAll();G.pause=false;$('bPau').textContent='❚❚'};$('bSk').onclick=skillScreen;
$('tele').onclick=()=>{const p=G&&G.pl[G.me];if(p&&has3(p,'m',0)&&p.tpCd<=0){G.tpMode=!G.tpMode;G.orbMode=false;if(G.tpMode)toast('Ziel für den Sprung antippen (sichtbarer Ort)')}}
// ---------- input ----------
const ptrs=new Map();let gest=null,down=null,lp=null;const sticks={};const keys={};let mouseW=null;
/* Gedrückt halten: gilt überall, auch in den Zonen der Steuerknüppel. Gemerkt wird der Sehstrahl beim Aufsetzen, damit das Ziel stimmt, auch wenn die Kamera nachläuft */
let hd=null;const HTOL=14;
function holdOn(ev,st){clearTimeout(lp);ray.setFromCamera({x:ev.clientX/innerWidth*2-1,y:-(ev.clientY/innerHeight)*2+1},camera);hd={id:ev.pointerId,x:ev.clientX,y:ev.clientY,t:performance.now(),r:ray.ray.clone()};
 lp=setTimeout(()=>{const q=hd;hd=null;if(!q||!G||G.over)return;if(st){const o=sticks[st==='L'?'R':'L'];if(o&&o.mv)return;delete sticks[st];ptrs.delete(q.id)}down=null;ray.ray.copy(q.r);const h=ray.intersectObject(L.terr)[0];ctxMenu(q.x,q.y,h&&[h.point.x*SC+W/2,h.point.z*SC+H/2]);if($('ctx').style.display==='flex')try{navigator.vibrate&&navigator.vibrate(12)}catch(_){}},420)}
function holdOff(id){if(hd&&(id==null||hd.id===id)){clearTimeout(lp);hd=null}}
function ptrReset(){ptrs.clear();delete sticks.L;delete sticks.R;gest=down=null;holdOff()}
addEventListener('blur',ptrReset);
cv.addEventListener('contextmenu',e=>e.preventDefault());
const stickZone=(x,y,pt)=>pt==='touch'&&G&&!G.over&&y>innerHeight*.42?(x<innerWidth*.38?'L':x>innerWidth*.62?'R':null):null;
function worldAt(cx,cy){ray.setFromCamera({x:cx/innerWidth*2-1,y:-(cy/innerHeight)*2+1},camera);const hit=ray.intersectObject(L.terr)[0];return hit?[hit.point.x*SC+W/2,hit.point.z*SC+H/2]:null}
cv.addEventListener('pointerdown',ev=>{cv.setPointerCapture(ev.pointerId);const now=performance.now();
 if(ev.pointerType==='touch'&&ev.isPrimary&&ptrs.size)ptrReset();
 if(ev.button===2){if(G&&!G.over)ctxMenu(ev.clientX,ev.clientY);return}
 const z=stickZone(ev.clientX,ev.clientY,ev.pointerType);
 ptrs.set(ev.pointerId,{x:ev.clientX,y:ev.clientY,sx:ev.clientX,sy:ev.clientY,t:now,stick:z&&!sticks[z]?z:null});const pr=ptrs.get(ev.pointerId);
 if(pr.stick){sticks[pr.stick]={id:ev.pointerId,ox:ev.clientX,oy:ev.clientY,x:ev.clientX,y:ev.clientY,t:now};holdOn(ev,pr.stick);return}
 const free=[...ptrs.values()].filter(p=>!p.stick);
 if(free.length===1){down={x:ev.clientX,y:ev.clientY,moved:false,btn:ev.button,ox:cam.ox,oz:cam.oz,t:now,id:ev.pointerId};if(ev.pointerType!=='mouse'||ev.button===0&&G&&!G.kb)holdOn(ev);else holdOff();
  if(G&&G.kb&&ev.pointerType==='mouse'&&ev.button===0){G.ctl.fire=true;G.ctl.aim=true}}
 if(free.length===2){const[a,b]=free;gest={d:hyp(a.x-b.x,a.y-b.y),z:cam.z,t:now,t0:Math.min(a.t,b.t),mv:0};down=null;holdOff()}});
const wpp=()=>2*cam.fit*cam.z*Math.tan(camera.fov*Math.PI/360)/innerHeight;
cv.addEventListener('pointermove',ev=>{mouseW=[ev.clientX,ev.clientY];if(!ptrs.has(ev.pointerId))return;const pr=ptrs.get(ev.pointerId);pr.x=ev.clientX;pr.y=ev.clientY;
 if(pr.stick){const s=sticks[pr.stick];if(s){s.x=ev.clientX;s.y=ev.clientY;if(!s.mv&&hyp(s.x-s.ox,s.y-s.oy)>HTOL){s.mv=1;holdOff(ev.pointerId)}}return}
 const free=[...ptrs.values()].filter(p=>!p.stick);
 if(free.length===2&&gest){const[a,b]=free,d=hyp(a.x-b.x,a.y-b.y);gest.mv=Math.max(gest.mv,Math.abs(d-gest.d));if(gest.mv>12){cam.z=clamp(gest.z*gest.d/Math.max(d,1),.55,4.2);closePop();if(cam.z>1.3)tip('a_zoom')}}
 else if(down&&down.id===ev.pointerId){const dx=ev.clientX-down.x,dy=ev.clientY-down.y;if(hyp(dx,dy)>(ev.pointerType==='mouse'?9:HTOL)){down.moved=true;holdOff(ev.pointerId)}if(down.moved&&!(G&&G.kb&&G.ctl.fire)){const k=wpp();cam.ox=down.ox-dx*k;cam.oz=down.oz-dy*k*1.25;cam.peekT=1.5}}});
function pUp(ev){const pr=ptrs.get(ev.pointerId),now=performance.now();holdOff(ev.pointerId);
 if(pr&&pr.stick){const s=sticks[pr.stick];if(s&&now-s.t<250&&hyp(s.x-s.ox,s.y-s.oy)<12)tap(s.ox,s.oy);delete sticks[pr.stick];ptrs.delete(ev.pointerId);return}
 if(gest){const free=[...ptrs.values()].filter(p=>!p.stick);if(free.length===2&&now-gest.t<320&&gest.mv<14&&Math.abs(gest.t-gest.t0)<200){resetZoom()}}
 if(down&&down.id===ev.pointerId&&!down.moved&&down.btn===0)tap(ev.clientX,ev.clientY,G&&G.kb&&ev.pointerType==='mouse');
 if(G&&G.kb&&ev.pointerType==='mouse'){G.ctl.fire=false;G.ctl.aim=false}
 ptrs.delete(ev.pointerId);const free=[...ptrs.values()].filter(p=>!p.stick);if(free.length<2)gest=null;if(!free.length)down=null}
cv.addEventListener('pointerup',pUp);cv.addEventListener('pointercancel',ev=>{const pr=ptrs.get(ev.pointerId);if(pr&&pr.stick)delete sticks[pr.stick];ptrs.delete(ev.pointerId);gest=null;down=null;holdOff(ev.pointerId)});
cv.addEventListener('wheel',ev=>{ev.preventDefault();cam.z=clamp(cam.z*(1+Math.sign(ev.deltaY)*.1),.55,4.2);closePop();if(cam.z>1.3)tip('a_zoom')},{passive:false});
function resetZoom(){cam.z=1;cam.ox=cam.oz=0;toast('Standard-Zoom',1000)}
addEventListener('keydown',e=>{if(!G)return;const k=e.key.toLowerCase();if(['w','a','s','d','arrowup','arrowdown','arrowleft','arrowright'].includes(k)){keys[k]=1;if(!G.kb){G.kb=1;tip('a_stick')}e.preventDefault()}
 if(k==='q'||k==='e')act('ab');if(k==='k')skillScreen();if(k==='f')$('tele').click();if(k==='o')$('orb').click();if(k==='t')troopPanel();if(k==='g')garPanel();if(k==='v'){act('vt');tip('a_veh')}if(k==='z')resetZoom();if(k==='escape'){closePop();closeCtx()}});
addEventListener('keyup',e=>{keys[e.key.toLowerCase()]=0});
function keysToCtl(){const c=G.ctl;let mx=0,my=0,ax=0,ay=0,aim=false,fire=false;
 const kx=(keys.d||keys.arrowright?1:0)-(keys.a||keys.arrowleft?1:0),ky=(keys.s||keys.arrowdown?1:0)-(keys.w||keys.arrowup?1:0);if(kx||ky){mx=kx;my=ky}
 if(G.kb&&mouseW){const h=G.pl[G.me].hero,wp=worldAt(mouseW[0],mouseW[1]);if(wp&&c.fire){ax=wp[0]-h.x;ay=wp[1]-h.y;aim=true;fire=true}}
 const L2=sticks.L,R2=sticks.R;if(L2){const dx=L2.x-L2.ox,dy=L2.y-L2.oy,d=hyp(dx,dy);if(L2.mv&&d>8){mx=dx/Math.max(55,d);my=dy/Math.max(55,d)}}
 if(R2){const dx=R2.x-R2.ox,dy=R2.y-R2.oy,d=hyp(dx,dy);if(d>14){ax=dx;ay=dy;aim=true;fire=true}}
 if(pad){if(Math.abs(pad.mx)+Math.abs(pad.my)>.25){mx=pad.mx;my=pad.my}if(hyp(pad.ax,pad.ay)>.3||pad.fire){ax=pad.ax||Math.cos(G.pl[G.me].hero.a);ay=pad.ay||Math.sin(G.pl[G.me].hero.a);aim=true;fire=pad.fire||hyp(pad.ax,pad.ay)>.6}}
 c.mx=mx;c.my=my;c.ax=ax;c.ay=ay;c.aim=aim;if(!G.kb||!c.fire||aim)c.fire=fire||(G.kb&&c.fire&&aim);if(R2||L2)tip('a_stick')}
let pad=null,padPrev=[];
function pollPad(){const gp=navigator.getGamepads?[...navigator.getGamepads()].find(g=>g&&g.connected):null;if(!gp){pad=null;return}
 const ax=i=>Math.abs(gp.axes[i]||0)>.18?gp.axes[i]:0,bt=i=>gp.buttons[i]&&gp.buttons[i].pressed,edge=i=>bt(i)&&!padPrev[i];
 pad={mx:ax(0),my:ax(1),ax:ax(2),ay:ax(3),fire:bt(7)||bt(5)};if(!G.padSeen){G.padSeen=1;toast('Gamepad erkannt: linker Stick laufen, rechter Stick zielen, Trigger feuern');tip('a_stick')}
 if(edge(0))act('ab');if(edge(1)){const h=G.pl[G.me].hero;act('or',[h.x+Math.cos(h.a)*200,h.y+Math.sin(h.a)*200])}if(edge(3))resetZoom();if(edge(2))troopPanel();
 if(bt(4))cam.z=clamp(cam.z*1.02,.55,4.2);if(bt(6))cam.z=clamp(cam.z/1.02,.55,4.2);padPrev=gp.buttons.map(b=>b.pressed)}
function drawSticks(){if(hd){const k=clamp((performance.now()-hd.t-130)/290,0,1);if(k>0){ox.globalAlpha=.8;ox.strokeStyle='#ffc15a';ox.lineWidth=4;ox.beginPath();ox.arc(hd.x,hd.y,38,-Math.PI/2,-Math.PI/2+k*Math.PI*2);ox.stroke();ox.globalAlpha=1}}for(const k of['L','R']){const s=sticks[k];if(!s)continue;ox.globalAlpha=.55;ox.strokeStyle=k==='L'?'#5ae0ff':'#ff4a3a';ox.lineWidth=3;ox.beginPath();ox.arc(s.ox,s.oy,55,0,7);ox.stroke();
 const dx=s.x-s.ox,dy=s.y-s.oy,d=hyp(dx,dy),m=Math.min(55,d);ox.fillStyle=ox.strokeStyle;ox.beginPath();ox.arc(s.ox+(d?dx/d*m:0),s.oy+(d?dy/d*m:0),22,0,7);ox.fill();ox.globalAlpha=1}
 if(mobile&&G&&!G.over&&!sticks.L&&!sticks.R&&G.t<40){ox.globalAlpha=.25;ox.strokeStyle='#fff';ox.lineWidth=2;for(const[x,y]of[[innerWidth*.14,innerHeight*.78],[innerWidth*.86,innerHeight*.78]]){ox.beginPath();ox.arc(x,y,46,0,7);ox.stroke()}ox.globalAlpha=1}}
$('mini').addEventListener('pointerdown',ev=>{ev.stopPropagation();ev.preventDefault();if(!G||G.over)return;const r=$('mini').getBoundingClientRect();moveHero((ev.clientX-r.left)/r.width*W,(ev.clientY-r.top)/r.height*H);closePop()});
function moveHero(x,y){const h=G.pl[G.me].hero;if(!h.alive)return;act('mv',[x,y]);h.hx=clamp(x,30,W-30);h.hy=clamp(y,30,H-30);h.order=1;h.tg=null;V3(h.hx,h.hy,.4,L.mark.position);L.mark.visible=true;sfx('build')}
function pickAt(x,y){const me=G.me;let best=null,bd=1e9;
 for(const tw of G.tw){const d=hyp(tw.x-x,tw.y-y);if(d<34&&d<bd&&(tw.vis||tw.own===me)){bd=d;best={k:'tw',ref:tw}}}if(best)return best;
 for(const o of L.ops){const d=hyp(o.x-x,o.y-y);if(d<(o.c?110:60)&&d<bd){bd=d;best={k:'op',ref:o}}}return best}
function tap(cx,cy,noMove){if(!G||G.over)return;closeCtx();
 for(const b of G.badges)if(hyp(cx-b.x,cy-b.y)<b.r){toast(b.info,4500);return}
 const wp=worldAt(cx,cy);if(!wp){closePop();return}const[x,y]=wp;
 if(G.orbMode){G.orbMode=false;act('or',[x,y]);return}if(G.tpMode){G.tpMode=false;if(!visible(x,y)){toast('Nur an sichtbare Orte');return}act('tp',[x,y]);return}
 const p=pickAt(x,y);if(p){if(p.k==='tw'&&p.ref.own===G.me){openPop({k:'tw',ref:p.ref,x:p.ref.x,y:p.ref.y});return}if(p.k==='op'){openPop({k:'op',ref:p.ref,x:p.ref.x,y:p.ref.y});return}}
 if($('pop').style.display==='block'){closePop();return}
 if(!noMove)moveHero(x,y)}
// ---------- context menu ----------
function closeCtx(){$('ctx').style.display='none'}
function ctxMenu(cx,cy,wq){if(!G||G.over||!G.pl[G.me].alive)return;closePop();const wp=wq||worldAt(cx,cy);if(!wp)return;const[x,y]=wp,me=G.pl[G.me],items=[];tip('a_ctx');
 let node=-1,nd=90;NODES.forEach((q,i)=>{const d=hyp(q[0]-x,q[1]-y);if(d<nd&&!(i<4&&hostile(i,G.me)&&G.pl[i].alive)){nd=d;node=i}});
 if(node>=0)items.push([`⑂ Abzweigung einstellen – ${node<4?(node===G.me?'deine Basis':'Basis '+G.pl[node].name):NN[node]}`,()=>openPop({k:'node',n:node,x:NODES[node][0],y:NODES[node][1]})]);
 let hs=null;for(const s of structs()){if(!hostile(G.me,s.own)||!visible(s.x,s.y))continue;if(hyp(s.x-x,s.y-y)<s.r+30)hs=s}
 if(hs){const nm=hs.k==='tw'?tName(hs.ref)+' von '+G.pl[hs.own].name:hs.k==='base'?'Basis von '+hs.ref.name:hs.ref.st==='hive'?'Hauptlager':hs.ref.name;
  items.push([`⊕ Angriffsziel: ${nm}`,()=>{act('fo',focusKey(hs));me.focus=hs;tip('a_focus');toast('Alle Truppen greifen '+nm+' an!')}])}
 if(me.focus)items.push(['✕ Angriffsziel aufheben',()=>{act('fo',[null]);me.focus=null;toast('Angriffsziel aufgehoben')}]);
 const pk=pickAt(x,y);if(pk&&pk.k==='op'&&(pk.ref.st==='site'||pk.ref.st==='ruin')){const o=pk.ref,c=o.c?CPR:o.st==='site'?OPC:OPR;items.push([`⬢ ${o.name} ${o.st==='site'?'errichten':'wieder aufbauen'} · ${c}`,()=>sendClaim(o)])}
 if(pk&&pk.k==='tw'&&pk.ref.own===G.me)items.push(['⚙ Turm öffnen',()=>openPop({k:'tw',ref:pk.ref,x:pk.ref.x,y:pk.ref.y})]);
 const vn=L.veins.find(v=>hyp(v.x-x,v.y-y)<70&&v.seen);if(vn){if(vn.dr&&G.tw.includes(vn.dr))items.push([`⛏ Bohrturm von ${vn.dr.own===G.me?'dir':G.pl[vn.dr.own].name}`,()=>openPop({k:'tw',ref:vn.dr,x:vn.x,y:vn.y}),vn.dr.own!==G.me]);else{const e=drillErr(vn,G.me);items.push([e?'⛏ Bohrturm: '+e:`⛏ Xenit-Bohrturm bauen · ${DRC}${vn.rich?' (reiche Ader)':''}`,()=>{act('dr',[vn.id]);updHud()},!!e])}}
 const err=siteErr(x,y,G.me);items.push([err?`▣ Hier kein Bau: ${err}`:'▣ Turm hier bauen',()=>openPop({k:'site',x,y}),!!err]);
 items.push(['➜ Held hierhin',()=>moveHero(x,y)]);
 {const v=me.veh;if(hyp(x-me.base[0],y-me.base[1])<300)items.push(['⛟ Garage – Fahrzeug wechseln',garPanel]);
  if(v.lvl)items.push([v.on?'⇩ Aussteigen':v.cd>0?`⇧ Fahrzeug in Reparatur (${Math.ceil(v.cd)} s)`:'⇧ Fahrzeug rufen & einsteigen',()=>{act('vt');tip('a_veh')},!v.on&&v.cd>0])}
 if(HWA[me.fac]&&hyp(x-me.base[0],y-me.base[1])<300){const h=me.hero,nah=h.alive&&hyp(h.x-me.base[0],h.y-me.base[1])<=BR+60;for(const k of HWA[me.fac])if(k!==hwOf(me))items.push([`⚔ ${HWS[k].n} ausrüsten (${HWD[k]})${nah?'':' (Held muss zur Basis)'}`,()=>{act('hw',[k]);tip('a_hw')},!nah||!!me.sv])}
 if(me.orbCd<=0)items.push(['✹ Orbitalschlag hier',()=>act('or',[x,y])]);
 items.push(['☰ Truppen & Aufrüstung',troopPanel]);
 const c=$('ctx');c.innerHTML=items.map((it,i)=>`<button data-i="${i}" ${it[2]?'disabled':''}>${it[0]}</button>`).join('');c.querySelectorAll('button').forEach(b=>b.onclick=()=>{closeCtx();items[+b.dataset.i][1]()});
 c.style.display='flex';const r=c.getBoundingClientRect();c.style.left=clamp(cx+12,8,innerWidth-r.width-8)+'px';c.style.top=clamp(cy-r.height/2,56,innerHeight-r.height-8)+'px';
 V3(x,y,.4,L.mark.position);L.mark.visible=true;setTimeout(()=>{if(!G.pl[G.me].hero.order)L.mark.visible=false},600)}
function sendClaim(o){const me=G.pl[G.me],h=me.hero,c=o.c?CPR:o.st==='site'?OPC:OPR;if(me.scrap<c){toast('Zu wenig Schrott ('+c+')');return}if(!h.alive){toast('Dein Held ist gefallen');return}
 act('cl',[L.ops.indexOf(o)]);if(hyp(h.x-o.x,h.y-o.y)<130){closePop();return}if(!G.client)me.pend=o;h.hx=o.x;h.hy=o.y;h.order=1;V3(o.x,o.y,.4,L.mark.position);L.mark.visible=true;toast(FA[me.fac].hero+' marschiert los – der Außenposten wird bei Ankunft errichtet.')}
// ---------- popups ----------
function garPanel(){const me=G.pl[G.me],h=me.hero;if(!h.alive||!me.alive)return;if(hyp(h.x-me.base[0],h.y-me.base[1])>290){G.garPend=1;moveHero(me.base[0]+(h.x>me.base[0]?70:-70),me.base[1]+20);toast(FA[me.fac].hero+' kehrt zur Garage zurück …');return}tip('a_garage');openPop({k:'gar',x:me.base[0],y:me.base[1]})}
function closePop(){$('pop').style.display='none';if(G){G.sel=null;G.pick=null}if(L&&L.ring)L.ring.visible=false}
function showRing(s,r){if(!r){L.ring.visible=false;return}V3(s.x,s.y,.6,L.ring.position);L.ring.scale.setScalar(r/SC);L.ring.visible=true}
const opbT=o=>{const B=OPB[o.bo];return B?`<div class="hg" style="color:${B.c}">${B.i} ${B.n}: ${B.a}</div>`:''};
function openPop(s){$('toast').style.opacity=0;G.sel=s;G.pick=null;refreshPop();const p=$('pop');p.style.display='block';const[sx,sy]=toScr(s.x,s.y,2),r=p.getBoundingClientRect();
 let left=sx+34,top=sy-r.height/2;if(left+r.width>innerWidth-8)left=sx-34-r.width;left=clamp(left,8,innerWidth-r.width-8);top=clamp(top,60,innerHeight-r.height-8);p.style.left=left+'px';p.style.top=top+'px'}
const vsT=ty=>`<b style="color:${DT[ty].c}">■ ${DT[ty].n}</b>`;
function refreshPop(){const s=G.sel;if(!s)return;const p=$('pop'),me=G.pl[G.me],F=FA[me.fac];
 if(s.k==='node'){showRing(s,0);const n=s.n,w=splitW(G.me,n),es=outE(n);tip('a_split');const sum=es.reduce((a,e)=>a+w[e],0)||1;
  const lab=e=>{const t=other(e,n);return t<4?(t===G.me?'→ zurück zur eigenen Basis':'→ Basis von '+G.pl[t].name+(G.pl[t].alive?'':' (zerstört)')):t===4?'→ Zentrum':t<=8?'→ Gabelung von '+(t-5===G.me?'dir':G.pl[t-5].name):'→ '+NN[t]};
  p.innerHTML=`<h3>Abzweigung: ${n<4?'Basis':NN[n]}</h3><p class="d" style="min-height:0">Wie viel Prozent deiner ankommenden Truppen laufen wohin weiter?</p>${es.map(e=>`<div class="sl"><span>${lab(e)}${EDGES[e].k==='flank'?' <small>(Schlucht)</small>':''}</span><input type="range" min="0" max="100" step="5" value="${w[e]}" data-e="${e}"><b>${Math.round(w[e]/sum*100)}%</b></div>`).join('')}<div class="row" style="margin-top:6px"><button id="pDef">Standard</button></div>`;
  p.querySelectorAll('input').forEach(i=>i.oninput=()=>{me.split[n]=me.split[n]||{};for(const e of es)me.split[n][e]=me.split[n][e]??w[e];me.split[n][+i.dataset.e]=+i.value;clearTimeout(refreshPop.sp);refreshPop.sp=setTimeout(()=>act('sp',[n,me.split[n]]),150);const ww=splitW(G.me,n),sm=es.reduce((a,e)=>a+ww[e],0)||1;p.querySelectorAll('.sl b').forEach((b,j)=>b.textContent=Math.round(ww[es[j]]/sm*100)+'%')});
  p.querySelector('#pDef').onclick=()=>{delete me.split[n];act('sp',[n,null]);refreshPop()};return}
 if(s.k==='gar'){const v=me.veh,T=VEHF[me.fac],ht=garHTML(T,v,V=>V.w?V.w.n+(V.m?' und '+(V.m.n||'Granatwerfer'):''):'Handwaffe',l=>VC[l],l=>me.scrap>=VC[l][0]&&(me.xen||0)>=VC[l][1]);showRing(s,0);if(p.querySelector('.gar')&&refreshPop.gh===ht)return;refreshPop.gh=ht;p.innerHTML=ht;
  p.querySelectorAll('[data-gv]').forEach(b=>b.onclick=()=>{const l=+b.dataset.gv;if(l===v.lvl)act('vt');else act('vg',[l]);tip('a_veh');if(T[l].sh)tip('a_shield');closePop()});p.querySelectorAll('[data-gb]').forEach(b=>b.onclick=()=>{act('vb');sfx('build');b.disabled=true;setTimeout(updHud,G.client?400:30)});return}
 if(s.k==='op'){const o=s.ref,c=o.c?CPR:o.st==='site'?OPC:OPR;showRing(o,o.c?SRC:SRO);
  if(o.st==='hive'){p.innerHTML=`<h3>Hauptlager: ${L.nat}</h3><div class="stats"><span>Panzerung: ${Math.ceil(o.hp)}/${o.max}</span><span>Welle alle 24 s</span></div><p class="d">Gelenkt von ${L.natL}. Wer den letzten Treffer landet, übernimmt das Zentrum. Halte gedrückt (Rechtsklick), um es als Angriffsziel zu markieren.</p>`;return}
  if(o.st==='on'){p.innerHTML=`<h3>${o.name}</h3><div class="stats"><span style="color:${OWNC[o.own]}">Besitzer: ${o.own===G.me?'Du':G.pl[o.own].name}</span><span>Integrität: ${Math.ceil(o.hp)}/${o.max}</span><span>+${o.c?3:o.bo==='scr'?2.7:1.2} Schrott/s</span></div>${opbT(o)}<p class="d">${o.own===G.me?'Versorgt Türme im Umkreis. Steht dein Held daneben, repariert er ihn.':'Feindlich! Gedrückt halten → als Angriffsziel markieren.'}</p>`;return}
  const h=me.hero,near=h.alive&&hyp(h.x-o.x,h.y-o.y)<130;
  p.innerHTML=`<h3>${o.st==='site'?o.name+' errichten':o.name+' – zerstört'}</h3>${opbT(o)}<p class="d">${o.c?'Das Zentrum! Riesiges Versorgungsnetz und +3 Schrott/s – aber jeder will es haben.':'Erweitert dein Versorgungsnetz (dort kannst du Türme bauen), lichtet den Nebel, +1,2 Schrott/s.'} Dein Held muss dafür vor Ort sein.</p><button id="pO" style="width:100%;margin-top:8px" ${me.scrap<c?'disabled':''}>${near?'Errichten':'Held hinschicken & errichten'} – <span class="cost">${c}</span></button>`;
  p.querySelector('#pO').onclick=()=>{sendClaim(o);closePop()};return}
 if(s.k==='site'){const err=siteErr(s.x,s.y,G.me),pk=G.pick;showRing(s,pk?AT[pk].range*F.tr:0);
  p.innerHTML=`<h3>Turm bauen</h3>${err?`<div class="hg" style="color:#ff6a5a">${err}</div>`:''}<div class="g">${AK.map(k=>`<button class="tb ${pk===k?'sel':''}" data-k="${k}" ${me.scrap<AT[k].cost||err?'disabled':''}><i style="--c:${DT[F.ty[k]].c}"></i><span>${F.tn[k]}</span><span class="cost">${AT[k].cost}</span></button>`).join('')}</div><p class="d">${pk?AKD[pk]+'<br>'+vsT(F.ty[pk])+(AT[pk].air?' · trifft Flieger':'')+'<br><b>Nochmal tippen zum Bauen.</b>':'Turm wählen, dann nochmal tippen. Die Farbe zeigt die Schadensart.'}</p>`;
  p.querySelectorAll('.tb').forEach(b=>b.onclick=()=>{const k=b.dataset.k;if(G.pick===k){if(act('bd',[s.x,s.y,k]))closePop();updHud()}else{G.pick=k;refreshPop()}});return}
 if(s.ref&&s.ref.type==='dri'){const tw=s.ref,v=L.veins[tw.vein];showRing(tw,0);p.innerHTML=`<h3>Xenit-Bohrturm${v&&v.rich?' (reiche Ader)':''}</h3>${tw.on?'':'<div class="hg" style="color:#ff6a5a">⚡ Ohne Versorgung – fördert nicht!</div>'}<div class="stats"><span>Förderung: 1 ✦ / ${v&&v.rich?4.5:7} s</span><span>Integrität: ${Math.ceil(tw.hp)}/${tw.max}</span></div><p class="d">Xenit ✦ bezahlt Turm-Spezialisierungen (${XB} ✦) und Truppenstufen ab 4 (${XT} ✦). Steht dein Held daneben, repariert er den Bohrer. Jeder Bohrturm, der bis zum Ende steht, bringt 1 Relikt.</p><div class="row"><button id="pS">Verkaufen +${Math.round(tw.spent*.6)}</button></div>`;p.querySelector('#pS').onclick=()=>{act('sl',[tw.id]);closePop();updHud()};return}
 const tw=s.ref,st=tStats(tw),T=AT[tw.type],uc=tw.lvl<3?Math.round(T.cost*(tw.lvl===1?.75:1.1)):0,bc=Math.round(T.cost*1.8),sell=Math.round(tw.spent*.6);showRing(tw,st.range);
 const rate=tw.type==='las'?'Dauerstrahl':tw.type==='bar'?'Wächter':(1/st.rate).toFixed(1)+'/s';
 p.innerHTML=`<h3>${tName(tw)} ${tw.br!=null?'– '+['Überladung','Präzision'][tw.br]:'Stufe '+tw.lvl}</h3>${tw.on?'':'<div class="hg" style="color:#ff6a5a">⚡ Ohne Versorgung!</div>'}<div class="stats"><span>Schaden: ${st.dmg.toFixed(0)}${tw.type==='las'?'/s':''}</span><span>Reichweite: ${st.range.toFixed(0)}</span><span>Feuerrate: ${rate}</span><span>Integrität: ${Math.ceil(tw.hp)}/${Math.ceil(tw.max)}</span></div><div style="font-size:12px;margin-bottom:6px">${vsT(st.ty)}${st.air?' · trifft Flieger':''}</div>
 ${tw.lvl<3?`<button id="pU" style="width:100%" ${me.scrap<uc?'disabled':''}>Aufrüsten auf Stufe ${tw.lvl+1} – <span class="cost">${uc}</span></button>`:tw.br==null?`<div class="brs"><button data-b="0" ${me.scrap<bc||(me.xen||0)<XB?'disabled':''}><b>Überladung</b><br>+70 % Schaden<br><span class="cost">${bc}</span> + <span style="color:#3fffc8">✦${XB}</span></button><button data-b="1" ${me.scrap<bc||(me.xen||0)<XB?'disabled':''}><b>Präzision</b><br>+20 % Reichweite, schneller${tw.type==='las'?', Strahl springt':''}<br><span class="cost">${bc}</span> + <span style="color:#3fffc8">✦${XB}</span></button></div>${(me.xen||0)<XB?'<p class="d" style="color:#3fffc8">Spezialisierungen kosten Xenit ✦ – bau einen Bohrturm auf einer leuchtenden Ader.</p>':''}`:'<p class="d">Voll ausgebaut.</p>'}
 <div class="row" style="margin-top:6px"><button id="pS">Verkaufen +${sell}</button></div>`;
 const u=p.querySelector('#pU');if(u)u.onclick=()=>{act('up',[tw.id,null]);if(G.client)u.disabled=true;updHud()};p.querySelectorAll('[data-b]').forEach(b=>b.onclick=()=>{act('up',[tw.id,+b.dataset.b]);if(G.client)b.disabled=true;updHud()});p.querySelector('#pS').onclick=()=>{act('sl',[tw.id]);closePop();updHud()}}
function troopPanel(){if(!G||G.over)return;closeCtx();if(!G.net)G.pause=true;$('bPau').textContent='▶';show('tpan');renderTroops()}
function renderTroops(){const me=G.pl[G.me],F=FA[me.fac],st=uStats(me.fac,me.tl),c=Math.round(120*(me.tl+1)*(F.uc||1));tip('a_troops');
 const foes=G.pl.filter(q=>q.alive&&hostile(G.me,q.i));
 $('tpB').innerHTML=`<div class="up"><b>${F.u.n} · Stufe ${me.tl+1}</b><p>${F.u.n0} pro Trupp, alle 16 s · Leben ${st.hp.toFixed(0)} · Schaden ${st.dmg.toFixed(0)} · Reichweite ${st.rng} · Fern ${Math.round(st.fm*100)} % · Nah ${Math.round(st.nm*100)} %${st.ch?' (stürmt)':''} · ${vsT(st.ty)} · Schwäche ${vsT(st.wk)}</p>
  <p>Dazu im Wechsel: 2 × ${SPC[me.fac].fl} (Flieger, Raketentürme treffen sie nicht) oder 1 × ${SPC[me.fac].md} (heilt ${cStats(me.fac,me.tl,'md').heal.toFixed(0)} Leben pro Sekunde).</p>
  <button id="tU" ${me.tl>=6||me.scrap<c||(me.xen||0)<troopX(me)?'disabled':''}>${me.tl>=6?'Maximal':'Aufrüsten – '+c+' Schrott'+(troopX(me)?' + ✦'+troopX(me)+' Xenit':'')}</button></div>
  <div class="up"><b>Wohin laufen sie?</b><p>Standard: Hauptstraße → Gabelung → Zentrum → gleichmäßig zu allen Gegnern. Schnellwahl für das Zentrum und deine Basis:</p><div class="row">
  <button data-q="c">Alle durch die Mitte</button>${foes.map(q=>`<button data-q="${q.i}" style="border-color:${OWNC[q.i]}">Fokus ${q.name}</button>`).join('')}<button data-q="fl">Halb über die Schluchten</button></div>
  <p>Feiner: gedrückt halten auf einem Knotenpunkt (Basis, Gabelung, Zentrum, Schlucht) → „Abzweigung einstellen“.</p></div>
  <div class="up"><b>Angriffsziel</b><p>${me.focus&&sAlive(me.focus)?'Aktiv: '+(me.focus.k==='tw'?tName(me.focus.ref):me.focus.k==='base'?'Basis von '+me.focus.ref.name:me.focus.ref.st==='hive'?'Hauptlager':me.focus.ref.name):'Keins. Gedrückt halten auf ein feindliches Gebäude → „Angriffsziel“.'}</p>${me.focus?'<button id="tF">Aufheben</button>':''}</div>`;
 $('tU').onclick=()=>{if(me.scrap>=c&&me.tl<6&&act('tl')){sfx('build');if(G.client){$('tU').disabled=true;setTimeout(()=>{if($('tpan').classList.contains('show'))renderTroops()},450)}else renderTroops();updHud()}};const f=$('tF');if(f)f.onclick=()=>{act('fo',[null]);me.focus=null;renderTroops()};
 $('tpB').querySelectorAll('[data-q]').forEach(b=>b.onclick=()=>{const q=b.dataset.q;me.split={};if(q==='fl'){const o={};for(const e of outE(G.me)){const t=other(e,G.me);o[e]=EDGES[e].k==='lane'?50:foes.some(f=>NB_(t).includes(f.i))?25:0}me.split[G.me]=o}
  else if(q!=='c'){const o={};for(const e of outE(4)){const j=other(e,4)-5;o[e]=j===+q?100:0}me.split[4]=o}act('sx',[me.split]);toast('Marschbefehl geändert');renderTroops()})}
$('tpX').onclick=()=>{hideAll();G.pause=false;$('bPau').textContent='❚❚'};
addEventListener('pointerdown',ev=>{if(window.__autoFs||ev.pointerType!=='touch')return;window.__autoFs=1;const d=document,e=d.documentElement,f=e.requestFullscreen||e.webkitRequestFullscreen;if(d.fullscreenElement||d.webkitFullscreenElement||!f||matchMedia('(display-mode: fullscreen)').matches)return;try{const r=f.call(e,{navigationUI:'hide'});if(r&&r.catch)r.catch(()=>{})}catch(_){}},true);
$('bTroop').onclick=troopPanel;$('veh').onclick=()=>{act('vt');tip('a_veh')};
addEventListener('pointerdown',ev=>{if(!G)return;const t=ev.target,inn=id=>{const e=$(id);return e&&e.contains(t)};if($('pop').style.display==='block'&&!inn('pop')&&!inn('ctx'))closePop();if($('ctx').style.display==='flex'&&!inn('ctx'))closeCtx()},true);
$('orb').onclick=()=>{const p=G&&G.pl[G.me];if(p&&p.orbCd<=0){G.orbMode=!G.orbMode;if(G.orbMode)toast('Ziel für den Orbitalschlag antippen');tip('a_abil')}};
$('abil').onclick=()=>{if(G&&!act('ab'))toast('Keine Ziele in der Nähe');tip('a_abil')};
$('bSpd').onclick=()=>{G.spd=G.spd===1?2:G.spd===2?3:1;$('bSpd').textContent=G.spd+'×'};
$('bPau').onclick=()=>{G.pause=!G.pause;$('bPau').textContent=G.pause?'▶':'❚❚'};
$('bFs').onclick=()=>{const d=document,el=d.documentElement;if(d.fullscreenElement||d.webkitFullscreenElement){(d.exitFullscreen||d.webkitExitFullscreen).call(d);return}const f=el.requestFullscreen||el.webkitRequestFullscreen;if(!f){toast('Vollbild wird hier nicht unterstützt – im Browser-Menü „Zum Startbildschirm hinzufügen“ startet das Spiel randlos.',4500);return}try{const r=f.call(el,{navigationUI:'hide'});if(r&&r.catch)r.catch(()=>toast('Vollbild wurde vom Browser abgelehnt. Tipp: Seite direkt im Browser öffnen (nicht in der Vorschau) oder zum Startbildschirm hinzufügen.',5000));if(screen.orientation&&screen.orientation.lock)screen.orientation.lock('landscape').catch(()=>{})}catch(e){toast('Vollbild nicht möglich in dieser Ansicht.')}};
$('bGear').onclick=()=>{const o=$('tBtns').classList.toggle('open');$('bGear').classList.toggle('on',o)};
setupFxOpts();
$('bZoom').onclick=resetZoom;
$('bMen').onclick=()=>{if(G&&G.net){netLeave()}else G.pause=true;menu()};
// ---------- menu / lobby / end ----------
function menu(){if(G&&G.net&&NET.role)netLeave();for(const id of['top','bot','heroP','mini','pstrip'])$(id).style.display='none';closeCtx();if(G)while(entG.children.length)entG.remove(entG.children[0]);G=null;if(!L)buildArena(0);show('menu')}
let LB=save.ar||{map:0,mode:'ffa',slots:[{fac:'st'},{fac:'kt'},{fac:'sk'},{fac:'lu'}]};
function lobby(){show('lobby');renderLobby()}
function renderLobby(){if(!$('lobby').classList.contains('show'))return;const m=['ffa','team','coop'],mn={ffa:'Jeder gegen jeden',team:'2 gegen 2 (West gegen Ost)',coop:'Koop gegen die Einheimischen'};
 const cl=NET.role==='lobbyclient',ho=NET.role==='lobbyhost',mi=cl&&NET.slots?NET.slots.findIndex(q=>q.peer===NET.myPeer):-1;if(cl){LB.map=NET.hostMap;LB.mode=NET.hostMode;if(NET.slots)NET.slots.forEach((q,i)=>{if(q.f)LB.slots[i].fac=q.f})}
 const who=i=>{if(cl){const q=NET.slots&&NET.slots[i];if(!q)return'…';if(i===mi)return'Du';return q.k==='h'?escH(q.n||'Mitspieler'):q.k==='o'?'Wartet auf Mitspieler …':'KI'}if(ho){const q=NET.slots[i];return i===0?'Du':q.k==='h'?escH(q.n||'Mitspieler'):q.k==='o'?'Wartet auf Mitspieler …':'KI'}return i===0?'Du':'Platz '+(i+1)+' · KI'};
 const canF=i=>cl?i===mi:ho?NET.slots[i].k!=='h'||i===0:true;
 $('lbM').innerHTML=AMAPS.map((a,i)=>`<button class="lv ${LB.map===i?'sel':''}" ${cl?'disabled':''} data-m="${i}" style="--g:${i?'linear-gradient(135deg,#8ab6c8,#0c1a26)':'linear-gradient(135deg,#ff6a20,#2a1a14)'}"><b>${a.n}</b><small>Hauptlager: ${a.nat}</small><small>${a.d}</small></button>`).join('');
 $('lbG').innerHTML=m.map(k=>`<button data-g="${k}" class="${LB.mode===k?'sel':''}" ${cl?'disabled':''}>${mn[k]}</button>`).join('');
 $('lbS').innerHTML=LB.slots.map((s,i)=>`<div class="slot" style="--c:${OWNC[i]}"><div class="row" style="justify-content:space-between"><b>${who(i)}</b>${ho&&i>0&&NET.slots[i].k!=='h'?`<button class="sw" data-sw="${i}">${NET.slots[i].k==='o'?'→ KI':'→ Mitspieler'}</button>`:''}<small>${['Südwest','Nordwest','Nordost','Südost'][i]}${LB.mode==='team'?' · Team '+(i<2?1:2):''}</small></div>
  <div class="fs">${FK.map(k=>`<button data-s="${i}" data-f="${k}" ${canF(i)?'':'disabled'} class="${s.fac===k?'sel':''}" style="--fc:${FA[k].c}">${FA[k].n}</button>`).join('')}</div><p class="sub" style="margin:4px 0 0;font-size:13px">${FA[s.fac].r} · ${FA[s.fac].perk}</p></div>`).join('');
 $('lbM').querySelectorAll('[data-m]').forEach(b=>b.onclick=()=>{LB.map=+b.dataset.m;if(ho)netPushLobby();renderLobby()});$('lbG').querySelectorAll('[data-g]').forEach(b=>b.onclick=()=>{LB.mode=b.dataset.g;if(ho)netPushLobby();renderLobby()});
 $('lbS').querySelectorAll('[data-s]').forEach(b=>b.onclick=()=>{const i=+b.dataset.s;LB.slots[i].fac=b.dataset.f;if(cl){NET.myFac=b.dataset.f;NET.room.presence({j:{n:myNick(),f:b.dataset.f}}).catch(()=>{})}if(ho)netPushLobby();renderLobby()});
 $('lbS').querySelectorAll('[data-sw]').forEach(b=>b.onclick=()=>{const q=NET.slots[+b.dataset.sw];q.k=q.k==='o'?'ai':'o';q.peer='';q.n='';netPushLobby();renderLobby()});
 const open=ho?NET.slots.filter(q=>q.k==='o').length:0;$('lbGo').style.display=cl?'none':'';$('lbGo').textContent=ho?(open?`Warte auf ${open} Mitspieler …`:'Alle bereit – Start ▸'):'Alle bereit – Start ▸';$('lbGo').disabled=!!open;$('lbR').style.display=cl?'none':'';renderNet()}
$('lbGo').onclick=async()=>{const b=$('lbGo');if(b.dataset.w)return;b.dataset.w=1;const tx=b.textContent;b.textContent='Welt lädt …';if(NET.role!=='lobbyhost'){save.ar=LB;persist()}await prepArena(LB);b.textContent=tx;delete b.dataset.w;if(!$('lobby').classList.contains('show'))return;if(NET.role==='lobbyhost'){if(!NET.slots.some(q=>q.k==='o'))netStart();return}newArena(JSON.parse(JSON.stringify(LB)))};$('lbBack').onclick=()=>{if(NET.role)netLeave();menu()};$('lbR').onclick=()=>{LB.slots.forEach((s,i)=>{if(i&&(!NET.slots||NET.slots[i].k!=='h'))s.fac=FK[Math.random()*5|0]});if(NET.role==='lobbyhost')netPushLobby();renderLobby()};
$('bArena').onclick=lobby;
function endScreen(win,spec){if(window.HDX&&!spec)HDX.jingle(win?'win':'lose');G.ended=!spec;if(!G.counted){G.counted=1;const st=G.pl[G.me].st,S=save.stats||(save.stats={games:0,wins:0,kills:0,tb:0,td:0,op:0,bd:0,deaths:0,xp:0});S.games++;if(win&&!spec)S.wins++;for(const k of['kills','tb','td','op','bd','deaths','xp'])S[k]+=st[k];const me0=G.pl[G.me],dr=G.tw.filter(t=>t.type==='dri'&&t.own===G.me).length;G.relG=(win&&!spec?3:me0.place===2?2:1)+dr;G.relD=dr;save.rel=(save.rel||0)+G.relG;persist();setTimeout(()=>G&&tip('a_rel'),400)}closePop();closeCtx();show('end');const me=G.pl[G.me];
 $('enT').textContent=spec?'Deine Basis ist gefallen':win?(G.mode==='coop'?'Planet erobert!':'Sieg – der Planet gehört dir!'):G.mode==='coop'?'Alle Basen gefallen':'Niederlage';
 $('enS').textContent=spec?'Platz '+me.place:win?'★★★':'';
 const st=me.st;$('enD').textContent=spec?'Du kannst zuschauen, wie die anderen es unter sich ausmachen, oder neu starten.':`Heldenstufe ${me.hero.lvl} · Abschüsse ${st.kills} · Türme gebaut ${st.tb} / zerstört ${st.td} · Außenposten ${st.op} · Basen ausgelöscht ${st.bd} · Truppenstufe ${me.tl+1} · Spielzeit ${Math.floor(G.t/60)}:${String(Math.floor(G.t%60)).padStart(2,'0')}`+(G.relG?` · +${G.relG} Relikte ⟡${G.relD?' (davon '+G.relD+' für intakte Bohrtürme)':''} – einzulösen in der Kampagne, Bastion → Relikt-Kammer`:'');
 $('enSp').style.display=spec?'':'none'}
$('enSp').onclick=()=>{hideAll();cam.z=2.6};$('enRe').onclick=()=>{if(G&&G.net){netLeave();G=null;lobby();return}newArena(JSON.parse(JSON.stringify(LB)))};$('enMe').onclick=menu;
window.__game={posOn,gy,camera,hurtU:(u,d,t,s)=>hurtU(u,d,t,s),unitObj,uStats,jugStats,cStats,mkUnit,cloneT,garPanel,vAbs:(u,d)=>vehAbsorb(u,d),eliminate:(p,s)=>eliminate(p,s),gun:{tip:brlTip,tips:brlTips,tower:towerTips,unit:unitMz,step:brlStep,body:vehBody},shots,act:(n,a)=>act(n,a),get NET(){return NET},learn,teleport,spawnPts,update:dt=>update(dt),get G(){return G},get L(){return L},newArena,build,FA,AT,ET,save,claimOp,siteErr,structs,ability,orbital,cam,tap,ctxMenu,EDGES,NODES,outE,splitW,vehBuy,vehToggle,VEHF,heroStats,vehModelF,THREE,rtsUnit,tplH,makeHeroModel,rtsBld,acidTrail,vehMain,learn,ability,heroStats,respT};
addEventListener('resize',resize);resize();menu();$('load').remove();requestAnimationFrame(frame);

