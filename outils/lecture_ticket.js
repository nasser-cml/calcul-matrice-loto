function lireClaude(f){
      /* Version hébergée : lecture gratuite dans le téléphone (code-barres ZXing, puis texte Tesseract), outils préchargés */
      var W=window.__CMLLECT||(window.__CMLLECT={});
      function charger(src,test){return new Promise(function(ok,ko){if(test())return ok();var s=document.createElement('script');s.src=src;s.onload=function(){test()?ok():ko()};s.onerror=ko;document.head.appendChild(s)})}
      W.zx=W.zx||function(){return charger('https://cdn.jsdelivr.net/npm/@zxing/library@0.21.3/umd/index.min.js',function(){return !!window.ZXing})};
      W.ts=W.ts||function(){if(W.wk)return W.wk;W.wk=charger('https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js',function(){return !!window.Tesseract}).then(function(){
          return window.Tesseract.createWorker('eng',1,{langPath:'https://cdn.jsdelivr.net/npm/@tesseract.js-data/eng@1.0.0/4.0.0_best_int'})}).then(function(w){
          return w.setParameters({tessedit_char_whitelist:'0123456789N°o '}).then(function(){return w})});W.wk.catch(function(){W.wk=null});return W.wk};
      function image(f){return new Promise(function(ok,ko){var u=URL.createObjectURL(f),im=new Image();im.onload=function(){ok(im)};im.onerror=ko;im.src=u})}
      function toile(im,max,rot,gris){var k=Math.min(1,max/Math.max(im.naturalWidth,im.naturalHeight)),w=Math.round(im.naturalWidth*k),h=Math.round(im.naturalHeight*k),c=document.createElement('canvas');
        if(rot){c.width=h;c.height=w}else{c.width=w;c.height=h}var x=c.getContext('2d');if(rot){x.translate(h,0);x.rotate(Math.PI/2)}x.drawImage(im,0,0,w,h);
        if(gris){var d=x.getImageData(0,0,c.width,c.height),p=d.data;for(var i=0;i<p.length;i+=4){var v=.3*p[i]+.59*p[i+1]+.11*p[i+2];v=v>150?255:v<90?0:v;p[i]=p[i+1]=p[i+2]=v}x.putImageData(d,0,0)}return c}
      function douze(t){var L=String(t||'').match(/\d[\d \-]{10,20}\d/g)||[],best=null;
        L.forEach(function(x){var d=x.replace(/\D/g,'');if(d.length===12&&!best)best=d;else if(d.length>12&&!best){var m=d.match(/0\d{11}/);if(m)best=m[0]}});return best}
      var IM;
      return image(f).then(function(im){IM=im;msg($('ix-st'),'Lecture du code-barres…');W.ts();
        return W.zx().then(function(){
          var Z=window.ZXing,h=new Map();h.set(Z.DecodeHintType.TRY_HARDER,true);
          h.set(Z.DecodeHintType.POSSIBLE_FORMATS,[Z.BarcodeFormat.ITF,Z.BarcodeFormat.CODE_128,Z.BarcodeFormat.CODE_39,Z.BarcodeFormat.EAN_13,Z.BarcodeFormat.UPC_A,Z.BarcodeFormat.CODABAR,Z.BarcodeFormat.CODE_93]);
          var r=new Z.MultiFormatReader();r.setHints(h);
          var essais=[[1400,0],[900,0],[1400,1]];
          for(var i=0;i<essais.length;i++){try{var c=toile(im,essais[i][0],essais[i][1]),bm=new Z.BinaryBitmap(new Z.HybridBinarizer(new Z.HTMLCanvasElementLuminanceSource(c)));
            var v=String(r.decode(bm).getText()||'').replace(/\D/g,'');if(v.length>=10)return {index:v.slice(-12)}}catch(e){}}
          return null}).catch(function(){return null})})
      .then(function(r){if(r||!IM)return r;msg($('ix-st'),'Lecture du numéro sous le code-barres…');
        return W.ts().then(function(w){return w.recognize(toile(IM,1500,0,true))}).then(function(o){var t=(o&&o.data&&o.data.text)||'',v=douze(t),tir=(t.match(/N\s*[°ºo]?\s*(\d{4})\b/)||[])[1];
            return v?{index:v,tirage:tir||''}:null}).catch(function(){return null})})
      .catch(function(){return null});
    }
    /* préchargement dès l'ouverture du menu Index (lecture plus rapide ensuite) */
    (function(){var b=document.querySelector('button[aria-controls=p-idx]');function pre(){setTimeout(function(){try{lireClaude.__pre=1;var W=window.__CMLLECT||(window.__CMLLECT={});
      var s=document.createElement('script');s.src='https://cdn.jsdelivr.net/npm/@zxing/library@0.21.3/umd/index.min.js';if(!window.ZXing)document.head.appendChild(s);
      var t=document.createElement('script');t.src='https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js';t.onload=function(){if(!W.wk)W.wk=window.Tesseract.createWorker('eng',1,{langPath:'https://cdn.jsdelivr.net/npm/@tesseract.js-data/eng@1.0.0/4.0.0_best_int'}).then(function(w){return w.setParameters({tessedit_char_whitelist:'0123456789N°o '}).then(function(){return w})})};if(!window.Tesseract)document.head.appendChild(t)}catch(e){}},400)}
      if(b)b.addEventListener('click',pre,{once:true})})();
