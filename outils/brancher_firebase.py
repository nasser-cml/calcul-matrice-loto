"""Prend la page lue sur l'appli Claude et écrit index.html branché sur Firebase.
Usage : python3 outils/brancher_firebase.py page_lue.html index.html
"""
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
if 'cml_acces' in s:
    raise SystemExit('page déjà branchée ?')
import re as _re
# retirer le message « nouvelle adresse » affiché seulement dans l'ancienne appli Claude
s = _re.sub(r'<!--CML-MIGRATION-->.*?<!--/CML-MIGRATION-->', '', s, flags=_re.S)
head = ('<script>try{window.__ACC=JSON.parse(localStorage.getItem("cml_acces")||"null")}catch(e){window.__ACC=null}'
        'try{window.__RES=JSON.parse(localStorage.getItem("cml_res")||"null")}catch(e){window.__RES=null}'
        'try{window.__PMU=JSON.parse(localStorage.getItem("cml_pmu")||"null")}catch(e){window.__PMU=null}'
        'try{window.__PROG=JSON.parse(localStorage.getItem("cml_prog")||"null")}catch(e){window.__PROG=null}'
        'try{window.__PROGG=JSON.parse(localStorage.getItem("cml_progg")||"[]")}catch(e){window.__PROGG=[]}'
        'try{if(localStorage.getItem("shema_ok_v2")!=="1"&&!/[?&]reinit/.test(location.search)){var m=document.cookie.match(/(?:^|; )cml_id=([^;]+)/);'
        'if(m){var o=JSON.parse(decodeURIComponent(m[1]));if(o&&o.t){localStorage.setItem("shema_info_v2",JSON.stringify(o));localStorage.setItem("shema_ok_v2","1");localStorage.setItem("cml_installe","1")}}}}catch(e){}</script>')
head += ('<link rel="manifest" href="/manifest.webmanifest"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'
         '<link rel="icon" href="/icon-192.png"><meta name="theme-color" content="#0d3b66">'
         '<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">'
         '<meta name="apple-mobile-web-app-title" content="CML"><meta name="apple-mobile-web-app-status-bar-style" content="default">')
i = s.find('<head>'); assert i >= 0, '<head> introuvable'
s = s[:i+6] + head + s[i+6:]
# Inscription : les nouveaux numéros envoient le message WhatsApp puis tapent le code de Nasser (même pendant la promo)
o = "var nv=!inscrit(tel.value);if(!nv)e.preventDefault();ecrire(KEY,'1');gate.hidden=true;document.body.style.overflow='';setTimeout(function(){try{location.reload()}catch(e4){}},nv?900:0);return;"
assert s.count(o) == 1, 'inscription directe introuvable'
s = s.replace(o, "setTimeout(etape2,700);return;")
# Tout le monde (anciens inscrits compris) envoie le message WhatsApp et tape le code de Nasser
o = "if(i0&&i0.t&&inscrit(i0.t)){try{localStorage.setItem(KEY,'1')}catch(e){}}"
assert s.count(o) == 1, 'entrée automatique des inscrits introuvable'
s = s.replace(o, "if(false){try{localStorage.setItem(KEY,'1')}catch(e){}}")
o = "var dejaI=inscrit(tel2.value);"
assert s.count(o) == 1, 'dejaI introuvable'
s = s.replace(o, "var dejaI=!!(window.__VAL&&window.__VAL[tel8(tel2.value)]);")
for o in ["function etape2(){if(!tel2.value)tel2.value=tel.value;f1.hidden=true;f2.hidden=false;if(window.__GRATUIT){",
          "if(!dejaI&&!window.__GRATUIT&&cin.value.length!==4)", "if(!dejaI&&!window.__GRATUIT&&cin.value!==codeDe(tel2.value))"]:
    assert s.count(o) == 1, 'étape 2 introuvable'
    s = s.replace(o, o.replace('window.__GRATUIT', 'false'))
# Lien de remise à zéro pour les tests : ?reinit
s = s.replace(head, head + '<script>(function(){var m=location.search.match(/[?&]compte=(\\d{8})/);if(!m)return;try{if(localStorage.getItem("cml_admin")==="1"){var t=m[1],nm=t==="96508580"?["Boubacar","Nasser"]:(t==="92323792"?["Test","Nasser"]:["",""]);localStorage.setItem("shema_info_v2",JSON.stringify({n:nm[0],p:nm[1],t:t}));localStorage.setItem("shema_ok_v2","1");localStorage.setItem("cml_installe","1");document.cookie="cml_id=;max-age=0;path=/"}}catch(e){}location.replace(location.pathname)})();</script>'
        '<script>if(/[?&]reinit/.test(location.search)){try{localStorage.clear();sessionStorage.clear();document.cookie="cml_id=;max-age=0;path=/"}catch(e){}location.replace(location.pathname)}</script>', 1)

