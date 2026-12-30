# Menu PMU « Rapport PMU Niger » : arrivée + rapports officiels LONANI (donnees/rapport_niger.json), Copier / WhatsApp.
import json, os
BOUTON = ('  <button type="button" aria-expanded="false" aria-controls="p-rap"><span class="ic" aria-hidden="true">📊</span>'
          '<span class="tx">Rapport PMU Niger</span><span class="tag free">FREE</span></button>\n')
PANNEAU = '<section class="panel card" id="p-rap" hidden aria-label="Rapport PMU Niger"><div id="rap-app"></div></section>\n'
CSS = r'''<style>
#rap-app{padding:4px 0 8px;color:#fff}
#rap-app .rp-h{text-align:center}#rap-app .rp-h h3{margin:0;color:#f4c542;font:900 22px system-ui,sans-serif}
#rap-app .rp-c{font:800 15px system-ui,sans-serif;margin-top:4px}#rap-app .rp-d{font:700 13px system-ui,sans-serif;opacity:.85}
#rap-app .rp-a{display:flex;justify-content:center;gap:6px;margin:10px 0}
#rap-app .rp-a span{width:46px;height:46px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:#fff;color:#0b3d1d;font:900 21px system-ui,sans-serif;box-shadow:0 0 0 3px #3fd68a}
#rap-app .rp-g{background:rgba(255,255,255,.06);border:2px solid #f4c542;border-radius:14px;margin:8px 0;padding:8px 12px}
#rap-app .rp-g b{display:block;color:#f4c542;font:900 17px system-ui,sans-serif;margin-bottom:3px}
#rap-app .rp-l{display:flex;justify-content:space-between;font:700 15px/1.7 system-ui,sans-serif;border-bottom:1px dashed rgba(255,255,255,.15)}
#rap-app .rp-l:last-child{border:0}#rap-app .rp-l i{font-style:normal;font-weight:900;color:#3fd68a}
#rap-app .rp-x{display:flex;gap:6px;margin-top:10px}#rap-app .rp-x>*{flex:1;padding:11px 4px;border-radius:10px;border:0;font:800 14px system-ui,sans-serif;text-align:center;text-decoration:none;color:#fff;cursor:pointer}
#rap-app .rp-cp{background:#2b3a55}#rap-app .rp-wa{background:#1f9d55}
#rap-app .rp-j{display:flex;flex-wrap:wrap;gap:5px;justify-content:center;margin-top:12px}
#rap-app .rp-j button{border:1px solid #f4c542;background:transparent;color:#f4c542;border-radius:999px;padding:5px 10px;font:800 12px system-ui,sans-serif}
#rap-app .rp-j button.on{background:#f4c542;color:#1a1200}
</style>'''
SCRIPT = r'''<script>(function(){var D=window.__RAPN||[],cur=0;var JR=['Dimanche','Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi'],MO=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'];
function dl(iso){var p=iso.split('-'),d=new Date(+p[0],+p[1]-1,+p[2]);return JR[d.getDay()]+' '+(+p[2])+' '+MO[+p[1]-1]+' '+p[0]}
function grp(r){var G=[],ix={};r.rap.forEach(function(x){if(!(x[0] in ix)){ix[x[0]]=G.length;G.push({n:x[0],l:[]})}G[ix[x[0]]].l.push([x[1],x[2]])});return G}
function texte(r){var s='🏇 *Rapport PMU Niger*\n📅 '+dl(r.iso)+'\n🏁 '+r.course+'\n\n🏆 *Arrivée : '+r.arr.join(' - ')+'*\n'+(r.np?'🚫 Non partants : '+r.np+'\n':'');
  grp(r).forEach(function(g){s+='\n💰 *'+g.n+'*\n';g.l.forEach(function(l){s+='▪ '+l[0]+' : '+l[1]+' F\n'})});return s+'\n🍀 Bonne chance, à bientôt.\n*Équipe Calcul Matrice Loto (CML)*'}
function rendre(){var box=document.getElementById('rap-app');if(!box)return;if(!D.length){box.innerHTML='<p style="text-align:center;padding:20px">⏳ Le rapport sera publié après la course.</p>';return}
  var r=D[cur],h='<div class="rp-h"><h3>📊 Rapport PMU Niger 🇳🇪</h3><div class="rp-c">🏁 '+r.course+'</div><div class="rp-d">📅 '+dl(r.iso)+'</div></div>'+
   '<div style="text-align:center;font:900 15px system-ui;margin-top:10px">🏆 Arrivée</div><div class="rp-a">'+r.arr.map(function(n){return '<span>'+n+'</span>'}).join('')+'</div>'+
   (r.np?'<div style="text-align:center;font:700 13px system-ui">🚫 Non partants : '+r.np+'</div>':'');
  grp(r).forEach(function(g){h+='<div class="rp-g"><b>💰 '+g.n+'</b>'+g.l.map(function(l){return '<div class="rp-l"><span>'+l[0]+'</span><i>'+l[1]+' F</i></div>'}).join('')+'</div>'});
  h+='<div class="rp-x"><button type="button" class="rp-cp">📋 Copier</button><a class="rp-wa" target="_blank" rel="noopener" href="https://api.whatsapp.com/send?text='+encodeURIComponent(texte(r))+'">📲 WhatsApp</a></div>';
  if(D.length>1)h+='<div class="rp-j">'+D.slice(0,10).map(function(x,i){var p=x.iso.split('-');return '<button type="button" data-i="'+i+'" class="'+(i===cur?'on':'')+'">'+p[2]+'/'+p[1]+'</button>'}).join('')+'</div>';
  h+='<p style="text-align:center;font:700 11px system-ui;opacity:.7;margin-top:10px">Rapports officiels PMU Niger (LONANI), en francs CFA.</p>';
  box.innerHTML=h;var b=box.querySelector('.rp-cp');b.onclick=function(){var t=texte(r),k=function(){b.textContent='✅ Copié';setTimeout(function(){b.textContent='📋 Copier'},1500)};if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(k,function(){prompt('Copie ce texte :',t)});else prompt('Copie ce texte :',t)};
  Array.prototype.forEach.call(box.querySelectorAll('.rp-j button'),function(x){x.onclick=function(){cur=+x.getAttribute('data-i');rendre()}})}
rendre();fetch('https://raw.githubusercontent.com/nasser-cml/calcul-matrice-loto/main/donnees/rapport_niger.json?t='+Math.floor(Date.now()/60000),{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(a){if(Array.isArray(a)&&a.length){D=a.sort(function(x,y){return x.iso<y.iso?1:-1});window.__RAPN=D;cur=0;rendre()}}).catch(function(){})})();</script>'''


