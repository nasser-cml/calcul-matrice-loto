# Animation « Joyeux Noël » : une seule fois par utilisateur, du 24/12 au 26/12/2026 (heure du Niger)
SCRIPT = r'''<style>
#noel{position:fixed;inset:0;z-index:2147483000;display:flex;align-items:center;justify-content:center;overflow:hidden;
 background:radial-gradient(ellipse at 50% 30%,#1b3a6b 0%,#0b1630 55%,#050a18 100%);opacity:0;transition:opacity .6s}
#noel.on{opacity:1}#noel.off{opacity:0}
#noel .nf{position:absolute;top:-6vh;color:#fff;opacity:.9;pointer-events:none;animation:nfall linear infinite;text-shadow:0 0 6px rgba(255,255,255,.7)}
@keyframes nfall{to{transform:translateY(112vh) translateX(var(--dx,20px)) rotate(360deg)}}
#noel .nb{position:relative;text-align:center;padding:24px;max-width:420px;color:#fff;font-family:system-ui,sans-serif;animation:npop .9s cubic-bezier(.2,1.4,.4,1) both}
@keyframes npop{from{transform:scale(.6);opacity:0}to{transform:scale(1);opacity:1}}
#noel .nt{font-size:96px;line-height:1;filter:drop-shadow(0 0 18px rgba(255,215,90,.55));animation:nbal 2.4s ease-in-out infinite}
@keyframes nbal{0%,100%{transform:rotate(-4deg)}50%{transform:rotate(4deg)}}
#noel h2{margin:14px 0 6px;font:900 40px/1.1 "Arial Black",Arial,sans-serif;background:linear-gradient(90deg,#ffd75a,#fff6c9,#ffd75a);-webkit-background-clip:text;background-clip:text;color:transparent;
 background-size:200% 100%;animation:nbril 2.5s linear infinite}
@keyframes nbril{to{background-position:200% 0}}
#noel .nn{font:800 22px system-ui,sans-serif;color:#fff;margin:4px 0 12px}
#noel p{margin:6px 0;font-size:16px;line-height:1.5;opacity:.95}
#noel .ns{margin-top:14px;font:800 15px system-ui,sans-serif;color:#ffd75a}
#noel .nk{margin-top:22px;font-size:13px;opacity:.7}
#noel .nl{position:absolute;left:0;right:0;top:0;height:10px;display:flex;justify-content:space-around}
#noel .nl i{width:12px;height:12px;border-radius:50%;margin-top:6px;animation:nlum 1.2s ease-in-out infinite}
@keyframes nlum{0%,100%{opacity:.35}50%{opacity:1;box-shadow:0 0 12px currentColor}}
</style>
<script>(function(){try{
 var now=new Date(Date.now()+3600000),iso=now.toISOString().slice(0,10);
 if(iso<'2026-12-24'||iso>'2026-12-26')return;
 if(localStorage.getItem('cml_noel2026'))return;
}catch(e){return}
function montrer(){if(document.getElementById('noel'))return;try{localStorage.setItem('cml_noel2026','1')}catch(e){}
 var nom='';try{var i=JSON.parse(localStorage.getItem('shema_info_v2')||'{}');nom=(i.p||'').trim().split(/\s+/)[0]||''}catch(e){}
 nom=nom.replace(/[<>&]/g,'');if(nom)nom=nom.charAt(0).toUpperCase()+nom.slice(1);
 var d=document.createElement('div');d.id='noel';d.setAttribute('role','dialog');d.setAttribute('aria-label','Joyeux Noël');
 var h='<div class="nl">';var C=['#ff4d4d','#ffd75a','#4dff88','#4dc3ff','#ff7ad9'];for(var k=0;k<14;k++)h+='<i style="color:'+C[k%5]+';background:'+C[k%5]+';animation-delay:'+(k%5*0.2)+'s"></i>';h+='</div>';
 for(var j=0;j<42;j++){var s=8+Math.random()*16;h+='<span class="nf" style="left:'+(Math.random()*100)+'vw;font-size:'+s+'px;animation-duration:'+(5+Math.random()*7)+'s;animation-delay:-'+(Math.random()*10)+'s;--dx:'+(Math.random()*80-40)+'px">'+(j%3?'❄':'•')+'</span>'}
 h+='<div class="nb"><div class="nt">🎄</div><h2>Joyeux Noël</h2>'+(nom?'<div class="nn">'+nom+' 🎁</div>':'')+
  '<p>Toute l’équipe <b>Calcul Matrice Loto et PMU</b> te souhaite un joyeux Noël et de belles fêtes de fin d’année, pleines de joie et de chance 🍀</p>'+
  '<div class="ns">✨ Merci d’être avec nous ✨</div><div class="nk">Touchez pour continuer</div></div>';
 d.innerHTML=h;document.body.appendChild(d);requestAnimationFrame(function(){d.classList.add('on')});
 var fin=function(){if(!d.parentNode)return;d.classList.add('off');setTimeout(function(){if(d.parentNode)d.parentNode.removeChild(d)},650)};
 d.addEventListener('click',fin);setTimeout(fin,9000)}
if(document.readyState==='complete')setTimeout(montrer,900);else window.addEventListener('load',function(){setTimeout(montrer,900)})})();</script>'''


def appliquer(s):
    j = s.rfind('</body>')
    return s[:j] + SCRIPT + s[j:]
