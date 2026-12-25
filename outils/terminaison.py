# Menu « Terminaison du jour » (Loto Niger) : la terminaison absente depuis le plus de tirages,
# puis ses 9 boules avec leur nombre de tirages d'absence. Copier / Partager WhatsApp / Enregistrer l'image.

BOUTON = ('  <button type="button" aria-expanded="false" aria-controls="p-tdj" class="tdj-m" aria-label="Terminaison du jour">'
          '<span class="ic big" aria-hidden="true"><span class="m">🎯</span><span class="s">🔚</span></span>'
          '<span class="tx">Terminaison du jour</span><span class="tag free">FREE</span></button>\n')

PANNEAU = '<section class="panel card" id="p-tdj" hidden aria-label="Terminaison du jour"><div id="tdj-app"></div></section>\n'

CSS = r'''<style>
#p-tdj .td-w{padding:4px 0 6px}
#p-tdj h2{margin:0;text-align:center;font:900 22px 'Arial Black',Arial,sans-serif;color:#f4c542}
#p-tdj .td-st{text-align:center;font-size:13px;opacity:.85;margin:4px 0 16px}
#p-tdj .td-top{margin:0 auto;max-width:230px;border-radius:22px;padding:16px 10px 14px;text-align:center;color:#fff;
 background:linear-gradient(160deg,#e05206,#b33a00);box-shadow:0 0 0 4px #f4c542,0 10px 30px rgba(224,82,6,.45)}
#p-tdj .td-l{font:800 14px system-ui,sans-serif;letter-spacing:2px;text-transform:uppercase}
#p-tdj .td-n{font:900 92px/1 'Arial Black',Arial,sans-serif;text-shadow:0 4px 0 rgba(0,0,0,.25)}
#p-tdj .td-d{font-size:13px;margin-top:4px;background:rgba(0,0,0,.25);border-radius:10px;padding:5px 8px;display:inline-block}
#p-tdj .td-ar{display:flex;justify-content:center;margin:6px 0 4px}
#p-tdj .td-g{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:4px}
#p-tdj .td-c{background:#fff;border-radius:14px;padding:10px 4px 8px;text-align:center;color:#13233f;border:3px solid #0db02b}
#p-tdj .td-b{width:56px;height:56px;margin:0 auto 6px;border-radius:50%;display:flex;align-items:center;justify-content:center;
 font:900 25px 'Arial Black',Arial,sans-serif;color:#fff;background:radial-gradient(circle at 35% 30%,#ffb066,#e05206 60%,#a33a00)}
#p-tdj .td-a{font-size:11.5px;line-height:1.25;color:#44516b}#p-tdj .td-a b{font-size:14px;color:#13233f}
#p-tdj .td-sig{text-align:center;margin-top:16px;font:800 13px system-ui,sans-serif;color:#fff}
#p-tdj .td-sig b{display:block;color:#f4c542;font:900 14px 'Arial Black',Arial,sans-serif;margin-top:2px}
#p-tdj .td-act{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
#p-tdj .td-act>*{flex:1 1 45%;padding:13px;border-radius:12px;border:0;font:800 15px system-ui,sans-serif;text-align:center;text-decoration:none;cursor:pointer}
#p-tdj .td-cp{background:#2b3a55;color:#fff}#p-tdj .td-wa{background:#1f9d55;color:#fff}#p-tdj .td-im{background:#f4c542;color:#1a1200;flex-basis:100%!important}
html body nav.menu.cartes button.tdj-m{--tg:linear-gradient(160deg,#ff9a3c,#a33a00)!important}
</style>'''

