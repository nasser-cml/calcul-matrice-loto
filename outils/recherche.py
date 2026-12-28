# Menu « Recherche de résultats » (dans LOTO) : on tape ou on photographie des boules, on choisit le pays et la période,
# CML cherche dans les résultats officiels enregistrés : Loto Niger (archive CML) et Côte d'Ivoire (Loto Bonheur, gagnants + machine).
BOUTON = ('  <button type="button" aria-expanded="false" aria-controls="p-rch" class="rch-m" aria-label="Recherche de résultats">'
          '<span class="ic big" aria-hidden="true"><span class="m">🔎</span><span class="s">🎱</span></span>'
          '<span class="tx">Recherche de résultats</span><span class="tag free">FREE</span></button>\n')
PANNEAU = '<section class="panel card" id="p-rch" hidden aria-label="Recherche de résultats"><div id="rch-app"></div></section>\n'

CSS = r'''<style>
#rch-app{padding:2px 0 12px}
#rch-app h3{margin:0 0 4px;text-align:center;color:#f4c542}
#rch-app .rc-i{text-align:center;font-size:13px;opacity:.85;margin:0 0 12px}
#rch-app label.rc-l{display:block;font:900 14px system-ui,sans-serif;color:#f4c542;margin:14px 0 6px}
#rch-app input.rc-in{width:100%;box-sizing:border-box;padding:13px;border-radius:12px;border:2px solid #f4c542;background:#07101f;color:#fff;font:900 20px system-ui,sans-serif;text-align:center;letter-spacing:1px}
#rch-app .rc-ph{display:flex;gap:8px;margin-top:8px}
#rch-app .rc-ph button{flex:1;padding:11px;border-radius:12px;border:0;font:800 14px system-ui,sans-serif;cursor:pointer;background:#2b4fd8;color:#fff}
#rch-app .rc-ph button:first-child{background:linear-gradient(#ffe27a,#e0a92a);color:#1a1200}
#rch-app .rc-ch{display:flex;flex-wrap:wrap;gap:6px}
#rch-app .rc-ch button{padding:8px 11px;border-radius:999px;border:1.5px solid rgba(255,255,255,.35);background:rgba(255,255,255,.06);color:#fff;font:800 13px system-ui,sans-serif;cursor:pointer}
#rch-app .rc-ch button.on{background:linear-gradient(#ffe27a,#e0a92a);color:#1a1200;border-color:#f4c542}
#rch-app .rc-ch button[disabled]{opacity:.45;cursor:not-allowed}
#rch-app .rc-dt{display:flex;gap:8px;margin-top:8px}#rch-app .rc-dt input{flex:1;padding:9px;border-radius:10px;border:1.5px solid #f4c542;background:#07101f;color:#fff;font:700 14px system-ui}
#rch-app .rc-go{display:block;width:100%;margin:16px 0 4px;padding:15px;border-radius:14px;border:0;background:linear-gradient(#ffe27a,#e0a92a);color:#1a1200;font:900 18px system-ui,sans-serif;cursor:pointer}
#rch-app .rc-st{text-align:center;font:700 13px system-ui;margin:6px 0;min-height:18px}
#rch-app .rc-sum{background:rgba(244,197,66,.1);border:1.5px solid #f4c542;border-radius:14px;padding:12px;margin:12px 0}
#rch-app .rc-sum h4{margin:0 0 6px;color:#f4c542;font:900 16px system-ui}
#rch-app .rc-sum p{margin:3px 0;font:700 14px/1.45 system-ui}
#rch-app .rc-t{background:#fff;color:#14241a;border-radius:14px;padding:10px 11px;margin:8px 0}
#rch-app .rc-h{display:flex;justify-content:space-between;gap:6px;font:900 14px system-ui;margin-bottom:6px}
#rch-app .rc-h small{font:800 12px system-ui;color:#55607a}
#rch-app .rc-bd{display:inline-block;font:900 12px system-ui;padding:3px 8px;border-radius:8px;margin:0 4px 6px 0;color:#fff}
#rch-app .rc-r{display:flex;align-items:center;gap:5px;margin:4px 0}
#rch-app .rc-r>b{flex:0 0 64px;font:800 12px system-ui;text-align:right;color:#3d4d44}
#rch-app .rc-r span{flex:1 1 0;max-width:40px;aspect-ratio:1;border-radius:50%;display:flex;align-items:center;justify-content:center;font:900 15px system-ui;background:#e8ebf0;color:#14241a}
#rch-app .rc-r span.ok{background:#0a8a3a;color:#fff;box-shadow:0 0 0 3px #f4c542}
#rch-app .rc-a{display:flex;gap:8px;margin-top:10px}#rch-app .rc-a>*{flex:1;padding:12px;border-radius:12px;border:0;font:800 14px system-ui;text-align:center;text-decoration:none;cursor:pointer}
#rch-app .rc-cp{background:#2b3a55;color:#fff}#rch-app .rc-wa{background:#1f9d55;color:#fff}
#rch-app .rc-plus{display:block;width:100%;margin:8px 0;padding:11px;border-radius:12px;border:1.5px solid #f4c542;background:transparent;color:#fff;font:800 14px system-ui;cursor:pointer}
#rch-app .rc-src{font-size:12px;opacity:.75;text-align:center;margin-top:12px;line-height:1.45}
html body nav.menu.cartes button.rch-m{--tg:linear-gradient(160deg,#ffd23a,#2b4fd8)!important}
</style>'''

