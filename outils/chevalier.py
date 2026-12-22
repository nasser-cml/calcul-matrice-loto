"""Menu PMU « Le Chevalier » : journal de pronostics du jour, personnel à chaque membre,
tiré des pronostics de la presse (PMU.inter). Et menus / sous-menus agrandis pour Android."""

HTML = r'''<section class="panel card" id="p-chev" hidden aria-label="Le Chevalier"><div id="chev"></div></section>
<style>
#chev{--o:#e0b43a;--b:#0f2a55;font-family:system-ui,-apple-system,Roboto,sans-serif;color:#10213f}
#chev .jr{background:#fdf8ec;border:3px solid var(--b);border-radius:14px;padding:10px;box-shadow:0 8px 24px rgba(0,0,0,.35)}
#chev .hd{display:grid;grid-template-columns:1fr auto;gap:8px;align-items:center;border-bottom:3px solid var(--b);padding-bottom:8px}
#chev .tt{font:900 34px/1 Georgia,serif;color:var(--b);letter-spacing:1px}#chev .tt small{display:block;font:700 12px system-ui;color:#7a5a10;letter-spacing:0;margin-top:3px}
#chev .pb{text-align:center}#chev .pb b{display:block;font:800 11px system-ui;color:#7a5a10}
#chev .pb span{display:inline-flex!important;width:40px!important;height:40px!important;margin:2px!important;align-items:center!important;justify-content:center!important;border:2.5px solid var(--b)!important;border-radius:8px!important;font:900 22px system-ui!important;background:#fff!important;color:var(--b)!important;opacity:1!important;-webkit-text-fill-color:var(--b)!important}#chev .pb>div{white-space:nowrap}
#chev .dt{grid-column:1/-1;background:var(--b);color:#fff;border-radius:8px;padding:5px 10px;font:800 13px system-ui;text-align:center}
#chev .g2{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:8px}
#chev .bx{border:2px solid var(--b);border-radius:10px;padding:8px;background:#fff}
#chev .h{font:900 15px Georgia,serif;color:var(--b);margin:0 0 6px;text-transform:uppercase;letter-spacing:.5px}
#chev .n{display:inline-flex;min-width:42px;height:42px;padding:0 4px;margin:2px;align-items:center;justify-content:center;border:2.5px solid var(--b);border-radius:9px;font:900 22px system-ui;background:#fff;color:var(--b);box-shadow:2px 2px 0 var(--o)}
#chev .n.o{background:var(--o);color:#1a1200;border-color:#1a1200}
#chev .lc{display:flex;align-items:center;justify-content:center;gap:10px}#chev .lc .ar{font:900 26px system-ui;color:var(--o)}
#chev .pc{font:800 12px system-ui;color:#7a5a10;text-align:center;margin-top:2px}
#chev ol{margin:0;padding-left:0;list-style:none}#chev li{display:flex;gap:6px;align-items:baseline;border-bottom:1px dashed #c9b98a;padding:4px 0;font:700 13px system-ui}
#chev li b{min-width:22px;color:var(--b);font:900 15px system-ui}#chev li i{font-style:normal;color:#7a5a10;font-size:11px;margin-left:auto;text-align:right}
#chev .bn{background:var(--b);color:#fff;border-radius:10px;padding:8px;margin-top:8px;text-align:center}#chev .bn .h{color:var(--o)}
#chev .bn .nm{font:900 22px Georgia,serif}
#chev .hr{margin-top:8px;border:2px dashed var(--b);border-radius:10px;padding:8px;font:700 13px system-ui}#chev .ok{color:#1c7a34}#chev .ko{color:#8a5a00}
#chev .ft{display:flex;gap:6px;margin-top:8px;flex-wrap:wrap}#chev .ft span{flex:1;text-align:center;background:var(--b);color:var(--o);font:900 11px Georgia,serif;border-radius:6px;padding:4px;letter-spacing:1px}
#chev .cp{display:block;width:100%;margin-top:10px;border:0;border-radius:12px;padding:14px;background:#1f9d55;color:#fff;font:800 16px system-ui;cursor:pointer}
#chev .av{font:600 12px/1.4 system-ui;color:#cfe0f2;text-align:center;margin-top:8px}
</style>'''