SCRIPT = r'''<script>(function(){
var J=['dimanche','lundi','mardi','mercredi','jeudi','vendredi','samedi'];
function z(n){return (n<10?'0':'')+n}
function calc(){var nj=jour(),hj=nj.getHours(),ij=nj.getFullYear()+'-'+z(nj.getMonth()+1)+'-'+z(nj.getDate());
  var R=(window.__R||[]).filter(function(e){return e.d<ij||(e.d===ij&&hj>=18)}).slice().sort(function(a,b){return a.d<b.d?1:-1});if(!R.length)return null;
  var A=R.slice().reverse(),last={},ch=null;function G(b){return b%10}
  function pick(i){var bt=null,bk=-1;for(var t=0;t<10;t++){var k=(t in last)?i-last[t]:i+1;if(k>bk){bk=k;bt=t}}return bt}
  A.forEach(function(e,i){e.n.forEach(function(b){last[G(b)]=i});if(ch===null||e.n.some(function(b){return G(b)===ch}))ch=pick(i)});
  var kk=(ch in last)?A.length-1-last[ch]:A.length,best={t:ch,k:kk,e:kk<R.length?R[kk]:null};
  var boules=[];for(var b=(best.t||10);b<=90;b+=10){var g=-1;for(var i=0;i<R.length;i++){if(R[i].n.indexOf(b)>=0){g=i;break}}boules.push({b:b,g:g<0?R.length:g})}
  var der=best.e?best.e.n.filter(function(b){return b%10===best.t}):[],dd=best.e?new Date(best.e.d+'T12:00:00'):null;
  return {t:best.t,k:best.k,der:der,dd:dd,boules:boules,last:R[0]}}
function jour(){var d=new Date(Date.now()+3600000+new Date().getTimezoneOffset()*0);return new Date(new Date().toLocaleString('en-US',{timeZone:'Africa/Niamey'}))}
function texte(c,jl){var L=['🎯 *Terminaison du jour, Loto Niger* 🇳🇪','📅 '+jl,'','🔚 *Terminaison '+c.t+'*'];
  L.push('⏳ Absente depuis *'+c.k+' tirage'+(c.k>1?'s':'')+'*'+(c.dd?(', dernière sortie : '+c.der.map(z).join(' ')+' le '+J[c.dd.getDay()]+' '+z(c.dd.getDate())+'/'+z(c.dd.getMonth()+1)):''));
  L.push('','🎱 *Les boules de la terminaison '+c.t+' :*',c.boules.map(function(x){return z(x.b)}).join(' - '),'');
  c.boules.forEach(function(x){L.push('🔹 *'+z(x.b)+'* : absente depuis '+x.g+' tirage'+(x.g>1?'s':''))});
  L.push('','🍀 Bonne chance, à bientôt.','*Équipe Calcul Matrice Loto (CML)*');return L.join('\n')}
function image(c,jl){var W=840,H=1620,cv=document.createElement('canvas');cv.width=W;cv.height=H;var x=cv.getContext('2d');
  var g=x.createRadialGradient(W/2,0,40,W/2,0,H*.8);g.addColorStop(0,'#1d3d73');g.addColorStop(1,'#0b1630');x.fillStyle=g;x.fillRect(0,0,W,H);
  function rr(X,Y,w,h,r){x.beginPath();x.moveTo(X+r,Y);x.arcTo(X+w,Y,X+w,Y+h,r);x.arcTo(X+w,Y+h,X,Y+h,r);x.arcTo(X,Y+h,X,Y,r);x.arcTo(X,Y,X+w,Y,r);x.closePath()}
  x.textAlign='center';x.fillStyle='#f4c542';x.font='900 46px Arial Black, Arial';x.fillText('🎯 TERMINAISON DU JOUR',W/2,90);
  x.fillStyle='#fff';x.globalAlpha=.85;x.font='26px system-ui, Arial';x.fillText('🇳🇪 Loto Niger · '+jl,W/2,135);x.globalAlpha=1;
  rr(160,175,520,380,44);x.fillStyle='#f4c542';x.fill();rr(170,185,500,360,38);var g2=x.createLinearGradient(170,185,670,545);g2.addColorStop(0,'#e05206');g2.addColorStop(1,'#b33a00');x.fillStyle=g2;x.fill();
  x.fillStyle='#fff';x.font='800 28px system-ui, Arial';x.fillText('T E R M I N A I S O N',W/2,240);x.font='900 190px Arial Black, Arial';x.fillText(String(c.t),W/2,410);
  rr(205,440,430,85,20);x.fillStyle='rgba(0,0,0,.25)';x.fill();x.fillStyle='#fff';x.font='26px system-ui, Arial';
  x.fillText('absente depuis '+c.k+' tirage'+(c.k>1?'s':''),W/2,475);if(c.dd)x.fillText('dernière sortie : '+c.der.map(z).join(' ')+', '+J[c.dd.getDay()]+' '+z(c.dd.getDate())+'/'+z(c.dd.getMonth()+1),W/2,510);
  x.strokeStyle='#f4c542';x.lineWidth=16;x.lineCap='round';x.beginPath();x.moveTo(W/2,570);x.lineTo(W/2,640);x.stroke();
  x.fillStyle='#f4c542';x.beginPath();x.moveTo(W/2-44,630);x.lineTo(W/2+44,630);x.lineTo(W/2,690);x.closePath();x.fill();
  c.boules.forEach(function(o,i){var cx=40+(i%3)*262,cy=710+Math.floor(i/3)*260,w=240,h=236;rr(cx,cy,w,h,28);x.fillStyle='#0db02b';x.fill();rr(cx+6,cy+6,w-12,h-12,24);x.fillStyle='#fff';x.fill();
    var bx=cx+w/2,by=cy+82,gb=x.createRadialGradient(bx-20,by-22,6,bx,by,58);gb.addColorStop(0,'#ffb066');gb.addColorStop(.6,'#e05206');gb.addColorStop(1,'#a33a00');
    x.beginPath();x.arc(bx,by,58,0,7);x.fillStyle=gb;x.fill();x.fillStyle='#fff';x.font='900 50px Arial Black, Arial';x.fillText(z(o.b),bx,by+18);
    x.fillStyle='#44516b';x.font='24px system-ui, Arial';x.fillText('absente',bx,cy+175);x.fillStyle='#13233f';x.font='800 28px system-ui, Arial';x.fillText(o.g+' tirage'+(o.g>1?'s':''),bx,cy+210)});
  x.fillStyle='#fff';x.font='800 28px system-ui, Arial';x.fillText('🍀 Bonne chance, à bientôt.',W/2,1520);x.fillStyle='#f4c542';x.font='900 30px Arial Black, Arial';x.fillText('Équipe Calcul Matrice Loto (CML)',W/2,1565);
  return cv}
function rendre(){var box=document.getElementById('tdj-app');if(!box)return;var c=calc();
  if(!c){box.innerHTML='<p style="text-align:center;padding:30px 10px">Résultats Loto Niger en cours de chargement…</p>';return}
  var j=jour();if(j.getHours()>=18)j=new Date(j.getTime()+864e5);var jl=J[j.getDay()]+' '+j.getDate()+' '+['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'][j.getMonth()]+' '+j.getFullYear();jl=jl.charAt(0).toUpperCase()+jl.slice(1);
  var h='<div class="td-w"><h2>🎯 TERMINAISON DU JOUR</h2><div class="td-st">🇳🇪 Loto Niger · '+jl+'</div>'+
   '<div class="td-top"><div class="td-l">Terminaison</div><div class="td-n">'+c.t+'</div><div class="td-d">absente depuis <b>'+c.k+' tirage'+(c.k>1?'s':'')+'</b>'+
   (c.dd?'<br>dernière sortie : '+c.der.map(z).join(' ')+', '+J[c.dd.getDay()]+' '+z(c.dd.getDate())+'/'+z(c.dd.getMonth()+1):'')+'</div></div>'+
   '<div class="td-ar"><svg width="60" height="70" viewBox="0 0 60 70" aria-hidden="true"><path d="M30 2v48" stroke="#f4c542" stroke-width="8" stroke-linecap="round"/><path d="M8 40l22 26 22-26z" fill="#f4c542"/></svg></div><div class="td-g">';
  c.boules.forEach(function(o){h+='<div class="td-c"><div class="td-b">'+z(o.b)+'</div><div class="td-a">absente<br><b>'+o.g+'</b> tirage'+(o.g>1?'s':'')+'</div></div>'});
  h+='</div><div class="td-sig">🍀 Bonne chance, à bientôt.<b>Équipe Calcul Matrice Loto (CML)</b></div>'+
   '<div class="td-act"><button type="button" class="td-cp">📋 Copier</button><a class="td-wa" target="_blank" rel="noopener">📲 Partager sur WhatsApp</a><button type="button" class="td-im">🖼️ Enregistrer l’image</button></div></div>';
  box.innerHTML=h;var txt=texte(c,jl);
  box.querySelector('.td-wa').href='https://api.whatsapp.com/send?text='+encodeURIComponent(txt);
  box.querySelector('.td-cp').onclick=function(){var b=this,ok=function(){b.textContent='✅ Copié';setTimeout(function(){b.textContent='📋 Copier'},1500)};
    if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(txt).then(ok,function(){prompt('Copie ce texte :',txt)});else prompt('Copie ce texte :',txt)};
  box.querySelector('.td-im').onclick=function(){var cv=image(c,jl),nom='Terminaison_du_jour_'+(c.last&&c.last.d||'')+'.png';
    cv.toBlob(function(bl){try{var f=new File([bl],nom,{type:'image/png'});if(navigator.canShare&&navigator.canShare({files:[f]})){navigator.share({files:[f],text:'Terminaison du jour, Loto Niger'}).catch(function(){});return}}catch(e){}
      var a=document.createElement('a');a.href=cv.toDataURL('image/png');a.download=nom;document.body.appendChild(a);a.click();a.remove()},'image/png')}}
window.__tdjRendre=rendre;
function go(){rendre();var b=document.querySelector('button[aria-controls=p-tdj]');if(b)b.addEventListener('click',function(){setTimeout(rendre,50)});
  var n=0,iv=setInterval(function(){n++;var L=(window.__R||[]).length;if(L!==go.L){go.L=L;rendre()}if(n>40)clearInterval(iv)},1500)}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',go);else go()})();</script>'''


