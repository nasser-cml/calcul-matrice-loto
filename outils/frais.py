# Résultats Côte d'Ivoire toujours frais : si l'application reste ouverte (ou revient au premier plan),
# on revérifie donnees/ci.json toutes les 5 minutes ; s'il y a un nouveau tirage, on recharge la page.
SCRIPT = r'''<script>(function(){
var enCours=false,dern=Date.now();
function connus(){try{var o=JSON.parse(localStorage.getItem('cml_res')||'{}');return (o.ci||[]).map(String)}catch(e){return []}}
function verifier(){if(enCours||document.hidden)return;var a=document.activeElement;if(a&&/INPUT|TEXTAREA|SELECT/.test(a.tagName))return;
 enCours=true;dern=Date.now();
 fetch('https://raw.githubusercontent.com/nasser-cml/calcul-matrice-loto/main/donnees/ci.json?t='+Math.floor(Date.now()/60000),{cache:'no-store'})
 .then(function(r){return r.ok?r.json():[]}).then(function(L){enCours=false;if(!Array.isArray(L)||!L.length)return;var k=connus(),s={};k.forEach(function(x){s[x]=1});
  var neuf=L.map(String).filter(function(x){return !s[x]});
  if(k.length&&neuf.length){try{var o=JSON.parse(localStorage.getItem('cml_res')||'{}');o.ci=(o.ci||[]).concat(neuf);localStorage.setItem('cml_res',JSON.stringify(o))}catch(e){}location.reload()}})
 .catch(function(){enCours=false})}
setInterval(verifier,300000);
document.addEventListener('visibilitychange',function(){if(!document.hidden&&Date.now()-dern>120000)setTimeout(verifier,1500)})})();</script>'''


def appliquer(s):
    j = s.rfind('</body>')
    return s[:j] + SCRIPT + s[j:]
