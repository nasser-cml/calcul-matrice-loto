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
var BODY='M33 31 Q50 37 67 31 L80 37 L91 72 L80 76 L71 50 L72 96 L28 96 L29 50 L20 76 L9 72 L20 37 Z';
var MANCHES='M67 31 L80 37 L91 72 L80 76 L71 50 L70 40 Z M33 31 L20 37 L9 72 L20 76 L29 50 L30 40 Z';
var TOQUE='M37 27 Q36 7 51 7 Q63 7 64 20 L77 22 Q78 27 64 27 Z';
function motif(k,c){switch(k){
 case 1:return '<g fill="'+c+'"><rect x="33" y="30" width="8" height="70"/><rect x="47" y="30" width="8" height="70"/><rect x="61" y="30" width="8" height="70"/></g>';
 case 2:return '<g fill="'+c+'"><rect x="0" y="46" width="100" height="9"/><rect x="0" y="66" width="100" height="9"/><rect x="0" y="86" width="100" height="9"/></g>';
 case 3:return '<path d="M26 34 L40 30 L80 100 L64 100 Z" fill="'+c+'"/>';
 case 4:return '<path d="M50 44 L55.5 57 L69 57 L58 65 L62 78 L50 70 L38 78 L42 65 L31 57 L44.5 57 Z" fill="'+c+'"/>';
 case 5:return '<g fill="'+c+'"><path d="M39 44 L46 55 L39 66 L32 55Z"/><path d="M53 44 L60 55 L53 66 L46 55Z"/><path d="M61 66 L68 77 L61 88 L54 77Z"/><path d="M46 66 L53 77 L46 88 L39 77Z"/></g>';
 case 6:return '<g fill="'+c+'"><rect x="50" y="0" width="50" height="64"/><rect x="0" y="64" width="50" height="40"/></g>';
 case 7:return '<path d="M29 48 L50 66 L71 48 L71 61 L50 79 L29 61 Z" fill="'+c+'"/>';
 case 8:return '<g fill="'+c+'"><circle cx="40" cy="48" r="4.5"/><circle cx="60" cy="48" r="4.5"/><circle cx="50" cy="62" r="4.5"/><circle cx="40" cy="76" r="4.5"/><circle cx="60" cy="76" r="4.5"/><circle cx="50" cy="89" r="4.5"/></g>';
 case 9:return '<g fill="'+c+'"><path d="M28 38 L39 33 L74 96 L63 100Z"/><path d="M72 38 L61 33 L26 96 L37 100Z"/></g>';
 case 10:return '<rect x="50" y="0" width="50" height="100" fill="'+c+'"/>';
 case 11:return '<rect x="0" y="58" width="100" height="16" fill="'+c+'"/>';
 default:return ''}}
var CACHE={};
function svg(n){n=+n;if(CACHE[n])return CACHE[n];var i=(n-1+200)%PAL.length,p=PAL[i],k=(n-1+200)%12,
  mc=(k===0||k===4||k===8||k===11)?p[1]:p[0],tq=(k%3===0)?p[1]:p[0];
 var s='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><defs><clipPath id="c"><path d="'+BODY+'"/></clipPath>'+
  '<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient></defs>'+
  '<path d="'+BODY+'" fill="'+p[0]+'"/><g clip-path="url(#c)">'+motif(k,p[1])+'<path d="'+MANCHES+'" fill="'+mc+'"/>'+
  (k===5||k===8?'<g fill="'+p[0]+'"><circle cx="81" cy="62" r="3.5"/><circle cx="19" cy="62" r="3.5"/></g>':'')+'<path d="'+BODY+'" fill="url(#g)"/></g>'+
  '<path d="'+BODY+'" fill="none" stroke="#1a1a1a" stroke-width="2.2" stroke-linejoin="round"/>'+
  '<path d="'+TOQUE+'" fill="'+tq+'" stroke="#1a1a1a" stroke-width="2.2" stroke-linejoin="round"/>'+
  '<path d="M37 27 Q36 7 51 7 Q63 7 64 20 L77 22 Q78 27 64 27 Z" fill="url(#g)"/></svg>';
 return CACHE[n]='url("data:image/svg+xml;charset=utf-8,'+encodeURIComponent(s)+'")'}
window.__casaque=svg;
var SEL='.pmu .pc-n,.pb span,.pr > span,.cas-n';
function deco(){var L=document.querySelectorAll(SEL);for(var j=0;j<L.length;j++){var e=L[j],t=(e.textContent||'').trim();if(!/^\d{1,2}$/.test(t))continue;
  if(e.getAttribute('data-cas')===t)continue;e.setAttribute('data-cas',t);e.classList.add('cas');
  var w=e.offsetWidth||40;if(w<30)w=30;var lab=e.classList.contains('cas-on')?'#1f9d55':'#0d1b3d';
  e.style.setProperty('background',svg(t)+' center top/auto 64% no-repeat,linear-gradient('+lab+','+lab+') center bottom/100% 34% no-repeat','important');
  ['color:#fff','text-shadow:none','box-shadow:none','border-radius:7px','align-items:flex-end','justify-content:center','padding:0 0 '+Math.round(w*0.04)+'px 0',
   'height:'+Math.round(w*1.45)+'px','min-height:'+Math.round(w*1.45)+'px','width:'+w+'px','min-width:'+w+'px','font-size:'+Math.round(w*0.4)+'px','line-height:1',
   'font-family:Arial Black,Arial,sans-serif','font-weight:900','vertical-align:middle','overflow:hidden'].forEach(function(x){var i=x.indexOf(':');e.style.setProperty(x.slice(0,i),x.slice(i+1),'important')});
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