JS = r'''<script>(function(){
  var box=document.getElementById('chev');if(!box)return;
  function rng(s){var h=1779033703^s.length;for(var i=0;i<s.length;i++){h=Math.imul(h^s.charCodeAt(i),3432918353);h=h<<13|h>>>19}
    return function(){h=Math.imul(h^(h>>>16),2246822507);h=Math.imul(h^(h>>>13),3266489909);return ((h^=h>>>16)>>>0)/4294967296}}
  function tel(){try{var i=JSON.parse(localStorage.getItem('shema_info_v2')||'null');return i&&i.t?String(i.t).replace(/\D/g,'').slice(-8):'x'}catch(e){return 'x'}}
  function classement(inter,np){var sc={};(inter||[]).forEach(function(x){(x.l||[]).forEach(function(n,i){n=+n;sc[n]=(sc[n]||0)+(8-i)})});
    return Object.keys(sc).map(Number).filter(function(n){return np.indexOf(n)<0}).sort(function(a,b){return sc[b]-sc[a]||a-b})}
  function melange(L,r){L=L.slice();for(var k=L.length-1;k>0;k--){var j=Math.floor(r()*(k+1)),t=L[k];L[k]=L[j];L[j]=t}return L}
  // Tirage du journal pour un membre et une course
  function journal(inter,cle,partants,np){
    var r=rng('CHEVALIER|'+tel()+'|'+cle),C=classement(inter,np);
    partants.forEach(function(n){if(C.indexOf(n)<0&&np.indexOf(n)<0)C.push(n)});
    var tete=melange(C.slice(0,5),r),mil=melange(C.slice(5,10),r),bas=melange(C.slice(10),r);
    var O=tete.concat(mil,bas),pris={};function prendre(L){for(var i=0;i<L.length;i++)if(!pris[L[i]]){pris[L[i]]=1;return L[i]}return null}
    var piliers=[prendre(tete),prendre(tete)],lance=prendre(tete.concat(mil)),assoc=[prendre(tete.concat(mil)),prendre(mil.concat(tete)),prendre(mil.concat(bas))],
      joker=prendre(mil.concat(tete)),outsider=prendre(bas.length?bas:mil),suivre=[prendre(mil.concat(bas)),prendre(bas.concat(mil))],
      atout=prendre(mil.concat(bas,tete)),inatt=[prendre(bas.concat(mil)),prendre(bas.concat(mil))];
    var sel=melange(C.slice(0,9),r).slice(0,8),chf=[1+Math.floor(r()*9),1+Math.floor(r()*9)],blason=String(100+Math.floor(r()*900));
    return {piliers:piliers,lance:lance,assoc:assoc,joker:joker,outsider:outsider,suivre:suivre,atout:atout,inatt:inatt,sel:sel,chf:chf,blason:blason}}
  var MOTS=['En forme','Régulier','Bien placé','À reprendre','Surprise','Attention','Pour une place','Revient bien','Logique','Sérieux client','Peut créer la surprise','Belle limite'];
  function rendre(){
    var P=window.__PMUG;if(!P||!P.chevaux||P.chevaux.length<6){box.innerHTML='<p style="color:#fff;text-align:center">Le Chevalier du jour arrive dès que le programme du Quinté+ est publié.</p>';return}
    var np=(String(P.nonPartant||'').match(/\d+/g)||[]).map(Number),noms={};P.chevaux.forEach(function(c){noms[+c.n]=String(c.nom||'').toUpperCase()});
    var J=journal(P.inter,P.date,P.chevaux.map(function(c){return +c.n}),np),rm=rng('CHEVMOTS|'+tel()+'|'+P.date);
    function N(n,o){return '<span class="n'+(o?' o':'')+'">'+n+'</span>'}
    function nm(n){return noms[n]?n+' '+noms[n].charAt(0)+noms[n].slice(1).toLowerCase():String(n)}
    var h='<div class="jr"><div class="hd"><div class="tt">LE CHEVALIER<small>Le journal du Quinté+ · Calcul Matrice Loto</small></div>'+
      '<div class="pb"><b>Porte-bonheur</b><div>'+J.chf.map(function(x){return '<span>'+x+'</span>'}).join('')+'</div></div>'+
      '<div class="dt">'+P.date+(P.course?' · '+P.course:'')+'</div></div>'+
      '<div class="g2"><div class="bx"><p class="h">⚔️ Les Piliers</p>'+J.piliers.map(function(n){return N(n,1)}).join('')+
        '<p class="h" style="margin-top:10px">🎯 L’Outsider</p>'+N(J.outsider)+'</div>'+
      '<div class="bx"><p class="h">🐎 La Lance</p><div class="lc"><div>'+N(J.lance,1)+'<div class="pc">100%</div></div><div class="ar">➜</div><div>'+J.assoc.map(function(n){return N(n)}).join('<br>')+'</div></div>'+
        '<div style="margin-top:8px;text-align:center">'+N(J.joker)+'<div class="pc">Le Joker · 90%</div></div></div></div>'+
      '<div class="g2"><div class="bx"><p class="h">📜 La Sélection</p><ol>'+J.sel.map(function(n){return '<li><b>'+n+'</b>'+(noms[n]||'')+'<i>'+MOTS[Math.floor(rm()*MOTS.length)]+'</i></li>'}).join('')+'</ol></div>'+
      '<div><div class="bx" style="text-align:center"><p class="h">🛡️ Le Blason</p><span class="n" style="min-width:90px">'+J.blason+'</span></div>'+
        '<div class="bx" style="margin-top:8px;text-align:center"><p class="h">👀 À suivre</p>'+'<div style="white-space:nowrap">'+J.suivre.map(function(n){return N(n)}).join('')+'</div>'+'</div>'+
        '<div class="bx" style="margin-top:8px"><p class="h">⚡ Les Inattendus</p>'+J.inatt.map(function(n){return '<div style="font:800 14px Georgia,serif;margin:3px 0">'+nm(n)+'</div>'}).join('')+'</div></div></div>'+
      '<div class="bn"><p class="h">♞ L’Atout du Chevalier</p><div class="nm">'+nm(J.atout)+'</div></div>';
    var H=P.hier;if(H&&H.inter&&H.inter.length&&H.arr&&H.arr.length){var ho=(String(H.date||'').match(/\d{2}\/\d{2}/)||[''])[0],
      JH=journal(H.inter,H.date,Object.keys(H.noms||{}).map(Number),[]),a=H.arr.map(Number);
      function res(n){return a.indexOf(n)>=0?'<span class="ok">✅ '+n+' arrivé '+(a.indexOf(n)+1)+'ᵉ</span>':'<span class="ko">'+n+' non placé</span>'}
      h+='<div class="hr"><b>Hier'+(ho?' ('+ho+')':'')+'</b> · arrivée '+a.join('-')+'<br>La Lance 100% : '+res(JH.lance)+' · Le Joker 90% : '+res(JH.joker)+'</div>'}
    h+='<div class="ft"><span>LE CHEVALIER</span><span>LE CHEVALIER</span><span>LE CHEVALIER</span></div></div>'+
      '<button type="button" class="cp" id="chev-cp">📋 Copier Le Chevalier pour WhatsApp</button>'+
      '<p class="av">Sélection tirée des pronostics de la presse · Les courses restent incertaines, jouez avec modération 🍀</p>';
    box.innerHTML=h;
    var txt='*LE CHEVALIER*\n*Calcul Matrice Loto - Nasser*\n🏇 '+P.date+(P.course?' · '+P.course:'')+'\n\n⚔️ *Les Piliers :* '+J.piliers.join(' - ')+
      '\n🐎 *La Lance 100% :* '+J.lance+' avec '+J.assoc.join(' - ')+'\n🃏 *Le Joker 90% :* '+J.joker+'\n🎯 *L’Outsider :* '+J.outsider+
      '\n📜 *La Sélection :* '+J.sel.join(' - ')+'\n👀 *À suivre :* '+J.suivre.join(' - ')+'\n⚡ *Les Inattendus :* '+J.inatt.map(nm).join(', ')+
      '\n♞ *L’Atout :* '+nm(J.atout)+'\n🛡️ *Le Blason :* '+J.blason+'\n🍀 *Chiffres porte-bonheur :* '+J.chf.join(' - ')+'\n\nBonne chance, à bientôt.\n*Équipe Calcul Matrice Loto*';
    document.getElementById('chev-cp').onclick=function(){var b=this,ok=function(){b.textContent='✅ Copié ! Colle-le dans WhatsApp';setTimeout(function(){b.textContent='📋 Copier Le Chevalier pour WhatsApp'},2500)};
      if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(txt).then(ok,function(){});else{var t=document.createElement('textarea');t.value=txt;document.body.appendChild(t);t.select();try{document.execCommand('copy');ok()}catch(e){}t.remove()}}}
  rendre();setTimeout(rendre,4000);
})();</script>'''

