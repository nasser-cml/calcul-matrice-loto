# Menu « Résultats du jour » dans Loto Côte d'Ivoire (comme lotobonheur.ci/resultats) + raccourci sur l'accueil
# + lien direct https://calcul-matrice-loto.pages.dev/#resultats-ci
CARTE = ('    <button type="button" class="ci-c dir" data-sub="dir" style="background:linear-gradient(135deg,#0a8a3a,#05451d)">'
         '<span class="ci-ct">Résultats du jour<br>Côte d’Ivoire</span><span class="ci-ci" aria-hidden="true">🟢</span>'
         '<span class="ci-gift" style="background:#f77f00">🔴 En direct</span></button>\n')
SOUS = '  <div class="ci-sub" id="ci-dir" hidden><div id="cid-app"></div></div>\n'
RACC = ('  <button type="button" class="gb cid-r" aria-label="Résultats Côte d’Ivoire"><span class="ic big" aria-hidden="true">🇨🇮</span>'
        '<span class="tx">Résultats Côte d’Ivoire</span><span class="tag free">FREE</span></button>\n')

CSS = r'''<style>
#cid-app{padding:2px 0 10px}
#cid-app h3{margin:0 0 4px;text-align:center}
#cid-app .cd-i{text-align:center;font-size:13px;opacity:.85;margin:0 0 10px}
#cid-app .cd-j{font:900 19px system-ui,sans-serif;margin:16px 4px 8px}
#cid-app .cd-t{background:#fff;color:#14241a;border-radius:16px;padding:12px 12px 10px;margin:0 0 10px;box-shadow:0 2px 10px rgba(0,0,0,.18)}
#cid-app .cd-n{font:900 17px system-ui,sans-serif;display:flex;justify-content:space-between;align-items:center;margin-bottom:8px}
#cid-app .cd-n small{font:800 13px system-ui,sans-serif;background:#e9f6ee;color:#0a8a3a;border-radius:8px;padding:3px 8px}
#cid-app .cd-r{display:flex;align-items:center;gap:6px;margin:5px 0}
#cid-app .cd-r>b{flex:0 0 74px;font:800 13px system-ui,sans-serif;text-align:right;color:#3d4d44}
#cid-app .cd-r span{flex:1 1 0;max-width:44px;aspect-ratio:1;border-radius:50%;background:#0a8a3a;color:#fff;display:flex;align-items:center;justify-content:center;font:900 17px system-ui,sans-serif}
#cid-app .cd-r.m span{background:#fff;color:#0a8a3a;border:2.5px solid #0a8a3a}
#cid-app .cd-a{display:flex;gap:8px;margin-top:8px}
#cid-app .cd-a>*{flex:1;padding:9px;border-radius:10px;border:0;font:800 13px system-ui,sans-serif;text-align:center;text-decoration:none;cursor:pointer}
#cid-app .cd-cp{background:#2b3a55;color:#fff}#cid-app .cd-wa{background:#1f9d55;color:#fff}
#cid-app .cd-off{display:block;margin:14px 0 0;padding:13px;border-radius:12px;background:#f77f00;color:#fff;text-align:center;font:800 15px system-ui,sans-serif;text-decoration:none}
#cid-app .cd-plus{display:block;width:100%;margin:6px 0 0;padding:12px;border-radius:12px;border:1.5px solid #0a8a3a;background:transparent;color:inherit;font:800 15px system-ui,sans-serif;cursor:pointer}
html body nav.menu.cartes button.cid-r{--tg:linear-gradient(160deg,#ff9a2e,#0a8a3a)!important}
</style>'''

