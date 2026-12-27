# Membres VIP abonnés (VIPFIN) : thème doré, badge « 👑 VIP jusqu'au … », message de bienvenue VIP (une seule fois par abonnement).
CSS = r'''<style>
html.cml-vipr body{background:radial-gradient(ellipse at 50% -10%,#3a2a05 0%,#140e02 45%,#050402 100%) fixed!important}
html.cml-vipr .home-h{background:linear-gradient(160deg,#3a2a05,#120c01)!important;border-bottom:2px solid #f4c542!important;box-shadow:0 6px 24px rgba(244,197,66,.25)!important}
html.cml-vipr .home-h h1{color:#f4c542!important;text-shadow:0 2px 0 rgba(0,0,0,.4),0 0 18px rgba(244,197,66,.35)}
html.cml-vipr .vipb{background:linear-gradient(135deg,#ffe27a,#c99a1c)!important;color:#1a1200!important;box-shadow:0 0 14px rgba(244,197,66,.7)!important;animation:vipLuit 2.2s ease-in-out infinite}
@keyframes vipLuit{0%,100%{box-shadow:0 0 8px rgba(244,197,66,.5)}50%{box-shadow:0 0 22px rgba(244,197,66,.95)}}
html.cml-vipr nav.menu.cartes button .ic{box-shadow:0 0 0 2px #f4c542,0 6px 16px rgba(244,197,66,.25)!important}
html.cml-vipr .panel.card{border-color:#f4c542!important;box-shadow:0 0 0 1px rgba(244,197,66,.35),0 10px 30px rgba(0,0,0,.45)!important}
#vipw{position:fixed;inset:0;z-index:2147483001;display:flex;align-items:center;justify-content:center;overflow:hidden;opacity:0;transition:opacity .6s;
 background:radial-gradient(ellipse at 50% 30%,#4a3606 0%,#1a1202 55%,#050402 100%)}
#vipw.on{opacity:1}#vipw.off{opacity:0}
#vipw .vf{position:absolute;top:-6vh;color:#f4c542;pointer-events:none;animation:vfall linear infinite;text-shadow:0 0 8px rgba(244,197,66,.9)}
@keyframes vfall{to{transform:translateY(112vh) rotate(360deg)}}
#vipw .vb{position:relative;text-align:center;padding:24px;max-width:420px;color:#fff;font-family:system-ui,sans-serif;animation:vpop .9s cubic-bezier(.2,1.4,.4,1) both}
@keyframes vpop{from{transform:scale(.6);opacity:0}to{transform:scale(1);opacity:1}}
#vipw .vc{font-size:104px;line-height:1;filter:drop-shadow(0 0 22px rgba(244,197,66,.8));animation:vbal 2.4s ease-in-out infinite}
@keyframes vbal{0%,100%{transform:rotate(-5deg)}50%{transform:rotate(5deg)}}
#vipw h2{margin:12px 0 4px;font:900 34px/1.1 "Arial Black",Arial,sans-serif;background:linear-gradient(90deg,#c99a1c,#fff3b8,#c99a1c);-webkit-background-clip:text;background-clip:text;color:transparent;background-size:200% 100%;animation:vbr 2.5s linear infinite}
@keyframes vbr{to{background-position:200% 0}}
#vipw .vn{font:900 22px system-ui,sans-serif;margin:2px 0 12px}
#vipw p{margin:6px 0;font-size:16px;line-height:1.5}
#vipw .vd{display:inline-block;margin-top:8px;padding:8px 16px;border-radius:999px;background:linear-gradient(135deg,#ffe27a,#c99a1c);color:#1a1200;font:900 16px system-ui,sans-serif}
#vipw .vs{margin-top:16px;font:800 13px system-ui,sans-serif}#vipw .vs b{display:block;color:#f4c542;font:900 14px "Arial Black",Arial,sans-serif;margin-top:2px}
#vipw .vk{margin-top:18px;font-size:13px;opacity:.7}
</style>'''

SCRIPT = r'''<script>(function(){
var F=window.__VIPFIN;if(!F)return;
document.documentElement.classList.add('cml-vipr');
var M=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'],p=F.split('-'),fl=(+p[2])+' '+M[+p[1]-1]+' '+p[0],fc=p[2]+'/'+p[1];
function badge(){Array.prototype.forEach.call(document.querySelectorAll('.vipb'),function(b){if(!b.__v){b.__v=1;b.textContent='👑 VIP · '+fc;b.setAttribute('aria-label','Membre VIP jusqu’au '+fl)}})}
function bienvenue(){var k='cml_vipw_'+F;try{if(localStorage.getItem(k))return;localStorage.setItem(k,'1')}catch(e){return}
  var nom='';try{var i=JSON.parse(localStorage.getItem('shema_info_v2')||'{}');nom=(i.p||'').trim().split(/\s+/)[0]||''}catch(e){}nom=nom.replace(/[<>&]/g,'');
  var d=document.createElement('div');d.id='vipw';d.setAttribute('role','dialog');d.setAttribute('aria-label','Bienvenue dans le VIP');var h='';
  for(var j=0;j<34;j++){h+='<span class="vf" style="left:'+(Math.random()*100)+'vw;font-size:'+(10+Math.random()*16)+'px;animation-duration:'+(5+Math.random()*7)+'s;animation-delay:-'+(Math.random()*10)+'s">'+(j%3?'✦':'★')+'</span>'}
  h+='<div class="vb"><div class="vc">👑</div><h2>Bienvenue dans le VIP</h2>'+(nom?'<div class="vn">'+nom+' 🎉</div>':'')+
   '<p>Merci pour ta confiance ! Ton abonnement est activé : tous les menus de <b>Calcul Matrice Loto et PMU</b> sont ouverts pour toi.</p>'+
   '<div class="vd">✅ Valable jusqu’au '+fl+'</div>'+
   '<div class="vs">🍀 Bonne chance, à bientôt.<b>Équipe Calcul Matrice Loto (CML)</b></div><div class="vk">Touchez pour continuer</div></div>';
  d.innerHTML=h;document.body.appendChild(d);requestAnimationFrame(function(){d.classList.add('on')});
  var fin=function(){if(!d.parentNode)return;d.classList.add('off');setTimeout(function(){if(d.parentNode)d.parentNode.removeChild(d)},650)};
  d.addEventListener('click',fin);setTimeout(fin,10000)}
function go(){badge();setTimeout(badge,1500);setTimeout(bienvenue,1200)}
if(document.readyState==='complete')go();else window.addEventListener('load',go)})();</script>'''


def appliquer(s):
    a = "if(x&&x>=td0&&(!f||x>f))f=x});return f})();"
    assert s.count(a) == 1, 'vip_premium : VIPFIN introuvable'
    s = s.replace(a, a + "window.__VIPFIN=VIPFIN;")
    h = s.find('</head>')
    s = s[:h] + CSS + s[h:]
    e = s.rfind('</body>')
    return s[:e] + SCRIPT + s[e:]
