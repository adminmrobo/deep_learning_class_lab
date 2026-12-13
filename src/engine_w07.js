/* 7주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W04)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W07||{};
function h(tag,attrs,kids){var e=document.createElement(tag);if(attrs)for(var k in attrs){if(k==="html")e.innerHTML=attrs[k];else if(k==="text")e.textContent=attrs[k];else if(k.slice(0,2)==="on")e.addEventListener(k.slice(2),attrs[k]);else e.setAttribute(k,attrs[k]);}
 (kids||[]).forEach(function(c){if(c!=null)e.appendChild(typeof c==="string"?document.createTextNode(c):c)});return e}
function fmt(x,d){d=d==null?2:d;if(!isFinite(x))return "∞";var v=(Math.round(x*Math.pow(10,d))/Math.pow(10,d)).toFixed(d);return /^-0\.?0*$/.test(v)?v.slice(1):v}
function sci(x){if(!isFinite(x))return "∞";if(x===0)return "0";var e=Math.floor(Math.log10(Math.abs(x)));if(e>=-2&&e<4)return fmt(x,e<0?4:3);return (x/Math.pow(10,e)).toFixed(2)+"×10^"+e}
function slider(label,min,max,step,val,show,cb){var out=h("output",{}),inp=h("input",{type:"range",min:min,max:max,step:step,value:val,"aria-label":label});
 var w=h("label",{class:"ctl"},[h("span",{class:"ctl-l",text:label}),inp,out]);function upd(){out.textContent=show(+inp.value);cb&&cb()}inp.addEventListener("input",upd);
 return {el:w,get:function(){return +inp.value},set:function(v){inp.value=v;upd()},init:function(){out.textContent=show(+inp.value)}}}
function btn(label,cb,cls){return h("button",{type:"button",class:"btn"+(cls?" "+cls:""),onclick:cb,text:label})}
function verdict(txt,ok){return h("p",{class:"verdict "+(ok?"ok":"warn"),html:txt,"aria-live":"polite"})}
function kv(pairs){return h("div",{class:"kv"},pairs.map(function(p){return h("div",{},[h("span",{text:p[0]}),h("b",{text:p[1]})])}))}
function E(n,a,inner){var s="<"+n;for(var k in a)s+=" "+k+'="'+a[k]+'"';return s+(inner==null?"/>":">"+inner+"</"+n+">")}
function svg(W,H,inner,label){return '<svg class="plot" viewBox="0 0 '+W+" "+H+'" role="img" aria-label="'+label+'">'+inner+"</svg>"}
function tbl(head,rows){return h("table",{class:"tbl"},[h("tr",{},head.map(function(x){return h("th",{html:x})}))].concat(rows.map(function(r){return h("tr",{},r.map(function(x){return h("td",{html:String(x)})}))})))}
function tk(t){var e=Math.round(Math.log10(t));return e>=-2&&e<=3?String(+t.toPrecision(1)):"10^"+e}
var COL=["#0f766e","#ea580c","#2563eb","#9333ea","#64748b"];
/* 선 그래프: series=[[이름,[값...],색]], log=true면 세로축 로그 */
function lines(series,o){o=o||{};var W=560,H=o.H||260,L=58,R=12,T=24,B=36,n=0,lo=Infinity,hi=-Infinity;
 series.forEach(function(s){n=Math.max(n,s[1].length);s[1].forEach(function(v){if(isFinite(v)&&(!o.log||v>0)){lo=Math.min(lo,v);hi=Math.max(hi,v)}})});
 if(o.lo!=null)lo=o.lo;if(o.hi!=null)hi=o.hi;var f=o.log?function(v){return Math.log10(Math.max(v,1e-12))}:function(v){return v};var a=f(lo),b=f(hi);if(b-a<1e-9)b=a+1;
 var X=function(i){return L+(W-L-R)*(n<=1?0:i/(n-1))},Y=function(v){return T+(H-T-B)*(1-(Math.min(Math.max(f(v),a),b)-a)/(b-a))},g="";
 var ticks=o.log?(function(){var t=[];for(var e=Math.ceil(a);e<=Math.floor(b);e++)t.push(Math.pow(10,e));return t})():[lo,(lo+hi)/2,hi];
 ticks.forEach(function(t){g+=E("line",{x1:L,x2:W-R,y1:Y(t),y2:Y(t),stroke:"#e2e8f0"})+E("text",{x:L-6,y:Y(t)+4,"text-anchor":"end","font-size":11,fill:"#64748b"},o.log?tk(t):fmt(t,o.dec==null?2:o.dec))});
 (o.xt||[1,Math.round(n/2),n]).forEach(function(t){g+=E("text",{x:X(t-1),y:H-B+16,"text-anchor":"middle","font-size":11,fill:"#64748b"},t)});
 g+=E("text",{x:(L+W-R)/2,y:H-4,"text-anchor":"middle","font-size":12,fill:"#334155"},o.xl||"에포크")+E("text",{x:L+6,y:T+12,"font-size":12,fill:"#334155"},o.yl||"");
 if(o.base!=null)g+=E("line",{x1:L,x2:W-R,y1:Y(o.base),y2:Y(o.base),stroke:"#94a3b8","stroke-dasharray":"4 4"})+E("text",{x:W-R-4,y:Y(o.base)-4,"text-anchor":"end","font-size":11,fill:"#64748b"},o.basel||"기준선");
 series.forEach(function(s){var d="";s[1].forEach(function(v,i){if(!isFinite(v))return;d+=(d?"L":"M")+X(i).toFixed(1)+" "+Y(v).toFixed(1)});g+=E("path",{d:d,fill:"none",stroke:s[2],"stroke-width":s[3]||2.4})});
 var lg=series.map(function(s){return '<span style="background:'+s[2]+'"></span>'+s[0]}).join(" ");
 return h("div",{},[h("div",{class:"svgbox",html:svg(W,H,g,o.label||"선 그래프")}),h("p",{class:"legend",html:lg})])}
