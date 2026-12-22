(function(p,g){if(!p&&!g&&!(window.__PROGG||[]).length)return;try{
var MOIS=['janvier','février','mars','avril','mai','juin','juillet','août','septembre','octobre','novembre','décembre'],JOURS=['Dimanche','Lundi','Mardi','Mercredi','Jeudi','Vendredi','Samedi'];
function lab(iso){var d=new Date(iso+'T12:00:00Z');return JOURS[d.getUTCDay()]+' '+d.getUTCDate()+' '+MOIS[d.getUTCMonth()]+' '+d.getUTCFullYear()}
var auj=new Date(Date.now()+36e5).toISOString().slice(0,10);
if(p){(p.resultats||[]).slice().sort(function(a,b){return a.iso<b.iso?-1:1}).forEach(function(r){var L=lab(r.iso);
 if(PMU.resultats.some(function(x){return x.date===L}))return;
 PMU.resultats.unshift({date:L,course:r.course||'',info:r.info||'',arr:(r.arr||[]).map(function(a){return[Number(a.n),a.nom||'']}),rapL:'Rapports PMU Niger (LONANI)',rap:(r.rap||[]).map(function(x){return[x.l||'',x.m||'','q']}),np:r.np||'Aucun'});
 if(PMU.resultats.length>7)PMU.resultats.length=7;
 if(r.inter&&r.inter.length){var noms={};(r.noms||[]).forEach(function(a){noms[a.n]=a.nom||''});(r.arr||[]).forEach(function(a){noms[a.n]=a.nom||''});
  PMU.hier={date:r.iso.slice(8,10)+'/'+r.iso.slice(5,7)+' – '+(r.course||''),arr:(r.arr||[]).map(function(a){return Number(a.n)}),noms:noms,inter:r.inter.map(function(x){return{s:x.s,l:x.l.map(Number)}}),source:''}}});
var q=p.prochaine;if(q&&q.iso&&q.iso>=auj&&q.chevaux&&q.chevaux.length){
 PMU.date=lab(q.iso);PMU.course=q.course||'';PMU.info=q.info||[];PMU.conditions=q.conditions||'';PMU.fermeture=q.fermeture||'';PMU.nonPartant=q.nonPartant||'Aucun';
 PMU.chevaux=q.chevaux.map(function(c){return{n:Number(c.n),nom:c.nom||'',f:'',perf:c.perf||'',ch:'',sa:'',dr:c.dr||'',en:'',g:'',c:'',av:'Neutre',txt:''}});
 if(q.inter&&q.inter.length){PMU.inter=q.inter.map(function(x){var l=x.l.map(Number);return{s:x.s,u:'',l:l,fav:l.slice(0,2),out:l.slice(2)}});
  var sc={};PMU.inter.forEach(function(x){x.l.forEach(function(n,i){sc[n]=(sc[n]||0)+(8-i)})});
  var o=Object.keys(sc).map(Number).sort(function(a,b){return sc[b]-sc[a]||a-b});PMU.defaut={base:o.slice(0,1),fav:o.slice(1,4),out:o.slice(4,8),autre:o.slice(8,11)}}
 PMU.tocard=q.tocard&&q.tocard.n?{n:Number(q.tocard.n),nom:q.tocard.nom||'',dr:'',en:'',txt:q.tocard.txt||'',s:q.tocard.s||(q.source?'Calcul automatique':'Nasser'),u:''}:null}}
if(!(g&&g.iso&&lab(g.iso)===PMU.date)){var gg=(window.__PROGG||[]).filter(function(x){return lab(x.iso)===PMU.date})[0];if(gg&&!(PMU.niger&&PMU.niger.jour===PMU.date))g={iso:gg.iso,titre:'Programme officiel LONANI',jackpot:'',pages:gg.pages,pdf:gg.pdf}}
if(g&&g.iso&&g.pages&&g.pages.length&&lab(g.iso)===PMU.date)PMU.niger={jour:PMU.date,titre:g.titre||'Programme officiel LONANI',jackpot:g.jackpot||'',pages:g.pages,pdf:g.pdf||''};
}catch(e){}})(window.__PMU,window.__PROG);
try{window.__PMUG=PMU}catch(e){}