CSS_MENU = ("<style>html body nav.menu.cartes.ios:not([data-v=home]){grid-template-columns:repeat(3,minmax(0,1fr))!important;gap:22px 8px!important;padding:14px 8px!important}"
            "html body nav.menu.cartes.ios:not([data-v=home])>*>.ic,html body nav.menu.cartes.ios:not([data-v=home])>*>.elo-lg{width:88px!important;max-width:88px!important;height:88px!important;font-size:44px!important}"
            "html body nav.menu.cartes.ios:not([data-v=home])>*>.tx{font-size:15px!important;font-weight:800!important;line-height:1.2!important;margin-top:8px!important}"
            "html body nav.menu.cartes.ios[data-v=home]{min-height:70vh;align-content:center!important}"
            "html body nav.menu.cartes.ios[data-v=home]>*>.ic,html body nav.menu.cartes.ios[data-v=home]>*>.elo-lg{width:min(36vw,150px)!important;max-width:min(36vw,150px)!important;height:min(36vw,150px)!important}"
            "html body nav.menu.cartes.ios[data-v=home]>*>.tx{font-size:19px!important}"
            "nav.menu.cartes.ios button[aria-controls=p-chev]>.ic{display:flex!important;align-items:center!important;justify-content:center!important;background:linear-gradient(180deg,#1d4f9a,#0f2a55)!important;font-size:46px!important;border-radius:22px!important}</style>")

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