# Textes de l'inscription : message WhatsApp + code pour tout le monde
for a, b in [
    ('<li>Appuie sur « Accéder » : l’application s’ouvre tout de suite, <b>aucun code n’est nécessaire</b>.</li>',
     '<li>Appuie sur « Accéder » : WhatsApp s’ouvre avec ton message pour Nasser. <b>Envoie-le</b>.</li>'),
    ('<li>Déjà inscrit ? Mets le même numéro WhatsApp que ton inscription et tu retrouves ton compte.</li>',
     '<li>Nasser te répond avec ton <b>code à 4 chiffres</b>. Reviens ici et tape-le pour entrer.</li>'),
    ('Écris ton numéro WhatsApp. Si tu es déjà inscrit, appuie directement sur Valider (le code n’est plus nécessaire).',
     'Écris ton numéro WhatsApp et le code à 4 chiffres envoyé par Nasser sur WhatsApp.')]:
    assert s.count(a) == 1, 'texte introuvable : ' + a[:40]
    s = s.replace(a, b)

# Lecture de la photo du ticket : gratuite dans le téléphone (ZXing + Tesseract), au lieu de Claude
_a = s.find('function lireClaude(f){')
_b = s.find('function lirePhoto(){', _a)
assert _a > 0 and _b > _a, 'lecture du ticket introuvable'
s = s[:_a] + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lecture_ticket.js'), encoding='utf8').read().strip() + '\n    ' + s[_b:]
# Analyse : boutons Copier et onglet « Liste par date »
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import analyse_listes
s = analyse_listes.appliquer(s)
import navigation
s = navigation.appliquer(s)
import chevalier
s = chevalier.appliquer(s)
import rapport_gagnants
s = rapport_gagnants.appliquer(s)
import eloto_index
s = eloto_index.appliquer(s)
import casaques
s = casaques.appliquer(s)
import rejetees
s = rejetees.appliquer(s)
import clique
s = clique.appliquer(s)
import terminaison
s = terminaison.appliquer(s)
import dizaine
s = dizaine.appliquer(s)
import frais
s = frais.appliquer(s)
import promo
s = promo.appliquer(s)
import ci_direct
s = ci_direct.appliquer(s)
import coups_surs
s = coups_surs.appliquer(s)
import vip_premium
s = vip_premium.appliquer(s)
import recherche
s = recherche.appliquer(s)
import rapport
s = rapport.appliquer(s)
import gratuit
s = gratuit.appliquer(s)
import bonne_annee
s = bonne_annee.appliquer(s)
import noel
s = noel.appliquer(s)
# Programme officiel LONANI récupéré par le robot : ajouté au menu « Programme officiel PMU »
_i = s.find('  var PROGS=['); _j = s.find('];', _i) + 2
assert _i > 0
s = s[:_j] + "(window.__PROGG||[]).forEach(function(g){if(g&&g.iso&&g.pages&&g.pages.length&&!PROGS.some(function(x){return x.d===g.iso}))PROGS.unshift({d:g.iso,t:g.t,p:g.pages,pdf:g.pdf})});" + s[_j:]
# accès
i = s.find('var OUV={'); assert i >= 0, 'OUV introuvable'
j = s.find('}', i) + 1; assert s[j] == ';'
s = s[:j+1] + '(function(a){if(a&&a.ouv)for(var k in a.ouv)if(!OUV[k]||a.ouv[k]>OUV[k])OUV[k]=a.ouv[k]})(window.__ACC);' + s[j+1:]
i = s.find('var INSCRITS=['); assert i >= 0, 'INSCRITS introuvable'
j = s.find(']', i) + 1; assert s[j] == ';'
s = s[:j+1] + 'if(window.__ACC&&window.__ACC.inscrits)INSCRITS=INSCRITS.concat(window.__ACC.inscrits);' + s[j+1:]
o = "var BLOQUES=['42995367','89283209'];"
assert s.count(o) == 1, 'BLOQUES introuvable'
s = s.replace(o, "var BLOQUES=(window.__ACC&&window.__ACC.bloques)||['42995367','89283209'];")
# résultats Loto Niger publiés depuis l'admin
assert s.count('var R=[') == 1, 'R introuvable'
i = s.find('var R=['); j = s.find('];', i) + 2
s = s[:j] + ('(function(a){if(!a||!a.niger)return;var k={};R.forEach(function(e){k[e.d]=1});'
             'a.niger.forEach(function(e){if(!k[e.d]){R.push({d:e.d,n:e.n.map(Number),t:Number(e.t)||0});k[e.d]=1}});'
             'R.sort(function(x,y){return x.d<y.d?1:x.d>y.d?-1:0})})(window.__RES);') + s[j:]