function ystats(){var x=D.x,y=D.y,n=x.length,mx=0,sx=0;x.forEach(function(v){mx+=v});mx/=n;x.forEach(function(v){sx+=(v-mx)*(v-mx)});sx=Math.sqrt(sx/n);
 return {n:n,mx:mx,sx:sx,xs:x.map(function(v){return (v-mx)/sx}),y:y}}
function J(xx,y,w,b){var s=0;for(var i=0;i<y.length;i++){var e=w*xx[i]+b-y[i];s+=e*e}return s/y.length}
function grad(xx,y,w,b){var gw=0,gb=0;for(var i=0;i<y.length;i++){var e=w*xx[i]+b-y[i];gw+=e*xx[i];gb+=e}return [2*gw/y.length,2*gb/y.length]}
function fit(xx,y){var n=y.length,mx=0,my=0,sxx=0,sxy=0;for(var i=0;i<n;i++){mx+=xx[i];my+=y[i]}mx/=n;my/=n;for(i=0;i<n;i++){sxx+=(xx[i]-mx)*(xx[i]-mx);sxy+=(xx[i]-mx)*(y[i]-my)}var w=sxy/sxx;return [w,my-w*mx]}
var X={};
function grid(vals,n,size,opt){opt=opt||{};var cs=size/n,s="",mx=opt.max||Math.max.apply(null,vals.map(Math.abs))||1;
 for(var i=0;i<vals.length;i++){var v=vals[i],r=Math.floor(i/n),c=i%n,f;
  if(opt.signed){var a=Math.min(1,Math.abs(v)/mx);f=v>=0?"rgba(234,88,12,"+a+")":"rgba(37,99,235,"+a+")"}else{var g=Math.round(255-Math.min(1,Math.max(0,v)/mx)*255);f="rgb("+g+","+g+","+g+")"}
  s+=E("rect",{x:c*cs,y:r*cs,width:cs,height:cs,fill:f,stroke:"#e2e8f0","stroke-width":0.6});
  if(opt.text)s+=E("text",{x:c*cs+cs/2,y:r*cs+cs/2+4,"text-anchor":"middle","font-size":Math.min(12,cs*0.38),fill:opt.signed?"#0f172a":(v/mx>0.55?"#fff":"#0f172a")},opt.dec?fmt(v,opt.dec):Math.round(v))}
 if(opt.box)s+=E("rect",{x:opt.box[1]*cs,y:opt.box[0]*cs,width:opt.box[2]*cs,height:opt.box[2]*cs,fill:"none",stroke:"#16a34a","stroke-width":3});
 return '<svg viewBox="0 0 '+size+" "+size+'" width="'+size+'" style="max-width:100%;height:auto;shape-rendering:crispEdges" role="img" aria-label="'+(opt.label||"격자 그림")+'">'+s+"</svg>"}
