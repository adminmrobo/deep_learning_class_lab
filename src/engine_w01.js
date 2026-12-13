/* 1주 실험 엔진 — 외부 라이브러리 없음. 숫자는 파이썬 노트북과 같은 순서·같은 식으로 계산합니다. */
(function(){
"use strict";
var D=window.W01||{};
var $=function(s,r){return (r||document).querySelector(s)};
function h(tag,attrs,kids){var e=document.createElement(tag);if(attrs)for(var k in attrs){if(k==="html")e.innerHTML=attrs[k];else if(k==="text")e.textContent=attrs[k];else if(k.slice(0,2)==="on")e.addEventListener(k.slice(2),attrs[k]);else e.setAttribute(k,attrs[k]);}
 (kids||[]).forEach(function(c){if(c!=null)e.appendChild(typeof c==="string"?document.createTextNode(c):c)});return e}
function fmt(x,d){d=d==null?2:d;var v=(Math.round(x*Math.pow(10,d))/Math.pow(10,d)).toFixed(d);return v==="-0."+"0".repeat(d)?(0).toFixed(d):v}
function pct(x,d){return (x*100).toFixed(d==null?1:d)+"%"}
function slider(label,min,max,step,val,show,cb){
 var out=h("output",{}),inp=h("input",{type:"range",min:min,max:max,step:step,value:val,"aria-label":label});
 var w=h("label",{class:"ctl"},[h("span",{class:"ctl-l",text:label}),inp,out]);
 function upd(){out.textContent=show(+inp.value);cb&&cb()} inp.addEventListener("input",upd);
 return {el:w,get:function(){return +inp.value},init:function(){out.textContent=show(+inp.value)}}}
function btn(label,cb,cls){return h("button",{type:"button",class:"btn"+(cls?" "+cls:""),onclick:cb,text:label})}
function bars(rows,max){var box=h("div",{class:"bars"});max=max||1;
 rows.forEach(function(r){var w=Math.max(0,Math.min(100,r[1]/max*100));
  box.appendChild(h("div",{class:"bar-row"},[h("span",{class:"bar-l",html:r[0]}),h("span",{class:"bar-t"},[h("span",{class:"bar-f "+(r[2]||""),style:"width:"+w+"%"})]),h("span",{class:"bar-v",text:r[3]})]))});return box}
function verdict(txt,ok){return h("p",{class:"verdict "+(ok?"ok":"warn"),html:txt,"aria-live":"polite"})}
function kv(pairs){return h("div",{class:"kv"},pairs.map(function(p){return h("div",{},[h("span",{text:p[0]}),h("b",{text:p[1]})])}))}
function E(n,a,inner){var s="<"+n;for(var k in a)s+=" "+k+'="'+a[k]+'"';return s+(inner==null?"/>":">"+inner+"</"+n+">")}
function step(u){return u>=0?1:0}

/* ---------- 물고기 데이터: 표준화(평균·모표준편차) ---------- */
var F=(D.fish||[]).map(function(r){return {sp:r[0],L:r[1],H:r[2]}});
function stdz(idx){var n=idx.length,mL=0,mH=0,vL=0,vH=0;idx.forEach(function(i){mL+=F[i].L;mH+=F[i].H});mL/=n;mH/=n;
 idx.forEach(function(i){vL+=(F[i].L-mL)*(F[i].L-mL);vH+=(F[i].H-mH)*(F[i].H-mH)});return {mL:mL,mH:mH,sL:Math.sqrt(vL/n),sH:Math.sqrt(vH/n)}}
var ALL=F.map(function(_,i){return i}),S0=stdz(ALL);
var XS=F.map(function(f){return [(f.L-S0.mL)/S0.sL,(f.H-S0.mH)/S0.sH]});
var KO=D.ko||{};

/* ---------- 산점도(표준화 좌표) ---------- */
function scatter(o){ /* o: X, y, w, b, mark(i)->extra, hi */
 var W=560,Hh=400,m={l:44,r:14,t:14,b:40},x0=-1.9,x1=3.4,y0=-1.9,y1=3.6;
 var X=function(v){return m.l+(v-x0)/(x1-x0)*(W-m.l-m.r)},Y=function(v){return Hh-m.b-(v-y0)/(y1-y0)*(Hh-m.t-m.b)};
 var s=E("rect",{x:m.l,y:m.t,width:W-m.l-m.r,height:Hh-m.t-m.b,fill:"#fbfcfd",stroke:"#e3e6ea"});
 [-1,0,1,2,3].forEach(function(v){s+=E("line",{x1:X(v),x2:X(v),y1:m.t,y2:Hh-m.b,stroke:"#eef2f6"})+E("text",{x:X(v),y:Hh-m.b+16,"font-size":11,"text-anchor":"middle",fill:"#5b6470"},v);
  s+=E("line",{x1:m.l,x2:W-m.r,y1:Y(v),y2:Y(v),stroke:"#eef2f6"})+E("text",{x:m.l-6,y:Y(v)+4,"font-size":11,"text-anchor":"end",fill:"#5b6470"},v)});
 s+=E("text",{x:(W+m.l)/2,y:Hh-6,"font-size":12,"text-anchor":"middle",fill:"#5b6470"},"x₁ 길이 (표준화)")+E("text",{x:m.l+6,y:m.t+14,"font-size":12,fill:"#5b6470"},"x₂ 높이 (표준화)");
 if(o.w&&(Math.abs(o.w[0])>1e-12||Math.abs(o.w[1])>1e-12)){var w=o.w,b=o.b,pts=[];
  if(Math.abs(w[1])>1e-9){pts=[[x0,-(w[0]*x0+b)/w[1]],[x1,-(w[0]*x1+b)/w[1]]]}else{pts=[[-b/w[0],y0],[-b/w[0],y1]]}
  var cid="cp"+Math.random().toString(36).slice(2,7);
  s+='<clipPath id="'+cid+'"><rect x="'+m.l+'" y="'+m.t+'" width="'+(W-m.l-m.r)+'" height="'+(Hh-m.t-m.b)+'"/></clipPath>';
  s+=E("line",{x1:X(pts[0][0]),y1:Y(pts[0][1]),x2:X(pts[1][0]),y2:Y(pts[1][1]),stroke:"#1f2328","stroke-width":3,"clip-path":"url(#"+cid+")"})}
 o.X.forEach(function(p,i){if(o.skip&&o.skip(i))return;var pos=o.y[i]===1,ex=o.mark?o.mark(i):{};
  s+=E("circle",{cx:X(p[0]).toFixed(1),cy:Y(p[1]).toFixed(1),r:ex.r||5.5,fill:ex.fill||(pos?"#db2777":"#0f766e"),"fill-opacity":ex.op||.8,stroke:ex.stroke||"#fff","stroke-width":ex.sw||1.2})});
 if(o.hi!=null){var p=o.X[o.hi];s+=E("circle",{cx:X(p[0]),cy:Y(p[1]),r:11,fill:"none",stroke:"#ea580c","stroke-width":3})}
 return '<svg class="plot" viewBox="0 0 '+W+' '+Hh+'" role="img" aria-label="'+(o.label||"물고기 산점도")+'">'+s+"</svg>"}

var X={};

/* 1 규칙으로 써 보기 — 머핀 vs 푸들 */
function rnd(seed){return function(){seed=(seed*9301+49297)%233280;return seed/233280}}
function muffin(cx,cy,R,seed,col){var r=rnd(seed),s="",c=col||"#b9844f";
 s+=E("path",{d:"M"+(cx-R*.78)+" "+(cy+R*.35)+" L"+(cx-R*.62)+" "+(cy+R*1.05)+" L"+(cx+R*.62)+" "+(cy+R*1.05)+" L"+(cx+R*.78)+" "+(cy+R*.35)+" Z",fill:"#d9c3a3",stroke:"#a8916f","stroke-width":2});
 for(var k=-3;k<=3;k++)s+=E("line",{x1:cx+k*R*.2,y1:cy+R*.4,x2:cx+k*R*.17,y2:cy+R*1.02,stroke:"#b9a27f","stroke-width":1.6});
 s+=E("ellipse",{cx:cx,cy:cy,rx:R,ry:R*.78,fill:c});
 for(var i=0;i<16;i++){var a=r()*6.28,d=r()*R*.85;s+=E("circle",{cx:cx+Math.cos(a)*d,cy:cy+Math.sin(a)*d*.75,r:R*(.05+r()*.06),fill:"#d7a873","fill-opacity":.8})}
 [[-.32,-.12],[.3,-.16],[.02+r()*.1-.05,.3]].forEach(function(q){s+=E("circle",{cx:cx+q[0]*R+(r()-.5)*R*.12,cy:cy+q[1]*R,r:R*.13,fill:"#2b2440"})});return s}
function poodle(cx,cy,R,seed,col,opt){opt=opt||{};var r=rnd(seed),s="",c=col||"#b07a48",dk=opt.dark?"#4a2e1a":"#94643a";
 if(!opt.noEars)s+=E("ellipse",{cx:cx-R*.85,cy:cy+R*.45,rx:R*.32,ry:R*.62,fill:dk})+E("ellipse",{cx:cx+R*.85,cy:cy+R*.45,rx:R*.32,ry:R*.62,fill:dk});
 s+=E("ellipse",{cx:cx,cy:cy,rx:R,ry:R*.86,fill:c});
 for(var i=0;i<22;i++){var a=r()*6.28,d=R*(.35+r()*.6);s+=E("circle",{cx:cx+Math.cos(a)*d,cy:cy+Math.sin(a)*d*.82,r:R*(.1+r()*.06),fill:"none",stroke:opt.dark?"#6b4429":"#c8955f","stroke-width":2})}
 s+=E("ellipse",{cx:cx,cy:cy+R*.38,rx:R*.42,ry:R*.3,fill:opt.dark?"#7a5033":"#c99a68"});
 if(opt.sleep){s+=E("path",{d:"M"+(cx-R*.42)+" "+(cy-R*.1)+" q"+(R*.12)+" "+(R*.1)+" "+(R*.24)+" 0",stroke:"#1d1a22","stroke-width":3,fill:"none"})+E("path",{d:"M"+(cx+R*.18)+" "+(cy-R*.1)+" q"+(R*.12)+" "+(R*.1)+" "+(R*.24)+" 0",stroke:"#1d1a22","stroke-width":3,fill:"none"})}
 else s+=E("circle",{cx:cx-R*.3,cy:cy-R*.1,r:R*.12,fill:"#1d1a22"})+E("circle",{cx:cx+R*.3,cy:cy-R*.1,r:R*.12,fill:"#1d1a22"});
 s+=E("ellipse",{cx:cx,cy:cy+R*.3,rx:R*.15,ry:R*.12,fill:"#1d1a22"});return s}
var CARDS=[{k:"p",dots:3,ears:1,dark:0,col:"#b07a48"},{k:"m",dots:3,ears:0,dark:0,col:"#b9844f"},{k:"m",dots:3,ears:0,dark:1,col:"#6e4326"},{k:"p",dots:1,ears:1,dark:0,col:"#a9784a",sleep:1},
 {k:"m",dots:3,ears:0,dark:0,col:"#c08b55"},{k:"p",dots:3,ears:1,dark:1,col:"#5a3a22"},{k:"p",dots:3,ears:0,dark:0,col:"#b98552",noEars:1},{k:"m",dots:3,ears:0,dark:0,col:"#ae7a47"}];
var RULES=[
 ["규칙 ① 갈색이고 둥글고 검은 점이 3개면 → 푸들",function(c){return c.dots===3?"p":"m"}],
 ["규칙 ② 양옆에 늘어진 귀가 보이면 → 푸들",function(c){return c.ears?"p":"m"}],
 ["규칙 ③ 귀가 보이면 푸들, 단 색이 진하면 → 머핀",function(c){return c.dark?"m":(c.ears?"p":"m")}],
 ["규칙 ④ ③에 더해, 점이 1개(눈 감음)여도 → 푸들",function(c){return c.dots===1?"p":(c.dark?"m":(c.ears?"p":"m"))}]];
X.rule=function(p){
 var grid=h("div",{class:"mpgrid"}),res=h("div",{class:"res"}),cur=-1,sel=h("div",{class:"btns"});
 var card=CARDS.map(function(c,i){var svg='<svg viewBox="0 0 140 150" aria-hidden="true">'+(c.k==="p"?poodle(70,70,42,i*7+3,c.col,c):muffin(70,64,44,i*11+5,c.col))+"</svg>";
  var el=h("div",{class:"mpcard",html:svg+'<span class="mpl">사진 '+(i+1)+"</span>"});grid.appendChild(el);return el});
 RULES.forEach(function(r,i){sel.appendChild(btn(r[0].split(" ")[0]+" "+r[0].split(" ")[1],function(){cur=i;run()}))});
 sel.appendChild(btn("정답 보기",function(){cur=-2;run()},"ghost"));
 p.append(h("p",{class:"note",text:"사진 8장은 설명용으로 새로 그린 그림입니다. 먼저 눈으로 맞혀 본 뒤, 규칙 버튼을 눌러 규칙이 몇 장을 틀리는지 보세요."}),grid,sel,res);
 function run(){res.innerHTML="";all(".btn",sel).forEach(function(b,i){b.classList.toggle("on",i===cur||(cur===-2&&i===4))});
  if(cur===-2){card.forEach(function(el,i){el.classList.remove("bad","good");el.querySelector(".mpl").textContent=(i+1)+" · "+(CARDS[i].k==="p"?"푸들":"머핀")});
   res.append(verdict("정답: 1·4·6·7은 푸들, 2·3·5·8은 머핀입니다. 사람은 1초면 맞히지만, 어떻게 알았는지 규칙으로 적기는 어렵습니다.",true));return}
  var r=RULES[cur],wrong=0;card.forEach(function(el,i){var g=r[1](CARDS[i]),ok=g===CARDS[i].k;if(!ok)wrong++;el.classList.toggle("bad",!ok);el.classList.toggle("good",ok);
   el.querySelector(".mpl").textContent=(i+1)+" · 규칙 판정: "+(g==="p"?"푸들":"머핀")+(ok?" ✓":" ✗")});
  res.append(h("p",{html:"<b>"+r[0]+"</b>"}),bars([["맞힌 사진",8-wrong,"c2",(8-wrong)+" / 8"],["틀린 사진",wrong,"c1",wrong+" / 8"]],8),
   verdict(wrong?"규칙이 사진 <b>"+wrong+"장</b>을 틀립니다. 빨간 테두리가 반례입니다. 반례를 막으려고 규칙을 하나 더하면, 다음 사진에서 또 반례가 나옵니다.":"이 8장은 모두 맞혔습니다. 하지만 <b>귀를 접고 잠든 초코색 푸들</b> 사진이 새로 들어오면? 규칙 ④는 그 사진을 어떻게 판정할지 손으로 따져 보세요.",!wrong))}
 function all(s,r){return Array.prototype.slice.call(r.querySelectorAll(s))}
};

/* 3 뉴런 하나 */
X.neuron=function(p){
 var res=h("div",{class:"res"}),fsel=h("select",{"aria-label":"활성함수"});
 [["step","계단 함수"],["sigmoid","시그모이드"],["relu","ReLU"]].forEach(function(o){fsel.appendChild(h("option",{value:o[0],text:o[1]}))});
 var x1=slider("x₁ 길이 (표준화)",-2,3,0.1,1,function(v){return fmt(v,1)},run),x2=slider("x₂ 높이 (표준화)",-2,3,0.1,0.5,function(v){return fmt(v,1)},run),
 w1=slider("w₁ 길이의 가중치",-1.5,1.5,0.1,0.8,function(v){return fmt(v,1)},run),w2=slider("w₂ 높이의 가중치",-1.5,1.5,0.1,-0.4,function(v){return fmt(v,1)},run),
 bb=slider("b 편향",-2,2,0.1,-0.3,function(v){return fmt(v,1)},run);fsel.addEventListener("change",run);
 p.append(h("div",{class:"ctls"},[x1.el,x2.el,w1.el,w2.el,bb.el]),h("div",{class:"selrow"},[h("span",{text:"활성함수 φ"}),fsel]),res);[x1,x2,w1,w2,bb].forEach(function(s){s.init()});
 function phi(u){var f=fsel.value;return f==="step"?step(u):f==="sigmoid"?1/(1+Math.exp(-u)):Math.max(0,u)}
 function run(){var u=w1.get()*x1.get()+w2.get()*x2.get()+bb.get(),y=phi(u);res.innerHTML="";
  var W=520,Hh=170,s="",ins=[[x1.get(),w1.get(),"x₁"],[x2.get(),w2.get(),"x₂"]];
  ins.forEach(function(r,i){var yy=50+i*70;s+=E("rect",{x:6,y:yy-20,width:90,height:40,rx:8,fill:"#e0f2f1",stroke:"#0f766e"})+E("text",{x:51,y:yy+5,"text-anchor":"middle","font-size":14,"font-weight":700},r[2]+" = "+fmt(r[0],1));
   s+=E("line",{x1:96,y1:yy,x2:236,y2:85,stroke:r[1]>=0?"#0f766e":"#db2777","stroke-width":1+Math.abs(r[1])*4})+E("text",{x:150,y:yy+(i?18:-8),"font-size":13,fill:"#b45309","font-weight":700},"w = "+fmt(r[1],1))});
  s+=E("circle",{cx:280,cy:85,r:42,fill:"#fff",stroke:"#0f766e","stroke-width":3})+E("text",{x:280,y:82,"text-anchor":"middle","font-size":15,"font-weight":700},"Σ + b")+E("text",{x:280,y:102,"text-anchor":"middle","font-size":13,fill:"#5b6470"},"u = "+fmt(u,2));
  s+=E("line",{x1:322,y1:85,x2:372,y2:85,stroke:"#0f766e","stroke-width":2.5})+E("rect",{x:374,y:60,width:60,height:50,rx:8,fill:"#fff",stroke:"#0f766e","stroke-width":2})+E("text",{x:404,y:90,"text-anchor":"middle","font-size":14,"font-weight":700},"φ");
  s+=E("line",{x1:434,y1:85,x2:460,y2:85,stroke:"#0f766e","stroke-width":2.5})+E("rect",{x:462,y:62,width:54,height:46,rx:8,fill:"#fff7ed",stroke:"#ea580c","stroke-width":2})+E("text",{x:489,y:91,"text-anchor":"middle","font-size":15,"font-weight":800,fill:"#b45309"},fmt(y,fsel.value==="step"?0:2));
  res.append(h("div",{class:"svgbox",html:'<svg viewBox="0 0 '+W+" "+Hh+'" role="img" aria-label="뉴런 하나의 계산 그림">'+s+"</svg>"}),
   h("p",{class:"note",html:"u = "+fmt(w1.get(),1)+" × "+fmt(x1.get(),1)+" + ("+fmt(w2.get(),1)+") × "+fmt(x2.get(),1)+" + ("+fmt(bb.get(),1)+") = <b>"+fmt(u,2)+"</b> → y = φ(u) = <b>"+fmt(y,fsel.value==="step"?0:3)+"</b>"}),
   fsel.value==="step"?verdict(y?"u가 0 이상이라 <b>1(도미라고 판정)</b>을 냅니다.":"u가 0보다 작아 <b>0(도미가 아니라고 판정)</b>을 냅니다.",!!y):verdict("계단 대신 "+(fsel.value==="sigmoid"?"시그모이드는 0~1 사이 값(확신의 정도)":"ReLU는 0 이상 값(세기)")+"을 냅니다. 같은 u라도 활성함수에 따라 출력이 달라집니다.",true))}
 run()};

/* 4 활성함수 도감 */
function erf(x){var t=1/(1+.3275911*Math.abs(x)),y=1-(((((1.061405429*t-1.453152027)*t)+1.421413741)*t-.284496736)*t+.254829592)*t*Math.exp(-x*x);return x>=0?y:-y}
var ACT=[["step","계단",function(u){return step(u)},"#64748b"],["sigmoid","시그모이드",function(u){return 1/(1+Math.exp(-u))},"#0f766e"],["tanh","tanh",function(u){return Math.tanh(u)},"#2563eb"],
 ["relu","ReLU",function(u){return Math.max(0,u)},"#db2777"],["leaky","Leaky ReLU (α=0.1로 크게)",function(u){return Math.max(.1*u,u)},"#ea580c"],["gelu","GELU",function(u){return u*.5*(1+erf(u/Math.SQRT2))},"#7c3aed"],["silu","SiLU(스위시)",function(u){return u/(1+Math.exp(-u))},"#15803d"]];
X.act=function(p){
 var on={step:1,sigmoid:1,relu:1},chips=h("div",{class:"btns"}),res=h("div",{class:"res"});
 ACT.forEach(function(a){var b=btn(a[1],function(){on[a[0]]=!on[a[0]];b.classList.toggle("on",!!on[a[0]]);run()});b.classList.toggle("on",!!on[a[0]]);b.style.borderColor=a[3];chips.appendChild(b)});
 var uu=slider("u (가중합)",-4,4,0.1,0.5,function(v){return fmt(v,1)},run);
 p.append(chips,h("div",{class:"ctls"},[uu.el]),res);uu.init();
 function run(){res.innerHTML="";var W=560,Hh=330,m={l:40,r:12,t:12,b:30},x0=-4,x1=4,y0=-1.2,y1=4,
  Xf=function(v){return m.l+(v-x0)/(x1-x0)*(W-m.l-m.r)},Yf=function(v){return Hh-m.b-(v-y0)/(y1-y0)*(Hh-m.t-m.b)},s="";
  [-4,-2,0,2,4].forEach(function(v){s+=E("line",{x1:Xf(v),x2:Xf(v),y1:m.t,y2:Hh-m.b,stroke:v?"#eef2f6":"#cbd5e1"})+E("text",{x:Xf(v),y:Hh-10,"font-size":11,"text-anchor":"middle",fill:"#5b6470"},v)});
  [-1,0,1,2,3,4].forEach(function(v){s+=E("line",{x1:m.l,x2:W-m.r,y1:Yf(v),y2:Yf(v),stroke:v?"#eef2f6":"#cbd5e1"})+E("text",{x:m.l-6,y:Yf(v)+4,"font-size":11,"text-anchor":"end",fill:"#5b6470"},v)});
  var rows=[],u=uu.get();
  ACT.forEach(function(a){if(!on[a[0]])return;var d="";for(var i=0;i<=160;i++){var x=x0+(x1-x0)*i/160,y=Math.max(y0,Math.min(y1,a[2](x)));d+=(i?"L":"M")+Xf(x).toFixed(1)+" "+Yf(y).toFixed(1)}
   s+=E("path",{d:d,fill:"none",stroke:a[3],"stroke-width":2.6});var yv=a[2](u);s+=E("circle",{cx:Xf(u),cy:Yf(Math.max(y0,Math.min(y1,yv))),r:5,fill:a[3]});rows.push([a[1],fmt(yv,3)])});
  s+=E("line",{x1:Xf(u),x2:Xf(u),y1:m.t,y2:Hh-m.b,stroke:"#ea580c","stroke-dasharray":"4 4"});
  res.append(h("div",{class:"svgbox",html:'<svg class="plot" viewBox="0 0 '+W+" "+Hh+'" role="img" aria-label="활성함수 그래프">'+s+"</svg>"}),
   kv(rows.map(function(r){return [r[0]+"(u = "+fmt(u,1)+")",r[1]]})),
   verdict(u<0?"u가 음수일 때: 계단·ReLU는 0, Leaky ReLU·GELU·SiLU는 0이 아닌 작은 값을 냅니다. 이 작은 값이 2주에 배울 '고칠 신호'를 살려 둡니다.":"u가 양수일 때: ReLU 계열은 u를 거의 그대로, 시그모이드·tanh는 1 근처에서 포화(더 커지지 않음)합니다.",true))}
 run()};

/* 5 단층 퍼셉트론 학습 */
X.train=function(p){
 var tsel=h("select",{"aria-label":"고를 종"}),esel=h("select",{"aria-label":"학습률"}),res=h("div",{class:"res"}),plot=h("div",{class:"svgbox"});
 [["Bream","도미 vs 나머지"],["Pike","강꼬치 vs 나머지"],["Perch","농어 vs 나머지"]].forEach(function(o){tsel.appendChild(h("option",{value:o[0],text:o[1]}))});
 [["0.01","η = 0.01"],["0.1","η = 0.1 (노트북과 같음)"],["1","η = 1"]].forEach(function(o){esel.appendChild(h("option",{value:o[0],text:o[1]}))});esel.value="0.1";
 var st,timer=null;
 function reset(){stop();var y=F.map(function(f){return f.sp===tsel.value?1:0});st={y:y,w:[0,0],b:0,k:0,ep:0,fix:0,lastFix:null,done:false,hi:null};draw("처음 상태: w = (0, 0), b = 0. 아직 직선이 없습니다.")}
 function one(){if(st.done)return;var x=XS[st.k],u=st.w[0]*x[0]+st.w[1]*x[1]+st.b,d=step(u)-st.y[st.k],eta=+esel.value;
  st.w=[st.w[0]-eta*d*x[0],st.w[1]-eta*d*x[1]];st.b=st.b-eta*d;if(d!==0)st.fix++;st.hi=st.k;var msg="물고기 "+st.k+"번("+(KO[F[st.k].sp]||F[st.k].sp)+"): u = "+fmt(u,3)+", ŷ = "+step(u)+", 정답 y = "+st.y[st.k]+" → δ = "+d+(d?" (고침)":" (그대로)");
  st.k++;if(st.k>=F.length){st.ep++;st.lastFix=st.fix;st.k=0;if(st.fix===0||st.ep>=100)st.done=true;st.fix=0}return msg}
 function epoch(){var m;do{m=one()}while(st.k!==0&&!st.done);return m}
 function acc(){var c=0;XS.forEach(function(x,i){if(step(st.w[0]*x[0]+st.w[1]*x[1]+st.b)===st.y[i])c++});return c/F.length}
 function draw(msg){var a=acc(),pos=st.y.reduce(function(s,v){return s+v},0),base=Math.max(pos,F.length-pos)/F.length;
  plot.innerHTML=scatter({X:XS,y:st.y,w:st.w,b:st.b,hi:st.hi,label:"표준화한 길이와 높이 위의 물고기 159마리와 퍼셉트론 직선"});res.innerHTML="";
  res.append(kv([["끝낸 에포크",st.ep],["직전 에포크에서 고친 횟수",st.lastFix==null?"—":st.lastFix],["w₁, w₂",fmt(st.w[0],3)+", "+fmt(st.w[1],3)],["b",fmt(st.b,3)]]),
   bars([["정확도",a,"c2",pct(a)],["기준선(많은 쪽만)",base,"c4",pct(base)]],1),h("p",{class:"note",text:msg||""}),
   st.done?(st.lastFix===0?verdict("<b>"+st.ep+"번째 에포크</b>에서 한 마리도 틀리지 않아 멈췄습니다. 직선 하나로 갈리는 문제입니다.",true):verdict("100 에포크를 돌아도 매번 고칠 물고기가 남습니다. 직선 하나로는 가를 수 없는 문제라 <b>마지막 직선은 정답이 아니라 멈춘 자리</b>입니다."+(a<base?" 정확도가 기준선보다 낮습니다.":""),false)):null)}
 function stop(){if(timer){clearInterval(timer);timer=null;playB.textContent="▶ 재생"}}
 var playB=btn("▶ 재생",function(){if(timer){stop();return}if(st.done)reset();playB.textContent="❚❚ 멈춤";timer=setInterval(function(){var m=epoch();draw(m);if(st.done)stop()},matchMedia("(prefers-reduced-motion:reduce)").matches?0:260)});
 p.append(h("div",{class:"selrow"},[tsel,esel]),h("div",{class:"btns"},[btn("한 마리씩",function(){stop();draw(one())}),btn("한 에포크",function(){stop();draw(epoch())}),playB,btn("처음부터",reset,"ghost")]),plot,res);
 tsel.addEventListener("change",reset);esel.addEventListener("change",reset);reset()};

/* 6 일반화 오류 */
X.gen=function(p){
 var G=D.gen||[],res=h("div",{class:"res"}),plot=h("div",{class:"svgbox"}),bs=h("div",{class:"btns"}),cur=3;
 G.forEach(function(g,i){bs.appendChild(btn("나누기 "+(i+1)+" (시드 "+g.seed+")",function(){cur=i;run()}))});
 p.append(h("p",{class:"note",text:"159마리를 무작위로 학습용 111마리와 시험용 48마리로 나눈 다섯 가지 경우입니다. 숫자는 노트북에서 실제로 돌린 값입니다. 속이 빈 동그라미가 시험용 물고기입니다."}),bs,plot,res);
 function run(){var g=G[cur],te={};g.test.forEach(function(i){te[i]=1});var wr={};g.wrong.forEach(function(i){wr[i]=1});
  Array.prototype.forEach.call(bs.children,function(b,i){b.classList.toggle("on",i===cur)});
  var Xg=F.map(function(f){return [(f.L-g.mu[0])/g.sd[0],(f.H-g.mu[1])/g.sd[1]]}),y=F.map(function(f){return f.sp==="Bream"?1:0});
  plot.innerHTML=scatter({X:Xg,y:y,w:g.w,b:g.b,label:"학습용과 시험용으로 나눈 물고기와 학습된 직선",mark:function(i){if(!te[i])return {r:4.5,op:.55};return wr[i]?{r:8,fill:"#fff",stroke:"#dc2626",sw:3,op:1}:{r:6.5,fill:"#fff",stroke:y[i]?"#db2777":"#0f766e",sw:2.4,op:1}}});
  res.innerHTML="";res.append(kv([["학습용 정확도",pct(g.tr)],["시험용 정확도",pct(g.te)],["시험에서 틀린 물고기",g.wrong.length+"마리"],["직선 ~ 가장 가까운 학습용 물고기",fmt(g.gap,3)]]),
   verdict(g.wrong.length?"학습용은 100%인데 시험용에서 <b>"+g.wrong.length+"마리</b>를 틀렸습니다(빨간 동그라미: "+(KO[F[g.wrong[0]].sp]||"")+"). 직선이 학습용 물고기에 바짝 붙어 멈췄기 때문입니다.":"이번 나누기에서는 시험용도 모두 맞혔습니다. 그래도 직선과 가장 가까운 학습용 물고기의 거리는 "+fmt(g.gap,3)+"로 아주 짧습니다. 조금만 다른 물고기가 오면 틀릴 수 있습니다.",!g.wrong.length))}
 run()};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
