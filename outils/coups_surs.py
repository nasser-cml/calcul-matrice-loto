# Menu VIP « Les Coups sûrs de la Côte d'Ivoire » dans Loto Côte d'Ivoire, verrouillé par code (0729).
# Tableau par terminaison : dernière sortie de chaque nombre (date, heure, tirage), plus récente en haut,
# la plus ancienne en rouge « 🔥 À JOUER ». Se met à jour tout seul à chaque nouveau tirage (donnees/ci.json).
CARTE = ('    <button type="button" class="ci-c csr" data-sub="csr" style="background:linear-gradient(135deg,#7a0c0c,#1a0b3d)">'
         '<span class="ci-ct">Les Coups sûrs de<br>la Côte d’Ivoire</span><span class="ci-ci" aria-hidden="true">🔮</span>'
         '<span class="ci-gift" style="background:#f4c542;color:#3b2a00">👑 VIP</span></button>\n')
SOUS = '  <div class="ci-sub" id="ci-csr" hidden><div id="csr-app"></div></div>\n'

CSS = r'''<style>
#csr-app{padding:2px 0 12px}
#csr-app .cs-box{background:linear-gradient(#1a1446,#0d0a26);border:3px solid #f4c542;border-radius:18px;padding:12px 6px 10px;color:#fff}
#csr-app h3{margin:0;text-align:center;color:#f4c542;font:900 21px system-ui,sans-serif}
#csr-app .cs-b{display:table;margin:6px auto 6px;background:#16a34a;color:#fff;border-radius:999px;padding:4px 14px;font:900 16px system-ui,sans-serif}
#csr-app .cs-l{text-align:center;font:700 11.5px/1.35 system-ui,sans-serif;margin:0 4px 8px;color:#e5e7eb}
#csr-app .cs-l b{color:#f4c542}
#csr-app .cs-g{display:grid;grid-template-columns:repeat(4,1fr);gap:5px}
#csr-app .cs-th{background:linear-gradient(#8b5cf6,#5b21b6);border-radius:10px;text-align:center;padding:3px 0;font:800 10px system-ui,sans-serif;margin-bottom:5px}
#csr-app .cs-th b{display:block;font:900 22px system-ui,sans-serif;line-height:1}
#csr-app .cs-c{background:#fff;color:#111827;border:2px solid #cbd5e1;border-radius:11px;text-align:center;padding:4px 2px 5px;margin-bottom:5px}
#csr-app .cs-c.old{background:linear-gradient(#ff3b3b,#c40000);color:#fff;border-color:#ffd60a;box-shadow:0 0 0 3px rgba(255,214,10,.5),0 0 16px rgba(255,59,59,.7)}
#csr-app .cs-f{font:900 10px system-ui,sans-serif;color:#ffd60a}
#csr-app .cs-n{font:900 28px system-ui,sans-serif;line-height:1.05;color:#0f1b4d}
#csr-app .cs-c.old .cs-n{color:#fff}
#csr-app .cs-s{font:800 8.5px system-ui,sans-serif;text-transform:uppercase;color:#6b7280}
#csr-app .cs-c.old .cs-s{color:#ffe08a}
#csr-app .cs-d{font:900 12px system-ui,sans-serif;color:#0b6b3a}
#csr-app .cs-h{font:900 15px system-ui,sans-serif;color:#b91c1c}
#csr-app .cs-t{font:800 11.5px/1.1 system-ui,sans-serif;color:#1f2937}
#csr-app .cs-c.old .cs-d,#csr-app .cs-c.old .cs-h,#csr-app .cs-c.old .cs-t{color:#fff}
#csr-app .cs-o{display:inline-block;margin-top:2px;border-radius:6px;padding:0 4px;font:800 8.5px system-ui,sans-serif;background:#16a34a;color:#fff}
#csr-app .cs-o.m{background:#2563eb}
#csr-app .cs-maj{text-align:center;font:700 11px system-ui,sans-serif;opacity:.8;margin:6px 0 0}
#csr-app .cs-a{display:flex;gap:6px;margin-top:10px}
#csr-app .cs-a>*{flex:1;padding:10px 4px;border-radius:10px;border:0;font:800 13px system-ui,sans-serif;text-align:center;text-decoration:none;cursor:pointer;color:#fff}
#csr-app .cs-cp{background:#2b3a55}#csr-app .cs-wa{background:#1f9d55}#csr-app .cs-im{background:#b45309}
#csr-app .cs-lock{text-align:center;padding:26px 12px;background:linear-gradient(#1a1446,#0d0a26);border:3px solid #f4c542;border-radius:18px;color:#fff}
#csr-app .cs-lock .k{font-size:54px}
#csr-app .cs-lock input{display:block;margin:12px auto;width:150px;font:900 26px system-ui,sans-serif;text-align:center;letter-spacing:8px;border-radius:12px;border:2px solid #f4c542;padding:8px}
#csr-app .cs-lock button{padding:11px 22px;border-radius:12px;border:0;background:#f4c542;color:#3b2a00;font:900 16px system-ui,sans-serif;cursor:pointer}
#csr-app .cs-sig{display:grid;grid-template-columns:1fr auto 1fr;align-items:end;margin-top:10px;padding:0 6px}
#csr-app .cs-sig .nm{font:900 italic 20px Georgia,serif;color:#f4c542;text-decoration:underline;text-underline-offset:4px}
#csr-app .cs-sig .wa{background:#1f9d55;color:#fff;text-decoration:none;border-radius:999px;padding:6px 12px;font:900 14px system-ui,sans-serif;white-space:nowrap}
#csr-app .cs-pt{background:linear-gradient(135deg,#0b6b3a,#064e2b);border:2px solid #3fd68a;border-radius:14px;padding:8px 10px;margin:0 2px 8px;text-align:center;font:700 14px/1.45 system-ui,sans-serif}#csr-app .cs-pt b{color:#ffd60a}#csr-app .cs-pn{font-size:17px}
#csr-app .cs-fl{width:30px;height:20px;vertical-align:-3px;border-radius:3px;box-shadow:0 0 0 1px rgba(255,255,255,.5);margin:0 3px}
#csr-app .cs-logo{display:block;margin:4px auto 2px;height:46px;background:#fff;border-radius:12px;padding:3px 10px}
#csr-app .cs-gen{display:block;width:100%;margin-top:10px;padding:13px;border:0;border-radius:12px;background:linear-gradient(135deg,#f4c542,#c99a1c);color:#1a1200;font:900 17px system-ui,sans-serif;cursor:pointer}
#csr-app .cs-cb{margin-top:10px;background:linear-gradient(#1a1446,#0d0a26);border:2px solid #f4c542;border-radius:14px;padding:10px 6px}
#csr-app .cs-cbt{text-align:center;color:#f4c542;font:900 16px system-ui,sans-serif}
#csr-app .cs-cbs{text-align:center;font:800 15px system-ui,sans-serif;margin:4px 0 8px}
#csr-app .cs-cbg{display:grid;grid-template-columns:repeat(4,1fr);gap:5px}
#csr-app .cs-cbg span{background:#fff;color:#0f1b4d;border-radius:8px;text-align:center;padding:6px 0;font:900 16px system-ui,sans-serif}
@media(min-width:820px){#csr-app .cs-cbg{grid-template-columns:repeat(8,1fr)}}
@keyframes csWin{0%,100%{background:linear-gradient(135deg,#f4c542,#c99a1c);box-shadow:0 0 18px #f4c542}50%{background:linear-gradient(135deg,#16a34a,#0b6b3a);box-shadow:0 0 28px #3fd68a}}
@keyframes csWin2{0%,100%{border-color:#3fd68a;box-shadow:0 0 10px #3fd68a}50%{border-color:#f4c542;box-shadow:0 0 18px #f4c542}}
#csr-app .cs-win{animation:csWin 1.2s ease-in-out infinite;border-radius:16px;padding:10px;margin:0 2px 10px;text-align:center;color:#fff;border:3px solid #fff}
#csr-app .cs-win.dc{animation:csWin2 1.4s ease-in-out infinite;background:#0b3d1d;border:3px solid #3fd68a}
#csr-app .cs-wt{font:900 22px system-ui,sans-serif;text-shadow:0 2px 6px rgba(0,0,0,.5)}#csr-app .cs-win.dc .cs-wt{font-size:21px;color:#3fd68a}
#csr-app .cs-ws{font:800 15px system-ui,sans-serif;margin-top:2px}
#csr-app .cs-wb{display:flex;justify-content:center;gap:8px;margin:8px 0 4px}
#csr-app .cs-wb span{width:54px;height:54px;border-radius:50%;background:#fff;color:#b91c1c;display:flex;align-items:center;justify-content:center;font:900 25px system-ui,sans-serif;box-shadow:0 0 0 3px #b91c1c}
#csr-app .cs-wb span.m{color:#1d4ed8;box-shadow:0 0 0 3px #1d4ed8}
#csr-app .cs-wl{font:800 13px system-ui,sans-serif}
#csr-app .cs-wa2{display:flex;gap:6px;margin-top:8px}#csr-app .cs-wa2>*{flex:1;padding:10px 4px;border-radius:10px;border:0;font:800 13px system-ui,sans-serif;text-decoration:none;color:#fff;cursor:pointer}
#csr-app .cs-wsh{background:#1f9d55}#csr-app .cs-wnx{background:#1a1446}
#csr-app .cs-c.win{animation:csWin2 .9s ease-in-out infinite;border-width:3px}
#csr-app .cs-jr{margin-top:10px;background:rgba(255,255,255,.05);border:2px solid #3fd68a;border-radius:14px;padding:8px 10px}
#csr-app .cs-jt{text-align:center;color:#3fd68a;font:900 16px system-ui,sans-serif;margin-bottom:4px}
#csr-app .cs-jl{display:grid;grid-template-columns:auto 1fr auto;gap:6px;align-items:center;font:700 12px/1.8 system-ui,sans-serif;white-space:nowrap;border-bottom:1px dashed rgba(255,255,255,.15)}#csr-app .cs-jl:last-child{border:0}
#csr-app .cs-jl b{color:#f4c542}#csr-app .cs-jl span:nth-child(2){overflow:hidden;text-overflow:ellipsis;opacity:.9;text-align:center}
#csr-app .cs-err{color:#ff8a8a;font:800 13px system-ui,sans-serif;min-height:18px;margin-top:8px}
</style>'''