function conv(px,k,pad){var n=8,K=3,P=pad?1:0,N=n+2*P-K+1,o=[];for(var i=0;i<N;i++)for(var j=0;j<N;j++){var z=0;for(var m=0;m<K;m++)for(var q=0;q<K;q++){var r=i+m-P,c=j+q-P;if(r>=0&&r<n&&c>=0&&c<n)z+=px[r*n+c]*k[m][q]}o.push(z)}return o}
function dbars(rows){var W=560,L=90,R=60,T=10,bh=18,gap=6,s="",H=T*2+rows.length*(bh+gap),X0=function(v){return L+(W-L-R)*v};
 rows.forEach(function(r,i){var y=T+i*(bh+gap);s+=E("text",{x:L-8,y:y+13,"text-anchor":"end","font-size":12,fill:"#334155"},r[0])+E("rect",{x:L,y:y,width:Math.max(1,X0(r[1])-L),height:bh,rx:3,fill:r[2]})+E("text",{x:X0(r[1])+6,y:y+13,"font-size":12,fill:"#0f172a"},fmt(r[1],3))});
 return h("div",{class:"svgbox",html:svg(W,H,s,"정확도 막대")})}


function qmap(str,n,size,label){return grid(str.split("").map(Number),n,size,{max:9,label:label||"특징 지도"})}
var SH=[-8,-4,0,4,8];

/* 1 8×8 → 32×32 */
X.data32=function(p){var box=h("div",{style:"display:flex;flex-wrap:wrap;gap:16px"});
 D.small.forEach(function(r){box.appendChild(h("div",{style:"text-align:center;font-size:.85rem;color:#475569",html:grid(r[1],8,72,{max:16,label:"8×8"})+" → "+grid(r[2],32,144,{max:16,label:"32×32"})+"<br>정답 "+r[0]}))});
 p.append(box,verdict("8×8 손글씨를 이웃 픽셀 사이를 부드럽게 채워(쌍선형 보간) 32×32로 키웠습니다. 픽셀은 16배 많아졌지만 <b>담긴 정보는 그대로 8×8</b>입니다. 진짜 MNIST(28×28)는 처음부터 세밀하게 찍은 사진입니다.",true))};

/* 2 LeNet-5 구조도 */
var LAY=[["입력","32×32×1",0,"손글씨 사진 한 장"],["C1","28×28×6",156,"5×5 필터 6장: (5·5·1 + 1)·6 = 156"],["S2","14×14×6",0,"2×2 풀링 — 매개변수 없음"],["C3","10×10×16",2416,"5×5×6 필터 16장: (5·5·6 + 1)·16 = 2,416"],["S4","5×5×16",0,"2×2 풀링"],["C5","1×1×120",48120,"5×5×16 필터 120장: (5·5·16 + 1)·120 = 48,120 — 출력 1×1이라 사실상 완전연결"],["F6","84",10164,"Dense: (120 + 1)·84 = 10,164"],["OUT","10",850,"Dense: (84 + 1)·10 = 850 → 소프트맥스"]];
X.lenet=function(p){var cur=5,res=h("div",{class:"res"});p.append(res);
 function run(){var W=620,H=200,s="",x=10,tot=61706;LAY.forEach(function(l,i){var dims=l[1].split("×").map(Number),side=dims.length>1?Math.max(14,Math.min(110,dims[0]*3.4)):Math.max(14,Math.min(110,dims[0]*0.9)),depth=dims.length>2?Math.min(26,dims[2]*1.6+4):6,y=100-side/2,c=i===cur?"#ea580c":i%2&&i<5?"#94a3b8":"#0f766e";
  for(var d=Math.min(4,Math.ceil(depth/6));d>=0;d--)s+=E("rect",{x:x+d*4,y:y-d*4,width:dims.length>1?side:12,height:side,fill:"#fff",stroke:c,"stroke-width":i===cur?2.4:1.2,"data-i":i,style:"cursor:pointer"});
  s+=E("text",{x:x+6,y:178,"font-size":12,fill:"#0f172a","font-weight":i===cur?"700":"400"},l[0])+E("text",{x:x+6,y:194,"font-size":10,fill:"#64748b"},l[1]);x+=dims.length>1?side+34:40});
  var box=h("div",{class:"svgbox",html:svg(W,H,s,"LeNet-5 구조도")});box.addEventListener("click",function(e){var i=e.target.getAttribute&&e.target.getAttribute("data-i");if(i!=null){cur=+i;run()}});
  var l=LAY[cur];res.innerHTML="";res.append(box,h("div",{class:"btns"},LAY.map(function(L,i){var b=btn(L[0],function(){cur=i;run()});if(i===cur)b.classList.add("on");return b})),
   kv([["층",l[0]],["출력 모양",l[1]],["매개변수",l[2].toLocaleString()],["전체 중 비율",fmt(l[2]/tot*100,1)+"%"]]),verdict(l[3]+(cur===5?" — 전체 61,706개의 78%가 이 층에 있습니다.":""),true))}
 run()};

