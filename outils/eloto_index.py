# Menu E-Lottery : « Calcul des index E-Lotto »
# Index du ticket (ex. LT-HPumY) : on écarte « LT- », a=1 … z=26 (chiffre = sa valeur),
# Nap2 = les index en 2 chiffres, Nap1 = somme de tous les chiffres (ramenée entre 01 et 90),
# division du nombre complet par le Nap1, puis découpage du résultat en paires (01 à 90) : 5 boules.

HTML = r'''
  <button type="button" class="elo-b" id="eli-b" aria-expanded="false" aria-controls="eli" style="background:linear-gradient(135deg,#1d4fd8,#0d2f8a)"><span class="i" aria-hidden="true">🧮</span><span><b>Calcul des index E-Lotto</b><small>Index du ticket en Nap1 et Nap2</small></span></button>
  <div class="rec" id="eli" hidden>
    <p class="rec-h">Calcul des index E-Lotto</p>
    <p class="eli-t">Écris l’index du ticket E-Lotto (en haut à droite, en bleu, par exemple <b>LT-HPumY</b>) ou le <b>numéro sous le code-barres d’un ticket LONANI</b> (par exemple 723613400685), ou prends le ticket en photo.</p>
    <input type="text" id="eli-code" autocomplete="off" autocapitalize="characters" spellcheck="false" placeholder="Ex : LT-HPumY" maxlength="24">
    <label class="eli-ph" for="eli-photo">📷 Photo du ticket</label>
    <input type="file" id="eli-photo" accept="image/*" hidden>
    <p class="eli-st" id="eli-st" aria-live="polite"></p>
    <button type="button" class="eli-go" id="eli-conv">Convertir l’index</button>
    <div id="eli-r1"></div>
    <button type="button" class="eli-go" id="eli-calc" hidden>Calculer</button>
    <div id="eli-r2"></div>
  </div>
'''

CSS = r'''<style>
#eli .eli-t{margin:2px 0 10px;font-size:14px;line-height:1.45;opacity:.92}
#eli input[type=text]{width:100%;box-sizing:border-box;padding:14px;border-radius:12px;border:2px solid #f4c542;background:#0d1b3d;color:#fff;font:800 22px system-ui,sans-serif;letter-spacing:2px;text-align:center}
#eli .eli-ph{display:block;margin:10px 0 0;padding:12px;border-radius:12px;background:#24365f;color:#fff;text-align:center;font:700 16px system-ui,sans-serif;cursor:pointer}
#eli .eli-st{min-height:18px;margin:8px 0;font-size:14px;color:#ffd27a}
#eli .eli-go{display:block;width:100%;margin:8px 0;padding:14px;border:0;border-radius:12px;background:#f4c542;color:#0d2f8a;font:900 18px system-ui,sans-serif}
#eli .eli-ch{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:10px 0}
#eli .eli-c{display:flex;flex-direction:column;align-items:center;min-width:50px;padding:6px 4px;border-radius:12px;background:#0d2f8a;border:2px solid #4c7dff}
#eli .eli-c b{font:900 20px system-ui,sans-serif;color:#fff}#eli .eli-c i{font:900 18px system-ui,sans-serif;font-style:normal;color:#ffd27a}
#eli .eli-bx{margin:10px 0;padding:12px;border-radius:14px;background:#0d1b3d;border:2px solid #f4c542;text-align:center}
#eli .eli-bx h4{margin:0 0 6px;font:900 18px system-ui,sans-serif;color:#f4c542}
#eli .eli-bx p{margin:4px 0;font-size:14px;line-height:1.45;overflow-wrap:anywhere}
#eli .eli-bl{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:6px 0}
#eli .eli-bl span{display:inline-flex;align-items:center;justify-content:center;width:46px;height:46px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff,#ffe08a 45%,#d39b17);color:#3a2400;font:900 19px system-ui,sans-serif;box-shadow:0 3px 8px rgba(0,0,0,.4)}
#eli .eli-bl.n1 span{width:62px;height:62px;font-size:26px;background:radial-gradient(circle at 35% 30%,#ff8a8a,#d42a1e 55%,#7a0e08);color:#fff}
#eli .eli-act{display:flex;gap:8px;margin-top:8px}#eli .eli-act>*{flex:1;padding:12px;border-radius:12px;border:0;font:800 15px system-ui,sans-serif;text-align:center;text-decoration:none}
#eli .eli-cp{background:#2b3a55;color:#fff}#eli .eli-wa{background:#1f9d55;color:#fff}
</style>'''