SCRIPT = r'''<script>(function(){
var CODE='0729',CLE='cml_csr_ok';
var COL=[[5,[85,65]],[2,[22,2]],[3,[13,73,33,3]],[4,[64,84,34]],[6,[76,26]],[7,[67,37,87]],[8,[78,8,38,68]],[9,[19,39,79,29]]];
var JC=['Dim','Lun','Mar','Mer','Jeu','Ven','Sam'],L=[],etat=null;
function z(n){n=+n;return (n<10?'0':'')+n}
function prochain(){var J=[['Benediction','Prestige','Awale'],['Reveil','Etoile','Akwaba'],['La Matinale','Emergence','Sika'],['Premiere Heure','Fortune','Baraka'],['Kado','Privilege','Monni'],['Cash','Solution','Wari'],['Soutra','Diamant','Moaye']];
  var NM={'Benediction':'Bénédiction','Awale':'Awalé','Reveil':'Réveil','Etoile':'Étoile','Emergence':'Émergence','Premiere Heure':'Première Heure','Privilege':'Privilège'};
  var now=new Date(),u=now.getTime();for(var k=0;k<3;k++){var d=new Date(Date.UTC(now.getUTCFullYear(),now.getUTCMonth(),now.getUTCDate()+k)),w=d.getUTCDay(),n=J[w],S=[];
    if(w===0||w===6)S.push([1,'Spécial Week-end 1h'],[3,'Spécial Week-end 3h']);
    S.push([7,'Digital Réveil'],[8,'Soleil'],[10,n[0]],[13,n[1]],[16,n[2]],[18,'Afterwork'],[21,'Digital 21h'],[22,'Digital 22h'],[23,'Digital 23h']);
    for(var i=0;i<S.length;i++){var t=d.getTime()+S[i][0]*36e5;if(t>u){var dl=new Date(t),jl=['Dimanche','Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi'][dl.getDay()];
      return {nom:NM[S[i][1]]||S[i][1],hci:S[i][0],hne:(S[i][0]+1)%24,jour:dl.toDateString()!==now.toDateString()?jl+' '+z(dl.getDate())+'/'+z(dl.getMonth()+1):''}}}}return null}
function entete(){var n=new Date(),J=['Dimanche','Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi'],p=prochain();
  return '<div class="cs-pt"><div class="cs-pd">📅 Aujourd’hui : <b>'+J[n.getDay()]+' '+z(n.getDate())+'/'+z(n.getMonth()+1)+'/'+n.getFullYear()+'</b></div>'+
   (p?'<div class="cs-pn">⏭️ Prochain tirage Côte d’Ivoire <svg class="cs-fl" viewBox="0 0 3 2" aria-label="Côte d’Ivoire"><rect width="1" height="2" fill="#f77f00"/><rect x="1" width="1" height="2" fill="#fff"/><rect x="2" width="1" height="2" fill="#009e60"/></svg> : <b>'+p.nom+'</b>'+(p.jour?' ('+p.jour+')':'')+'</div><div class="cs-ph">⏰ <b>'+p.hci+'h</b> heure de Côte d’Ivoire · <b>'+p.hne+'h</b> heure du Niger</div>':'')+'</div>'}
function combis(){var B=etat.map(function(c){return c.l[c.l.length-1].v}),P=[];B.forEach(function(a){B.forEach(function(b){if(a!==b)P.push(z(a)+'-'+z(b))})});return {b:B,p:P}}
function combTexte(){var c=combis();return '🇨🇮 *Coups sûrs Côte d’Ivoire*\n🔥 *Boules à jouer :* '+c.b.map(z).join(' - ')+'\n\n🎯 *'+c.p.length+' combinaisons Nap2*\n'+c.p.join('\n')+'\n\n🍀 Bonne chance, à bientôt.\n*Équipe Calcul Matrice Loto (CML)*'}
var cbOuv=false;function montrerComb(btn,sans){var w=document.getElementById('cs-cb');if(w&&!sans){w.remove();cbOuv=false;btn.textContent='🎲 Générer les combinaisons';return}cbOuv=true;
  var c=combis();w=document.createElement('div');w.id='cs-cb';w.className='cs-cb';
  w.innerHTML='<div class="cs-cbt">🎯 '+c.p.length+' combinaisons Nap2 avec les 8 boules à jouer</div><div class="cs-cbs">🔥 '+c.b.map(z).join(' · ')+'</div><div class="cs-cbg">'+c.p.map(function(x){return '<span>'+x+'</span>'}).join('')+'</div>'+
   '<div class="cs-a"><button type="button" class="cs-cp cs-cbc">📋 Copier</button><a class="cs-wa" target="_blank" rel="noopener" href="https://api.whatsapp.com/send?text='+encodeURIComponent(combTexte())+'">📲 WhatsApp</a></div>';
  btn.parentNode.insertBefore(w,btn.nextSibling);btn.textContent='✖ Masquer les combinaisons';var k=w.querySelector('.cs-cbc');
  k.onclick=function(){var tx=combTexte(),f=function(){k.textContent='✅ Copié';setTimeout(function(){k.textContent='📋 Copier'},1500)};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(tx).then(f,function(){prompt('Copie :',tx)});else prompt('Copie :',tx)};
  if(!sans)w.scrollIntoView({behavior:'smooth',block:'start'})}
function tirMs(t){var p=t.d.split('-');return Date.UTC(+p[0],+p[1]-1,+p[2],parseInt(t.h,10)||0)}
function apres(ms){var d0=new Date(ms);for(var k=0;k<3;k++){var d=Date.UTC(d0.getUTCFullYear(),d0.getUTCMonth(),d0.getUTCDate()+k),w=new Date(d).getUTCDay(),H=(w===0||w===6)?[1,3]:[];
  H=H.concat([7,8,10,13,16,18,21,22,23]);for(var i=0;i<H.length;i++){var t=d+H[i]*36e5;if(t>ms)return t}}return ms+3*36e5}
function gains(){var A=L.slice().reverse(),der={},G=[],lim=Date.now()-7*864e5;
  A.forEach(function(t){var k=t.d+'|'+t.h;
    if(tirMs(t)>=lim){var P=COL.map(function(c){var L2=c[1].slice().sort(function(a,b){var X=der[a]||'',Y=der[b]||'';return X<Y?1:X>Y?-1:0});return L2[L2.length-1]});
      var g=(t.g||[]).map(Number),m=(t.m||[]).map(Number),hh=P.filter(function(b){return g.indexOf(b)>=0}),mm=P.filter(function(b){return hh.indexOf(b)<0&&m.indexOf(b)>=0});
      if(hh.length+mm.length>=2)G.push({t:t,ty:hh.length>=2?'nap2':mm.length>=2?'dc':'oud',b:hh,mc:mm})}
    [t.g,t.m].forEach(function(x){(x||[]).forEach(function(v){der[+v]=k})})});
  return G.reverse()}
var GA=[],GW=null;
var LBG={nap2:'NAP2 EN HAUT GAGNANT',dc:'DOUBLE CHANCE GAGNANTE',oud:'ONE UP / ONE DOWN GAGNANT'},LBJ={nap2:'🎯 Nap2 en haut',dc:'✅ Double chance',oud:'↕️ One up/one down'};
function gainVu(g){try{return localStorage.getItem('cml_gain_vu')===g.t.d+'|'+g.t.h}catch(e){return false}}
function gainActif(){GA=gains();GW=null;var g=GA[0];if(!g||!L.length)return;var t=L[0];if(g.t.d!==t.d||g.t.h!==t.h)return;if(Date.now()>=apres(tirMs(g.t))||gainVu(g))return;GW=g}
function gainTexte(g){var nap=g.ty==='nap2';return '🎉 *'+LBG[g.ty]+' !*\n🇨🇮 *'+g.t.n+'* · '+jd(g.t.d)+' à '+g.t.h+'\n'+
  (g.b.length?'⬆ En haut : *'+g.b.map(z).join(' - ')+'*\n':'')+(g.mc.length?'⬇ Machine : *'+g.mc.map(z).join(' - ')+'*\n':'')+
  '\n🔮 *Les coups sûrs de la Côte d’Ivoire*, suivez-les en direct :\n'+(location.hostname.indexOf('pages.dev')>=0&&/coups|pronostic/.test(location.pathname)?location.origin+location.pathname:'https://calcul-matrice-loto.pages.dev/coups-surs')+
  '\n\n🍀 Bonne chance, à bientôt.\n*Équipe Calcul Matrice Loto (CML)*'}
function bandeau(){if(!GW)return '';var g=GW,nap=g.ty==='nap2';
  return '<div class="cs-win'+(nap?'':' dc')+'"><div class="cs-wt">🎉 '+LBG[g.ty]+' !'+'</div><div class="cs-ws">🇨🇮 '+g.t.n+' · '+jd(g.t.d)+' à '+g.t.h+'</div>'+
   '<div class="cs-wb">'+g.b.map(function(b){return '<span>'+z(b)+'</span>'}).join('')+g.mc.map(function(b){return '<span class="m">'+z(b)+'</span>'}).join('')+'</div>'+
   '<div class="cs-wl">'+(g.b.length?'⬆ en haut : '+g.b.map(z).join(' - '):'')+(g.b.length&&g.mc.length?' · ':'')+(g.mc.length?'⬇ machine : '+g.mc.map(z).join(' - '):'')+'</div>'+
   '<div class="cs-wa2"><a class="cs-wsh" target="_blank" rel="noopener" href="https://api.whatsapp.com/send?text='+encodeURIComponent(gainTexte(g))+'">📲 Partager le gain</a><button type="button" class="cs-wnx">➡️ Voir le prochain pronostic</button></div></div>'}
function estWin(x){return !!(GW&&x.r&&x.r.d===GW.t.d&&x.r.h===GW.t.h&&(GW.b.indexOf(x.v)>=0||GW.mc.indexOf(x.v)>=0))}
function journal(){if(!GA.length)return '';return '<div class="cs-jr"><div class="cs-jt">🏆 Derniers gains (7 jours)</div><div style="text-align:center;font:700 11px system-ui;opacity:.8;margin-bottom:4px">Gain = au moins 2 boules à jouer sorties : en haut, en bas (machine) ou une en haut et une en bas</div>'+GA.slice(0,15).map(function(g){
  return '<div class="cs-jl"><span>'+LBJ[g.ty]+'</span><span>'+jd(g.t.d)+' '+g.t.h+' · '+g.t.n+'</span><b>'+g.b.concat(g.mc).map(z).join(' - ')+'</b></div>'}).join('')+'</div>'}
function gainClic(box){var b=box.querySelector('.cs-wnx');if(b)b.onclick=function(){try{localStorage.setItem('cml_gain_vu',GW.t.d+'|'+GW.t.h)}catch(e){}GW=null;rendre()}}
function ok(){if(window.__GRATUIT)return true;try{return localStorage.getItem(CLE)==='1'}catch(e){return !!window.__csrOk}}
function calc(){var der={};L.forEach(function(t){[[t.g,'haut'],[t.m,'machine']].forEach(function(x){(x[0]||[]).forEach(function(v){v=+v;var k=t.d+'|'+t.h;
    if(!der[v]||k>der[v].k)der[v]={k:k,d:t.d,h:t.h,n:t.n,ou:x[1]}})})});
  return COL.map(function(c){var L2=c[1].slice().sort(function(a,b){var A=der[a]?der[a].k:'',B=der[b]?der[b].k:'';return A<B?1:A>B?-1:0});
    return {t:c[0],l:L2.map(function(v,i){return {v:v,r:der[v]||null,old:i===L2.length-1}})}})}
function jd(d){var p=d.split('-');return JC[new Date(+p[0],+p[1]-1,+p[2]).getDay()]+' '+p[2]+'/'+p[1]}
function texte(){var s='🔮 *Pronostic VIP Côte d’Ivoire*\n✅ *Les coups sûrs*\n\n';etat.forEach(function(c){var o=c.l[c.l.length-1];
  s+='🔥 *Terminaison '+c.t+' : '+z(o.v)+'*'+(o.r?' (dernière sortie '+jd(o.r.d)+' à '+o.r.h+', '+o.r.n+')':'')+'\n'});
  return s+'\n📌 Les dates et heures sont celles de la dernière sortie, pas l’heure à jouer.\n\n🍀 Bonne chance, à bientôt.\n*Équipe Calcul Matrice Loto (CML)*'}
function verrou(box){box.innerHTML='<div class="cs-lock"><div class="k">🔒</div><h3>Les Coups sûrs de la Côte d’Ivoire</h3><p>Menu réservé aux membres VIP. Entre ton code d’accès.</p>'+
  '<input type="tel" inputmode="numeric" maxlength="4" id="csr-code" autocomplete="off"><button type="button" id="csr-go">🔓 Ouvrir</button><div class="cs-err" id="csr-err"></div>'+
  '<p style="margin-top:14px;font-size:13px">Pas de code ? <a style="color:#f4c542;font-weight:800" target="_blank" rel="noopener" href="https://wa.me/22796508580">Écris à Nasser sur WhatsApp</a></p></div>';
  var i=box.querySelector('#csr-code'),go=function(){if(i.value.trim()===CODE){try{localStorage.setItem(CLE,'1')}catch(e){}window.__csrOk=1;rendre()}else{box.querySelector('#csr-err').textContent='❌ Code incorrect';i.value='';i.focus()}};
  box.querySelector('#csr-go').onclick=go;i.onkeydown=function(e){if(e.key==='Enter')go()};setTimeout(function(){i.focus()},100)}
function rendre(){var box=document.getElementById('csr-app');if(!box)return;if(!ok())return verrou(box);
  if(!L.length){box.innerHTML='<p style="text-align:center;padding:24px">⏳ Chargement des derniers tirages…</p>';return}
  etat=calc();gainActif();var h='<div class="cs-box"><img class="cs-logo" src="/eloto-logo.png" alt="e-Lottery"><h3>🔮 Pronostic VIP Côte d’Ivoire <svg class="cs-fl" viewBox="0 0 3 2" aria-label="Côte d’Ivoire"><rect width="1" height="2" fill="#f77f00"/><rect x="1" width="1" height="2" fill="#fff"/><rect x="2" width="1" height="2" fill="#009e60"/></svg></h3><div style="text-align:center;font:800 13px system-ui,sans-serif;opacity:.9">Loto Bonheur · jouez en ligne sur e-Lottery</div><div class="cs-b">✅ Les coups sûrs</div>'+entete()+bandeau()+
   '<p class="cs-l">📌 Date, heure et tirage = <b>dernière sortie</b> de la boule (ce n’est pas l’heure à jouer).<br>De la plus récente (en haut) à la plus ancienne (en bas).</p><div class="cs-g">';
  etat.forEach(function(c){h+='<div><div class="cs-th">Terminaison<b>'+c.t+'</b></div>';c.l.forEach(function(x){var r=x.r;
    h+='<div class="cs-c'+(x.old?' old':'')+(estWin(x)?' win':'')+'">'+(x.old?'<div class="cs-f">🔥 À JOUER</div>':'')+'<div class="cs-n">'+z(x.v)+'</div>'+
     (r?'<div class="cs-s">Sortie le</div><div class="cs-d">'+jd(r.d)+'</div><div class="cs-h">à '+r.h+'</div><div class="cs-s">Tirage</div><div class="cs-t">'+r.n+'</div><div class="cs-o'+(r.ou==='machine'?' m':'')+'">'+(r.ou==='haut'?'⬆ en haut':'⬇ machine')+'</div>'
       :'<div class="cs-s">Pas sortie<br>depuis le 01/12</div>')+'</div>'});h+='</div>'});
  var t=L[0];h+='</div><button type="button" class="cs-gen">🎲 Générer les combinaisons</button>'+journal()+'<p class="cs-maj">🔄 Mis à jour tout seul après chaque tirage · dernier tirage pris en compte : '+t.n+' '+jd(t.d)+' '+t.h+'</p><div class="cs-sig"><span class="nm">Nasser</span><a class="wa" href="https://wa.me/22796508580" target="_blank" rel="noopener">📲 WhatsApp 96508580</a><span></span></div></div>'+
   '<div class="cs-a"><button type="button" class="cs-cp">📋 Copier</button><a class="cs-wa" target="_blank" rel="noopener" href="https://api.whatsapp.com/send?text='+encodeURIComponent(texte())+'">📲 WhatsApp</a><button type="button" class="cs-im">🖼️ Image</button></div>';
  box.innerHTML=h;gainClic(box);var b=box.querySelector('.cs-cp');
  b.onclick=function(){var tx=texte(),k=function(){b.textContent='✅ Copié';setTimeout(function(){b.textContent='📋 Copier'},1500)};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(tx).then(k,function(){prompt('Copie ce texte :',tx)});else prompt('Copie ce texte :',tx)};
  box.querySelector('.cs-im').onclick=image;var g=box.querySelector('.cs-gen');if(g){g.onclick=function(){montrerComb(g)};if(cbOuv)montrerComb(g,1)}}
function image(){var W=1200,cw=138,gap=6,x0=(W-8*cw-7*gap)/2,ch=200,mx=0;etat.forEach(function(c){mx=Math.max(mx,c.l.length)});var H=250+mx*(ch+10)+80;
  var cv=document.createElement('canvas');cv.width=W;cv.height=H;var g=cv.getContext('2d');var F=function(w,s){g.font=w+' '+s+'px system-ui,sans-serif'};
  var gr=g.createLinearGradient(0,0,0,H);gr.addColorStop(0,'#1a1446');gr.addColorStop(1,'#0d0a26');g.fillStyle=gr;g.fillRect(0,0,W,H);g.strokeStyle='#f4c542';g.lineWidth=8;g.strokeRect(4,4,W-8,H-8);
  g.textAlign='center';g.fillStyle='#f4c542';F(900,48);g.fillText('🔮 Pronostic VIP Côte d’Ivoire',W/2,70);g.fillStyle='#16a34a';g.beginPath();g.roundRect(W/2-160,92,320,50,25);g.fill();g.fillStyle='#fff';F(900,30);g.fillText('✅ Les coups sûrs',W/2,128);
  F(700,17);g.fillStyle='#e5e7eb';g.fillText('📌 Date, heure et tirage = dernière sortie de la boule (ce n’est pas l’heure à jouer) · Plus récente en haut, plus ancienne en bas',W/2,170);
  etat.forEach(function(c,i){var x=x0+i*(cw+gap),cx=x+cw/2;g.fillStyle='#6d28d9';g.beginPath();g.roundRect(x,185,cw,62,12);g.fill();g.fillStyle='#fff';F(800,15);g.fillText('Terminaison',cx,205);F(900,34);g.fillText(c.t,cx,240);
   c.l.forEach(function(e,j){var y=257+j*(ch+10),r=e.r;g.fillStyle=e.old?'#d90f0f':'#fff';g.beginPath();g.roundRect(x,y,cw,ch,14);g.fill();if(e.old){g.strokeStyle='#ffd60a';g.lineWidth=4;g.stroke()}
    var c1=e.old?'#fff':'#0f1b4d',c2=e.old?'#ffe08a':'#6b7280';if(e.old){g.fillStyle='#ffd60a';F(900,14);g.fillText('🔥 À JOUER',cx,y+20)}
    g.fillStyle=c1;F(900,52);g.fillText(z(e.v),cx,y+72);
    if(r){g.fillStyle=c2;F(800,12);g.fillText('SORTIE LE',cx,y+94);g.fillStyle=e.old?'#fff':'#0b6b3a';F(900,19);g.fillText(jd(r.d),cx,y+116);g.fillStyle=e.old?'#fff':'#b91c1c';F(900,24);g.fillText('à '+r.h,cx,y+143);
     g.fillStyle=c2;F(800,11);g.fillText('TIRAGE',cx,y+160);g.fillStyle=e.old?'#fff':'#1f2937';F(800,r.n.length>12?14:17);g.fillText(r.n,cx,y+180)}
    else{g.fillStyle=c2;F(800,13);g.fillText('Pas sortie',cx,y+110)}})});
  g.textAlign='left';F('italic 900',34);g.fillStyle='#f4c542';g.fillText('Nasser',40,H-30);var nw=g.measureText('Nasser').width;g.fillRect(40,H-22,nw,4);
  g.textAlign='center';g.fillStyle='#1f9d55';g.beginPath();g.roundRect(W/2-150,H-66,300,46,23);g.fill();g.fillStyle='#fff';F(900,24);g.fillText('📲 WhatsApp 96508580',W/2,H-34);
  cv.toBlob(function(bl){var f;try{f=new File([bl],'Coups_surs_CI.png',{type:'image/png'})}catch(e){}
   if(f&&navigator.canShare&&navigator.canShare({files:[f]}))navigator.share({files:[f]}).catch(function(){});
   else{var a=document.createElement('a');a.href=URL.createObjectURL(bl);a.download='Coups_surs_CI.png';document.body.appendChild(a);a.click();a.remove()}},'image/png')}
function charger(){var lire=window.__ciLire;if(!lire){setTimeout(charger,500);return}var loc=[];try{loc=(JSON.parse(localStorage.getItem('cml_res')||'{}').ci||[])}catch(e){}
  var base=loc.concat(String(window.RCI_MAJ||'').split(';'));L=lire(base);rendre();
  fetch('https://raw.githubusercontent.com/nasser-cml/calcul-matrice-loto/main/donnees/ci.json?t='+Math.floor(Date.now()/60000),{cache:'no-store'}).then(function(r){return r.ok?r.json():[]})
   .then(function(a){if(Array.isArray(a)&&a.length){L=lire(base.concat(a.map(String)));rendre()}}).catch(function(){})}
window.__csrCalc=function(){return etat};
function go(){var o=window.ciSub;if(!o){setTimeout(go,300);return}if(!o.__csr){window.ciSub=function(k){o(k);var D=document.getElementById('ci-csr');if(D)D.hidden=k!=='csr';
    if(k==='csr'){var abt=document.getElementById('ab-t');if(abt)abt.textContent='Les Coups sûrs de la Côte d’Ivoire';charger()}};window.ciSub.__csr=1;
   for(var p in o)if(o.hasOwnProperty(p)&&!(p in window.ciSub))window.ciSub[p]=o[p]}
  if(/coups-surs/i.test(location.hash))setTimeout(function(){var ci=document.querySelector('nav.menu button[aria-controls=p-ci]');if(ci)ci.click();setTimeout(function(){window.ciSub('csr')},150)},1600);
  setInterval(function(){var D=document.getElementById('ci-csr');if(D&&!D.hidden&&!document.hidden)charger()},120000);setInterval(function(){var D=document.getElementById('ci-csr');if(D&&!D.hidden&&L.length)rendre()},60000)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){setTimeout(go,50)});else setTimeout(go,50)})();</script>'''


def appliquer(s):
    a = '<button type="button" class="ci-c dir" data-sub="dir"'
    assert s.count(a) == 1, 'coups_surs : carte Résultats du jour introuvable'
    s = s.replace(a, CARTE.strip() + '\n    ' + a)
    b = '<div class="ci-sub" id="ci-dir" hidden>'
    assert s.count(b) == 1
    s = s.replace(b, SOUS.strip() + '\n  ' + b)
    h = s.find('</head>')
    s = s[:h] + CSS + s[h:]
    e = s.rfind('</body>')
    return s[:e] + SCRIPT + s[e:]
