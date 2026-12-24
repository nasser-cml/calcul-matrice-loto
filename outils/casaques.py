# PMU : chaque numéro de cheval est affiché dans une casaque de jockey (couleurs et motif propres à chaque numéro)
# Dessins originaux CML (pas les vraies casaques des propriétaires).

SCRIPT = r'''<style>
.cas{display:inline-flex!important;align-items:center!important;justify-content:center!important;box-sizing:border-box!important;
 border-radius:0!important;box-shadow:none!important;padding:16% 0 0 0!important;color:#111!important;text-shadow:none!important;
 font-family:"Arial Black",Arial,sans-serif!important;font-weight:900!important;line-height:1!important;filter:drop-shadow(0 2px 3px rgba(0,0,0,.45))}
.cas.pb-f,.cas.pb-o,.cas.pb-t,.cas.pb-x,.cas.pb-b,.cas.pb-a,.cas.pb-no,.cas.pb-ok,.cas.cas-on{border-bottom:4px solid transparent!important}
.cas.pb-f{border-bottom-color:#36e07f!important}.cas.pb-o{border-bottom-color:#4c8dff!important}.cas.pb-t{border-bottom-color:#ff5fb0!important}
.cas.pb-x{border-bottom-color:#21c4cc!important}.cas.pb-b{border-bottom-color:#ffd75a!important}.cas.pb-a,.cas.pb-no{border-bottom-color:#9aa3b5!important}
.cas.pb-ok,.cas.cas-on{border-bottom-color:#3fd68a!important;filter:drop-shadow(0 0 7px #3fd68a)!important}
</style>
<script>(function(){
var PAL=[['#0b2c8f','#ffffff'],['#d7261e','#ffd400'],['#ffffff','#0b8a3e'],['#ffd400','#111111'],['#1aa6e8','#ffffff'],['#7a1fa2','#ffd400'],
 ['#0b8a3e','#ffffff'],['#f28c00','#0b2c8f'],['#111111','#ff2f6d'],['#e91e63','#ffffff'],['#8b5a2b','#ffe08a'],['#00a19a','#111111'],
 ['#ffffff','#d7261e'],['#3949ab','#ff9800'],['#c62828','#ffffff'],['#9e9e9e','#0b2c8f'],['#ffeb3b','#7a1fa2'],['#004d40','#ffd400'],
 ['#ff7043','#111111'],['#5d4037','#80deea']];
var BODY='M30 14 L42 9 Q50 19 58 9 L70 14 L93 35 L80 49 L71 41 L71 93 L29 93 L29 41 L20 49 L7 35 Z';
function motif(k,c){switch(k){
 case 1:return '<g fill="'+c+'"><rect x="29" y="0" width="7" height="100"/><rect x="43" y="0" width="7" height="100"/><rect x="57" y="0" width="7" height="100"/></g>';
 case 2:return '<g fill="'+c+'"><rect x="0" y="30" width="100" height="9"/><rect x="0" y="52" width="100" height="9"/><rect x="0" y="74" width="100" height="9"/></g>';
 case 3:return '<path d="M22 22 L36 14 L82 92 L66 100 Z" fill="'+c+'"/>';
 case 4:return '<path d="M50 24 L55 37 L69 37 L58 45 L62 58 L50 50 L38 58 L42 45 L31 37 L45 37 Z" fill="'+c+'"/>';
 case 5:return '<g fill="'+c+'"><path d="M36 40 L43 50 L36 60 L29 50Z"/><path d="M50 40 L57 50 L50 60 L43 50Z"/><path d="M64 40 L71 50 L64 60 L57 50Z"/><path d="M43 62 L50 72 L43 82 L36 72Z"/><path d="M57 62 L64 72 L57 82 L50 72Z"/></g>';
 case 6:return '<g fill="'+c+'"><rect x="50" y="0" width="50" height="52"/><rect x="0" y="52" width="50" height="48"/></g>';
 case 7:return '<path d="M29 40 L50 60 L71 40 L71 52 L50 72 L29 52 Z" fill="'+c+'"/>';
 case 8:return '<g fill="'+c+'"><circle cx="38" cy="32" r="4.5"/><circle cx="62" cy="32" r="4.5"/><circle cx="36" cy="80" r="4.5"/><circle cx="64" cy="80" r="4.5"/><circle cx="50" cy="86" r="4"/></g>';
 case 9:return '<g fill="'+c+'"><path d="M24 18 L36 12 L82 90 L70 98Z"/><path d="M76 18 L64 12 L18 90 L30 98Z"/></g>';
 case 10:return '<rect x="50" y="0" width="50" height="100" fill="'+c+'"/>';
 case 11:return '<g fill="'+c+'"><path d="M70 14 L93 35 L80 49 L71 41Z"/><path d="M30 14 L7 35 L20 49 L29 41Z"/><rect x="0" y="84" width="100" height="10"/></g>';
 default:return '<path d="M70 14 L93 35 L80 49 L71 41Z M30 14 L7 35 L20 49 L29 41Z" fill="'+c+'"/>'}}
var CACHE={};
function svg(n){n=+n;if(CACHE[n])return CACHE[n];var i=(n-1+200)%PAL.length,p=PAL[i],k=(n-1+200)%12;
 var s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><clipPath id="c"><path d="'+BODY+'"/></clipPath></defs>'+
  '<path d="'+BODY+'" fill="'+p[0]+'"/><g clip-path="url(#c)">'+motif(k,p[1])+'</g>'+
  '<path d="'+BODY+'" fill="none" stroke="#111" stroke-width="2.4" stroke-linejoin="round"/>'+
  '<path d="M42 9 Q50 19 58 9" fill="none" stroke="#111" stroke-width="2.4"/>'+
  '<circle cx="50" cy="61" r="20" fill="#fff" stroke="#111" stroke-width="2"/>'+
  '<text x="50" y="'+(n>9?70:71.5)+'" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="'+(n>9?25:30)+'" fill="#111">'+n+'</text></svg>';
 return CACHE[n]='url("data:image/svg+xml;charset=utf-8,'+encodeURIComponent(s)+'")'}
window.__casaque=svg;
var SEL='.pmu .pc-n,.pb span,.pr > span,.cas-n';
function deco(){var L=document.querySelectorAll(SEL);for(var j=0;j<L.length;j++){var e=L[j],t=(e.textContent||'').trim();if(!/^\d{1,2}$/.test(t))continue;
  if(e.getAttribute('data-cas')===t)continue;e.setAttribute('data-cas',t);e.classList.add('cas');
  e.style.setProperty('background',svg(t)+' center/contain no-repeat','important');
  ['color:transparent','text-shadow:none','box-shadow:none','border-radius:0'].forEach(function(x){var i=x.indexOf(':');e.style.setProperty(x.slice(0,i),x.slice(i+1),'important')});
}}
var f=0;function plan(){if(f)return;f=1;(window.requestAnimationFrame||setTimeout)(function(){f=0;deco()})}
function go(){deco();try{new MutationObserver(plan).observe(document.body,{childList:true,subtree:true,characterData:true})}catch(e){}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();</script>'''


def appliquer(s):
    # pronostic PMU du jour (2e page d'accueil) et page de félicitation PMU : numéros marqués « cas-n »
    a = "function bl(L){return L.map(function(n){return '<span style=\"display:inline-flex;"
    assert s.count(a) == 1, 'casaques : pronostic PMU introuvable'
    s = s.replace(a, "function bl(L){return L.map(function(n){return '<span class=\"cas-n\" style=\"display:inline-flex;")
    b = "function bo(n,on){return '<span style=\\\"display:inline-flex;"
    if s.count(b) == 1:
        s = s.replace(b, "function bo(n,on){return '<span class=\\\"cas-n'+(on?' cas-on':'')+'\\\" style=\\\"display:inline-flex;")
    else:
        b2 = "function bo(n,on){return '<span style=\"display:inline-flex;"
        assert s.count(b2) == 1, 'casaques : félicitation PMU introuvable'
        s = s.replace(b2, "function bo(n,on){return '<span class=\"cas-n'+(on?' cas-on':'')+'\" style=\"display:inline-flex;")
    j = s.rfind('</body>')
    return s[:j] + SCRIPT + s[j:]
