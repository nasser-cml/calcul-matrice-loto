"""Nouvelle organisation (version hébergée) :
- 2 pages d'accueil : 1) Bonjour + arrivée d'hier + pronostic du jour ; 2) Côte d'Ivoire (2 boules) + pronostic PMU du jour.
- Menu principal en 4 parties : LOTO (Loto Niger, Loto Côte d'Ivoire), PMU, E-Lottery, Divers."""

def appliquer(s):
    def rep(a, b, n=1):
        nonlocal s
        assert s.count(a) == n, 'navigation : introuvable ' + a[:60]
        s = s.replace(a, b)
    # ---- Pages d'accueil ----
    rep("if(rester!==true){var bv=bienvenue();o=bv.el;var p1=false;", "if(rester!==true){var bv=accueil1();o=bv.el;var p1=false;")
    rep("o=promoTurbo();var p2=false;var suite2=function(){if(p2||fini||!o)return;p2=true;var y=o;y.classList.add('out');setTimeout(function(){if(y.parentNode)y.parentNode.removeChild(y)},550);o=pageCI();o.addEventListener('click',fermer);document.body.appendChild(o);setTimeout(fermer,10000)};o.addEventListener('click',suite2);document.body.appendChild(o);setTimeout(suite2,8000)};",
        "o=pageCI();o.addEventListener('click',fermer);document.body.appendChild(o);setTimeout(fermer,15000)};")
    rep("    function montrer(rester){",
        "    function accueil1(){var bv=bienvenue(),el=bv.el,t=promoTurbo();\n"
        "      Array.prototype.forEach.call(t.querySelectorAll('.t5-c'),function(c){c.style.margin='10px auto 0';c.style.animation='none';el.insertBefore(c,el.querySelector('.sk'))});\n"
        "      el.style.overflowY='auto';el.style.justifyContent='flex-start';el.style.paddingTop='18px';el.style.paddingBottom='60px';return {el:el,duree:bv.duree+6000}}\n"
        "    function pmuSplash(){var P=window.__PMUG;if(!P||!P.chevaux||P.chevaux.length<6)return '';\n"
        "      var tel=String((window.__APPST||{}).tel||(typeof MONTEL!=='undefined'&&MONTEL)||'x'),r=prng('PMUSPL|'+tel+'|'+P.date),D=P.defaut||{},O=[];\n"
        "      [].concat(D.base||[],D.fav||[],D.out||[],D.autre||[]).forEach(function(n){n=+n;if(O.indexOf(n)<0)O.push(n)});\n"
        "      P.chevaux.forEach(function(c){var n=+c.n;if(O.indexOf(n)<0)O.push(n)});\n"
        "      var np=String(P.nonPartant||'').match(/\\d+/g)||[];O=O.filter(function(n){return np.indexOf(String(n))<0});\n"
        "      var Q=O.slice(0,9);for(var k=Q.length-1;k>0;k--){var j=Math.floor(r()*(k+1)),z=Q[k];Q[k]=Q[j];Q[j]=z}Q=Q.slice(0,5);\n"
        "      function bl(L){return L.map(function(n){return '<span style=\"display:inline-flex;align-items:center;justify-content:center;width:38px;height:38px;margin:2px;border-radius:9px;background:#fff;color:#0b3d1d;font:900 18px system-ui,sans-serif;box-shadow:0 2px 5px rgba(0,0,0,.4)\">'+n+'</span>'}).join('')}\n"
        "      function li(t,L){return '<div style=\"display:flex;align-items:center;justify-content:space-between;gap:6px;margin:6px 0\"><b style=\"color:#f4c542;font:800 15px system-ui;min-width:64px;text-align:left\">'+t+'</b><span>'+bl(L)+'</span></div>'}\n"
        "      return '<div class=\"t5-c\" style=\"margin-top:12px;border-color:#2bc15f\"><div class=\"t5-h\">🏇 Pronostic PMU du jour</div><div class=\"t5-n\" style=\"font-size:15px\">'+(P.course||'Quinté+')+'</div><div class=\"t5-d\">'+(P.date||'')+'</div>'+\n"
        "        li('Tiercé',Q.slice(0,3))+li('Quarté+',Q.slice(0,4))+li('Quinté+',Q)+'<div class=\"t5-s\">🧮 Sélection Calcul Matrice Loto · à jouer au PMU Niger</div></div>'}\n"
        "    function pmuFete(){try{if(!window.__cmlRapport)return '';var RS=((window.__PMU||{}).resultats||[]).filter(function(r){return r.arr&&r.arr.length>=5&&r.chev}).sort(function(a,b){return a.iso<b.iso?1:-1});\n"
        "      var r0=RS[0],hier=new Date(Date.now()-864e5).toISOString().slice(0,10);if(!r0||r0.iso<hier)return '';\n"
        "      var tel=String((window.__APPST||{}).tel||(typeof MONTEL!=='undefined'&&MONTEL)||'');if(!/^\\d{8}$/.test(tel))return '';\n"
        "      var R=window.__cmlRapport([{t:tel,n:'',v:true}],r0.iso),x=(R.pmu||[]).filter(function(y){return y.pari})[0];if(!x)return '';\n"
        "      var inf={};try{inf=JSON.parse(localStorage.getItem('shema_info_v2')||'{}')||{}}catch(e){}\n"
        "      var nomc=[inf.p,inf.n].filter(function(v){return v&&String(v).trim()}).join(' ').replace(/[<>&]/g,'')||'Champion',arr=R.info.pmu.arr,dd=r0.iso.split('-').reverse().slice(0,2).join('/');\n"
        "      function bo(n,on){return '<span style=\"display:inline-flex;align-items:center;justify-content:center;width:40px;height:40px;margin:2px;border-radius:10px;background:'+(on?'#3fd68a':'#fff')+';color:#0b3d1d;font:900 19px system-ui;box-shadow:'+(on?'0 0 12px #3fd68a':'0 2px 5px rgba(0,0,0,.4)')+'\">'+n+'</span>'}\n"
        "      var lig=x.pari.map(function(pa){var k=/^Tierc/.test(pa)?3:/^Quart/.test(pa)?4:5;return '<div style=\"margin:8px 0\"><b style=\"color:#f4c542;font:900 16px system-ui\">🏆 '+pa+'</b><div>'+x.p.slice(0,k).map(function(n){return bo(n,arr.indexOf(n)>=0)}).join('')+'</div></div>'}).join('');\n"
        "      return '<div class=\"t5-c\" style=\"margin-top:12px;border-color:#3fd68a\"><div style=\"font-size:40px;line-height:1\">🎉🏆🎉</div><div class=\"t5-h\" style=\"font-size:24px\">FÉLICITATIONS</div>'+\n"
        "        '<div class=\"t5-n\" style=\"font-size:20px;color:#fff\">'+nomc+'</div><div class=\"t5-d\">🏇 PMU du '+dd+' · '+(r0.course||'Quinté+')+'</div>'+lig+\n"
        "        '<div class=\"t5-d\">🏁 Arrivée :</div><div>'+arr.map(function(n){return bo(n,x.p.indexOf(n)>=0)}).join('')+'</div>'+\n"
        "        '<div class=\"t5-s\">🧮 Pronostic PMU du jour Calcul Matrice Loto</div></div>'}catch(e){return ''}}\n"
        "    window.__pmuFete=pmuFete;window.__pmuSplash=pmuSplash;function montrer(rester){")
    rep("'<div class=\"sk\">Touchez pour continuer</div>';\n      // ---- Nap2 validé",
        "pmuSplash()+'<div class=\"sk\">Touchez pour continuer</div>';try{var _pf=pmuFete();if(_pf)x.insertAdjacentHTML('afterbegin',_pf)}catch(e){}x.style.overflowY='auto';x.style.justifyContent='flex-start';x.style.paddingTop='18px';x.style.paddingBottom='60px';\n      // ---- Nap2 validé")
    # ---- Menu en 4 parties ----
    rep('<nav class="menu cartes ios" aria-label="Menu" data-v="home">\n',
        '<nav class="menu cartes ios" aria-label="Menu" data-v="home">\n'
        '  <button type="button" class="gb gb4" data-g="loto" aria-label="LOTO"><span class="ic big" aria-hidden="true">🎱</span><span class="tx">LOTO</span></button>\n'
        '  <button type="button" class="gb gb4" data-g="divers" aria-label="Divers"><span class="ic big" aria-hidden="true">🧰</span><span class="tx">Divers</span></button>\n')
    rep("var GN={niger:'Loto Niger',pmu:'PMU Niger'}", "var GN={niger:'Loto Niger',pmu:'PMU Niger',loto:'LOTO',divers:'Divers'}")
    rep("Array.prototype.forEach.call(nav.querySelectorAll('.gb'),function(b){b.setAttribute('data-grp','home')});",
        "Array.prototype.forEach.call(nav.querySelectorAll('.gb'),function(b){b.setAttribute('data-grp','home')});\n"
        "    (function(){function g(sel,v){Array.prototype.forEach.call(nav.querySelectorAll(sel),function(b){b.setAttribute('data-grp',v)})}\n"
        "      g('.gb[data-g=niger]','loto');g('button[aria-controls=p-ci]','loto');\n"
        "      g('button[aria-controls=p-grp],button[aria-controls=p-alerte],button[aria-controls=p-cnt],a.abo','divers');g('#nap1-m','niger');\n"
        "      g('button[aria-controls=p-elo]','home')})();")
    css = ("nav.menu.cartes.ios[data-v=loto]>[data-grp=loto],nav.menu.cartes.ios[data-v=divers]>[data-grp=divers],"
           ".menu.cartes[data-v=loto] [data-grp=loto],.menu.cartes[data-v=divers] [data-grp=divers]{display:flex!important}"
           "html body nav.menu.cartes.ios[data-v=home]{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:16px 12px!important;padding:14px 10px!important}"
           "html body nav.menu.cartes.ios[data-v=home]>*{order:9!important;grid-column:auto!important}"
           "html body nav.menu.cartes[data-v=niger]>#nap1-m{order:-1!important}"
           "html body nav.menu.cartes.ios[data-v=home]>.gb[data-g=loto]{order:1!important}html body nav.menu.cartes.ios[data-v=home]>.gb[data-g=pmu]{order:2!important}"
           "html body nav.menu.cartes.ios[data-v=home]>button[aria-controls=p-elo]{order:3!important}html body nav.menu.cartes.ios[data-v=home]>.gb[data-g=divers]{order:4!important}"
           "html body nav.menu.cartes.ios[data-v=home]>*>.ic,html body nav.menu.cartes.ios[data-v=home]>*>.elo-lg{width:110px!important;max-width:110px!important;height:110px!important}"
           "nav.menu.cartes.ios[data-v=home]>*>.tx{font-size:17px!important;font-weight:900!important}"
           "nav.menu.cartes.ios .gb4>.ic{display:flex!important;align-items:center!important;justify-content:center!important;font-size:56px!important;border-radius:24px!important}"
           "nav.menu.cartes.ios .gb4[data-g=loto]>.ic{background:linear-gradient(180deg,#e8731f,#7a3206)!important}"
           "nav.menu.cartes.ios .gb4[data-g=divers]>.ic{background:linear-gradient(180deg,#5b6cff,#1d2a8a)!important}")
    i = s.find('</head>')
    s = s[:i] + '<style>' + css + '</style>' + s[i:]

    # ---- Page d'accueil 1 sur Android : tout visible sans défiler (arrivée + Top 5) ----
    css2 = ("html body #splash.bv{justify-content:flex-start!important;gap:8px!important;padding:14px 12px 18px!important;overflow-y:auto!important}"
            "html body #splash.bv>.sl,html body #splash.bv>.st,html body #splash.bv>.bvd{display:none!important}"
            "html body #splash.bv>.bvA{font-size:17px!important;margin:0!important}"
            "html body #splash.bv>.bvh{font-size:21px!important;margin:0!important}"
            "html body #splash.bv>.bvV{font-size:16px!important;margin:0!important}"
            "html body #splash.bv>.bvV2{font-size:13px!important;margin:0!important}"
            "html body #splash.bv>.bvf{height:46px!important;overflow:visible!important;margin:2px 0!important}"
            "html body #splash.bv>.bvf>*{transform:scale(.44)!important;transform-origin:top center!important}"
            "html body #splash.bv>.bvm{font-size:15px!important;margin:0 8px!important}"
            "html body #splash.bv>.t5-c{padding:10px 8px!important;flex:0 0 auto!important}"
            "html body #splash.bv .t5-h{font-size:17px!important}html body #splash.bv .t5-n{font-size:15px!important;margin-top:2px!important}"
            "html body #splash.bv .t5-d{font-size:12px!important;margin:1px 0 6px!important}html body #splash.bv .t5-s{margin-top:6px!important}"
            "html body #splash.bv .t5-b{width:48px!important;height:48px!important;font-size:20px!important}"
            "html body #splash.bv .t5-b.ar{width:52px!important;height:52px!important}"
            "html body #splash.bv>.sk{position:static!important;order:99;margin-top:2px!important;flex:0 0 auto!important}"
            "@media (max-height:700px){html body #splash.bv>.bvf{display:none!important}html body #splash.bv>.bvm{display:none!important}}")
    i = s.find('</head>')
    s = s[:i] + '<style>' + css2 + '</style>' + s[i:]
    rep("if(window.MENU_ORDRE&&MENU_ORDRE.length){ORD=MENU_ORDRE.slice();appliquer(ORD)}",
        "window.MENU_ORDRE=['g-loto','g-pmu','p-elo','g-divers'];try{if(!localStorage.getItem('nav4_ok')){localStorage.removeItem('shema_menu_ordre');localStorage.setItem('nav4_ok','1')}}catch(e){}\n    if(window.MENU_ORDRE&&MENU_ORDRE.length){ORD=MENU_ORDRE.slice();appliquer(ORD)}")
    return s