SCRIPT = r'''<script>(function(){
var JN=['Dimanche','Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi'];
var PAYS=[['tous','🌍 Tous'],['ne','🇳🇪 Niger'],['ci','🇨🇮 Côte d’Ivoire'],['bj','🇧🇯 Bénin',1],['tg','🇹🇬 Togo (Extragames)',1],['gh','🇬🇭 Ghana',1],['ng','🇳🇬 Nigeria',1],['sn','🇸🇳 Sénégal',1],['bf','🇧🇫 Burkina',1],['gn','🇬🇳 Guinée',1],['cm','🇨🇲 Cameroun',1]];
var PER=[['j','Aujourd’hui'],['h','Hier'],['7','7 jours'],['30','30 jours'],['all','Tout'],['p','Choisir les dates']];
var st={pays:'tous',per:'7',du:'',au:'',max:30},CI=null,last=null;
function z(n){n=+n;return (n<10?'0':'')+n}
function iso(d){return d.getFullYear()+'-'+z(d.getMonth()+1)+'-'+z(d.getDate())}
function auj(){return new Date(new Date().toLocaleString('en-US',{timeZone:'Africa/Niamey'}))}
function fr(s){var p=s.split('-');return JN[new Date(+p[0],+p[1]-1,+p[2]).getDay()]+' '+p[2]+'/'+p[1]+'/'+p[0]}
function boules(t){var o=[];String(t||'').split(/[^0-9]+/).forEach(function(x){if(!x)return;if(x.length>2&&x.length%2===0){for(var i=0;i<x.length;i+=2)o.push(+x.substr(i,2))}else o.push(+x)});
  var u=[];o.forEach(function(v){if(v>=1&&v<=90&&u.indexOf(v)<0)u.push(v)});return u}
function bornes(){var a=auj(),d=new Date(a),f=new Date(a);
  if(st.per==='j'){}else if(st.per==='h'){d.setDate(d.getDate()-1);f=new Date(d)}else if(st.per==='7')d.setDate(d.getDate()-6);else if(st.per==='30')d.setDate(d.getDate()-29);
  else if(st.per==='all')return ['0000','9999'];else return [st.du||'0000',st.au||'9999'];return [iso(d),iso(f)]}
function tirages(){var T=[];
  if(st.pays==='tous'||st.pays==='ne')(window.__R||[]).forEach(function(r){T.push({p:'🇳🇪 Loto Niger',d:r.d,n:'Tirage N° '+r.t,h:'15h30',g:r.n.slice(),m:null})});
  if((st.pays==='tous'||st.pays==='ci')&&CI)CI.forEach(function(t){T.push({p:'🇨🇮 Côte d’Ivoire',d:t.d,n:t.n,h:t.h,g:t.g.map(Number),m:t.m?t.m.map(Number):null})});
  return T}
function chargerCI(){var loc=[];try{loc=(JSON.parse(localStorage.getItem('cml_res')||'{}').ci||[])}catch(e){}
  var base=loc.concat(String(window.RCI_MAJ||'').split(';'));if(window.__ciLire)CI=window.__ciLire(base);
  return fetch('https://raw.githubusercontent.com/nasser-cml/calcul-matrice-loto/main/donnees/ci.json?t='+Math.floor(Date.now()/60000),{cache:'no-store'}).then(function(r){return r.ok?r.json():[]})
   .then(function(a){if(Array.isArray(a)&&window.__ciLire)CI=window.__ciLire(base.concat(a.map(String)))}).catch(function(){})}
function analyse(B,t){var hg=B.filter(function(b){return t.g.indexOf(b)>=0}),hm=t.m?B.filter(function(b){return t.m.indexOf(b)>=0&&hg.indexOf(b)<0}):[],bd=[];
  if(B.length===1){if(hg.length)bd.push(['🎯 Nap1 en haut','#0a8a3a']);else if(hm.length)bd.push(['🔁 Nap1 en bas (machine)','#2b4fd8'])}
  else{var nh=hg.length,nb=hm.length;
    if(nh>=2)bd.push([(nh>=3?'🏆 Nap'+nh:'🎯 Nap2')+' direct (en haut)','#0a8a3a']);
    if(t.m){var bb=B.filter(function(b){return t.m.indexOf(b)>=0}).length;if(bb>=2)bd.push(['🔁 Nap'+bb+' double chance (en bas)','#2b4fd8'])}
    if(nh>=1&&nb>=1)bd.push(['↕️ One up / one down','#b8580a']);}
  return {hg:hg,hm:hm,bd:bd}}
function carte(t,a){var row=function(lab,L,cls){return '<div class="rc-r"><b>'+lab+'</b>'+L.map(function(v){return '<span class="'+(cls.indexOf(v)>=0?'ok':'')+'">'+z(v)+'</span>'}).join('')+'</div>'};
  return '<div class="rc-t"><div class="rc-h"><span>'+t.p+' · '+t.n+'</span><small>'+fr(t.d)+(t.h?' · '+t.h:'')+'</small></div>'+a.bd.map(function(b){return '<span class="rc-bd" style="background:'+b[1]+'">'+b[0]+'</span>'}).join('')+
   row('Gagnants',t.g,last.B)+(t.m?row('Machine',t.m,last.B):'')+'</div>'}
function texte(){if(!last)return '';var L=['🔎 *Recherche de résultats CML*','🎱 Boules : *'+last.B.map(z).join(' - ')+'*','📅 '+last.lib,''];
  if(!last.res.length)L.push('❌ Aucune sortie trouvée sur cette période.');
  last.res.slice(0,15).forEach(function(x){L.push('✅ *'+x.t.p.replace(/^\S+ /,'')+'*, '+x.t.n+', '+fr(x.t.d)+' : '+x.a.bd.map(function(b){return b[0].replace(/^\S+ /,'')}).join(', '))});
  if(last.res.length>15)L.push('➕ et '+(last.res.length-15)+' autres');
  L.push('','🍀 Bonne chance, à bientôt.','*Équipe Calcul Matrice Loto (CML)*');return L.join('\n')}
function chercher(){var box=document.getElementById('rch-app'),B=boules(box.querySelector('.rc-in').value),S=box.querySelector('.rc-st'),O=box.querySelector('.rc-out');
  if(!B.length){S.textContent='✍️ Écris au moins une boule entre 01 et 90.';O.innerHTML='';return}
  S.textContent='⏳ Recherche en cours…';
  (CI?Promise.resolve():chargerCI()).then(function(){var bo=bornes(),T=tirages().filter(function(t){return t.d>=bo[0]&&t.d<=bo[1]}).sort(function(a,b){return a.d!==b.d?(a.d<b.d?1:-1):((b.h||'')>(a.h||'')?1:-1)});
    var res=[];T.forEach(function(t){var a=analyse(B,t);if(a.bd.length)res.push({t:t,a:a})});
    var lib=st.per==='all'?'Tout l’historique':st.per==='p'?('Du '+(st.du?st.du.split('-').reverse().join('/'):'début')+' au '+(st.au?st.au.split('-').reverse().join('/'):'aujourd’hui')):PER.filter(function(p){return p[0]===st.per})[0][1];
    lib+=' · '+PAYS.filter(function(p){return p[0]===st.pays})[0][1].replace(/^\S+ /,'');
    last={B:B,res:res,lib:lib};
    // statistiques par boule
    var sb=B.map(function(b){var n=0,nb=0,dr=null;T.forEach(function(t){if(t.g.indexOf(b)>=0){n++;if(!dr)dr=t}else if(t.m&&t.m.indexOf(b)>=0)nb++});
      return '<p>🎱 <b>'+z(b)+'</b> : sorti <b>'+n+'</b> fois en haut'+(nb?' et '+nb+' fois en bas':'')+(dr?' · dernière fois '+fr(dr.d)+' ('+dr.p.replace(/^\S+ /,'')+')':'')+'</p>'}).join('');
    var h='<div class="rc-sum"><h4>📊 '+res.length+' tirage'+(res.length>1?'s':'')+' trouvé'+(res.length>1?'s':'')+' sur '+T.length+'</h4><p>'+lib+'</p>'+sb+'</div>';
    res.slice(0,st.max).forEach(function(x){h+=carte(x.t,x.a)});
    if(res.length>st.max)h+='<button type="button" class="rc-plus">➕ Voir plus de résultats</button>';
    h+='<div class="rc-a"><button type="button" class="rc-cp">📋 Copier</button><a class="rc-wa" target="_blank" rel="noopener" href="https://api.whatsapp.com/send?text='+encodeURIComponent(texte())+'">📲 Partager</a></div>';
    O.innerHTML=h;S.textContent='';
    var pl=O.querySelector('.rc-plus');if(pl)pl.onclick=function(){st.max+=30;chercher()};
    O.querySelector('.rc-cp').onclick=function(){var b=this,tx=texte(),ok=function(){b.textContent='✅ Copié';setTimeout(function(){b.textContent='📋 Copier'},1500)};
      if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(tx).then(ok,function(){prompt('Copie ce texte :',tx)});else prompt('Copie ce texte :',tx)}})}
var W={};
function charger(u,ok){return new Promise(function(res,rej){if(ok())return res();var s=document.createElement('script');s.src=u;s.onload=function(){res()};s.onerror=rej;document.head.appendChild(s)})}
function photo(f){var box=document.getElementById('rch-app'),S=box.querySelector('.rc-st');if(!f)return;S.textContent='⏳ Lecture de la photo… (quelques secondes)';
  if(!W.w)W.w=charger('https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js',function(){return !!window.Tesseract}).then(function(){
    return window.Tesseract.createWorker('eng',1,{langPath:'https://cdn.jsdelivr.net/npm/@tesseract.js-data/eng@1.0.0/4.0.0_best_int'})}).then(function(w){return w.setParameters({tessedit_char_whitelist:'0123456789 -,.:/'}).then(function(){return w})});
  W.w.then(function(w){return w.recognize(f)}).then(function(r){var t=String(r.data&&r.data.text||''),B=[];
      t.split(/[^0-9]+/).forEach(function(x){if(x.length===1||x.length===2){var v=+x;if(v>=1&&v<=90&&B.indexOf(v)<0)B.push(v)}});
      if(!B.length){S.textContent='❌ Aucune boule lue sur la photo. Écris-les à la main.';return}
      box.querySelector('.rc-in').value=B.slice(0,10).map(z).join(' ');S.textContent='✅ Boules lues : vérifie-les, corrige si besoin, puis appuie sur Rechercher.'})
   .catch(function(){S.textContent='❌ Lecture impossible. Vérifie ta connexion ou écris les boules à la main.'})}
function rendre(){var box=document.getElementById('rch-app');if(!box||box.__ok)return;box.__ok=1;
  var h='<h3>🔎 Recherche de résultats</h3><p class="rc-i">Tape tes boules ou prends ton pronostic en photo : CML cherche s’il est sorti, et où.</p>'+
   '<label class="rc-l" for="rc-in">🎱 Tes boules</label><input id="rc-in" class="rc-in" inputmode="numeric" placeholder="ex : 12 45 ou 12-45-78" autocomplete="off">'+
   '<div class="rc-ph"><button type="button" data-c="1">📸 Prendre en photo</button><button type="button" data-c="0">🖼️ Joindre une image</button></div>'+
   '<input type="file" accept="image/*" capture="environment" class="rc-f1" hidden><input type="file" accept="image/*" class="rc-f0" hidden>'+
   '<label class="rc-l">🌍 Pays</label><div class="rc-ch rc-pays">'+PAYS.map(function(p){return '<button type="button" data-v="'+p[0]+'"'+(p[2]?' disabled title="Bientôt"':'')+(p[0]===st.pays?' class="on"':'')+'>'+p[1]+(p[2]?' · bientôt':'')+'</button>'}).join('')+'</div>'+
   '<label class="rc-l">📅 Période</label><div class="rc-ch rc-per">'+PER.map(function(p){return '<button type="button" data-v="'+p[0]+'"'+(p[0]===st.per?' class="on"':'')+'>'+p[1]+'</button>'}).join('')+'</div>'+
   '<div class="rc-dt" hidden><input type="date" class="rc-du" aria-label="Du"><input type="date" class="rc-au" aria-label="Au"></div>'+
   '<button type="button" class="rc-go">🔎 Rechercher</button><div class="rc-st" aria-live="polite"></div><div class="rc-out"></div>'+
   '<p class="rc-src">📌 <b>Règles :</b> Nap2 direct = les 2 boules en haut (gagnants) · Double chance = les 2 boules en bas (machine) · One up / one down = une en haut et une en bas.<br>'+
   '📚 <b>Sources :</b> Loto Niger = archive officielle CML (LONANI) · Côte d’Ivoire = résultats officiels Loto Bonheur. Les autres pays arrivent bientôt, avec une source fiable.</p>';
  box.innerHTML=h;
  function choix(sel,k){Array.prototype.forEach.call(box.querySelectorAll(sel+' button'),function(b){b.onclick=function(){if(b.disabled)return;st[k]=b.getAttribute('data-v');st.max=30;
    Array.prototype.forEach.call(box.querySelectorAll(sel+' button'),function(x){x.classList.toggle('on',x===b)});if(k==='per')box.querySelector('.rc-dt').hidden=st.per!=='p';if(last)chercher()}})}
  choix('.rc-pays','pays');choix('.rc-per','per');
  box.querySelector('.rc-du').onchange=function(){st.du=this.value;if(last)chercher()};box.querySelector('.rc-au').onchange=function(){st.au=this.value;if(last)chercher()};
  box.querySelector('.rc-go').onclick=function(){st.max=30;chercher()};
  box.querySelector('.rc-in').addEventListener('keydown',function(e){if(e.key==='Enter'){st.max=30;chercher()}});
  Array.prototype.forEach.call(box.querySelectorAll('.rc-ph button'),function(b){b.onclick=function(){box.querySelector('.rc-f'+b.getAttribute('data-c')).click()}});
  Array.prototype.forEach.call(box.querySelectorAll('input[type=file]'),function(i){i.onchange=function(){photo(i.files&&i.files[0]);i.value=''}});
  chargerCI()}
function go(){var b=document.querySelector('nav.menu button[aria-controls=p-rch]'),pc=document.querySelector('nav.menu button[aria-controls=p-ci]');
  if(b&&pc){var pl=function(){var g=pc.getAttribute('data-grp');if(g&&b.getAttribute('data-grp')!==g)b.setAttribute('data-grp',g);b.style.setProperty('order','100','important')};pl();setTimeout(pl,800);setTimeout(pl,2500)}
  if(b)b.addEventListener('click',function(){setTimeout(rendre,30)});if(/recherche/i.test(location.hash))setTimeout(function(){if(b)b.click()},1500)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){setTimeout(go,0)});else setTimeout(go,0)})();</script>'''


def appliquer(s):
    b = '<button type="button" aria-expanded="false" aria-controls="p-ci"'
    assert s.count(b) == 1, 'recherche : bouton Loto Côte d’Ivoire introuvable'
    k = s.find(b)
    k = s.find('</button>', k) + len('</button>')
    s = s[:k] + '\n' + BOUTON.rstrip('\n') + s[k:]
    c = '<section class="panel card" id="p-tdj"'
    assert s.count(c) == 1
    s = s.replace(c, PANNEAU + c)
    for old, new in (("'p-dzj':['🎱','🔢'],", "'p-dzj':['🎱','🔢'],'p-rch':['🔎','🎱'],"),
                     ("'p-dzj':'Dizaine du jour',", "'p-dzj':'Dizaine du jour','p-rch':'Recherche de résultats',")):
        assert s.count(old) == 1, 'recherche : ' + old
        s = s.replace(old, new)
    h = s.find('</head>')
    s = s[:h] + CSS + s[h:]
    e = s.rfind('</body>')
    return s[:e] + SCRIPT + s[e:]