def appliquer(s):
    b = '<button type="button" aria-expanded="false" aria-controls="p-cli">'
    assert s.count(b) == 1, 'rapport : bouton Cliqué introuvable'
    k = s.find(b); k = s.find('</button>', k) + len('</button>\n')
    s = s[:k] + BOUTON + s[k:]
    c = '<section class="panel card cli" id="p-cli"'
    assert s.count(c) == 1
    s = s.replace(c, PANNEAU + c)
    for old, new in (("'p-term':'Le coup sûr des terminaisons Loto',", "'p-term':'Le coup sûr des terminaisons Loto','p-rap':'Rapport PMU Niger',"), ("'p-cli':['🎯','🏇'],", "'p-cli':['🎯','🏇'],'p-rap':['📊','🏇'],"), ("'p-cli':'pmu',", "'p-cli':'pmu','p-rap':'pmu',")):
        assert s.count(old) == 1, 'rapport : ' + old
        s = s.replace(old, new)
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'donnees', 'rapport_niger.json'), encoding='utf-8'))
    d.sort(key=lambda x: x['iso'], reverse=True)
    h = s.find('</head>')
    s = s[:h] + CSS + '<script>window.__RAPN=' + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + ';</script>' + s[h:]
    e = s.rfind('</body>')
    return s[:e] + SCRIPT + s[e:]
