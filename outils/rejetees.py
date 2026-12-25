# Boules rejetées : nom d'origine, liste du jour envoyée par Nasser (donnees/rejetees.json), boutons Copier / Partager WhatsApp
import json, os

SCRIPT = r'''<script>(function(){
var DEF=%s;
function esc(t){return String(t).replace(/[<>&]/g,'')}
function texteWA(d,jl){var L=['*#Boules #rejetées pour le #divertissement 💯 de ce '+jl+'*',''];
  d.pays.forEach(function(p){L.push(p.code==='ne'?'*'+p.nom.toUpperCase()+'*'+p.drapeau:p.nom+' '+p.drapeau);p.series.forEach(function(s){L.push(s)});L.push('')});
  L.push('🍀 Bonne chance, à bientôt.','*Équipe Calcul Matrice Loto*');return L.join('\n')}
function texteAuto(box,jl){var L=['*#Boules #rejetées pour le #divertissement 💯 de ce '+jl+'*',''];
  [].forEach.call(box.querySelectorAll('.rj-c'),function(c){var p=(c.querySelector('.rj-p')||{}).textContent||'';L.push(c.classList.contains('ne')?'*'+p.replace(/^\S+\s*/,'').toUpperCase()+'*🇳🇪':p.replace(/^(\S+)\s+(.*)$/,'$2 $1'));
    [].forEach.call(c.querySelectorAll('.rj-l'),function(l){L.push([].map.call(l.querySelectorAll('.rj-b'),function(b){return b.textContent}).join('-'))});L.push('')});
  L.push('🍀 Bonne chance, à bientôt.','*Équipe Calcul Matrice Loto*');return L.join('\n')}
function boutons(box,txt){var d=document.createElement('div');d.className='rj-act';
  d.innerHTML='<button type="button" class="rj-cp">📋 Copier</button><a class="rj-wa" target="_blank" rel="noopener">Partager sur WhatsApp</a>';box.appendChild(d);
  d.querySelector('.rj-wa').href='https://api.whatsapp.com/send?text='+encodeURIComponent(txt);
  d.querySelector('.rj-cp').onclick=function(){var b=this,ok=function(){b.textContent='✅ Copié';setTimeout(function(){b.textContent='📋 Copier'},1500)};
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(txt).then(ok,function(){prompt('Copie ce texte :',txt)});else prompt('Copie ce texte :',txt)}}
function rendre(d){var box=document.getElementById('rej-app');if(!box||!window.__rejIso)return;var jl=window.__rejJl||'';
  if(d&&d.iso===window.__rejIso&&d.pays&&d.pays.length){
    var h='<div class="rj-h"><h2>🚫 Boules rejetées</h2><p>pour le <b>divertissement</b> 💯 de ce <b>'+esc(jl)+'</b></p></div>';
    d.pays.forEach(function(p){h+='<div class="rj-c rj-'+esc(p.code)+(p.code==='ne'?' ne':'')+'"><div class="rj-p">'+p.drapeau+' '+esc(p.nom)+'</div>';
      p.series.forEach(function(s){h+='<div class="rj-l">'+String(s).split(/[^0-9]+/).filter(Boolean).map(function(b){return '<span class="rj-b">'+(b.length<2?'0':'')+b+'</span>'}).join('')+'</div>'});h+='</div>'});
    h+='<p class="rj-f" style="color:#fff;font-weight:700">#divertissement 💯</p>';box.innerHTML=h;boutons(box,texteWA(d,jl))}
  else if(!box.querySelector('.rj-act'))boutons(box,texteAuto(box,jl))}
window.__rejRendre=rendre;
function go(){rendre(DEF);try{fetch('https://raw.githubusercontent.com/nasser-cml/calcul-matrice-loto/main/donnees/rejetees.json?t='+Math.floor(Date.now()/300000),{cache:'no-store'}).then(function(r){return r.ok?r.json():null}).then(function(d){if(d&&(!DEF||d.iso!==DEF.iso||JSON.stringify(d)!==JSON.stringify(DEF)))rendre(d)}).catch(function(){})}catch(e){}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();</script>'''

CSS = '''<style>.rj-act{display:flex;gap:8px;margin-top:12px}.rj-act>*{flex:1;padding:13px;border-radius:12px;border:0;font:800 15px system-ui,sans-serif;text-align:center;text-decoration:none}
.rj-cp{background:#2b3a55;color:#fff}.rj-wa{background:#1f9d55;color:#fff}</style>'''


def appliquer(s):
    a = '["Boules rejetées","Boules écartées"],'
    assert s.count(a) == 1, 'rejetees : renommage introuvable'
    s = s.replace(a, '')
    b = "var iso=isoOf(cible),jl=cible.toLocaleDateString('fr-FR',{weekday:'long',day:'numeric',month:'long',year:'numeric'});\n    var r=prng('REJ|'+iso)"
    assert s.count(b) == 1, 'rejetees : bloc des boules rejetées introuvable'
    s = s.replace(b, b.replace("var r=prng('REJ|'+iso)", "window.__rejIso=iso;window.__rejJl=jl;var r=prng('REJ|'+iso)"))
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'donnees', 'rejetees.json'), encoding='utf-8'))
    i = s.find('</head>')
    s = s[:i] + CSS + s[i:]
    j = s.rfind('</body>')
    return s[:j] + (SCRIPT % json.dumps(d, ensure_ascii=False)) + s[j:]
