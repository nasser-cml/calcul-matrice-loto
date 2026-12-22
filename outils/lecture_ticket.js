function lireClaude(f){
      /* Version hébergée : lecture gratuite dans le téléphone (code-barres ZXing, puis lecture du texte Tesseract) */
      function charger(src,test){return new Promise(function(ok,ko){if(test())return ok();var s=document.createElement('script');s.src=src;s.onload=function(){test()?ok():ko()};s.onerror=ko;document.head.appendChild(s)})}
      function image(f){return new Promise(function(ok,ko){var u=URL.createObjectURL(f),im=new Image();im.onload=function(){ok(im)};im.onerror=ko;im.src=u})}
      function toile(im,max,rot){var k=Math.min(1,max/Math.max(im.naturalWidth,im.naturalHeight)),w=Math.round(im.naturalWidth*k),h=Math.round(im.naturalHeight*k),c=document.createElement('canvas');
        if(rot){c.width=h;c.height=w}else{c.width=w;c.height=h}var x=c.getContext('2d');if(rot){x.translate(h,0);x.rotate(Math.PI/2)}x.drawImage(im,0,0,w,h);return c}
      function douze(t){var L=String(t||'').replace(/[OoQD]/g,'0').replace(/[Il|]/g,'1').match(/\d[\d \-]{10,20}\d/g)||[],best=null;
        L.forEach(function(x){var d=x.replace(/\D/g,'');if(d.length===12&&!best)best=d;else if(d.length>12&&!best){var m=d.match(/0\d{11}/);if(m)best=m[0]}});return best}
      var IM;
      return image(f).then(function(im){IM=im;msg($('ix-st'),'Lecture du code-barres…');
        return charger('https://cdn.jsdelivr.net/npm/@zxing/library@0.21.3/umd/index.min.js',function(){return !!window.ZXing}).then(function(){
          var Z=window.ZXing,h=new Map();h.set(Z.DecodeHintType.TRY_HARDER,true);
          h.set(Z.DecodeHintType.POSSIBLE_FORMATS,[Z.BarcodeFormat.ITF,Z.BarcodeFormat.CODE_128,Z.BarcodeFormat.CODE_39,Z.BarcodeFormat.EAN_13,Z.BarcodeFormat.UPC_A,Z.BarcodeFormat.CODABAR,Z.BarcodeFormat.CODE_93]);
          var r=new Z.MultiFormatReader();r.setHints(h);
          var essais=[[1600,0],[1000,0],[2200,0],[1600,1],[1000,1]];
          for(var i=0;i<essais.length;i++){try{var c=toile(im,essais[i][0],essais[i][1]),bm=new Z.BinaryBitmap(new Z.HybridBinarizer(new Z.HTMLCanvasElementLuminanceSource(c)));
            var v=String(r.decode(bm).getText()||'').replace(/\D/g,'');if(v.length>=10)return {index:v.slice(-12)}}catch(e){}}
          return null}).catch(function(){return null})})
      .then(function(r){if(r||!IM)return r;msg($('ix-st'),'Lecture du numéro sous le code-barres… (la première fois peut prendre 20 secondes)');
        return charger('https://cdn.jsdelivr.net/npm/tesseract.js@5.1.1/dist/tesseract.min.js',function(){return !!window.Tesseract}).then(function(){
          var c=toile(IM,2000,0);return window.Tesseract.recognize(c,'eng',{}).then(function(o){var t=(o&&o.data&&o.data.text)||'',v=douze(t),tir=(t.match(/N\s*[°ºo.]?\s*(?:de\s*)?tirage\D{0,6}(\d{3,5})/i)||[])[1];
            return v?{index:v,tirage:tir||''}:null})}).catch(function(){return null})})
      .catch(function(){return null});
    }
