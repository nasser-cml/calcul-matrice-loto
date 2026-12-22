"""Rapport des gagnants (admin) : fonction window.__cmlRapport(membres, iso) dans l'application."""

RAPPORT = r"""
    window.__cmlRapport=function(M,iso){var out={niger:[],ci:[],pmu:[],info:{}};
      var MO=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'],JO=['Dimanche','Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi'];
      function lab(s){var d=new Date(s+'T12:00:00Z');return JO[d.getUTCDay()]+' '+d.getUTCDate()+' '+MO[d.getUTCMonth()]+' '+d.getUTCFullYear()}
      var LIEU={'Shema':'dans le *Shema du jour* (menu LOTO, Loto Niger)','Top Boule':'dans la *Top Boule du jour Loto* (menu LOTO, Loto Niger)','Croix Nationale':'dans la *Croix Nationale Loto* (menu LOTO, Loto Niger)',
        'Combinaison':'dans la *Combinaison du jour Loto* (menu LOTO, Loto Niger)','5 boules du jour':'dans les *5 boules du jour* (page d’accueil)','Boule Secrète':'dans la *Boule Secrète* (VIP)','TOP BOULE ⭐':'dans la *TOP BOULE ⭐* (VIP)'};
      // ---- Loto Niger ----
      var e=null;for(var i=0;i<R.length;i++)if(R[i].d===iso){e=R[i];break}
      if(e){out.info.niger={n:e.n,t:e.t,d:e.d};M.forEach(function(m){var a=MONTEL,b=ESTVIP,g=null;MONTEL=m.t;ESTVIP=!!m.v;window.__gL={};try{g=gainsDe(e)}catch(x){}var GL=window.__gL;window.__gL=null;MONTEL=a;ESTVIP=b;if(!g||!g.G.length)return;
        var par={};g.G.forEach(function(x){(par[x[1]]=par[x[1]]||[]).push(x[0])});
        Object.keys(par).forEach(function(k){var L=par[k],un=/Shema$|la Top Boule$|Croix Nationale$/.test(k),niv=un?1:(L.length>=3?3:L.length>=2?2:0);
          var src=k.replace(/^Elle était dans (la |le |les )?/,'');if(niv)out.niger.push({t:m.t,n:m.n,niv:niv,b:L,src:src,p:GL[k]||null,lieu:LIEU[src]||('dans '+src)})})})}
      // ---- Côte d'Ivoire ----
      var RC=(window.__RCI||[]).filter(function(r){return r.d===iso})[0];
      if(RC){out.info.ci=RC.t.length;var dj=new Date(iso+'T12:00:00Z').getUTCDay(),dec=dj===5?0:dj===6?1:dj===0?2:dj===1?3:-1,vI=dec>=0?new Date(Date.parse(iso)-dec*864e5).toISOString().slice(0,10):null;
        var NA=window.__CINAPS||[],CIC=[];for(var q=0;q<NA.length-1;q++)CIC.push([NA[q],NA[q+1]]);if(!CIC.length)CIC=[[85,22],[22,33],[33,84],[84,26],[26,87],[87,38],[38,29]];var DM=window.__CIMAJ;
        M.forEach(function(m){var pc=vI&&window.__ciPaireWE?window.__ciPaireWE(m.t,vI):CIC[hashStr('CI-DISP|'+(DM?DM.d+DM.x[2]:'')+'|'+m.t)()%CIC.length];if(!pc)return;
          RC.t.forEach(function(t){if(t[1].indexOf(pc[0])>=0&&t[1].indexOf(pc[1])>=0)out.ci.push({t:m.t,n:m.n,niv:2,b:[pc[0],pc[1]],src:t[0]+' '+t[2],tir:t[1],p:[pc[0],pc[1]],lieu:'dans la *paire Côte d’Ivoire du jour* (menu LOTO, Loto Côte d’Ivoire)'})})})}
      // ---- PMU Quinté+ ----
      var P=window.__PMUG||{},L=lab(iso),res=(P.resultats||[]).filter(function(r){return r.date===L})[0],H=P.hier,dm=iso.slice(8,10)+'/'+iso.slice(5,7);
      if(res&&H&&H.inter&&H.inter.length&&String(H.date||'').indexOf(dm)===0){var arr=res.arr.map(function(x){return +x[0]}),np=(String(res.np||'').match(/\d+/g)||[]).map(Number);
        out.info.pmu={arr:arr,c:res.course};var sc={};H.inter.forEach(function(x){x.l.forEach(function(n,k){sc[n]=(sc[n]||0)+(8-k)})});
        var O0=Object.keys(sc).map(Number).sort(function(a,b){return sc[b]-sc[a]||a-b}).slice(0,11),part=Object.keys(H.noms||{}).map(Number).sort(function(a,b){return a-b});
        M.forEach(function(m){var r=prng('PMUSPL|'+m.t+'|'+L),O=O0.slice();part.forEach(function(n){if(O.indexOf(n)<0)O.push(n)});O=O.filter(function(n){return np.indexOf(n)<0});
          var Q=O.slice(0,9);for(var k=Q.length-1;k>0;k--){var j=Math.floor(r()*(k+1)),z=Q[k];Q[k]=Q[j];Q[j]=z}Q=Q.slice(0,5);
          var ok=Q.filter(function(n){return arr.indexOf(n)>=0});if(ok.length>=2)out.pmu.push({t:m.t,n:m.n,niv:ok.length>=3?3:2,b:ok,src:'Pronostic PMU du jour',p:Q,lieu:'dans le *Pronostic PMU du jour* (2e page d’accueil, Quinté+)'});
          if(window.__chevJ){var J=window.__chevJ(H.inter,H.date,part,[],m.t);if(J&&arr.slice(0,3).indexOf(J.lance)>=0)out.pmu.push({t:m.t,n:m.n,niv:1,b:[J.lance],src:'La Lance du Chevalier',p:[J.lance],lieu:'dans *La Lance du Chevalier* (menu PMU, arrivé '+(arr.indexOf(J.lance)+1)+'e)'})}})}
      return out};
"""

def appliquer(s):
    for x, y in [
        ("var L5=vipBoules(mm[0],dd)||[],", "var L5=vipBoules(mm[0],dd)||[],_gl=window.__gL&&(window.__gL['Elle était dans '+mm[1]]=L5),"),
        ("var okC=LC.filter(", "if(window.__gL){window.__gL['Elle était dans la Combinaison']=LC;window.__gL['Elle était dans le Shema']=[base];window.__gL['Elle était dans la Top Boule']=[top];window.__gL['Elle était dans la Croix Nationale']=[cx]}var okC=LC.filter("),
        ("var ok55=B5.filter(", "if(window.__gL)window.__gL['Elle était dans les 5 boules du jour']=B5;var ok55=B5.filter("),
    ]:
        assert s.count(x) == 1, 'rapport : ancrage gainsDe ' + x
        s = s.replace(x, y)
    a = "window.__gainsDe=function(e){return gainsDe(e)};"
    assert s.count(a) == 1, 'rapport : ancrage introuvable'
    return s.replace(a, a + RAPPORT)
