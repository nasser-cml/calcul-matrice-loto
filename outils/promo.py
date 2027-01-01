# Promo CML : gratuit pour tout le monde jusqu'au 31/12/2026 inclus (fin le 01/01/2027 00h00, heure du Niger).
# Ensuite, pour ceux qui n'ont pas d'accès VIP : page 1 = salutation + texte de motivation + résultat Loto Niger de la veille
# (aucun pronostic), page 2 = gros cadenas.
FIN = '2027-01-01T00:00:00+01:00'

CADENAS = r'''
    window.__cmlVerr=function(){try{return !window.__GRATUIT&&!window.__ESTVIP&&MONTEL!=='96508580'}catch(e){return false}};
    function pageCadenas(){var x=document.createElement('div');x.id='splash';x.className='bv';x.setAttribute('role','dialog');x.setAttribute('aria-label','Application expirée');
      var nm=nomU(),wa='https://api.whatsapp.com/send?phone=22796508580&text='+encodeURIComponent('Bonjour Nasser 👋, mon application CML a expiré, je souhaite la réactiver.'+(MONTEL?' Mon numéro : '+MONTEL:''));
      var FETE=Date.now()<Date.parse('2027-02-01T00:00:00+01:00'),nm2=nm||'Cher membre';
      var MOTV=[nm2+', 2027 te réserve une belle surprise 🎁',nm2+', la victoire se prépare, reste dans le jeu ! 🏆',nm2+', nouvelle année, nouvelle chance : c’est ton tour ! 🍀',
        nm2+', les grands gagnants ne lâchent jamais. 2027 sera ton année ! 💪',nm2+', ta patience va payer, on avance ensemble en 2027 ! ✨',nm2+', 2027 commence, garde le sourire et la tête froide ! 😎',
        nm2+', chaque tirage est une nouvelle chance. Prépare-toi ! 🎯',nm2+', cette année, on joue malin avec CML ! 🧠'],mot=MOTV[Math.floor(Math.random()*MOTV.length)];
      x.innerHTML=(FETE?'<canvas class="cad-fx" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none"></canvas><div class="cad-gf" style="position:absolute;inset:0;pointer-events:none;overflow:hidden"></div>':'')+'<div style="position:relative;z-index:1;text-align:center;padding:0 22px;max-width:420px">'+
        (FETE?'<div style="font:900 23px/1.1 Arial Black,Arial,sans-serif;color:#ffd75a;white-space:nowrap;text-shadow:0 0 16px rgba(255,200,60,.8);animation:cadB 1.8s ease-in-out infinite">🎆 Bonne année 2027 ! 🎆</div><div style="margin:8px auto 14px;max-width:380px;font:800 16px/1.45 system-ui,sans-serif;color:#fff;background:rgba(0,0,0,.35);border:2px solid rgba(255,215,90,.6);border-radius:14px;padding:9px 12px">'+mot.replace(/[<>&]/g,'')+'</div>':'')+
        '<div style="font-size:'+(FETE?'110':'150')+'px;line-height:1;filter:drop-shadow(0 0 26px rgba(244,197,66,.6));animation:cadP 1.6s ease-in-out infinite">🔒</div>'+
        '<div style="margin-top:14px;font:900 28px/1.15 Arial Black,Arial,sans-serif;color:#f4c542">APPLICATION EXPIRÉE</div>'+
        '<p style="font:700 16px/1.5 system-ui,sans-serif;color:#fff;margin:12px 0 0">'+(nm?nm+', t':'T')+'on application Calcul Matrice Loto a expiré.</p>'+
        '<p style="font:700 16px/1.5 system-ui,sans-serif;color:#fff;margin:8px 0 0">Merci de bien vouloir la <b style="color:#f4c542">réactiver</b> pour continuer à l’utiliser.</p>'+
        '<p style="font:700 14px/1.5 system-ui,sans-serif;color:#fff;opacity:.9;margin:14px 0 0">📲 Pour la réactiver, appuie sur le bouton ci-dessous et écris à Nasser sur WhatsApp (96508580).</p>'+
        '<a href="'+wa+'" target="_blank" rel="noopener" onclick="event.stopPropagation()" style="display:block;margin:16px auto 0;max-width:300px;padding:15px;border-radius:14px;background:linear-gradient(135deg,#f4c542,#c99a1c);color:#1a1200;font:900 17px system-ui,sans-serif;text-decoration:none">🔓 Réactiver mon application</a>'+
        '<div style="margin-top:16px;font:800 13px system-ui,sans-serif;color:#fff">🍀 Bonne chance, à bientôt.<b style="display:block;color:#f4c542;font:900 14px Arial Black,Arial,sans-serif;margin-top:2px">Équipe Calcul Matrice Loto (CML)</b></div></div>'+
        '<style>@keyframes cadP{0%,100%{transform:scale(1)}50%{transform:scale(1.07)}}@keyframes cadB{0%,100%{transform:scale(1)}50%{transform:scale(1.06)}}@keyframes cadG{from{transform:translateY(-10vh) rotate(0)}to{transform:translateY(110vh) rotate(360deg)}}</style>';
      if(FETE)setTimeout(function(){try{cadFx(x)}catch(e){}},50);
      return x}
    function cadFx(x){var cv=x.querySelector('.cad-fx'),gf=x.querySelector('.cad-gf');if(!cv)return;x.style.overflow='hidden';
      var E=['🎁','🎉','🎊','✨','🥂','🎁'];for(var i=0;i<14;i++){var e=document.createElement('span');e.textContent=E[i%E.length];
        e.style.cssText='position:absolute;top:-10vh;left:'+(Math.random()*95)+'%;font-size:'+(22+Math.random()*20)+'px;opacity:.85;animation:cadG '+(7+Math.random()*7)+'s linear '+(-Math.random()*12)+'s infinite';gf.appendChild(e)}
      var g=cv.getContext('2d'),W,H,P=[],R=[],d=Math.min(2,window.devicePixelRatio||1),C=['#ffd75a','#ff4d6d','#4dd2ff','#7CFC00','#ff9f1c','#c77dff','#fff'];
      function t(){W=cv.width=x.clientWidth*d;H=cv.height=x.clientHeight*d}t();addEventListener('resize',t);
      function f(){R.push({x:W*(.1+Math.random()*.8),y:H,vy:-(H/60)*(.9+Math.random()*.3),ty:H*(.08+Math.random()*.3),c:C[Math.floor(Math.random()*C.length)]})}
      function ec(a,b,c){var n=50+Math.floor(Math.random()*30);for(var i=0;i<n;i++){var an=Math.PI*2*i/n,v=(1.5+Math.random()*3.5)*d;P.push({x:a,y:b,vx:Math.cos(an)*v,vy:Math.sin(an)*v,l:55+Math.random()*30,c:Math.random()<.2?'#fff':c})}}
      var k=0;(function pas(){if(!x.isConnected)return;k++;g.globalCompositeOperation='destination-out';g.fillStyle='rgba(0,0,0,.2)';g.fillRect(0,0,W,H);g.globalCompositeOperation='lighter';
        if(k%26===0||Math.random()<.015)f();
        R=R.filter(function(r){r.y+=r.vy;r.vy*=.985;g.fillStyle=r.c;g.fillRect(r.x-1.5*d,r.y,3*d,8*d);if(r.y<=r.ty){ec(r.x,r.y,r.c);return false}return true});
        P=P.filter(function(p){p.x+=p.vx;p.y+=p.vy;p.vy+=.045*d;p.vx*=.98;p.vy*=.98;p.l--;g.globalAlpha=Math.max(0,p.l/85);g.fillStyle=p.c;g.beginPath();g.arc(p.x,p.y,2*d,0,7);g.fill();g.globalAlpha=1;return p.l>0});
        requestAnimationFrame(pas)})();f();setTimeout(f,300)}
    setTimeout(function cadW(){try{if(window.__cmlVerr&&window.__cmlVerr()&&!document.querySelector('[aria-label="Application expirée"]')&&!document.querySelector('[aria-label="Bienvenue"]')){var c=pageCadenas();c.style.zIndex='2147483647';document.body.appendChild(c);document.documentElement.style.overflow='hidden'}}catch(e){}setTimeout(cadW,4000)},12000);
    function resVeille(){try{var A=R[0];if(!A)return null;var p=A.d.split('-'),dA=new Date(+p[0],+p[1]-1,+p[2]),aj=new Date(Date.now()+3600e3).toISOString().slice(0,10);
      var y=document.createElement('div');y.className='rvl';y.style.cssText='display:block;width:calc(100% - 36px);height:auto;margin:16px auto 0;max-width:360px;padding:14px 12px;box-sizing:border-box;opacity:0;animation:rvIn .7s ease forwards;border-radius:16px;background:rgba(255,255,255,.08);border:1.5px solid #f4c542;text-align:center';
      y.innerHTML='<div style="font:900 18px system-ui,sans-serif;color:#f4c542">🇳🇪 '+(A.d===aj?'Résultat du jour':'Résultat de la veille')+' · Loto Niger</div><div style="font:700 15px system-ui,sans-serif;color:#fff;opacity:.9;margin:4px 0 10px">'+NOMS[dA.getDay()]+' '+pad(dA.getDate())+'/'+pad(dA.getMonth()+1)+' · Tirage N° '+A.t+'</div>'+
        '<div style="display:flex;justify-content:center;gap:7px">'+A.n.map(function(v){return '<span style="width:50px;height:50px;flex:0 0 50px;border-radius:50%;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 35% 30%,#ffb066,#e05206 60%,#a33a00);color:#fff;font:900 22px Arial Black,Arial,sans-serif;box-shadow:inset -2px -3px 5px rgba(0,0,0,.35)">'+pad(v)+'</span>'}).join('')+'</div><style>@keyframes rvIn{to{opacity:1}}</style>';
      return y}catch(e){return null}}
'''