/* 3 학습 곡선 */
X.train=function(p){var H=D.H,k=["1998년식 (tanh · 평균 풀링)","요즘식 (ReLU · 최대 풀링)"];
 p.append(lines(k.map(function(n,i){return [n+" 검증",H[n].val_accuracy,COL[i]]}).concat(k.map(function(n,i){return [n+" 학습",H[n].accuracy,COL[i],1]})),{yl:"정확도",lo:0,hi:1,xt:[1,20,40,64],label:"LeNet-5 학습 곡선"}),
  verdict("두 설정 모두 검증 정확도 0.95 안팎에서 조기 종료로 멈췄습니다(64·36에포크). 요즘식(ReLU)은 더 빨리 올라가지만 이 작은 데이터에서 최종 성적은 비슷합니다(시험 0.952 대 0.942).",true))};

/* 4 세 모델 비교 */
X.compare=function(p){var T=D.table,names=Object.keys(T),rows=[],c={"MLP":"#94a3b8","6주식 작은 CNN":"#2563eb","LeNet-5":"#0f766e"};
 SH.forEach(function(d,j){names.forEach(function(n){rows.push([(d>0?"+":"")+d+" "+n.replace("6주식 작은 ","작은 "),T[n][j+1],c[n]])})});
 p.append(kv(names.map(function(n){return [n+" 매개변수",T[n][0].toLocaleString()]})),dbars(rows),
  verdict("옮기지 않은 사진에서는 셋 다 0.94~0.95입니다. 4픽셀(원래 사진의 1픽셀) 옮기면 LeNet-5가 0.53으로 가장 덜 무너지지만, 8픽셀이면 셋 다 찍기 수준입니다. 학습용 300장으로는 구조의 장점이 충분히 드러나지 않습니다.",false))};

/* 5 데이터를 늘리면 */
X.more=function(p){var G=D.grow;p.append(dbars([["MLP 300장",G["MLP|300"],"#cbd5e1"],["MLP 700장",G["MLP|700"],"#94a3b8"],["LeNet 300장",G["LeNet-5|300"],"#99f6e4"],["LeNet 700장",G["LeNet-5|700"],"#0f766e"]]),
  kv([["MLP 늘어난 폭",(G["MLP|700"]-G["MLP|300"]>=0?"+":"")+fmt(G["MLP|700"]-G["MLP|300"],3)],["LeNet-5 늘어난 폭","+"+fmt(G["LeNet-5|700"]-G["LeNet-5|300"],3)]]),
  verdict("학습용을 300 → 700장으로 늘리자 MLP는 +0.008, LeNet-5는 <b>+0.032</b> 좋아져 0.974가 되었습니다. 가중치가 많고 구조가 깊은 모델일수록 데이터를 더 많이 먹고 더 크게 자랍니다.",true))};

