"""Prend la page lue sur l'appli Claude et écrit index.html branché sur Firebase.
Usage : python3 outils/brancher_firebase.py page_lue.html index.html
"""
import sys, os
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
if 'cml_acces' in s:
    raise SystemExit('page déjà branchée ?')
head = ('<script>try{window.__ACC=JSON.parse(localStorage.getItem("cml_acces")||"null")}catch(e){window.__ACC=null}'
        'try{window.__RES=JSON.parse(localStorage.getItem("cml_res")||"null")}catch(e){window.__RES=null}'
        'try{window.__PMU=JSON.parse(localStorage.getItem("cml_pmu")||"null")}catch(e){window.__PMU=null}'
        'try{window.__PROG=JSON.parse(localStorage.getItem("cml_prog")||"null")}catch(e){window.__PROG=null}</script>')
head += ('<link rel="manifest" href="/manifest.webmanifest"><link rel="apple-touch-icon" href="/apple-touch-icon.png">'
         '<link rel="icon" href="/icon-192.png"><meta name="theme-color" content="#0d3b66">'
         '<meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes">'
         '<meta name="apple-mobile-web-app-title" content="CML"><meta name="apple-mobile-web-app-status-bar-style" content="default">')
i = s.find('<head>'); assert i >= 0, '<head> introuvable'
s = s[:i+6] + head + s[i+6:]
# Inscription : les nouveaux numéros envoient le message WhatsApp puis tapent le code de Nasser (même pendant la promo)
o = "var nv=!inscrit(tel.value);if(!nv)e.preventDefault();ecrire(KEY,'1');gate.hidden=true;document.body.style.overflow='';setTimeout(function(){try{location.reload()}catch(e4){}},nv?900:0);return;"
assert s.count(o) == 1, 'inscription directe introuvable'
s = s.replace(o, "var nv=!inscrit(tel.value);if(nv){setTimeout(etape2,700);return}e.preventDefault();ecrire(KEY,'1');gate.hidden=true;document.body.style.overflow='';setTimeout(function(){try{location.reload()}catch(e4){}},0);return;")
for o in ["function etape2(){if(!tel2.value)tel2.value=tel.value;f1.hidden=true;f2.hidden=false;if(window.__GRATUIT){",
          "if(!dejaI&&!window.__GRATUIT&&cin.value.length!==4)", "if(!dejaI&&!window.__GRATUIT&&cin.value!==codeDe(tel2.value))"]:
    assert s.count(o) == 1, 'étape 2 introuvable'
    s = s.replace(o, o.replace('window.__GRATUIT', 'false'))
# Lien de remise à zéro pour les tests : ?reinit
s = s.replace(head, head + '<script>if(/[?&]reinit/.test(location.search)){try{localStorage.clear();sessionStorage.clear()}catch(e){}location.replace(location.pathname)}</script>', 1)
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
# PMU publié depuis l'admin
i = s.find('  var PMU={'); assert i >= 0, 'PMU introuvable'
j = s.find('    vip:true\n  };', i); assert j >= 0, 'fin du bloc PMU introuvable'
j += len('    vip:true\n  };')
s = s[:j] + '\n' + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'pmu_merge.js'), encoding='utf8').read().strip() + s[j:]
sync = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sync_acces.html'), encoding='utf8').read().strip()
i = s.rfind('</body>'); assert i >= 0
vis = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'visites.html'), encoding='utf8').read().strip()
inst = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'installer.html'), encoding='utf8').read().strip()
s = s[:i] + '<script src="firebase-config.js"></script>' + sync + vis + inst + s[i:]
open(dst, 'w', encoding='utf8').write(s)
print('ok', len(s))
