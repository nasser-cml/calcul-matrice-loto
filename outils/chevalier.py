"""Menu PMU « Le Chevalier » : journal de pronostics du jour, personnel à chaque membre,
tiré des pronostics de la presse (PMU.inter). Et menus / sous-menus agrandis pour Android."""

import os as _os
HTML = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'chevalier_style.html'),encoding='utf8').read()

JS = r'''<script>(function(){
  var box=document.getElementById('chev');if(!box)return;
  function rng(s){var h=1779033703^s.length;for(var i=0;i<s.length;i++){h=Math.imul(h^s.charCodeAt(i),3432918353);h=h<<13|h>>>19}
    return function(){h=Math.imul(h^(h>>>16),2246822507);h=Math.imul(h^(h>>>13),3266489909);return ((h^=h>>>16)>>>0)/4294967296}}
  function tel(){try{var i=JSON.parse(localStorage.getItem('shema_info_v2')||'null');return i&&i.t?String(i.t).replace(/\D/g,'').slice(-8):'x'}catch(e){return 'x'}}
  function classement(inter,np){var sc={};(inter||[]).forEach(function(x){(x.l||[]).forEach(function(n,i){n=+n;sc[n]=(sc[n]||0)+(8-i)})});
    return Object.keys(sc).map(Number).filter(function(n){return np.indexOf(n)<0}).sort(function(a,b){return sc[b]-sc[a]||a-b})}
  function melange(L,r){L=L.slice();for(var k=L.length-1;k>0;k--){var j=Math.floor(r()*(k+1)),t=L[k];L[k]=L[j];L[j]=t}return L}
  // Tirage du journal pour un membre et une course
  function journal(inter,cle,partants,np,tt){
    var r=rng('CHEVALIER|'+(tt||tel())+'|'+cle),C=classement(inter,np);
    partants.forEach(function(n){if(C.indexOf(n)<0&&np.indexOf(n)<0)C.push(n)});
    var tete=melange(C.slice(0,5),r),mil=melange(C.slice(5,10),r),bas=melange(C.slice(10),r);
    var O=tete.concat(mil,bas),pris={};function prendre(L){for(var i=0;i<L.length;i++)if(!pris[L[i]]){pris[L[i]]=1;return L[i]}return null}
    var piliers=[prendre(tete),prendre(tete)],lance=prendre(tete.concat(mil)),assoc=[prendre(tete.concat(mil)),prendre(mil.concat(tete)),prendre(mil.concat(bas))],
      joker=prendre(mil.concat(tete)),outsider=prendre(bas.length?bas:mil),suivre=[prendre(mil.concat(bas)),prendre(bas.concat(mil))],
      atout=prendre(mil.concat(bas,tete)),inatt=[prendre(bas.concat(mil)),prendre(bas.concat(mil))];
    var sel=melange(C.slice(0,9),r).slice(0,8),chf=[1+Math.floor(r()*9),1+Math.floor(r()*9)],blason=String(100+Math.floor(r()*900));
    return {piliers:piliers,lance:lance,assoc:assoc,joker:joker,outsider:outsider,suivre:suivre,atout:atout,inatt:inatt,sel:sel,chf:chf,blason:blason}}
  window.__chevJ=journal;
  var MOTS=['En forme','Régulier','Bien placé','À reprendre','Surprise','Attention','Pour une place','Revient bien','Logique','Sérieux client','Peut créer la surprise','Belle limite'];
__RENDU__
  rendre();setTimeout(rendre,4000);
})();</script>'''

CSS_MENU = ("<style>html body nav.menu.cartes.ios:not([data-v=home]){grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:22px 8px!important;padding:14px 8px!important}"
            "html body nav.menu.cartes.ios:not([data-v=home])>*>.ic,html body nav.menu.cartes.ios:not([data-v=home])>*>.elo-lg{width:88px!important;max-width:88px!important;height:88px!important;font-size:44px!important}"
            "html body nav.menu.cartes.ios:not([data-v=home])>*>.tx{font-size:15px!important;font-weight:800!important;line-height:1.2!important;margin-top:8px!important}"
            "html body nav.menu.cartes.ios[data-v=home]{min-height:70vh;align-content:center!important}"
            "html body nav.menu.cartes.ios[data-v=home]>*>.ic,html body nav.menu.cartes.ios[data-v=home]>*>.elo-lg{width:min(36vw,150px)!important;max-width:min(36vw,150px)!important;height:min(36vw,150px)!important}"
            "html body nav.menu.cartes.ios[data-v=home]>*>.tx{font-size:19px!important}"
            "nav.menu.cartes.ios button[aria-controls=p-chev]>.ic{display:flex!important;align-items:center!important;justify-content:center!important;background:linear-gradient(180deg,#1d4f9a,#0f2a55)!important;font-size:46px!important;border-radius:22px!important}</style>")

JS = JS.replace('__RENDU__', open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)),'chevalier_rendu.js'),encoding='utf8').read())

def appliquer(s):
    def rep(a, b):
        nonlocal s
        assert s.count(a) == 1, 'chevalier : introuvable ' + a[:60]
        s = s.replace(a, b)
    rep('  <button type="button" aria-expanded="false" aria-controls="p-pvip">',
        '  <button type="button" aria-expanded="false" aria-controls="p-chev" aria-label="Le Chevalier, journal du Quinté"><span class="ic" aria-hidden="true">♞</span><span class="tx">Le Chevalier</span><span class="tag free">FREE</span></button>\n'
        '  <button type="button" aria-expanded="false" aria-controls="p-pvip">')
    rep('<section id="p-shema" hidden', HTML + '\n<section id="p-shema" hidden')
    rep("'p-pvip':'pmu'", "'p-pvip':'pmu','p-chev':'pmu'")
    i = s.find('</head>'); s = s[:i] + CSS_MENU + s[i:]
    i = s.rfind('</body>'); s = s[:i] + JS + s[i:]
    return s
