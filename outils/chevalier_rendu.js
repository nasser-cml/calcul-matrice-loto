  function rendre(){
    var P=window.__PMUG;if(!P||!P.chevaux||P.chevaux.length<6){box.innerHTML='<p style="color:#fff;text-align:center">Le Chevalier du jour arrive dès que le programme du Quinté+ est publié.</p>';return}
    var np=(String(P.nonPartant||'').match(/\d+/g)||[]).map(Number),noms={};P.chevaux.forEach(function(c){noms[+c.n]=String(c.nom||'').toUpperCase()});
    var J=journal(P.inter,P.date,P.chevaux.map(function(c){return +c.n}),np),rm=rng('CHEVMOTS|'+tel()+'|'+P.date);
    function B(n,c){return '<span class="bl '+(c||'b52')+'">'+n+'</span>'}
    function cap(x){x=String(x||'').toLowerCase();return x.charAt(0).toUpperCase()+x.slice(1)}
    var crs=String(P.course||'').split(/\s+[–-]\s+/),hip=crs[0]||'',prix=crs.slice(1).join(' – ');
    var fer=(String(P.fermeture||'').match(/(\d{1,2})\s*h\s*(\d{2})/)||[]),ferm=fer[1]?fer[1]+'h'+fer[2]:'';
    var FL='<svg class="fl" viewBox="0 0 30 20"><rect width="30" height="7" fill="#f77f00"/><rect y="6.6" width="30" height="7" fill="#fff"/><rect y="13.3" width="30" height="7" fill="#0db02b"/><circle cx="15" cy="10" r="2.6" fill="#e05206"/></svg>';
    var h='<div class="cvw"><div class="cv" id="cv">'+
      '<div class="top"><div class="tit gd">'+FL+'<span class="cr">👑</span><div class="t1">LE CHEVALIER</div><div class="t2">Le journal du Quinté+ · Calcul Matrice Loto</div></div>'+
        '<div class="cvpb gd"><p>Porte-bonheur</p>'+J.chf.map(function(x){return B(x,'b60')}).join(' ')+'</div>'+
        '<div class="rb">'+P.date+(hip?' · <b>'+hip+'</b>':'')+(prix?'<br>'+cap(prix):'')+'</div></div>'+
      '<div class="mid">'+
        '<div><div class="bx gd"><div class="hd">🏆 Les Piliers</div><div class="in">'+J.piliers.map(function(n){return B(n,'b52')}).join(' ')+'</div></div>'+
          '<div class="bx gd" style="margin-top:8px"><div class="hd">🎯 L’Outsider</div><div class="in">'+B(J.outsider,'b80')+'</div></div></div>'+
        '<div class="bx gd"><div class="hd" style="justify-content:center">🐎 La Lance</div><div class="lnc"><div style="text-align:center">'+B(J.lance,'b52')+'<span class="tg">100%</span></div>'+
          '<div class="rs">'+J.assoc.map(function(n){return '<div style="display:flex;align-items:center;gap:3px"><span class="ar">➜</span>'+B(n,'b46')+'</div>'}).join('')+'</div></div>'+
          '<div class="in" style="padding-top:0">'+B(J.joker,'b52')+'<br><span class="tg">Le Joker · 90%</span></div></div>'+
        '<div class="bx gd"><div class="hd">🐴 La Sélection</div><ul class="sl">'+J.sel.map(function(n){return '<li><b>'+n+'</b><span>'+(noms[n]||'')+'</span><i>➜ '+MOTS[Math.floor(rm()*MOTS.length)]+'</i></li>'}).join('')+'</ul></div>'+
        '<div><div class="bx gd"><div class="hd" style="font-size:13px">🛡️ Le Blason</div><div class="sh">'+J.blason+'</div></div>'+
          '<div class="bx gd" style="margin-top:8px"><div class="hd" style="font-size:13px;background:linear-gradient(180deg,#e32b2b,#a80f0f)">👀 À suivre</div><div class="in">'+J.suivre.map(function(n){return B(n,'b46')}).join(' ')+'</div></div></div>'+
      '</div>'+
      '<div class="bot"><div class="bx gd ina"><div class="hd">⚡ Les Inattendus</div><div style="padding:4px">'+J.inatt.map(function(n){return '<div class="r"><b>'+n+'</b>'+cap(noms[n]||'')+'</div>'}).join('')+'</div></div>'+
        '<div class="at gd"><span class="kn">♞</span><p>L’Atout du Chevalier ⭐</p><div class="v">'+J.atout+' '+cap(noms[J.atout]||'')+'</div></div></div>';
    var H=P.hier;if(H&&H.inter&&H.inter.length&&H.arr&&H.arr.length){var ho=(String(H.date||'').match(/\d{2}\/\d{2}/)||[''])[0],
      JH=journal(H.inter,H.date,Object.keys(H.noms||{}).map(Number),[]),a=H.arr.map(Number);
      var res=function(n){var k=a.indexOf(n);return k>=0?'<span class="ok">✅ '+n+' arrivé '+(k+1)+(k===0?'ᵉʳ':'ᵉ')+'</span>':'<span class="ko">'+n+' non placé</span>'};
      h+='<div class="hi gd">✅ Hier'+(ho?' ('+ho+')':'')+' : arrivée '+a.join('-')+'<br>La Lance 100% : '+res(JH.lance)+' · Le Joker 90% : '+res(JH.joker)+'</div>'}
    h+='<div class="ft"><div class="gd">⏰ Fermeture des jeux'+(ferm?' : '+ferm:'')+'</div><div class="gd">⭐ PMU NIGER</div></div><div style="height:22px"></div><span class="sg">Le Chevalier</span></div></div>'+
      '<button type="button" class="cp" id="chev-cp">📋 Copier Le Chevalier pour WhatsApp</button>'+
      '<p class="av">Sélection tirée des pronostics de la presse · Les courses restent incertaines, jouez avec modération 🍀</p>';
    box.innerHTML=h;
    var cv=document.getElementById('cv'),w=cv.parentNode;var ech=function(){if(!w.clientWidth)return;var k=Math.min(1.6,w.clientWidth/600);cv.style.transform='scale('+k+')';w.style.height=(cv.offsetHeight*k)+'px'};
    ech();setTimeout(ech,60);window.addEventListener('resize',ech);var bt=document.querySelector('button[aria-controls=p-chev]');if(bt)bt.addEventListener('click',function(){setTimeout(ech,30);setTimeout(ech,300)});
    var txt='*LE CHEVALIER*\n*Calcul Matrice Loto - Nasser*\n🏇 '+P.date+(P.course?' · '+P.course:'')+'\n\n⚔️ *Les Piliers :* '+J.piliers.join(' - ')+
      '\n🐎 *La Lance 100% :* '+J.lance+' avec '+J.assoc.join(' - ')+'\n🃏 *Le Joker 90% :* '+J.joker+'\n🎯 *L’Outsider :* '+J.outsider+
      '\n📜 *La Sélection :* '+J.sel.join(' - ')+'\n👀 *À suivre :* '+J.suivre.join(' - ')+'\n⚡ *Les Inattendus :* '+J.inatt.map(function(n){return n+' '+cap(noms[n]||'')}).join(', ')+
      '\n♞ *L’Atout :* '+J.atout+' '+cap(noms[J.atout]||'')+'\n🛡️ *Le Blason :* '+J.blason+'\n🍀 *Porte-bonheur :* '+J.chf.join(' - ')+(ferm?'\n⏰ *Fermeture des jeux :* '+ferm:'')+'\n\nBonne chance, à bientôt.\n*Équipe Calcul Matrice Loto*';
    document.getElementById('chev-cp').onclick=function(){var b=this,ok=function(){b.textContent='✅ Copié ! Colle-le dans WhatsApp';setTimeout(function(){b.textContent='📋 Copier Le Chevalier pour WhatsApp'},2500)};
      if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(txt).then(ok,function(){});else{var t=document.createElement('textarea');t.value=txt;document.body.appendChild(t);t.select();try{document.execCommand('copy');ok()}catch(e){}t.remove()}}}
