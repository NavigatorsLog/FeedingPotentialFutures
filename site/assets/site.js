(function(){
"use strict";
var $=function(s,r){return (r||document).querySelector(s)}, $$=function(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))};
function esc(t){return String(t==null?"":t).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;","\"":"&quot;"}[c]})}
// strike-through markup ~~x~~ used in the catalog
function fmt(t,q){var h=esc(t).replace(/~~(.+?)~~/g,"<del>$1</del>");
  if(q){q.split(/\s+/).filter(function(w){return w.length>1}).forEach(function(w){
    var re=new RegExp("("+w.replace(/[.*+?^${}()|[\]\\]/g,"\\$&")+")(?![^<]*>)","gi");h=h.replace(re,"<mark>$1</mark>")})}
  return h.replace(/\b(D-\d{3})\b/g,'<a href="drawings.html#$1">$1</a>').replace(/\b(E-0\d\d)\b/g,function(m){return HAVE[m]?'<a href="reports/'+m+'.html">'+m+'</a>':m})}
var HAVE={};
function getJSON(u){return fetch(u).then(function(r){if(!r.ok)throw new Error(u+" "+r.status);return r.json()})}

/* ---------- drawing viewer ---------- */
var dlg=$("dialog.viewer");
if(dlg){
  var img=$("img",dlg),ttl=$(".ttl",dlg),pane=$(".pane",dlg),dl=$(".dl",dlg);
  function openSheet(a){img.src=a.getAttribute("data-full");img.alt=a.getAttribute("data-title");ttl.textContent=a.getAttribute("data-title");dl.href=a.getAttribute("data-pdf");pane.classList.remove("zoom");
    if(dlg.showModal)dlg.showModal();else dlg.setAttribute("open","");history.replaceState(null,"","#"+a.id)}
  $$("a.sheet").forEach(function(a){a.addEventListener("click",function(e){e.preventDefault();openSheet(a)})});
  pane.addEventListener("click",function(){pane.classList.toggle("zoom")});
  $(".close",dlg).addEventListener("click",function(){dlg.close();history.replaceState(null,"",location.pathname)});
  if(location.hash){var t=document.getElementById(location.hash.slice(1));if(t&&t.classList.contains("sheet"))openSheet(t)}
}

/* ---------- 14-sol menu ---------- */
var mroot=$("#menu-app");
if(mroot){getJSON("assets/data/menu.json").then(function(m){
  var pick=$(".solpick",mroot),out=$(".sol-out",mroot),sols=[];
  m.plan.forEach(function(r){if(sols.indexOf(r[0])<0)sols.push(r[0])});
  sols.forEach(function(s){var b=document.createElement("button");b.textContent=s;b.setAttribute("aria-pressed","false");b.setAttribute("aria-label","Sol "+s);b.onclick=function(){show(s)};pick.appendChild(b)});
  function show(s){$$("button",pick).forEach(function(b){b.setAttribute("aria-pressed",b.textContent==s?"true":"false")});
    var rows=m.plan.filter(function(r){return r[0]==s}),h="",st=(m.sol_totals||{})[String(s)]||{};
    rows.forEach(function(r){var rc=m.recipes[r[2]]||{};
      h+='<div class="meal"><span class="k">'+esc(r[1])+' · '+esc(r[2])+' · '+esc(r[6])+' kcal · '+esc(r[7])+' g protein · '+esc(r[5])+' g serving</span><div class="d">'+esc(r[3])+'</div><div class="i">'+esc(rc.ingredients||"")+'</div></div>'});
    out.innerHTML='<p class="count">Sol '+s+' · '+(st.base_kcal||"")+' kcal base'+(st.eva_kcal?' + '+st.eva_kcal+' kcal EVA food':'')+' · Earth share of base '+(st.earth_share_pct!=null?st.earth_share_pct+'%':'')+'</p>'+h}
  show(1);
}).catch(function(e){mroot.insertAdjacentHTML("beforeend",'<p class="mute">Menu data could not load ('+esc(e.message)+'). The workbook is in the Library.</p>')})}