def appliquer(s):
    a = 'var R=['
    i = s.find(a)
    assert i > 0, 'terminaison : tableau R introuvable'
    j = s.find('];', i)
    s = s[:j + 2] + 'window.__R=R;' + s[j + 2:]
    b = '<button type="button" aria-expanded="false" aria-controls="p-rej"'
    assert s.count(b) == 1, 'terminaison : bouton Boules rejetées introuvable'
    k = s.find(b)
    k = s.find('</button>', k) + len('</button>\n')
    s = s[:k] + BOUTON + s[k:]
    c = '<section class="panel card" id="p-rej"'
    assert s.count(c) == 1
    s = s.replace(c, PANNEAU + c)
    for old, new in (("'p-term':'niger',", "'p-term':'niger','p-tdj':'niger',"),
                     ("'p-rej':['🎱','🚫'],", "'p-rej':['🎱','🚫'],'p-tdj':['🎯','🔚'],"),
                     ("'p-term':'Le coup sûr des terminaisons Loto',", "'p-term':'Le coup sûr des terminaisons Loto','p-tdj':'Terminaison du jour',")):
        assert s.count(old) == 1, 'terminaison : ' + old
        s = s.replace(old, new)
    h = s.find('</head>')
    s = s[:h] + CSS + s[h:]
    e = s.rfind('</body>')
    return s[:e] + SCRIPT + s[e:]
