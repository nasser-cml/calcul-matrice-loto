# Jusqu'au 31/12/2026 (window.__GRATUIT) : CML a l'air entièrement gratuit, aucune mention de VIP, de cadenas ni d'abonnement.
CODE = r'''<style>
html.cml-free .tag.vip,html.cml-free .vipb,html.cml-free #vipw,html.cml-free .lk,html.cml-free .cs-vipx{display:none!important}
html.cml-free .se{display:inline!important}
html.cml-free .home-h p::after{content:none!important}
</style><script>(function(){if(!window.__GRATUIT)return;var H=document.documentElement;H.classList.add('cml-free');
var RX=[[/Pronostic PMU VIP/g,'Pronostic PMU'],[/Pronostic VIP /g,'Pronostic '],[/SHEMA VIP/g,'SHEMA'],[/Shema VIP/g,'Shema'],[/\s*\(VIP\)/g,''],[/🔒\s?/g,''],[/👑\s?VIP/g,''],[/\s+VIP\b/g,''],[/\bVIP\s+/g,'']];
function net(t){var v=t.nodeValue,o=v;if(!/VIP|🔒/.test(v))return;RX.forEach(function(r){v=v.replace(r[0],r[1])});if(v!==o)t.nodeValue=v}
function passe(root){if(!root)return;if(root.nodeType===3){var p=root.parentNode;if(p&&!/^(SCRIPT|STYLE|TEXTAREA)$/.test(p.nodeName))net(root);return}
  if(root.nodeType!==1||/^(SCRIPT|STYLE|TEXTAREA|CANVAS)$/.test(root.nodeName))return;
  var w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,null),n;while(n=w.nextNode()){var p=n.parentNode;if(p&&!/^(SCRIPT|STYLE|TEXTAREA)$/.test(p.nodeName))net(n)}
  Array.prototype.forEach.call(root.querySelectorAll?root.querySelectorAll('.ci-gift'):[],function(g){if(!g.textContent.trim())g.style.display='none'})}
function go(){passe(document.body);new MutationObserver(function(M){M.forEach(function(m){if(m.type==='characterData')net(m.target);else Array.prototype.forEach.call(m.addedNodes,passe)})})
  .observe(document.body,{childList:true,subtree:true,characterData:true});var t=document.title;if(/VIP/.test(t))document.title=t.replace(/\s*VIP/g,'')}
if(document.body)go();else document.addEventListener('DOMContentLoaded',go)})();</script>'''


def appliquer(s):
    e = s.rfind('</body>')
    return s[:e] + CODE + s[e:]
