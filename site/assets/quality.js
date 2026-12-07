/* Quality control page: search and filter every question with its current answer (2026-12-03). */
(function(){
var app=document.getElementById("qc-app");if(!app)return;
function $(s,r){return (r||document).querySelector(s)}function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
function strike(s){return esc(s).replace(/~~(.+?)~~/g,'<s>$1</s><span class="sup"> (superseded)</span>')}
function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]})}
var input=$("#qq"),list=$(".results",app),cnt=$(".count",app),more=$(".qcmore"),fsrc=$("#qsrc"),ffix=$("#qfix"),fcode=$("#qcode");
var D=null,ans="",shown=50,REP={};
function evLink(e){
  var x=String(e).replace(/^site\//,"");
  if(/^reports\/.+\.html$/.test(x))return '<a href="'+esc(x)+'">'+esc(x.replace(/^reports\/|\.html$/g,""))+'</a>';
  if(REP[x])return '<a href="reports/'+esc(x)+'.html">'+esc(x)+'</a>';
  if(/^(question-ledger|evidence)\//.test(x)||/\.(py|json|csv|md|txt)$/.test(x))return '<span>'+esc(x)+'</span>';
  return '<a href="library.html?q='+encodeURIComponent(x)+'">'+esc(x)+'</a>'}
function rec(q){
  var a=q.a||"",cls=a==="N/A"?"NA":a,h='<div class="rec" id="'+esc(q.id)+'"><span class="id">'+esc(q.id)+'</span><span class="ans '+cls+'">'+esc(a||"unanswered")+'</span>';
  if(q.src==="ADDED")h+='<span class="chip warm">added '+esc(q.add.date)+'</span>';
  if(!q.rv)h+='<span class="chip alert">awaiting blind review</span>';
  h+='<div class="t">'+esc(q.q)+'</div><div class="m">'+esc(q.src)+(q.h?' · '+esc(q.h):'')+'</div>';
  h+='<details><summary>Answer, evidence and review</summary><dl>';
  if(q.b)h+='<dt>Basis</dt><dd>'+strike(q.b)+'</dd>';
  if(q.a==="Yes"){if(q.m)h+='<dt>Maturity</dt><dd>'+esc(q.m)+'</dd>';if(q.r)h+='<dt>Becomes No if</dt><dd>'+esc(q.r)+'</dd>'}
  if(q.c&&q.c.length)h+='<dt>Gap</dt><dd>'+q.c.map(function(k){return '<b>'+esc(k)+'</b> '+esc(D.codes[k]||"")}).join(", ")+'</dd>';
  if(q.f)h+='<dt>Fix</dt><dd>'+(/^OI-/.test(q.f)?'<a href="library.html?q='+encodeURIComponent(q.f)+'">'+esc(q.f)+'</a> '+strike(D.oi[q.f]||""):esc(q.f))+'</dd>';
  if(q.e&&q.e.length)h+='<dt>Evidence</dt><dd>'+q.e.map(evLink).join(", ")+'</dd>';
  if(q.fu){var u=q.fu;h+='<dt>Why still No</dt><dd>'+esc(u.k)+(u.w?': '+esc(u.w):'')+'</dd>';if(u.y)h+='<dt>Becomes Yes when</dt><dd>'+esc(u.y)+'</dd>';if(u.s)h+='<dt>Next step</dt><dd>'+esc(u.s)+(u.o?' (who: '+esc(u.o)+'; costs money: '+esc(u.$||'unknown')+')':'')+'</dd>';if(u.l&&u.l.length)h+='<dt>Linked</dt><dd>'+u.l.map(function(x){return '<a href="library.html?q='+encodeURIComponent(x)+'">'+esc(x)+'</a>'}).join(', ')+'</dd>';if(u.t)h+='<dt>Look again when</dt><dd>'+esc(u.t)+'</dd>'}
  h+='<dt>Review</dt><dd>'+(q.rv?'agreed by a blind AI reviewer, packet '+esc(q.rv.p)+' ('+esc(q.rv.d)+')':'not yet reviewed for this release')+'</dd>';
  if(q.add)h+='<dt>Added</dt><dd>'+esc(q.add.date)+' by '+esc(q.add.by)+', raised by '+evLink(q.add.origin)+'</dd>';
  h+='<dt>History</dt><dd>on record in '+esc(q.n||0)+' release'+(q.n==1?'':'s')+' (an unchanged answer is carried to each new release; changed evidence sends it back for a fresh answer and review)</dd></dl></details></div>';
  return h}
function run(reset){
  if(reset)shown=50;
  $$(".tabs button",app).forEach(function(b){b.setAttribute("aria-pressed",b.dataset.a===ans?"true":"false")});
  var raw=input.value.trim(),words=raw.toLowerCase().split(/\s+/).filter(Boolean),s=fsrc.value,f=ffix.value,k=fcode.value,res=[];
  D.questions.forEach(function(q){
    if(ans==="ADDED"){if(q.src!=="ADDED")return}else if(ans==="PENDING"){if(q.rv)return}else if(ans&&q.a!==ans)return;
    if(s&&q.src!==s)return;if(f&&q.f!==f)return;if(k&&!(q.c&&q.c.indexOf(k)>=0))return;
    if(words.length){var hay=(q.id+" "+q.q+" "+q.h+" "+(q.b||"")+" "+(q.f||"")+" "+(q.e||[]).join(" ")).toLowerCase();
      for(var i=0;i<words.length;i++)if(hay.indexOf(words[i])<0)return}
    res.push(q)});
  cnt.textContent=res.length.toLocaleString()+" of "+D.questions.length.toLocaleString()+" questions"+(raw?' match "'+raw+'"':"");
  list.innerHTML=res.slice(0,shown).map(rec).join("")||'<p class="mute">No question matches. Try fewer words or clear a filter.</p>';
  more.hidden=res.length<=shown;more.textContent="Show "+Math.min(100,res.length-shown).toLocaleString()+" more";
  var u=new URL(location.href);[["q",raw],["a",ans],["src",s],["fix",f],["code",k]].forEach(function(p){if(p[1])u.searchParams.set(p[0],p[1]);else u.searchParams.delete(p[0])});u.searchParams.delete("id");history.replaceState(null,"",u)}
fetch("assets/data/questions.json").then(function(r){if(!r.ok)throw new Error(r.status);return r.json()}).then(function(d){
  D=d;(d.reports||[]).forEach(function(x){REP[x]=1});
  var c=d.counts||{},dc=d.decoys||{},au=d.automation||{},n=function(x){return Number(x||0).toLocaleString()};
  var V={questions:n(c.questions),no:n(c.no),yes:n(c.yes),na:n(c.na),reviewed:n(c.reviewed),decoys:n(dc.caught)+" of "+n(dc.planted)};
  $$("[data-k]").forEach(function(el){if(V[el.dataset.k]!=null)el.textContent=V[el.dataset.k]});
  var qa=$("#qc-auto");if(qa){qa.textContent="List as of "+(d.exported||"")+", release "+(d.release||"")+"."+(au.runs?" Automated nightly review (on trial until 14 nights pass, E-246): "+n(au.runs)+" run"+(au.runs==1?"":"s")+", last "+au.last_run+"; "+n(au.answers_with_second_look)+" answers have had a second look by two other AI models; "+n(au.reopened_open)+" sent back for re-answering.":"")}
  Object.keys(d.sources).forEach(function(k){if(d.by_source[k]){var o=document.createElement("option");o.value=k;o.textContent=k+" ("+d.by_source[k]+")";fsrc.appendChild(o)}});
  (d.all_fixes||d.top_fixes).forEach(function(t){var o=document.createElement("option");o.value=t[0];o.textContent=t[0]+" ("+t[1]+")";ffix.appendChild(o)});
  Object.keys(d.codes).forEach(function(k){var o=document.createElement("option");o.value=k;o.textContent=k+": "+d.codes[k];fcode.appendChild(o)});
  var ol=$(".qcfix");if(ol)ol.innerHTML=d.top_fixes.map(function(t){return '<li><a href="?fix='+encodeURIComponent(t[0])+'#qc-app">'+esc(t[0])+'</a> named by '+t[1]+' answers: '+strike(d.oi[t[0]]||"")+'</li>'}).join("");
  var p=new URLSearchParams(location.search);input.value=p.get("q")||"";ans=p.get("a")||"";fsrc.value=p.get("src")||"";ffix.value=p.get("fix")||"";fcode.value=p.get("code")||"";
  var id=p.get("id");if(id){input.value=id}
  run(true)}).catch(function(e){list.innerHTML='<p class="mute">The question list could not load ('+esc(e.message)+'). Download it as <a href="files/question_ledger_questions_and_answers.csv">CSV</a>.</p>'});
var t;input.addEventListener("input",function(){clearTimeout(t);t=setTimeout(function(){run(true)},150)});
[fsrc,ffix,fcode].forEach(function(el){el.addEventListener("change",function(){run(true)})});
$$(".tabs button",app).forEach(function(b){b.addEventListener("click",function(){ans=b.dataset.a;run(true)})});
more.addEventListener("click",function(){shown+=100;run(false)});
})();