/* ---------- library search ---------- */
var lib=$("#lib-app");
if(lib){
  var input=$("input.search",lib),tabs=$(".tabs",lib),list=$(".results",lib),cnt=$(".count",lib),data={},active="All";
  var SETS=[["Experiments","Experiments"],["Claims","Claims"],["Decisions","Decisions"],["OpenItems","Open items"],["Requirements","Requirements"],["DataValues","Data values"],["Sources","Sources"],["Reports","Reports"]];
  Promise.all([getJSON("assets/data/catalog.json"),getJSON("assets/data/decisions.json"),getJSON("assets/data/reports.json")]).then(function(r){
    var c=r[0];
    function rows(name,fn){return (c[name]?c[name].rows:[]).map(fn)}
    var have=HAVE;r[2].forEach(function(d){have[d.id]=1});
    data.Experiments=rows("Experiments",function(x){var mt=parseFloat((String(x[7]).match(/\d+(\.\d+)?/)||[])[0]);var ev=(isNaN(mt)||mt<4)?"analytically addressed, physically unverified":"physically unverified";return {id:x[0],t:x[1],m:[x[5],/^maturity/i.test(x[7])?x[7]:(x[7]?"Maturity "+x[7]:""),ev,(x[8]||"").replace(/ 00:00:00$/,"")].filter(Boolean).join(" · "),b:[x[4],x[6]].join(" "),link:have[x[0]]?"reports/"+x[0]+".html":""}});
    data.Claims=rows("Claims",function(x){return {id:x[0],t:x[1],m:[x[2],"maturity "+String(x[4]).replace(/\.0$/,"")].join(" · "),b:[x[3],x[5]].join(" ")}});
    data.OpenItems=rows("OpenItems",function(x){return {id:x[0],t:x[1],m:[x[2],x[3]].filter(Boolean).join(" · "),b:""}});
    data.Requirements=rows("Requirements",function(x){return {id:x[0],t:x[1],m:x.slice(2).filter(Boolean).join(" · "),b:""}});
    data.DataValues=rows("DataValues",function(x){return {id:x[0],t:x[1]+": "+x[2]+" "+x[3],m:[x[4],x[5],x[6],x[7]].filter(Boolean).join(" · "),b:x[8]}});
    data.Sources=rows("Sources",function(x){return {id:x[0],t:x[1],m:[x[2],x[3],x[6]].filter(Boolean).join(" · "),b:x[5],url:/^https?:/.test(x[4])?x[4]:""}});
    data.Decisions=r[1].map(function(d){return {id:d.id,t:d.title+": "+d.text,m:d.date,b:""}});
    data.Reports=r[2].map(function(d){return {id:d.id,t:d.title,m:"full experiment report",b:d.text,link:"reports/"+d.id+".html"}});
    SETS.forEach(function(s){var b=document.createElement("button");b.textContent=s[1]+" ("+data[s[0]].length+")";b.dataset.k=s[0];b.setAttribute("aria-pressed","false");b.onclick=function(){active=s[0];run()};tabs.appendChild(b)});
    var all=document.createElement("button");all.textContent="All";all.dataset.k="All";all.onclick=function(){active="All";run()};tabs.insertBefore(all,tabs.firstChild);
    var p=new URLSearchParams(location.search);if(p.get("q"))input.value=p.get("q");if(p.get("set")&&data[p.get("set")])active=p.get("set");
    run();
  }).catch(function(e){list.innerHTML='<p class="mute">Library data could not load ('+esc(e.message)+').</p>'});
  var timer;input.addEventListener("input",function(){clearTimeout(timer);timer=setTimeout(run,120)});
  function run(){
    $$("button",tabs).forEach(function(b){b.setAttribute("aria-pressed",b.dataset.k==active?"true":"false")});
    var q=input.value.trim().toLowerCase(),words=q.split(/\s+/).filter(Boolean),res=[];
    SETS.forEach(function(s){if(active!="All"&&active!=s[0])return;(data[s[0]]||[]).forEach(function(it){
      var hay=(it.id+" "+it.t+" "+it.m+" "+it.b).toLowerCase(),score=0;
      for(var i=0;i<words.length;i++){var w=words[i];if(hay.indexOf(w)<0)return;score+=(it.id.toLowerCase()==w?50:0)+((it.t||"").toLowerCase().indexOf(w)>=0?3:1)}
      res.push({it:it,set:s[1],score:score})})});
    if(words.length)res.sort(function(a,b){return b.score-a.score});
    cnt.textContent=res.length+" records"+(q?' match "'+input.value.trim()+'"':"");
    var lim=q?250:60;var h=res.slice(0,lim).map(function(r){var it=r.it;
      var id=it.link?'<a class="id" href="'+it.link+'">'+esc(it.id)+'</a>':'<span class="id">'+esc(it.id)+'</span>';
      return '<div class="rec">'+id+'<span class="chip">'+esc(r.set)+'</span><div class="t">'+fmt(it.t,q)+'</div>'+(it.m?'<div class="m">'+fmt(it.m,"")+'</div>':'')+(it.url?'<div class="m"><a href="'+esc(it.url)+'" rel="noopener">source link</a></div>':'')+'</div>'}).join("");
    list.innerHTML=h+(res.length>lim?'<p class="mute">Showing the first '+lim+'. Search or pick a type to see more.</p>':'');
    var u=new URL(location.href);if(q)u.searchParams.set("q",input.value.trim());else u.searchParams.delete("q");if(active!="All")u.searchParams.set("set",active);else u.searchParams.delete("set");history.replaceState(null,"",u);
  }
}
/* ---------- menus page (both menus, dish pictures) ---------- */
var mz=$("#menus-app");
if(mz){Promise.all([getJSON("assets/data/menus.json"),getJSON("assets/data/food_images.json").catch(function(){return {}})]).then(function(r){
  var D=r[0],IMG=r[1],tabs=$(".menu-tabs"),status=$(".menu-status"),cur=null,curSol=1;
  function n(v,d){if(v==null||v==="")return "";var x=Number(v);return isNaN(x)?esc(v):(d!=null?x.toFixed(d):String(Math.round(x*10)/10))}
  function pic(slug,cls){var im=IMG[slug];if(!im)return "";return '<img class="'+(cls||"dishpic")+'" loading="lazy" src="'+esc(im.sm||im.src)+'" alt="'+esc(im.alt||"")+'" width="480" height="360">'}
  D.menus.forEach(function(m,i){var b=document.createElement("button");b.textContent=m.short;b.setAttribute("aria-pressed","false");b.onclick=function(){load(i)};tabs.appendChild(b)});
  function load(i){cur=D.menus[i];$$("button",tabs).forEach(function(b,j){b.setAttribute("aria-pressed",j==i?"true":"false")});
    status.innerHTML='<b>'+esc(cur.title)+'.</b> '+esc(cur.status);
    $(".readme",mz).innerHTML=cur.readme.slice(1).map(function(t){return "<li>"+fmt(t)+"</li>"}).join("");
    var sp=$(".sols",mz);sp.innerHTML="";var sols=[];cur.plan.forEach(function(p){if(sols.indexOf(p.sol)<0)sols.push(p.sol)});
    sols.forEach(function(s){var b=document.createElement("button");b.textContent=s;b.setAttribute("aria-label","Sol "+s);b.onclick=function(){sol(s)};sp.appendChild(b)});
    sol(curSol);dishes();tables();
    var u=new URL(location.href);u.searchParams.set("m",cur.key);history.replaceState(null,"",u)}
  function sol(s){curSol=s;$$(".sols button",mz).forEach(function(b){b.setAttribute("aria-pressed",b.textContent==s?"true":"false")});
    var st=cur.sols.filter(function(x){return x.Sol==s})[0]||{},head=cur.sol_cols.slice(1).map(function(c){return esc(c)+": "+n(st[c])}).join(" · ");
    var h='<p class="count">Sol '+s+' · '+head+'</p>';
    cur.plan.filter(function(p){return p.sol==s}).forEach(function(p){
      h+='<div class="meal'+(IMG[p.slug]?' withpic':'')+'">'+pic(p.slug)+'<div><span class="k">'+esc(p.meal)+' · '+esc(p.id)+' · '+n(p.kcal,0)+' kcal · '+n(p.protein)+' g protein · '+n(p.g,0)+' g ('+n(p.oz)+' oz)'+(p.earth_pct!=null?' · '+n(p.earth_pct,0)+'% Earth':'')+'</span><div class="d">'+esc(p.dish)+'</div><div class="i">'+esc(p.ingredients||"")+'</div></div></div>'});
    $(".sol-out",mz).innerHTML=h}
  function dishes(){var seen={},h="";Object.keys(cur.recipes).forEach(function(id){var rc=cur.recipes[id],times=cur.plan.filter(function(p){return p.id==id}).length;
      h+='<article class="dish">'+(pic(rc.slug,"dishpic big")||'<div class="nopic">picture to come</div>')+'<span class="k">'+esc(id)+' · '+esc(rc.meal||"")+(rc.protein_src?' · '+esc(rc.protein_src):'')+' · served '+times+'x in 14 sols</span><h3>'+esc(rc.dish)+'</h3><p class="i">'+esc(rc.nominal||"")+(rc.raw?' · eaten raw: '+esc(rc.raw):'')+'</p>'+(IMG[rc.slug]&&IMG[rc.slug].note?'<p class="src">'+esc(IMG[rc.slug].note)+'</p>':'')+'</article>'});
    $(".dishes",mz).innerHTML=h}
  function tables(){var c=cur.nutrition_cols;
    $(".nut",mz).innerHTML='<table><thead><tr>'+c.slice(0,6).map(function(x){return "<th>"+esc(x)+"</th>"}).join("")+'</tr></thead><tbody>'+cur.nutrition.map(function(r){return "<tr><td>"+esc(r[0])+"</td><td>"+esc(r[1])+'</td><td class="num">'+n(r[2])+'</td><td class="num">'+n(r[3])+'</td><td class="num">'+n(r[4])+"</td><td>"+esc(r[5]||"")+"</td></tr>"}).join("")+"</tbody></table>";
    $(".ingr",mz).innerHTML='<table><thead><tr><th>Ingredient</th><th>Grown or Earth</th><th>g per sol</th><th>How it is used</th></tr></thead><tbody>'+cur.ingredients.map(function(r){return "<tr><td>"+esc(r.name)+"</td><td>"+esc(r.source)+'</td><td class="num">'+n(r.g)+"</td><td>"+esc(r.prep||"")+"</td></tr>"}).join("")+"</tbody></table>";
    var ch=cur.changes.length?'<span class="kicker">WHAT CHANGED FROM V1</span><h2>Changes</h2><div class="tbl"><table><thead><tr><th>Change</th><th>Why</th></tr></thead><tbody>'+cur.changes.map(function(r){return "<tr><td>"+esc(r[0])+"</td><td>"+fmt(r[1]||"")+"</td></tr>"}).join("")+"</tbody></table></div>":"";
    if(cur.extra.length)ch+='<span class="kicker" style="display:block;margin-top:24px">SUPPLEMENT AND EVA</span><div class="tbl"><table><tbody>'+cur.extra.map(function(r){return "<tr><td>"+esc(r[0])+"</td><td>"+fmt(r[1]||"")+"</td></tr>"}).join("")+"</tbody></table></div>";
    $(".changes",mz).innerHTML=ch}
  var q=new URL(location.href).searchParams.get("m"),start=0;D.menus.forEach(function(m,i){if(m.key==q)start=i});load(start);
}).catch(function(e){mz.insertAdjacentHTML("afterbegin",'<p class="mute">Menu data could not load ('+esc(e.message)+'). The workbooks are linked below.</p>')})}

