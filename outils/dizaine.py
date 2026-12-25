# Menu « Dizaine du jour » (Loto Niger) : la terminaison absente depuis le plus de tirages,
# puis ses 9 boules avec leur nombre de tirages d'absence. Copier / Partager WhatsApp / Enregistrer l'image.

BOUTON = ('  <button type="button" aria-expanded="false" aria-controls="p-dzj" class="dzj-m" aria-label="Dizaine du jour">'
          '<span class="ic big" aria-hidden="true"><span class="m">🎱</span><span class="s">🔢</span></span>'
          '<span class="tx">Dizaine du jour</span><span class="tag free">FREE</span></button>\n')

PANNEAU = '<section class="panel card" id="p-dzj" hidden aria-label="Dizaine du jour"><div id="dzj-app"></div></section>\n'

CSS = r'''<style>
#p-dzj .dz-w{padding:4px 0 6px}
#p-dzj h2{margin:0;text-align:center;font:900 22px 'Arial Black',Arial,sans-serif;color:#5ff0d6}
#p-dzj .dz-r{font:800 16px system-ui,sans-serif;margin-top:2px}
#p-dzj .dz-g .dz-c.dz-c1{grid-column:2}#p-dzj .dz-g .dz-c.dz-c2{grid-column:2}
#p-dzj .dz-st{text-align:center;font-size:13px;opacity:.85;margin:4px 0 16px}
#p-dzj .dz-top{margin:0 auto;max-width:230px;border-radius:22px;padding:16px 10px 14px;text-align:center;color:#fff;
 background:linear-gradient(160deg,#7b3cff,#3d168f);box-shadow:0 0 0 4px #5ff0d6,0 10px 30px rgba(123,60,255,.5)}
#p-dzj .dz-l{font:800 14px system-ui,sans-serif;letter-spacing:2px;text-transform:uppercase}
#p-dzj .dz-n{font:900 80px/1.05 'Arial Black',Arial,sans-serif;text-shadow:0 4px 0 rgba(0,0,0,.25)}
#p-dzj .dz-d{font-size:13px;margin-top:4px;background:rgba(0,0,0,.25);border-radius:10px;padding:5px 8px;display:inline-block}
#p-dzj .dz-ar{display:flex;justify-content:center;margin:6px 0 4px}
#p-dzj .dz-g{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:4px}
#p-dzj .dz-c{background:#fff;border-radius:14px;padding:9px 2px 7px;text-align:center;color:#1a0b3d;border:3px solid #5ff0d6}
#p-dzj .dz-b{width:48px;height:48px;margin:0 auto 5px;border-radius:50%;display:flex;align-items:center;justify-content:center;
 font:900 21px 'Arial Black',Arial,sans-serif;color:#fff;background:radial-gradient(circle at 35% 30%,#c6a6ff,#7b3cff 60%,#3d168f)}
#p-dzj .dz-a{font-size:11.5px;line-height:1.25;color:#55507a}#p-dzj .dz-a b{font-size:14px;color:#1a0b3d}
#p-dzj .dz-sig{text-align:center;margin-top:16px;font:800 13px system-ui,sans-serif;color:#fff}
#p-dzj .dz-sig b{display:block;color:#5ff0d6;font:900 14px 'Arial Black',Arial,sans-serif;margin-top:2px}
#p-dzj .dz-act{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
#p-dzj .dz-act>*{flex:1 1 45%;padding:13px;border-radius:12px;border:0;font:800 15px system-ui,sans-serif;text-align:center;text-decoration:none;cursor:pointer}
#p-dzj .dz-cp{background:#2b3a55;color:#fff}#p-dzj .dz-wa{background:#1f9d55;color:#fff}#p-dzj .dz-im{background:#5ff0d6;color:#1a1200;flex-basis:100%!important}
html body nav.menu.cartes button.dzj-m{--tg:linear-gradient(160deg,#9b6bff,#3d168f)!important}
</style>'''

