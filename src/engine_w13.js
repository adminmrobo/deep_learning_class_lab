/* 13주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W04)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W13||{};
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
function dbars(rows){var W=560,L=140,R=60,T=10,bh=18,gap=6,s="",H=T*2+rows.length*(bh+gap),X0=function(v){return L+(W-L-R)*v};
 rows.forEach(function(r,i){var y=T+i*(bh+gap);s+=E("text",{x:L-8,y:y+13,"text-anchor":"end","font-size":12,fill:"#334155"},r[0])+E("rect",{x:L,y:y,width:Math.max(1,X0(r[1])-L),height:bh,rx:3,fill:r[2]})+E("text",{x:X0(r[1])+6,y:y+13,"font-size":12,fill:"#0f172a"},fmt(r[1],3))});
 return h("div",{class:"svgbox",html:svg(W,H,s,"정확도 막대")})}







var DG="영일이삼사오육칠팔구";function read4(n){var o="";[[1000,"천"],[100,"백"],[10,"십"],[1,""]].forEach(function(r){var d=Math.floor(n/r[0]);n%=r[0];if(d)o+=(d===1&&r[1]?"":DG[d])+r[1]});return o}
function readK(n){if(n===0)return "영";var hi=Math.floor(n/10000),lo=n%10000;return (hi?(hi===1?"":read4(hi))+"만":"")+read4(lo)}

function mat(M,title,dec){return h("div",{},[h("h4",{text:title}),tbl([""].concat(M[0].map(function(_,j){return "열 "+(j+1)})),M.map(function(r,i){return ["줄 "+(i+1)].concat(r.map(function(v){return fmt(v,dec==null?3:dec)}))}))])}
function heat(M,rl,cl,title){var cs=44,L=60,T=28,s="";cl.forEach(function(c,j){s+=E("text",{x:L+j*cs+cs/2,y:T-8,"text-anchor":"middle","font-size":12,fill:"#334155"},c)});
 M.forEach(function(r,i){s+=E("text",{x:L-8,y:T+i*cs+cs/2+4,"text-anchor":"end","font-size":12,fill:"#334155"},rl[i]);r.forEach(function(v,j){s+=E("rect",{x:L+j*cs,y:T+i*cs,width:cs-2,height:cs-2,rx:4,fill:"rgba(15,118,110,"+(0.06+0.94*v)+")"})+E("text",{x:L+j*cs+cs/2-1,y:T+i*cs+cs/2+4,"text-anchor":"middle","font-size":11,fill:v>0.5?"#fff":"#0f172a"},fmt(v,2))})});
 return h("div",{},[h("h4",{text:title}),h("div",{class:"svgbox",html:svg(L+cl.length*cs+10,T+M.length*cs+10,s,title)})])}
var WORDS=["도미","큼","무거움"];
X.qkv=function(p){var Q=D.qkv.Q,K=D.qkv.K,V=D.qkv.V,scale=true,box=h("div",{}),b=btn("√d로 나누기 켜짐 — 눌러서 끄기",function(){scale=!scale;b.textContent=scale?"√d로 나누기 켜짐 — 눌러서 끄기":"√d로 나누기 꺼짐 — 눌러서 켜기";run()});
 p.append(h("div",{class:"two"},[mat(Q,"Q = XW_Q (질문)",0),mat(K,"K = XW_K (열쇠)",0),mat(V,"V = XW_V (내용)",0)]),b,box);
 function run(){var S=Q.map(function(q){return K.map(function(k){return (q[0]*k[0]+q[1]*k[1])/(scale?Math.SQRT2:1)})}),A=S.map(function(r){var m=Math.max.apply(null,r),e=r.map(function(v){return Math.exp(v-m)}),z=e.reduce(function(a,b){return a+b});return e.map(function(v){return v/z})}),
  Z=A.map(function(a){return [0,1].map(function(c){return a[0]*V[0][c]+a[1]*V[1][c]+a[2]*V[2][c]})});
  box.innerHTML="";box.append(h("div",{class:"two"},[heat(A,WORDS,WORDS,"비율 A = softmax(QKᵀ"+(scale?"/√2":"")+") — 줄 = 묻는 단어"),mat(Z,"출력 Z = AV")]),
   verdict(scale?"'무거움'(줄 3)은 '무거움' 자신에게 "+fmt(A[2][2],2)+", '큼'에 "+fmt(A[2][1],2)+"의 비율을 줍니다. 단어마다 문장 속 다른 단어를 비율로 섞어 새 표현(Z)을 만듭니다.":"√d로 나누지 않으면 점수가 커져 비율이 한쪽으로 쏠립니다(무거움→무거움 "+fmt(A[2][2],2)+"). 차원이 크면 더 심해져 기울기가 작아집니다. 그래서 √d로 나눕니다.",scale))}run()};
X.order=function(p){var PE=D.PE,s="",cs=22,L=40,T=24;PE.forEach(function(r,i){s+=E("text",{x:L-6,y:T+i*cs+cs/2+4,"text-anchor":"end","font-size":11,fill:"#334155"},i);r.forEach(function(v,j){s+=E("rect",{x:L+j*cs,y:T+i*cs,width:cs-1,height:cs-1,fill:v>=0?"rgba(234,88,12,"+Math.abs(v)+")":"rgba(37,99,235,"+Math.abs(v)+")"})})});
 s+=E("text",{x:L,y:14,"font-size":11,fill:"#334155"},"차원 → (짝수 sin, 홀수 cos)");
 p.append(kv([["단어 순서를 섞으면 출력도 똑같이 섞일 뿐","예(True)"],["위치 표시를 더하면 섞인 문장은 다른 출력","예(True)"]]),h("div",{class:"svgbox",html:svg(L+16*cs+10,T+12*cs+10,s,"위치 표시 무늬")}),
  h("p",{class:"note",text:"자리 0~11(세로) × 16차원(가로)의 위치 표시. 주황 +, 파랑 −. 앞 차원은 빠르게, 뒤 차원은 천천히 바뀝니다."}),
  verdict("셀프 어텐션은 모든 단어 쌍을 한꺼번에 보므로 순서를 모릅니다. 자리마다 다른 사인·코사인 무늬를 더해 '몇 번째인지'를 알려 줍니다. 7단계에서 이것을 빼면 어떻게 되는지 봅니다.",true))};
X.multihead=function(p){var sd=slider("모델 차원 d",16,1024,16,64,String,run),sh=slider("머리 수 h",1,16,1,4,String,run),box=h("div",{});p.append(h("div",{class:"ctls"},[sd.el,sh.el]),box);sd.init();sh.init();
 function run(){var d=sd.get(),hh=sh.get(),ok=d%hh===0;box.innerHTML="";box.append(kv([["머리마다 차원",ok?String(d/hh):"나누어떨어지지 않음"],["매개변수 4d² + 4d",(4*d*d+4*d).toLocaleString()],["머리 수와 매개변수","머리를 늘려도 그대로"]]),
  verdict(ok?"d = "+d+"를 머리 "+hh+"개로 나누면 머리마다 "+(d/hh)+"차원씩 따로 주의합니다. 머리를 늘려도 전체 매개변수는 같고, 여러 관점(예: 앞 단어, 같은 종류의 단어)을 나란히 봅니다.":"d가 머리 수로 나누어떨어져야 합니다.",ok))}run()};
X.layer=function(p){var parts=[["입력 x (임베딩 + 위치)","#e2e8f0",""],["멀티헤드 셀프 어텐션","#ccfbf1","16,640"],["더하기(지름길) + 층 정규화","#fef3c7","128"],["앞먹임 MLP 64 → 128 → 64","#dbeafe","16,576"],["더하기(지름길) + 층 정규화","#fef3c7","128"],["출력 (같은 모양)","#e2e8f0",""]],W=420,s="",y=6;
 parts.forEach(function(r,i){s+=E("rect",{x:60,y:y,width:300,height:38,rx:8,fill:r[1],stroke:"#94a3b8"})+E("text",{x:210,y:y+24,"text-anchor":"middle","font-size":13,fill:"#0f172a"},r[0])+(r[2]?E("text",{x:370,y:y+24,"font-size":11,fill:"#475569"},r[2]):"");if(i<parts.length-1)s+=E("line",{x1:210,x2:210,y1:y+38,y2:y+50,stroke:"#64748b","marker-end":""});y+=50});
 s+=E("path",{d:"M60 25 C20 25 20 140 60 140",fill:"none",stroke:"#ea580c","stroke-dasharray":"4 3"})+E("path",{d:"M60 140 C20 140 20 240 60 240",fill:"none",stroke:"#ea580c","stroke-dasharray":"4 3"});
 p.append(h("div",{class:"svgbox",html:svg(W,y+4,s,"인코더 층 구조")}),kv([["직접 조립","33,472"],["파이토치 TransformerEncoderLayer","33,472"]]),
  verdict("주황 점선이 지름길(9주 잔차)입니다. 층 하나 = 주의(단어끼리 정보 교환) + 앞먹임(단어마다 따로 생각), 그 사이마다 지름길과 정규화. 이 층을 여러 개 쌓으면 트랜스포머 인코더입니다.",true))};
X.data=function(p){var inp=h("input",{type:"number",min:0,max:999999,value:305,style:"width:200px;font:inherit;padding:8px;border:1px solid #cbd5e1;border-radius:8px","aria-label":"숫자 입력"}),box=h("div",{});p.append(inp,box);inp.addEventListener("input",run);
 function run(){var n=Math.max(0,Math.min(999999,Math.floor(+inp.value||0))),r=readK(n),rv=+String(n).split("").reverse().join("");box.innerHTML="";box.append(kv([["읽기",r],["숫자를 뒤집으면 ("+rv+")",readK(rv)]]),verdict("같은 숫자 글자라도 순서가 바뀌면 읽기가 완전히 달라집니다. 순서를 모르는 모델은 이 둘을 구별할 수 없습니다.",true))}run()};
X.transformer=function(p){var R=D.R_tf,G=D.gru,rows=[];["2","3","4","5","6"].forEach(function(k){rows.push([k+"자리 12주 GRU+어텐션",G[k],"#94a3b8"]);rows.push([k+"자리 트랜스포머",R[k],"#0f766e"])});
 var hb=h("div",{style:"display:flex;flex-wrap:wrap;gap:10px"}),dg="305207".split("");D.heads.forEach(function(Hm,i){hb.appendChild(heat(Hm,dg,dg,"머리 "+(i+1)))});
 p.append(dbars(rows),kv([["트랜스포머 학습 시간",fmt(D.sec[0],0)+"초"],["매개변수",D.nparam]]),h("h4",{text:"인코더 1층 머리 4개의 셀프 어텐션 비율 — 입력 305207 (줄 = 묻는 자리)"}),hb,
  verdict("순서대로 읽지 않고 숫자 여섯 개가 서로를 한꺼번에 보는 트랜스포머도 6자리에서 "+fmt(R["6"],3)+"를 맞혔습니다. 머리마다 보는 무늬가 다릅니다 — 머리 2·4는 두 개의 0이 서로를 보고, 머리 3은 여러 자리가 첫 숫자 3을 봅니다.",true))};
X.nopos=function(p){var R=D.R_tf,N=D.R_np,rows=[];["2","3","4","5","6"].forEach(function(k){rows.push([k+"자리 위치 있음",R[k],"#0f766e"]);rows.push([k+"자리 위치 없음",N[k],"#ea580c"])});
 p.append(dbars(rows),tbl(["숫자","정답","위치 있음","위치 없음"],D.ex.map(function(e){return [e[0],e[1],e[2]===e[1]?e[2]:"<b style='color:#c2410c'>"+e[2]+"</b>",e[3]===e[1]?e[3]:"<b style='color:#c2410c'>"+e[3]+"</b>"]})),
  verdict("위치 표시를 빼면 트랜스포머는 입력 숫자를 '주머니'로만 봅니다. 305와 503은 같은 재료라 구별할 수 없고, 자리가 많아질수록 거의 맞히지 못합니다. 순서는 위치 표시 하나에 달려 있습니다.",false))};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
