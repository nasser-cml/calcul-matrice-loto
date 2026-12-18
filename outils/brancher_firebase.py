"""Prend la page lue sur l'appli Claude et écrit index.html branché sur Firebase.
Usage : python3 outils/brancher_firebase.py page_lue.html index.html
"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf8').read()
if 'cml_acces' in s:
    raise SystemExit('page déjà branchée ?')
head = '<script>try{window.__ACC=JSON.parse(localStorage.getItem("cml_acces")||"null")}catch(e){window.__ACC=null}</script>'
i = s.find('<head>'); assert i >= 0, '<head> introuvable'
s = s[:i+6] + head + s[i+6:]
i = s.find('var OUV={'); assert i >= 0, 'OUV introuvable'
j = s.find('}', i) + 1; assert s[j] == ';'
s = s[:j+1] + '(function(a){if(a&&a.ouv)for(var k in a.ouv)if(!OUV[k]||a.ouv[k]>OUV[k])OUV[k]=a.ouv[k]})(window.__ACC);' + s[j+1:]
i = s.find('var INSCRITS=['); assert i >= 0, 'INSCRITS introuvable'
j = s.find(']', i) + 1; assert s[j] == ';'
s = s[:j+1] + 'if(window.__ACC&&window.__ACC.inscrits)INSCRITS=INSCRITS.concat(window.__ACC.inscrits);' + s[j+1:]
o = "var BLOQUES=['42995367','89283209'];"
assert s.count(o) == 1, 'BLOQUES introuvable'
s = s.replace(o, "var BLOQUES=(window.__ACC&&window.__ACC.bloques)||['42995367','89283209'];")
sync = open(__file__.replace('brancher_firebase.py', 'sync_acces.html'), encoding='utf8').read().strip()
i = s.rfind('</body>'); assert i >= 0
s = s[:i] + '<script src="firebase-config.js"></script>' + sync + s[i:]
open(dst, 'w', encoding='utf8').write(s)
print('ok', len(s))
