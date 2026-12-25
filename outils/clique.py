# Cliqué du jour PMU : le même pour tout le monde, lu dans donnees/clique.json
# (écrit chaque jour par le robot à partir du programme LONANI, ou par Nasser en manuel)
import json, os

FIN = r'''<script>(function(){
function go(){try{fetch('https://raw.githubusercontent.com/nasser-cml/calcul-matrice-loto/main/donnees/clique.json?t='+Math.floor(Date.now()/300000),{cache:'no-store'})
 .then(function(r){return r.ok?r.json():null}).then(function(d){var a=window.__CLIQ0||{};
  if(d&&d.iso&&d.selection&&(d.iso>(a.iso||'')||(d.iso===a.iso&&JSON.stringify(d)!==JSON.stringify(a)))&&window.__cliRendre){window.__CLIQ0=d;window.__cliRendre(d)}}).catch(function(){})}catch(e){}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();</script>'''


def appliquer(s):
    r = '["CLIQUÉ DU JOUR","COUP DE CŒUR DU JOUR"],["Cliqué du jour","Coup de cœur du jour"],'
    assert s.count(r) == 1, 'clique : renommage introuvable'
    s = s.replace(r, '')
    a = "  (function(){\n    var box=document.getElementById('cli-app');if(!box)return;\n    var C=CLIQUE,NOM={};"
    assert s.count(a) == 1, 'clique : début du rendu introuvable'
    s = s.replace(a, "  window.__cliRendre=function(CLIQUE){\n    var box=document.getElementById('cli-app');if(!box)return;\n"
                     "    var C=CLIQUE,NOM={};if(C.noms)for(var k in C.noms)NOM[+k]=C.noms[k];")
    b = "else prompt('Copie ce texte :',wa)};\n  })();"
    assert s.count(b) == 1, 'clique : fin du rendu introuvable'
    s = s.replace(b, "else prompt('Copie ce texte :',wa)};\n  };\n  window.__cliRendre(window.__CLIQ0&&window.__CLIQ0.selection?window.__CLIQ0:CLIQUE);")
    d = json.load(open(os.path.join(os.path.dirname(__file__), '..', 'donnees', 'clique.json'), encoding='utf-8'))
    i = s.find('</head>')
    s = s[:i] + '<script>window.__CLIQ0=' + json.dumps(d, ensure_ascii=False).replace('</', '<\\/') + ';</script>' + s[i:]
    j = s.rfind('</body>')
    return s[:j] + FIN + s[j:]