SCRIPT = r'''<script>(function(){
var J=['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'];
function z(n){return (n<10?'0':'')+n}
function dz(b){return Math.min(Math.floor(b/10),8)}
function big(t){return t===0?'01':String(t*10)}
function plage(t){return 'de '+(t===0?'01':t*10)+' à '+(t===8?'90':(t*10+9))}
function calc(){var nj=jour(),hj=nj.getHours(),ij=nj.getFullYear()+'-'+z(nj.getMonth()+1)+'-'+z(nj.getDate());
  var R=(window.__R||[]).filter(function(e){return e.d<ij||(e.d===ij&&hj>=18)}).slice().sort(function(a,b){return a.d<b.d?1:-1});if(!R.length)return null;
  var A=R.slice().reverse(),last={},ch=null;function G(b){return dz(b)}
  function pick(i){var bt=null,bk=-1;for(var t=0;t<9;t++){var k=(t in last)?i-last[t]:i+1;if(k>bk){bk=k;bt=t}}return bt}
  A.forEach(function(e,i){e.n.forEach(function(b){last[G(b)]=i});if(ch===null||e.n.some(function(b){return G(b)===ch}))ch=pick(i)});
  var kk=(ch in last)?A.length-1-last[ch]:A.length,best={t:ch,k:kk,e:kk<R.length?R[kk]:null};
  var boules=[];for(var b=Math.max(1,best.t*10);b<=(best.t===8?90:best.t*10+9);b++){var g=-1;for(var i=0;i<R.length;i++){if(R[i].n.indexOf(b)>=0){g=i;break}}boules.push({b:b,g:g<0?R.length:g})}
  var der=best.e?best.e.n.filter(function(b){return dz(b)===best.t}):[],dd=best.e?new Date(best.e.d+'T12:00:00'):null;
  return {t:best.t,k:best.k,der:der,dd:dd,boules:boules,last:R[0]}}
function jour(){var d=new Date(Date.now()+3600000+new Date().getTimezoneOffset()*0);return new Date(new Date().toLocaleString('en-US',{timeZone:'Africa/Niamey'}))}
function texte(c,jl){var L=['🎱 *Dizaine du jour, Loto Niger* 🇳🇪','📅 '+jl,'','🔢 *Dizaine '+big(c.t)+'* ('+plage(c.t)+')'];
  L.push('⏳ Absente depuis *'+c.k+' tirage'+(c.k>1?'s':'')+'*'+(c.dd?(', dernière sortie : '+c.der.map(z).join(' ')+' le '+J[c.dd.getDay()]+' '+z(c.dd.getDate())+'/'+z(c.dd.getMonth()+1)):''));
  L.push('','🎱 *Les boules de la dizaine '+big(c.t)+' :*',c.boules.map(function(x){return z(x.b)}).join(' - '),'');
  c.boules.forEach(function(x){L.push('🔹 *'+z(x.b)+'* : absente depuis '+x.g+' tirage'+(x.g>1?'s':''))});
  L.push('','🍀 Bonne chance, à bientôt.','*Équipe Calcul Matrice Loto (CML)*');return L.join('\n')}
function image(c,jl){var W=840,H=1600,cv=document.createElement('canvas');cv.width=W;cv.height=H;var x=cv.getContext('2d');
  var g=x.createRadialGradient(W/2,0,40,W/2,0,H*.8);g.addColorStop(0,'#4b2a8a');g.addColorStop(1,'#1a0b3d');x.fillStyle=g;x.fillRect(0,0,W,H);
  function rr(X,Y,w,h,r){x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+w,Y,X+w,Y+h,r);x.arcTo(X+w,Y+h,X,Y+h,r);x.arcTo(X,Y+h,X,Y,r);x.arcTo(X,Y,X+w,Y,r);x.closePath()}
  x.textAlign='center';x.fillStyle='#5ff0d6';x.font='900 46px Arial Black, Arial';x.fillText('🎱 DIZAINE DU JOUR',W/2,90);
  x.fillStyle='#fff';x.globalAlpha=.85;x.font='26px system-ui, Arial';x.fillText('🇳🇪 Loto Niger · '+jl,W/2,135);x.globalAlpha=1;
  rr(160,175,520,380,44);x.fillStyle='#5ff0d6';x.fill();rr(170,185,500,360,38);var g2=x.createLinearGradient(170,185,670,545);g2.addColorStop(0,'#7b3cff');g2.addColorStop(1,'#3d168f');x.fillStyle=g2;x.fill();
  x.fillStyle='#fff';x.font='800 28px system-ui, Arial';x.fillText('D I Z A I N E',W/2,240);x.font='900 150px Arial Black, Arial';x.fillText(big(c.t),W/2,375);x.font='800 30px system-ui, Arial';x.fillText(plage(c.t),W/2,420);
  rr(205,440,430,85,20);x.fillStyle='rgba(0,0,0,.25)';x.fill();x.fillStyle='#fff';x.font='26px system-ui, Arial';
  x.fillText('absente depuis '+c.k+' tirage'+(c.k>1?'s':''),W/2,475);if(c.dd)x.fillText('dernière sortie : '+c.der.map(z).join(' ')+', '+J[c.dd.getDay()]+' '+z(c.dd.getDate())+'/'+z(c.dd.getMonth()+1),W/2,510);
  x.strokeStyle='#5ff0d6';x.lineWidth=16;x.lineCap='round';x.beginPath();x.moveTo(W/2,570);x.lineTo(W/2,640);x.stroke();
  x.fillStyle='#5ff0d6';x.beginPath();x.moveTo(W/2-44,630);x.lineTo(W/2+44,630);x.lineTo(W/2,690);x.closePath();x.fill();
  var nb=c.boules.length;c.boules.forEach(function(o,i){var row=Math.floor(i/4),inr=Math.min(4,nb-row*4),off=(4-inr)*97;var cx=36+off+(i%4)*194,cy=710+row*250,w=180,h=230;rr(cx,cy,w,h,28);x.fillStyle='#5ff0d6';x.fill();rr(cx+6,cy+6,w-12,h-12,24);x.fillStyle='#fff';x.fill();
    var bx=cx+w/2,by=cy+78,gb=x.createRadialGradient(bx-18,by-20,6,bx,by,52);gb.addColorStop(0,'#c6a6ff');gb.addColorStop(.6,'#7b3cff');gb.addColorStop(1,'#3d168f');
    x.beginPath();x.arc(bx,by,52,0,7);x.fillStyle=gb;x.fill();x.fillStyle='#fff';x.font='900 44px Arial Black, Arial';x.fillText(z(o.b),bx,by+16);
    x.fillStyle='#55507a';x.font='24px system-ui, Arial';x.fillText('absente',bx,cy+175);x.fillStyle='#1a0b3d';x.font='800 28px system-ui, Arial';x.fillText(o.g+' tirage'+(o.g>1?'s':''),bx,cy+210)});
  x.fillStyle='#fff';x.font='800 28px system-ui, Arial';x.fillText('🍀 Bonne chance, à bientôt.',W/2,1500);x.fillStyle='#5ff0d6';x.font='900 30px Arial Black, Arial';x.fillText('Équipe Calcul Matrice Loto (CML)',W/2,1545);
  return cv}
function rendre(){var box=document.getElementById('dzj-app');if(!box)return;var c=calc();
  if(!c){box.innerHTML='<p style="text-align:center;padding:30px 10px">Résultats Loto Niger en cours de chargement…</p>';return}
  var j=jour();if(j.getHours()>=18)j=new Date(j.getTime()+864e5);var jl=J[j.getDay()]+' '+j.getDate()+' '+['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'][j.getMonth()]+' '+j.getFullYear();jl=jl.charAt(0).toUpperCase()+jl.slice(1);
  var h='<div class="dz-w"><h2>🎱 DIZAINE DU JOUR</h2><div class="dz-st">🇳🇪 Loto Niger · '+jl+'</div>'+
   '<div class="dz-top"><div class="dz-l">Dizaine</div><div class="dz-n">'+big(c.t)+'</div><div class="dz-r">'+plage(c.t)+'</div><div class="dz-d">absente depuis <b>'+c.k+' tirage'+(c.k>1?'s':'')+'</b>'+
   (c.dd?'<br>dernière sortie : '+c.der.map(z).join(' ')+', '+J[c.dd.getDay()]+' '+z(c.dd.getDate())+'/'+z(c.dd.getMonth()+1):'')+'</div></div>'+
   '<div class="dz-ar"><svg width="60" height="70" viewBox="0 0 60 70" aria-hidden="true"><path d="M30 2v48" stroke="#5ff0d6" stroke-width="8" stroke-linecap="round"/><path d="M8 40l22 26 22-26z" fill="#5ff0d6"/></svg></div><div class="dz-g">';
  var nb=c.boules.length,rs=nb%4;c.boules.forEach(function(o,i){h+='<div class="dz-c'+(rs===2&&i===nb-2?' dz-c1':'')+(rs===1&&i===nb-1?' dz-c2':'')+'"><div class="dz-b">'+z(o.b)+'</div><div class="dz-a">absente<br><b>'+o.g+'</b> tirage'+(o.g>1?'s':'')+'</div></div>'});
  h+='</div><div class="dz-sig">🍀 Bonne chance, à bientôt.<b>Équipe Calcul Matrice Loto (CML)</b></div>'+
   '<div class="dz-act"><button type="button" class="dz-cp">📋 Copier</button><a class="dz-wa" target="_blank" rel="noopener">📲 Partager sur WhatsApp</a><button type="button" class="dz-im">🖼️ Enregistrer l’image</button></div></div>';
  box.innerHTML=h;var txt=texte(c,jl);
  box.querySelector('.dz-wa').href='https://api.whatsapp.com/send?text='+encodeURIComponent(txt);
  box.querySelector('.dz-cp').onclick=function(){var b=this,ok=function(){b.textContent='✅ Copié';setTimeout(function(){b.textContent='📋 Copier'},1500)};
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(txt).then(ok,function(){prompt('Copie ce texte :',txt)});else prompt('Copie ce texte :',txt)};
  box.querySelector('.dz-im').onclick=function(){var cv=image(c,jl),nom='Dizaine_du_jour_'+(c.last&&c.last.d||'')+'.png';
    cv.toBlob(function(bl){try{var f=new File([bl],nom,{type:'image/png'});if(navigator.canShare&&navigator.canShare({files:[f]})){navigator.share({files:[f],text:'Dizaine du jour, Loto Niger'}).catch(function(){});return}}catch(e){}
      var a=document.createElement('a');a.href=cv.toDataURL('image/png');a.download=nom;document.body.appendChild(a);a.click();a.remove()},'image/png')}}
window.__dzjRendre=rendre;
function go(){rendre();var b=document.querySelector('button[aria-controls=p-dzj]');if(b)b.addEventListener('click',function(){setTimeout(rendre,50)});
  var n=0,iv=setInterval(function(){n++;var L=(window.__R||[]).length;if(L!==go.L){go.L=L;rendre()}if(n>40)clearInterval(iv)},1500)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();</script>'''


def appliquer(s):
    b = '<button type="button" aria-expanded="false" aria-controls="p-tdj"'
    assert s.count(b) == 1, 'terminaison : bouton Boules rejetées introuvable'
    k = s.find(b)
    k = s.find('</button>', k) + len('</button>\n')
    s = s[:k] + BOUTON + s[k:]
    c = '<section class="panel card" id="p-tdj"'
    assert s.count(c) == 1
    s = s.replace(c, PANNEAU + c)
    for old, new in (("'p-tdj':'niger',", "'p-tdj':'niger','p-dzj':'niger',"),
                     ("'p-tdj':['🎯','🔚'],", "'p-tdj':['🎯','🔚'],'p-dzj':['🎱','🔢'],"),
                     ("'p-tdj':'Terminaison du jour',", "'p-tdj':'Terminaison du jour','p-dzj':'Dizaine du jour',")):
        assert s.count(old) == 1, 'dizaine : ' + old
        s = s.replace(old, new)
    h = s.find('</head>')
    s = s[:h] + CSS + s[h:]
    e = s.rfind('</body>')
    return s[:e] + SCRIPT + s[e:]