SCRIPT = r'''<script>(function(){
var JN=['Dimanche','Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi'];
var SP={'Digital Reveil 7h':['Digital Réveil','07h'],'Digital Reveil 8h':['Soleil','08h'],'Soleil':['Soleil','08h'],'Digital 21h':['Digital','21h'],'Digital 22h':['Digital','22h'],'Digital 23h':['Digital','23h'],
 'Special Weekend 1h':['Spécial Week-end','01h'],'Special Weekend 3h':['Spécial Week-end','03h'],'Afterwork':['Afterwork','18h']};
[['Reveil','Réveil'],['Etoile','Étoile'],['Akwaba','Akwaba'],['La Matinale','La Matinale'],['Emergence','Émergence'],['Sika','Sika'],['Premiere Heure','Première Heure'],['Fortune','Fortune'],['Baraka','Baraka'],
 ['Kado','Kado'],['Privilege','Privilège'],['Monni','Monni'],['Cash','Cash'],['Solution','Solution'],['Wari','Wari'],['Soutra','Soutra'],['Diamant','Diamant'],['Moaye','Moaye'],['Benediction','Bénédiction'],['Prestige','Prestige'],['Awale','Awalé']]
 .forEach(function(x,i){SP[x[0]]=[x[1],['10h','13h','16h'][i%3]]});
var L=[],jours=3;
function z(n){n=+n;return (n<10?'0':'')+n}
function lire(liste){var by={};(liste||[]).forEach(function(it){var p=String(it).split('~');if(p.length<3||!/^\d{4}-\d\d-\d\d$/.test(p[0]))return;
  var m=SP[p[1].trim()]||[p[1].trim(),''],g=p[2].trim().split(/\D+/).filter(Boolean),mc=p[3]?p[3].trim().split(/\D+/).filter(Boolean):[];if(g.length!==5)return;
  by[p[0]+'|'+m[0]+'|'+m[1]]={d:p[0],n:m[0],h:m[1],g:g,m:mc.length===5?mc:null}});
  return Object.keys(by).map(function(k){return by[k]}).sort(function(a,b){return a.d!==b.d?(a.d<b.d?1:-1):(a.h<b.h?1:-1)})}
function texte(t){var p=t.d.split('-');return '🇨🇮 *'+t.n+(t.h?' '+t.h:'')+'*\n📅 '+JN[new Date(+p[0],+p[1]-1,+p[2]).getDay()]+' '+p[2]+'/'+p[1]+'/'+p[0]+'\n\n🎯 *Gagnants :* '+t.g.map(z).join(' - ')+
  (t.m?'\n⚙️ *Machine :* '+t.m.map(z).join(' - '):'')+'\n\n🍀 Bonne chance, à bientôt.\n*Équipe Calcul Matrice Loto (CML)*'}
function rendre(){var box=document.getElementById('cid-app');if(!box)return;
  var h='<h3>🟢 Résultats du jour · Côte d’Ivoire</h3><p class="cd-i">Résultats officiels Loto Bonheur, mis à jour tout seuls après chaque tirage.</p>';
  if(!L.length){box.innerHTML=h+'<p style="text-align:center;padding:24px">⏳ Chargement des résultats…</p>';return}
  var ds=[];L.forEach(function(t){if(ds.indexOf(t.d)<0)ds.push(t.d)});ds=ds.slice(0,jours);
  ds.forEach(function(d){var p=d.split('-');h+='<div class="cd-j">'+JN[new Date(+p[0],+p[1]-1,+p[2]).getDay()]+' '+p[2]+'/'+p[1]+'</div>';
    L.filter(function(t){return t.d===d}).forEach(function(t){var i=L.indexOf(t);
      h+='<div class="cd-t"><div class="cd-n">'+t.n+(t.h?'<small>'+t.h+'</small>':'')+'</div>'+
        '<div class="cd-r"><b>Gagnants :</b>'+t.g.map(function(v){return '<span>'+(+v)+'</span>'}).join('')+'</div>'+
        (t.m?'<div class="cd-r m"><b>Machine :</b>'+t.m.map(function(v){return '<span>'+(+v)+'</span>'}).join('')+'</div>':'')+
        '<div class="cd-a"><button type="button" class="cd-cp" data-i="'+i+'">📋 Copier</button><a class="cd-wa" target="_blank" rel="noopener" href="https://api.whatsapp.com/send?text='+encodeURIComponent(texte(t))+'">📲 WhatsApp</a></div></div>'})});
  h+='<button type="button" class="cd-plus">📅 Voir les jours précédents</button><a class="cd-off" href="https://lotobonheur.ci/resultats" target="_blank" rel="noopener">🌐 Voir sur le site officiel lotobonheur.ci</a>';
  box.innerHTML=h;
  Array.prototype.forEach.call(box.querySelectorAll('.cd-cp'),function(b){b.onclick=function(){var tx=texte(L[+b.getAttribute('data-i')]),ok=function(){b.textContent='✅ Copié';setTimeout(function(){b.textContent='📋 Copier'},1500)};
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(tx).then(ok,function(){prompt('Copie ce texte :',tx)});else prompt('Copie ce texte :',tx)}});
  box.querySelector('.cd-plus').onclick=function(){jours+=3;rendre()}}
function charger(){var loc=[];try{loc=(JSON.parse(localStorage.getItem('cml_res')||'{}').ci||[])}catch(e){}
  L=lire(loc.concat(String(window.RCI_MAJ||'').split(';')));rendre();
  fetch('https://raw.githubusercontent.com/nasser-cml/calcul-matrice-loto/main/donnees/ci.json?t='+Math.floor(Date.now()/60000),{cache:'no-store'}).then(function(r){return r.ok?r.json():[]})
   .then(function(a){if(Array.isArray(a)&&a.length){L=lire(loc.concat(String(window.RCI_MAJ||'').split(';'),a.map(String)));rendre()}}).catch(function(){})}
function ouvrir(){var ci=document.querySelector('nav.menu button[aria-controls=p-ci]');if(ci)ci.click();setTimeout(function(){if(window.ciSub){window.ciSub('dir');try{history.pushState({p:'p-ci',sub:'dir'},'')}catch(e){}}},120)}
window.__ciDirOuvrir=ouvrir;window.__ciLire=lire;window.__ciSP=SP;
function go(){var o=window.ciSub;if(o&&!o.__dir){window.ciSub=function(k){o(k);var D=document.getElementById('ci-dir');if(D)D.hidden=k!=='dir';
    if(k==='dir'){var abt=document.getElementById('ab-t');if(abt)abt.textContent='Résultats du jour Côte d’Ivoire';charger()}};window.ciSub.__dir=1}
  var r=document.querySelector('button.cid-r'),pc=document.querySelector('nav.menu button[aria-controls=p-ci]');
  if(r&&pc){var pl=function(){if(r.previousElementSibling!==pc)pc.parentNode.insertBefore(r,pc.nextSibling);var g=pc.getAttribute('data-grp');if(g&&r.getAttribute('data-grp')!==g)r.setAttribute('data-grp',g);r.style.setProperty('order','99','important')};pl();setTimeout(pl,800);setTimeout(pl,2500)}
  if(r)r.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();ouvrir()},true);
  if(/resultats-ci/i.test(location.hash))setTimeout(ouvrir,1500);
  setInterval(function(){var D=document.getElementById('ci-dir');if(D&&!D.hidden&&!document.hidden)charger()},120000)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){setTimeout(go,0)});else setTimeout(go,0)})();</script>'''


def appliquer(s):
    a = '<button type="button" class="ci-c res" data-sub="res">'
    assert s.count(a) == 1, 'ci_direct : carte Résultat introuvable'
    s = s.replace(a, CARTE.strip() + '\n    ' + a)
    b = '<div class="ci-sub" id="ci-res" hidden>'
    assert s.count(b) == 1
    s = s.replace(b, SOUS.strip() + '\n  ' + b)
    c = '<button type="button" class="gb" data-g="niger" aria-label="Loto Niger">'
    assert s.count(c) == 1, 'ci_direct : bouton Loto Niger introuvable'
    s = s.replace(c, RACC.strip() + '\n  ' + c)
    h = s.find('</head>')
    s = s[:h] + CSS + s[h:]
    e = s.rfind('</body>')
    return s[:e] + SCRIPT + s[e:]