/* 6 특징 지도 */
X.maps=function(p){var cur=0,res=h("div",{class:"res"}),bs=h("div",{class:"btns"});
 D.samples.forEach(function(s,i){bs.appendChild(btn("사진 "+(i+1)+" (정답 "+s.t+", 판정 "+s.p+")",function(){cur=i;run()}))});p.append(bs,res);
 function run(){Array.prototype.forEach.call(bs.children,function(b,i){b.classList.toggle("on",i===cur)});var S=D.samples[cur];
  var c1=h("div",{style:"display:flex;flex-wrap:wrap;gap:6px"}),c3=h("div",{style:"display:flex;flex-wrap:wrap;gap:4px"});
  S.c1.forEach(function(m,k){c1.appendChild(h("div",{style:"font-size:.75rem;text-align:center;color:#64748b",html:qmap(m,28,84)+"<br>C1-"+k}))});
  S.c3.forEach(function(m,k){c3.appendChild(h("div",{style:"font-size:.7rem;text-align:center;color:#64748b",html:qmap(m,10,50)+"<br>"+k}))});
  var mx=Math.max.apply(null,S.c5),c5="";S.c5.forEach(function(v,i){c5+=E("rect",{x:i*4.6,y:60-Math.max(0,v)/mx*58,width:3.6,height:Math.max(0,v)/mx*58,fill:"#0f766e"})});
  res.innerHTML="";res.append(h("div",{html:"<h4>입력 32×32</h4>"+grid(S.img,32,128,{max:16,label:"입력"})}),h("h4",{text:"C1 특징 지도 6장 (28×28)"}),c1,h("h4",{text:"C3 특징 지도 16장 (10×10)"}),c3,
   h("h4",{text:"C5 — 사진 전체를 요약한 숫자 120개"}),h("div",{class:"svgbox",html:svg(560,64,c5,"C5 120개 값")}),
   verdict("층을 지날수록 지도는 작아지고(28 → 10 → 1) 장수는 늘어납니다(6 → 16 → 120). C1은 획의 경계를, C3는 그 조합을 보고, C5는 사진 전체를 120개 숫자로 요약합니다. 사진 1은 정답 5를 9로 잘못 판정한 예입니다.",S.t===S.p))}
 run()};

/* 7 확신 문턱 */
X.errors=function(p){var C=D.C,conf=D.conf,ok=D.ok,res=h("div",{class:"res"}),th=slider("자동 판정 확신 문턱",0.3,0.99,0.01,0.8,function(v){return fmt(v,2)},run);
 var W=420,L=40,T=34,cs=34,s="",mx=0;C.forEach(function(r,i){r.forEach(function(v,j){if(i!==j)mx=Math.max(mx,v)})});
 for(var i=0;i<10;i++){s+=E("text",{x:L-10,y:T+i*cs+cs/2+4,"text-anchor":"end","font-size":12,fill:"#334155"},i)+E("text",{x:L+i*cs+cs/2,y:T-8,"text-anchor":"middle","font-size":12,fill:"#334155"},i);
  for(var j=0;j<10;j++){var v=C[i][j],f=i===j?"rgba(15,118,110,"+(0.15+0.85*v/110)+")":v?"rgba(234,88,12,"+(0.2+0.8*v/mx)+")":"#f8fafc";s+=E("rect",{x:L+j*cs,y:T+i*cs,width:cs-2,height:cs-2,rx:3,fill:f})+(v?E("text",{x:L+j*cs+cs/2-1,y:T+i*cs+cs/2+4,"text-anchor":"middle","font-size":11,fill:i===j?"#fff":"#0f172a"},v):"")}}
 p.append(h("div",{class:"svgbox",html:svg(W,T+10*cs+10,s,"LeNet-5 혼동 행렬")}),h("div",{class:"ctls"},[th.el]),res);th.init();
 function run(){var t0=th.get(),n=conf.length,keep=0,good=0;for(var i=0;i<n;i++)if(conf[i]>=t0){keep++;if(ok[i]==="1")good++}
  res.innerHTML="";res.append(kv([["자동 판정 비율",fmt(keep/n,3)],["자동 판정 정확도",fmt(good/Math.max(1,keep),3)],["사람에게 넘기는 장수",(n-keep)+"장"],["자동 판정 중 틀린 장수",(keep-good)+"장"]]),
   verdict("문턱을 올리면 기계가 맡는 비율은 줄지만, 맡은 것의 정확도는 올라갑니다. 0.95면 77.9%를 자동 처리하며 정확도 0.994입니다. 1990년대 수표 인식기도 이렇게 자신 없는 수표는 사람에게 넘겼습니다.",true))}
 run()};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