JS = r'''<script>(function(){
  var $=function(i){return document.getElementById(i)};if(!$('eli'))return;
  var b=$('eli-b'),box=$('eli'),code=$('eli-code'),st=$('eli-st'),r1=$('eli-r1'),r2=$('eli-r2'),calc=$('eli-calc'),IDX=null,LON=false;
  b.addEventListener('click',function(){var o=box.hidden;box.hidden=!o;b.setAttribute('aria-expanded',o?'true':'false');if(o)setTimeout(function(){code.focus()},50)});
  function pad(n){return (n<10?'0':'')+n}
  function nettoyer(v){v=String(v||'').replace(/\s+/g,'');v=v.replace(/^L[\s\-–—_.:]*T(?=[\s\-–—_.:])/i,'').replace(/^[\-–—_.:]+/,'');return v.replace(/[^A-Za-z0-9]/g,'')}
  function convertir(){var v=nettoyer(code.value);r2.innerHTML='';calc.hidden=true;IDX=null;
    if(v.length<2){r1.innerHTML='';st.textContent='Écris l’index du ticket (par exemple LT-HPumY).';return}
    LON=/^\d{8,}$/.test(v);
    if(LON){IDX=[];for(var q=0;q<v.length;q+=2){var pq=v.substr(q,2);IDX.push({c:pq,v:+pq,w:pq.length})}}
    else IDX=v.split('').map(function(c){var k=c.toLowerCase();return {c:c,v:/[a-z]/.test(k)?k.charCodeAt(0)-96:+k}});
    st.textContent='';
    r1.innerHTML=LON?'<div class="eli-bx"><h4>🎟️ Ticket LONANI : '+v+'</h4><div class="eli-ch">'+IDX.map(function(x){return '<span class="eli-c"><b>'+x.c+'</b><i>'+x.c+'</i></span>'}).join('')+'</div>'+
      '<p>Numéro du ticket (sous le code-barres) découpé en paires</p></div>':
      '<div class="eli-bx"><h4>🔤 Index convertis</h4><div class="eli-ch">'+IDX.map(function(x){return '<span class="eli-c"><b>'+x.c+'</b><i>'+pad(x.v)+'</i></span>'}).join('')+'</div>'+
      '<p>a=1, b=2, c=3 … z=26 · « LT- » est écarté</p></div>';
    calc.hidden=false}
  function calculer(){if(!IDX)return;var paires=IDX.map(function(x){return LON?x.c:pad(x.v)}),chif=paires.join(''),som=0;if(LON)paires=paires.filter(function(p){return p.length===2&&+p>=1&&+p<=90});
    for(var i=0;i<chif.length;i++)som+=+chif[i];
    var n1=som;while(n1>90)n1-=90;if(n1<1)n1=90;
    // division exacte (nombre complet ÷ Nap1), avec assez de décimales
    var N=BigInt(chif.replace(/^0+/,'')||'0'),D=BigInt(n1),ent=N/D,rest=N%D,dec='';
    for(var k=0;k<40;k++){rest*=10n;dec+=String(rest/D);rest%=D}
    var tout=String(ent)+dec,B=[];
    for(var j=0;j+1<tout.length&&B.length<5;j+=2){var p=+tout.substr(j,2);if(p>=1&&p<=90&&B.indexOf(p)<0)B.push(p)}
    var entTxt=String(ent).replace(/\B(?=(\d{3})+(?!\d))/g,' ');
    var codeTxt=IDX.map(function(x){return x.c}).join('');
    r2.innerHTML='<div class="eli-bx"><h4>🎯 Nap2</h4><div class="eli-bl">'+paires.map(function(p){return '<span>'+p+'</span>'}).join('')+'</div></div>'+
      '<div class="eli-bx"><h4>🏆 Nap1</h4><div class="eli-bl n1"><span>'+pad(n1)+'</span></div><p>'+chif.split('').join('+')+' = '+som+(som>90?' (−90 → '+n1+')':'')+'</p></div>'+
      '<div class="eli-bx"><h4>➗ Division</h4><p>'+(chif.replace(/^0+/,'')||'0')+' ÷ '+n1+' = '+entTxt+','+dec.slice(0,4)+'…</p></div>'+
      '<div class="eli-bx"><h4>🎱 Les 5 boules</h4><div class="eli-bl">'+B.map(function(p){return '<span>'+pad(p)+'</span>'}).join('')+'</div><p>Résultat de la division découpé en paires (01 à 90)</p>'+
      '<div class="eli-act"><button type="button" class="eli-cp" id="eli-cp">📋 Copier</button><a class="eli-wa" id="eli-wa" target="_blank" rel="noopener">Partager sur WhatsApp</a></div></div>';
    var txt=(LON?'🎟️ *Ticket LONANI :* ':'🎟️ *Index E-Lotto :* ')+codeTxt+'\n\n🎯 *Nap2 :* '+paires.join(' - ')+'\n🏆 *Nap1 :* '+chif.split('').join('+')+' = '+som+(som>90?' (−90 = '+pad(n1)+')':'')+'\n🎱 *5 boules :* '+B.map(pad).join(' - ')+'\n\n🍀 Bonne chance, à bientôt.\n*Équipe Calcul Matrice Loto (CML)*';
    $('eli-wa').href='https://api.whatsapp.com/send?text='+encodeURIComponent(txt);
    $('eli-cp').onclick=function(){var t=this;var ok=function(){t.textContent='✅ Copié';setTimeout(function(){t.textContent='📋 Copier'},1500)};
      if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(txt).then(ok,function(){prompt('Copie ce texte :',txt)});else prompt('Copie ce texte :',txt)};
    r2.scrollIntoView({behavior:'smooth',block:'start'})}
  $('eli-conv').addEventListener('click',convertir);calc.addEventListener('click',calculer);
  code.addEventListener('keydown',function(e){if(e.key==='Enter'){e.preventDefault();convertir()}});
  code.addEventListener('input',function(){r1.innerHTML='';r2.innerHTML='';calc.hidden=true;IDX=null});
  // ---- lecture de la photo (gratuite, dans le téléphone) ----
  var W=window.__CMLLECT||(window.__CMLLECT={});
  function charger(src,test){return new Promise(function(ok,ko){if(test())return ok();var s=document.createElement('script');s.src=src;s.onload=function(){test()?ok():ko()};s.onerror=ko;document.head.appendChild(s)})}
  function lecteur(){if(W.wkL)return W.wkL;W.wkL=charger('https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js',function(){return !!window.Tesseract}).then(function(){
      return window.Tesseract.createWorker('eng',1,{langPath:'https://cdn.jsdelivr.net/npm/@tesseract.js-data/eng@1.0.0/4.0.0_best_int'})}).then(function(w){
      return w.setParameters({tessedit_char_whitelist:'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-'}).then(function(){return w})});W.wkL.catch(function(){W.wkL=null});return W.wkL}
  b.addEventListener('click',function(){if(!box.hidden)try{lecteur()}catch(e){}});
  function image(f){return new Promise(function(ok,ko){var u=URL.createObjectURL(f),im=new Image();im.onload=function(){ok(im)};im.onerror=ko;im.src=u})}
  function toile(im,max,inv){var k=Math.min(1,max/Math.max(im.naturalWidth,im.naturalHeight)),w=Math.round(im.naturalWidth*k),h=Math.round(im.naturalHeight*k),c=document.createElement('canvas');c.width=w;c.height=h;
    var x=c.getContext('2d');x.drawImage(im,0,0,w,h);var d=x.getImageData(0,0,w,h),p=d.data;
    for(var i=0;i<p.length;i+=4){var v=.3*p[i]+.59*p[i+1]+.11*p[i+2];if(inv)v=255-v;v=v>140?255:0;p[i]=p[i+1]=p[i+2]=v}x.putImageData(d,0,0);return c}
  function trouver(t){t=String(t||'');var m=t.match(/L\s*T\s*[-–—_ ]\s*([A-Za-z0-9]{3,10})/)||t.match(/\bLT([A-Za-z0-9]{4,10})\b/);if(m)return m[1];var n=t.replace(/[ \t]/g,'').match(/\b(\d{10,14})\b/);return n?'#'+n[1]:null}
  $('eli-photo').addEventListener('change',function(){var f=this.files&&this.files[0];this.value='';if(!f)return;
    st.textContent='Lecture de la photo… (quelques secondes)';r1.innerHTML='';r2.innerHTML='';calc.hidden=true;var IM;
    image(f).then(function(im){IM=im;return lecteur()}).then(function(w){
      var essais=[[1600,true],[1600,false],[1000,true]],i=0;
      function suivant(){if(i>=essais.length)return null;var e=essais[i++];return w.recognize(toile(IM,e[0],e[1])).then(function(o){var v=trouver(o&&o.data&&o.data.text);return v||suivant()})}
      return suivant()}).then(function(v){
      if(v&&v.charAt(0)==='#'){v=v.slice(1);code.value=v;convertir();st.textContent='✅ Numéro du ticket LONANI lu : '+v+'. Vérifie-le, corrige si besoin.'}else if(v){code.value='LT-'+v;st.textContent='✅ Index lu : LT-'+v+'. Vérifie bien les lettres (majuscules et minuscules), corrige si besoin, puis appuie sur Convertir.';convertir();st.textContent='✅ Index lu : LT-'+v+'. Vérifie bien les lettres, corrige si besoin.'}
      else st.textContent='Index non trouvé sur la photo. Rapproche-toi de l’index bleu (en haut à droite) ou écris-le à la main.'})
    .catch(function(){st.textContent='Lecture impossible sur cet appareil. Écris l’index à la main.'})});
})();</script>'''


def appliquer(s):
    a = '<h2 id="elo-t" class="sr">E-Lottery</h2>'
    assert s.count(a) == 1, 'eloto_index : titre E-Lottery introuvable'
    s = s.replace(a, a + HTML)
    i = s.find('</head>')
    s = s[:i] + CSS + s[i:]
    j = s.rfind('</body>')
    s = s[:j] + JS + s[j:]
    return s