def appliquer(s):
    def r(a, b, n=1):
        nonlocal s
        assert s.count(a) == n, ('promo', a[:70], s.count(a))
        s = s.replace(a, b)
    r("Date.parse('2026-12-28T08:00:00+01:00')", "Date.parse('" + FIN + "')", 2)
    r("['bvV2','une semaine offerte à tous']", "['bvV2','offert à tous jusqu’au 31/12']")
    r("GRATUIT?[['bvG','🎁 '+(nm?nm+', a':'A')+'ccès gratuit : 3 jours d’essai']]", "GRATUIT?[['bvG','🎁 '+(nm?nm+', a':'A')+'ccès gratuit jusqu’au 31/12']]")
    r("*une semaine gratuite* pour tous, profites-en.", "*CML gratuit pour tous jusqu’au 31 décembre*, profites-en.")
    r("x.textContent='🎁 Promo week-end : 3 jours d’essai gratuit. Écris ton numéro WhatsApp et appuie sur Valider.'",
      "x.textContent='🎁 Promotion : CML gratuit pour tous jusqu’au 31 décembre. Écris ton numéro WhatsApp et appuie sur Valider.'")
    # ESTVIP accessible partout
    r("if(ESTVIP)document.documentElement.classList.add('vip');", "if(ESTVIP)document.documentElement.classList.add('vip');window.__ESTVIP=ESTVIP;")
    # page 1 : résultat de la veille (seulement quand l'appli est verrouillée)
    a = "var sk=document.createElement('div');sk.className='sk';sk.textContent='Touchez pour continuer';x.appendChild(sk);\n      return {el:x,duree:Math.min(12000"
    r(a, "if(window.__cmlVerr&&window.__cmlVerr()){var rv=resVeille();if(rv){rv.style.animationDelay=t.toFixed(2)+'s';x.appendChild(rv);t+=0.6}}\n      " + a)
    # page 1 (accueil1) : sans pronostic quand verrouillé ; page 2 : cadenas au lieu du pronostic Côte d'Ivoire
    r("function accueil1(){var bv=bienvenue(),el=bv.el,t=promoTurbo();",
      "function accueil1(){var bv=bienvenue(),el=bv.el;if(window.__cmlVerr&&window.__cmlVerr())return bv;var t=promoTurbo();")
    r("o=pageCI();o.addEventListener('click',fermer);document.body.appendChild(o);setTimeout(fermer,15000)",
      "if(window.__cmlVerr&&window.__cmlVerr()){o=pageCadenas();o.style.zIndex='2147483647';document.body.appendChild(o);document.documentElement.style.overflow='hidden'}else{o=pageCI();o.addEventListener('click',fermer);document.body.appendChild(o);setTimeout(fermer,15000)}")
    r("function bienvenue(){", CADENAS + "    function bienvenue(){")
    r("]].concat(window.__TESTV&&!VIPFIN?", "]].concat(GRATUIT?[]:window.__TESTV&&!VIPFIN?")
    return s