/* ---------- E-130 restaurant menus ---------- */
var rm=$("#rmenu");
if(rm){Promise.all([getJSON("assets/data/menus.json"),getJSON("assets/data/food_images.json").catch(function(){return {}})]).then(function(r){
  var M=r[0].menus.filter(function(m){return m.key=="v2"})[0],IMG=r[1],notes={};try{notes=JSON.parse(rm.getAttribute("data-notes"))}catch(e){}
  var grown={};M.ingredients.forEach(function(i){grown[i.name]=/^Grown/.test(i.source)});
  function pretty(nom){return String(nom||"").split("; ").map(function(p){var m=p.match(/^(.*?) [\d.]+ g$/);return m?m[1]:p}).filter(function(n){return ["salt","canola oil","soybean oil","olive oil","baking powder","yeast"].indexOf(n)<0}).slice(0,6).map(function(n){var nice=n.replace("wheat whole","whole wheat").replace("wheat milled","flour").replace("egg dried","egg").replace("milk powder","milk").replace("dry bean","beans").replace("white potato","potato");return grown[n]?'<span class="g">'+esc(nice)+'</span>':esc(nice)}).join(", ")}
  var stats={};M.plan.forEach(function(p){var s=stats[p.id]||(stats[p.id]={n:0,kcal:0,prot:0,earth:0,meal:p.meal});s.n++;s.kcal+=p.kcal;s.prot+=p.protein;s.earth+=p.earth_pct||0});
  function pic(slug,cls){var im=IMG[slug];return im?'<img loading="lazy" src="'+esc(im.sm||im.src)+'" alt="'+esc(im.alt||"")+'">':'<span class="noimg" aria-hidden="true"></span>'}
  var order=[["breakfast","Breakfast"],["lunch","Lunch"],["dinner","Supper"],["supplemental","Small plates and sweets"],["eva","For work outside"]];
  var h="";order.forEach(function(o){
    var ids=Object.keys(M.recipes).filter(function(id){var rc=M.recipes[id];var meal=(rc.meal||"");if(o[0]=="eva")return /^E/.test(id);if(o[0]=="supplemental")return /^S/.test(id);return meal==o[0]});
    if(!ids.length)return;
    var note=notes[o[0]]||notes[o[0]+" 1"]||"";
    h+='<section class="rsec"><h2>'+o[1]+'</h2><p class="rnote">'+esc(note)+'</p>';
    ids.forEach(function(id){var rc=M.recipes[id],st=stats[id]||{n:0};var kc=st.n?Math.round(st.kcal/st.n):"",pr=st.n?Math.round(st.prot/st.n):"",gr=st.n?Math.round(100-st.earth/st.n):"";
      h+='<div class="ritem">'+pic(rc.slug)+'<div><div class="line"><span class="n">'+esc(rc.dish)+'</span><span class="dots"></span><span class="kc">'+kc+' kcal</span></div><div class="d">'+pretty(rc.nominal)+'</div><div class="t">'+esc(id)+(pr!==""?' · '+pr+' g protein':'')+(gr!==""?' · '+gr+'% grown here':'')+(st.n?' · on '+st.n+' of 14 sols':' · EVA sols')+'</div></div></div>'});
    h+='</section>'});
  $(".rcarte",rm).innerHTML=h;
  var sp=$(".sols",rm),sols=[];M.plan.forEach(function(p){if(sols.indexOf(p.sol)<0)sols.push(p.sol)});
  sols.forEach(function(s){var b=document.createElement("button");b.textContent=s;b.setAttribute("aria-label","Sol "+s);b.onclick=function(){day(s)};sp.appendChild(b)});
  function day(s){$$(".sols button",rm).forEach(function(b){b.setAttribute("aria-pressed",b.textContent==s?"true":"false")});
    var st=M.sols.filter(function(x){return x.Sol==s})[0]||{};
    $(".rday",rm).innerHTML=M.plan.filter(function(p){return p.sol==s}).map(function(p){return '<div class="card">'+pic(p.slug)+'<span class="m">'+esc(p.meal.replace(/ \d$/,""))+'</span><div class="n">'+esc(p.dish)+'</div><span class="k">'+Math.round(p.kcal)+' kcal · '+Math.round(100-(p.earth_pct||0))+'% grown</span></div>'}).join("")+'<p class="rmeta" style="grid-column:1/-1;text-align:center">Sol '+s+': '+(st["Base energy (kcal)"]||"")+' kcal'+(st["EVA item (kcal)"]?' plus '+st["EVA item (kcal)"]+' kcal EVA bar':'')+'</p>'}
  day(1);
}).catch(function(e){rm.insertAdjacentHTML("beforeend",'<p class="mute">The menu could not load ('+esc(e.message)+').</p>')})}

})();

/* 2026-12-03 (outside review): switch to hide superseded (struck) text while reading; the text stays in the page */
(function(){
  var KEY="fpf-hide-superseded", on=false;
  try{on=localStorage.getItem(KEY)==="1"}catch(e){}
  function apply(){document.body.classList.toggle("hide-sup",on);var b=document.querySelector(".suptoggle");if(b){b.textContent=on?"Show superseded text":"Hide superseded text";b.setAttribute("aria-pressed",on?"true":"false")}}
  function init(){
    if(!document.querySelector("s")){return}
    var f=document.querySelector(".safety")||document.querySelector("footer.site .wrap")||document.body;
    var b=document.createElement("button");b.type="button";b.className="suptoggle";if(f.classList&&f.classList.contains("safety")){b.style.marginTop="0";b.style.marginLeft="10px";b.style.minHeight="32px";b.style.padding="2px 12px"}
    b.title="Superseded text is struck through and kept, never deleted. This only hides it from view.";
    b.addEventListener("click",function(){on=!on;try{localStorage.setItem(KEY,on?"1":"0")}catch(e){}apply()});
    f.appendChild(b);apply();
  }
  if(document.readyState==="loading"){document.addEventListener("DOMContentLoaded",init)}else{init()}
})();