# résultats Côte d'Ivoire publiés depuis l'admin
i = s.find('<script id="ci-maj">'); assert i >= 0, 'ci-maj introuvable'
j = s.find('</script>', i) + 9
s = s[:j] + ('<script>(function(a){if(!a||!a.ci||!a.ci.length)return;var s=window.RCI_MAJ||"",k={};'
             's.split(";").forEach(function(e){var p=e.split("~");k[p[0]+"~"+p[1]]=1});'
             'a.ci.forEach(function(e){var p=e.split("~");if(p.length>=3&&!k[p[0]+"~"+p[1]]){s+=(s?";":"")+e;k[p[0]+"~"+p[1]]=1}});'
             'window.RCI_MAJ=s})(window.__RES)</script>') + s[j:]
# Lien personnel de Nasser : ?moi=<clé secrète> ouvre l'application sur son compte (seule l'empreinte SHA-256 de la clé est ici)
_moi = ("<script>(function(){try{var q=new URLSearchParams(location.search),k=q.get('moi');if(!k||!window.crypto||!crypto.subtle)return;"
        "document.documentElement.style.visibility='hidden';"
        "crypto.subtle.digest('SHA-256',new TextEncoder().encode(k)).then(function(b){var h=Array.prototype.map.call(new Uint8Array(b),function(x){return ('0'+x.toString(16)).slice(-2)}).join('');"
        "if(h==='89910c6b65c0a320cfa961883e28b580bfddf21e42aedbf7ac4fcb1acb37050e'){var L=localStorage;L.setItem('shema_ok_v2','1');L.setItem('shema_info_v2',JSON.stringify({n:'Boubacar',p:'Nasser',t:'96508580'}));L.setItem('cml_installe','1');"
        "try{document.cookie='cml_id='+encodeURIComponent(JSON.stringify({n:'Boubacar',p:'Nasser',t:'96508580'}))+';max-age=31536000;path=/;SameSite=Lax'}catch(e){}}"
        "location.replace('/')}).catch(function(){location.replace('/')})}catch(e){}})();</script>")
_h = s.find('<head>')
s = s[:_h + 6] + _moi + s[_h + 6:]
# Nasser reconnu automatiquement sur un navigateur où il s'est connecté à l'admin
_adm = ("<script>(function(){try{var L=localStorage;if(L.getItem('cml_admin')==='1'&&!L.getItem('shema_ok_v2')){"
        "L.setItem('shema_ok_v2','1');L.setItem('shema_info_v2',JSON.stringify({n:'Boubacar',p:'Nasser',t:'96508580'}));L.setItem('cml_installe','1')}}catch(e){}})();</script>")
_h = s.find('<head>')
assert _h >= 0
s = s[:_h + 6] + _adm + s[_h + 6:]
# Alerte arnaques : numéros signalés par Nasser (motif factuel, comportement observé)
_arn = ("var ARNAQUES=["
  "{t:'96541135',m:' — profil WhatsApp « Salima ». Administrateur du groupe WhatsApp « Lonani victoire assuré 🇳🇪🇳🇪 ». Demande de payer AVANT de recevoir des boules, puis envoie des boules au hasard. Ne paie jamais : bloque ce numéro, signale le groupe à WhatsApp et quitte-le.',d:'2026-12-25'},"
  "{t:'+229 99 02 78 04',m:' — profil « Mohamed Moussa ». Administrateur du même groupe « Lonani victoire assuré », signalé comme lié au numéro 96 54 11 35. Bloque-le et ne paie rien.',d:'2026-12-25'},"
  "{t:'+229 97 22 69 42',m:' — profil « Prudence ». Administrateur du même groupe « Lonani victoire assuré », signalé comme lié au numéro 96 54 11 35. Bloque-le et ne paie rien.',d:'2026-12-25'}"
  "];")
