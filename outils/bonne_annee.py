# Feu d'artifice « Bonne année 2027 » : une fois par utilisateur, du 01/01 au 03/01/2027 (heure du Niger).
# Message tiré au hasard + personnalisation avec le prénom. Se ferme d'un toucher ou après 12 s, puis CML continue normalement.
SCRIPT = r'''<style>
#bna{position:fixed;inset:0;z-index:2147483600;overflow:hidden;background:radial-gradient(ellipse at 50% 35%,#1a1446 0%,#0a0820 60%,#030210 100%);opacity:0;transition:opacity .6s;cursor:pointer}
#bna.on{opacity:1}#bna.off{opacity:0}#bna canvas{position:absolute;inset:0;width:100%;height:100%}
#bna .bna-bb{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:min(92vw,440px);text-align:center;color:#fff;font-family:system-ui,sans-serif;animation:bpop 1s cubic-bezier(.2,1.4,.4,1) both;pointer-events:none}
@keyframes bpop{from{transform:translate(-50%,-50%) scale(.5);opacity:0}to{transform:translate(-50%,-50%) scale(1);opacity:1}}
#bna .bna-by{position:static;font:900 96px/1 "Arial Black",Arial,sans-serif;color:#ffd75a;text-shadow:0 0 18px rgba(255,200,60,.9),0 0 40px rgba(255,140,0,.6);animation:bbr 1.6s ease-in-out infinite}
@keyframes bbr{0%,100%{transform:scale(1)}50%{transform:scale(1.08)}}
#bna h2{margin:6px 0 4px;font:900 34px/1.1 "Arial Black",Arial,sans-serif;color:#fff;text-shadow:0 0 14px rgba(255,215,90,.7)}
#bna .bna-bn{font:800 22px system-ui,sans-serif;color:#ffd75a;margin:8px 0 10px}
#bna .bna-bm{font:700 17px/1.5 system-ui,sans-serif;background:rgba(0,0,0,.35);border:2px solid rgba(255,215,90,.6);border-radius:16px;padding:12px 14px}
#bna .bna-bs{margin-top:12px;font:800 14px system-ui,sans-serif;color:#ffd75a}
#bna .bna-bk{margin-top:16px;font-size:13px;opacity:.75}
</style>
<script>(function(){try{
 var iso=new Date(Date.now()+3600000).toISOString().slice(0,10);
 var TEST=/[?&]bna=1/.test(location.search);
 if(!TEST&&(iso<'2027-01-01'||iso>'2027-01-03'))return;
 if(!TEST&&localStorage.getItem('cml_bna2027'))return;
}catch(e){return}
var MSG=['Que 2027 t’apporte la santé, la paix et beaucoup de joie, à toi et à toute ta famille. 🙏',
 'Nouvelle année, nouvelles chances ! Que chaque jour de 2027 soit rempli de belles surprises. ✨',
 'Merci d’avoir été avec nous en 2026. Ensemble, faisons de 2027 une année encore plus belle. 🤝',
 'Que la chance t’accompagne tout au long de 2027 et que tous tes projets se réalisent. 🍀',
 'Bonne et heureuse année ! Santé, prospérité et réussite pour toi et tes proches. 🎊',
 'En 2027, on joue avec la tête, on garde le sourire et on avance ensemble. 💪',
 'Que cette année t’ouvre de nouvelles portes et t’apporte tout ce que tu mérites. 🌟',
 'Une année de plus ensemble ! Toute l’équipe CML te souhaite le meilleur pour 2027. ❤️'];
function montrer(){if(document.getElementById('bna'))return;try{localStorage.setItem('cml_bna2027','1')}catch(e){}
 var nom='';try{var i=JSON.parse(localStorage.getItem('shema_info_v2')||'{}');nom=(i.p||'').trim().split(/\s+/)[0]||''}catch(e){}
 nom=nom.replace(/[<>&"]/g,'');var m=MSG[Math.floor(Math.random()*MSG.length)];
 var o=document.createElement('div');o.id='bna';o.setAttribute('role','dialog');o.setAttribute('aria-label','Bonne année 2027');
 o.innerHTML='<canvas></canvas><div class="bna-bb"><div style="font-size:54px">🎆🥂🎇</div><div class="bna-by">2027</div><h2>BONNE ANNÉE !</h2>'+
  (nom?'<div class="bna-bn">🎉 '+nom+', bonne et heureuse année !</div>':'<div class="bna-bn">🎉 Bonne et heureuse année à toi !</div>')+
  '<div class="bna-bm">'+m+'</div><div class="bna-bs">Équipe Calcul Matrice Loto (CML)</div><div class="bna-bk">Touchez l’écran pour continuer</div></div>';
 document.body.appendChild(o);requestAnimationFrame(function(){o.classList.add('on')});
 var cv=o.querySelector('canvas'),g=cv.getContext('2d'),W,H,P=[],R=[],fin=false,dpr=Math.min(2,window.devicePixelRatio||1);
 function tail(){W=cv.width=innerWidth*dpr;H=cv.height=innerHeight*dpr}tail();addEventListener('resize',tail);
 var C=['#ffd75a','#ff4d6d','#4dd2ff','#7CFC00','#ff9f1c','#c77dff','#ffffff'];
 function fusee(){R.push({x:W*(.15+Math.random()*.7),y:H,vy:-(H/55)*(.9+Math.random()*.35),ty:H*(.15+Math.random()*.35),c:C[Math.floor(Math.random()*C.length)]})}
 function eclat(x,y,c){var n=60+Math.floor(Math.random()*40);for(var i=0;i<n;i++){var a=Math.PI*2*i/n,v=(2+Math.random()*4)*dpr;P.push({x:x,y:y,vx:Math.cos(a)*v,vy:Math.sin(a)*v,l:60+Math.random()*30,c:Math.random()<.2?'#fff':c})}}
 var t=0;function pas(){if(fin)return;t++;g.globalCompositeOperation='destination-out';g.fillStyle='rgba(0,0,0,.22)';g.fillRect(0,0,W,H);g.globalCompositeOperation='lighter';
  if(t%18===0||Math.random()<.03)fusee();
  R=R.filter(function(r){r.y+=r.vy;r.vy*=.985;g.fillStyle=r.c;g.fillRect(r.x-1.5*dpr,r.y,3*dpr,8*dpr);if(r.y<=r.ty){eclat(r.x,r.y,r.c);return false}return true});
  P=P.filter(function(p){p.x+=p.vx;p.y+=p.vy;p.vy+=.05*dpr;p.vx*=.98;p.vy*=.98;p.l--;g.globalAlpha=Math.max(0,p.l/90);g.fillStyle=p.c;g.beginPath();g.arc(p.x,p.y,2*dpr,0,7);g.fill();g.globalAlpha=1;return p.l>0});
  requestAnimationFrame(pas)}
 for(var k=0;k<3;k++)setTimeout(fusee,k*250);pas();
 function fermer(){if(fin)return;fin=true;o.classList.add('off');setTimeout(function(){o.remove()},650)}
 o.addEventListener('click',fermer);setTimeout(fermer,12000)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',function(){setTimeout(montrer,300)});else setTimeout(montrer,300)})();</script>'''


def appliquer(s):
    j = s.rfind('</body>')
    return s[:j] + SCRIPT + s[j:]
