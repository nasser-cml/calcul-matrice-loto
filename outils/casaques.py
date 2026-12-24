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
var BODY='M39 33 L61 33 L76 39 L93 76 L83 81 L71 55 L69 95 L31 95 L29 55 L17 81 L7 76 L24 39 Z';
var MANCHES='M61 33 L76 39 L93 76 L83 81 L71 55 L69 45 Z M39 33 L24 39 L7 76 L17 81 L29 55 L31 45 Z';
var TOQUE='M37 27 Q37 7 50 7 Q63 7 63 27 Z';
function motif(k,c){switch(k){
 case 1:return '<g fill="'+c+'"><rect x="33" y="30" width="7" height="70"/><rect x="47" y="30" width="7" height="70"/><rect x="61" y="30" width="7" height="70"/></g>';
 case 2:return '<g fill="'+c+'"><rect x="0" y="44" width="100" height="8"/><rect x="0" y="62" width="100" height="8"/><rect x="0" y="80" width="100" height="8"/></g>';
 case 3:return '<path d="M28 36 L40 32 L78 98 L64 100 Z" fill="'+c+'"/>';
 case 4:return '<path d="M50 40 L54.5 51 L66 51 L57 58 L60.5 69 L50 62 L39.5 69 L43 58 L34 51 L45.5 51 Z" fill="'+c+'"/>';
 case 5:return '<g fill="'+c+'"><path d="M38 44 L45 54 L38 64 L31 54Z"/><path d="M50 44 L57 54 L50 64 L43 54Z"/><path d="M62 44 L69 54 L62 64 L55 54Z"/><path d="M44 66 L51 76 L44 86 L37 76Z"/><path d="M56 66 L63 76 L56 86 L49 76Z"/></g>';
 case 6:return '<g fill="'+c+'"><rect x="50" y="0" width="50" height="62"/><rect x="0" y="62" width="50" height="40"/></g>';
 case 7:return '<path d="M29 46 L50 64 L71 46 L71 58 L50 76 L29 58 Z" fill="'+c+'"/>';
 case 8:return '<g fill="'+c+'"><circle cx="40" cy="44" r="4"/><circle cx="60" cy="44" r="4"/><circle cx="50" cy="54" r="4"/><circle cx="40" cy="64" r="4"/><circle cx="60" cy="64" r="4"/></g>';
 case 9:return '<g fill="'+c+'"><path d="M30 38 L40 33 L72 94 L62 98Z"/><path d="M70 38 L60 33 L28 94 L38 98Z"/></g>';
 case 10:return '<rect x="50" y="0" width="50" height="100" fill="'+c+'"/>';
 case 11:return '<g fill="'+c+'"><rect x="0" y="52" width="100" height="14"/></g>';
 default:return ''}}
var CACHE={};
function svg(n){n=+n;if(CACHE[n])return CACHE[n];var i=(n-1+200)%PAL.length,p=PAL[i],k=(n-1+200)%12,
  mc=(k===0||k===4||k===8||k===11)?p[1]:p[0],tq=(k%3===0)?p[1]:p[0];
 var s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><clipPath id="c"><path d="'+BODY+'"/></clipPath></defs>'+
  '<path d="'+BODY+'" fill="'+p[0]+'"/><g clip-path="url(#c)">'+motif(k,p[1])+'<path d="'+MANCHES+'" fill="'+mc+'"/>'+(k===5||k===8?'<g fill="'+p[0]+'"><circle cx="80" cy="62" r="3.5"/><circle cx="20" cy="62" r="3.5"/></g>':'')+'</g>'+
  '<path d="'+BODY+'" fill="none" stroke="#111" stroke-width="2.4" stroke-linejoin="round"/>'+
  '<path d="'+TOQUE+'" fill="'+tq+'" stroke="#111" stroke-width="2.4" stroke-linejoin="round"/>'+
  '<path d="M35 27 L67 27 L71 31 L35 31 Z" fill="'+(tq===p[0]?p[1]:p[0])+'" stroke="#111" stroke-width="2" stroke-linejoin="round"/>'+
  '<circle cx="50" cy="77" r="14.5" fill="#fff" stroke="#111" stroke-width="2"/>'+
  '<text x="50" y="'+(n>9?83.5:85)+'" text-anchor="middle" font-family="Arial Black,Arial,sans-serif" font-weight="900" font-size="'+(n>9?18:22)+'" fill="#111">'+n+'</text></svg>';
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