assert s.count("var ARNAQUES=[];") == 1, 'arnaques : liste introuvable'
s = s.replace("var ARNAQUES=[];", _arn)
# Croix : la date et le titre restent dans l'image ; drapeau de la Côte d'Ivoire dans la version CI
_fit = ("<script>(function(){function cadre(x,max,fs){var n=(x.textContent||'').length,cle=n+'|'+max;if(x.getAttribute('data-fit')===cle)return;"
        "var l=0;try{l=x.getComputedTextLength()}catch(e){}if(!l)l=n*fs*0.72;"
        "x.removeAttribute('textLength');x.removeAttribute('lengthAdjust');if(l>max){x.setAttribute('textLength',String(max));x.setAttribute('lengthAdjust','spacingAndGlyphs')}x.setAttribute('data-fit',cle)}"
        "function ajuster(){var c=document.getElementById('croix');if(!c)return;var ci=/IVOIRE/i.test(c.textContent||'');"
        "[].forEach.call(c.querySelectorAll('text'),function(x){var y=x.getAttribute('y');if(y==='82'){x.setAttribute('font-size','42');cadre(x,540,42)}else if(y==='851'){x.setAttribute('font-size','42');cadre(x,476,42)}});"
        "var bd=c.querySelector('.cx-bd'),so=c.querySelector('.cx-sol');if(bd){if(ci)bd.setAttribute('transform','rotate(-90 300 508)');else bd.removeAttribute('transform')}if(so)so.style.display=ci?'none':''}"
        "function go(){var c=document.getElementById('croix');if(!c)return setTimeout(go,300);ajuster();"
        "try{new MutationObserver(function(){setTimeout(ajuster,0)}).observe(c,{childList:true,subtree:true,characterData:true})}catch(e){}"
        "document.addEventListener('click',function(){setTimeout(ajuster,60)},true)}"
        "if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();</script>")
_i = s.rfind('</body>')
s = s[:_i] + _fit + s[_i:]
import croix
s = croix.appliquer(s)
# Anciens membres (liste INSCRITS) : connus du script de connexion
_o = "function inscrit(t){var d=t8(t);"
assert s.count(_o) == 1, 'inscrit() introuvable'
s = s.replace(_o, "window.__cmlInscrit=inscrit;" + _o)
# Pronostic Côte d'Ivoire : les numéros Machine (x[3]) comptent comme sortis, comme les tirages MAC
_o = "x[1].concat(CIMAC[r.d+'~'+x[0]+' '+x[2]]||CIMAC[r.d+'~'+x[0]]||[])"
assert s.count(_o) == 2, 'calcul des Nap CI introuvable'
s = s.replace(_o, "x[1].concat(x[3]||[],CIMAC[r.d+'~'+x[0]+' '+x[2]]||CIMAC[r.d+'~'+x[0]]||[])")
# PMU publié depuis l'admin
i = s.find('  var PMU={'); assert i >= 0, 'PMU introuvable'
j = s.find('    vip:true\n  };', i); assert j >= 0, 'fin du bloc PMU introuvable'
j += len('    vip:true\n  };')
s = s[:j] + '\n' + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pmu_merge.js'), encoding='utf8').read().strip() + s[j:]
sync = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sync_acces.html'), encoding='utf8').read().strip()
i = s.rfind('</body>'); assert i >= 0
vis = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'visites.html'), encoding='utf8').read().strip()
con = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'connexion.html'), encoding='utf8').read().strip()
adm = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'raccourcis_admin.html'), encoding='utf8').read().strip()
inst = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'installer.html'), encoding='utf8').read().strip()
s = s[:i] + '<script src="firebase-config.js"></script>' + sync + vis + con + adm + inst + s[i:]
# Liens WhatsApp : wa.me abîme les emojis sur certains téléphones, api.whatsapp.com/send les garde
import re as _re
s = _re.sub(r"https://wa\.me/(\d+)\?text=", r"https://api.whatsapp.com/send?phone=\1&text=", s)
s = s.replace("https://wa.me/?text=", "https://api.whatsapp.com/send?text=")
s = _re.sub(r"https://wa\.me/(\d+)(?=[\"'])", r"https://api.whatsapp.com/send?phone=\1", s)
open(dst, 'w', encoding='utf8').write(s)
print('ok', len(s))
