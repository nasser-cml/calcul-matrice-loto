"""Ajouts à l'onglet Analyse (version hébergée) : boutons Copier (Fréquences, Retards)
et nouvel onglet « Liste par date » (tous les tirages d'un jour du mois ou d'un jour de la semaine)."""

def appliquer(s):
    def rep(a, b):
        nonlocal s
        assert s.count(a) == 1, 'analyse : introuvable ' + a[:50]
        s = s.replace(a, b)
    # numéro de tirage dans les données Niger
    rep("var DN=R.map(function(r){var d=dob(r.d);return {d:r.d,l:NOMS[d.getDay()],j:JN[d.getDay()],n:r.n}});",
        "var DN=R.map(function(r){var d=dob(r.d);return {d:r.d,l:NOMS[d.getDay()],j:JN[d.getDay()],n:r.n,t:r.t}});")
    rep("var S={c:'ne',t:'top5',per:'all',f:'',q:''};",
        "var S={c:'ne',t:'top5',per:'all',f:'',q:'',lm:'jm',lv:String(new Date().getDate())};var TXT='';\n"
        "    var SIG='*Calcul Matrice Loto - Nasser*';\n"
        "    function pays(){return S.c==='ne'?'Loto Niger':'Côte d’Ivoire'}\n"
        "    function filtreTxt(){return (S.f?' · '+(S.c==='ne'?S.f:S.f.replace(/^h/,'')):'')+(S.per==='all'?'':' · '+S.per+' mois')}\n"
        "    function bCopie(){return '<button type=\"button\" class=\"an-cp\" id=\"an-cp\">📋 Copier la liste pour WhatsApp</button>'}\n")
    # Fréquences : texte à copier
    rep("L.slice(-10).reverse().forEach(function(x,i){h+=ligne(i+1,P(x.v),x.c+' fois','sur '+D.length+' tirages',100*x.c/mx,true)});\n      return h+'</div>'}",
        "L.slice(-10).reverse().forEach(function(x,i){h+=ligne(i+1,P(x.v),x.c+' fois','sur '+D.length+' tirages',100*x.c/mx,true)});\n"
        "      TXT=SIG+'\\n🔥 *Fréquences '+pays()+'*'+filtreTxt()+'\\n'+D.length+' tirages analysés\\n\\n*Les 15 boules qui sortent le plus*\\n'+"
        "L.slice(0,15).map(function(x,i){return (i+1)+'. '+P(x.v)+' : '+x.c+' fois'}).join('\\n')+'\\n\\n*Les 10 boules qui sortent le moins*\\n'+"
        "L.slice(-10).reverse().map(function(x,i){return (i+1)+'. '+P(x.v)+' : '+x.c+' fois'}).join('\\n');\n"
        "      return bCopie()+h+'</div>'}")
    # Retards : texte à copier
    rep("L.slice(0,20).forEach(function(x,i){h+=ligne(i+1,P(x.v),x.k+' tirages sans sortir',x.d?'Dernière sortie : '+dt(x.d.d)+' · '+x.d.l:'Jamais sortie',100*x.k/mx,true)});\n      return h+'</div>'}",
        "L.slice(0,20).forEach(function(x,i){h+=ligne(i+1,P(x.v),x.k+' tirages sans sortir',x.d?'Dernière sortie : '+dt(x.d.d)+' · '+x.d.l:'Jamais sortie',100*x.k/mx,true)});\n"
        "      TXT=SIG+'\\n⏳ *Retards '+pays()+'*'+(S.f?' · '+(S.c==='ne'?S.f:S.f.replace(/^h/,'')):'')+'\\n\\n*Les 20 boules les plus en retard*\\n'+"
        "L.slice(0,20).map(function(x,i){return (i+1)+'. '+P(x.v)+' : '+x.k+' tirages sans sortir'+(x.d?' (dernière : '+dt(x.d.d)+')':'')}).join('\\n');\n"
        "      return bCopie()+h+'</div>'}")
    # Nouvel onglet « Liste par date »
    rep("var TABS=[['top5','📅 Top 5 du jour'],",
        "function vListe(){var D=base(),JS=['lundi','mardi','mercredi','jeudi','vendredi','samedi','dimanche'],opts='';\n"
        "      if(S.lm==='jm'){for(var k=1;k<=31;k++)opts+=opt(String(k),'Le '+k+(k===1?'ᵉʳ':'')+' de chaque mois',S.lv)}else JS.forEach(function(j){opts+=opt(j,'Chaque '+j,S.lv)});\n"
        "      var h='<p class=\"an-i\">Tous les tirages d’un même jour, à copier et coller sur WhatsApp</p><div class=\"an-f\"><select id=\"an-lm\">'+opt('jm','Jour du mois',S.lm)+opt('js','Jour de la semaine',S.lm)+'</select><select id=\"an-lv\">'+opts+'</select></div>';\n"
        "      var L=D.filter(function(x){return S.lm==='jm'?+x.d.slice(8,10)===+S.lv:x.j===S.lv});\n"
        "      var tit=S.lm==='jm'?'Tous les '+S.lv+(S.lv==='1'?'ᵉʳ':'')+' du mois':'Tous les '+S.lv+'s';\n"
        "      function lig(x){return dt(x.d)+' · '+(S.c==='ne'?x.l+(x.t?' N° '+x.t:''):x.l)+' : '+x.n.map(P).join(' - ')}\n"
        "      TXT=SIG+'\\n📋 *'+tit+' · '+pays()+'*'+(S.f?' · '+(S.c==='ne'?S.f:S.f.replace(/^h/,'')):'')+'\\n'+L.length+' tirage'+(L.length>1?'s':'')+'\\n\\n'+L.map(lig).join('\\n');\n"
        "      h+='<h3 class=\"an-h\">📋 '+tit+' · '+L.length+' tirage'+(L.length>1?'s':'')+'</h3>';\n"
        "      if(!L.length)return h+'<p class=\"an-i\">Aucun tirage pour ce choix.</p>';\n"
        "      h+=bCopie()+'<div class=\"an-l\">'+L.map(function(x){return '<div class=\"an-r\" style=\"display:block;padding:9px 12px\"><b style=\"color:#f4c542\">'+dt(x.d)+' · '+(S.c==='ne'?x.l+(x.t?' · N° '+x.t:''):x.l)+'</b><div style=\"margin-top:4px;font-weight:800;letter-spacing:.5px\">'+x.n.map(P).join(' - ')+'</div></div>'}).join('')+'</div>';\n"
        "      return h}\n"
        "    var TABS=[['top5','📅 Top 5 du jour'],['liste','📋 Liste par date'],")
    rep("h+=S.t==='top5'?vTop5():S.t==='freq'?vFreq():",
        "TXT='';h+=S.t==='liste'?vListe():S.t==='top5'?vTop5():S.t==='freq'?vFreq():")
    rep("var qf=document.getElementById('an-qf');if(qf)qf.onsubmit=function(e){e.preventDefault();S.q=document.getElementById('an-qi').value;rendre()};",
        "var qf=document.getElementById('an-qf');if(qf)qf.onsubmit=function(e){e.preventDefault();S.q=document.getElementById('an-qi').value;rendre()};\n"
        "      var lm=document.getElementById('an-lm');if(lm)lm.onchange=function(){S.lm=lm.value;S.lv=S.lm==='jm'?String(new Date().getDate()):['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'][new Date().getDay()];rendre()};\n"
        "      var lv=document.getElementById('an-lv');if(lv)lv.onchange=function(){S.lv=lv.value;rendre()};\n"
        "      var cp=document.getElementById('an-cp');if(cp)cp.onclick=function(){var t=TXT,ok=function(){cp.textContent='✅ Copié ! Colle-le dans WhatsApp';setTimeout(function(){cp.textContent='📋 Copier la liste pour WhatsApp'},2500)};\n"
        "        if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(ok,function(){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');ok()}catch(e){}a.remove()});\n"
        "        else{var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');ok()}catch(e){}a.remove()}};")
    # style du bouton
    rep("<style>", "<style>.an-cp{display:block;width:100%;margin:6px 0 12px;border:0;border-radius:12px;padding:13px;background:#1f9d55;color:#fff;font:800 15px/1.2 system-ui,sans-serif;cursor:pointer}</style><style>") if s.count("<style>")==1 else None
    if '.an-cp{' not in s:
        i = s.find('</head>')
        s = s[:i] + '<style>.an-cp{display:block;width:100%;margin:6px 0 12px;border:0;border-radius:12px;padding:13px;background:#1f9d55;color:#fff;font:800 15px/1.2 system-ui,sans-serif;cursor:pointer}</style>' + s[i:]
    return s
