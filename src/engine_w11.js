/* 11주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W04)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W11||{};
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






function rm(p,q){var s=0;for(var i=0;i<p.length;i++)s+=(p[i]-q[i])*(p[i]-q[i]);return Math.sqrt(s/p.length)}
function testSeries(){return D.y.slice(D.split)}
X.step=function(p){var sx=slider("입력 가중치 w_x",0,2,0.1,0.8,function(v){return fmt(v,1)},run),sh=slider("기억 가중치 w_h",0,1.5,0.05,0.5,function(v){return fmt(v,2)},run),box=h("div",{});p.append(h("div",{class:"ctls"},[sx.el,sh.el]),box);sx.init();sh.init();
 function run(){var wx=sx.get(),wh=sh.get(),hh=0,H=[];for(var t=1;t<=12;t++){hh=Math.tanh(wx*(t===1?1:0)+wh*hh);H.push(hh)}
  box.innerHTML="";box.append(lines([["기억 h_t",H,"#0f766e",3]],{yl:"h",lo:0,hi:1,xt:[1,4,8,12],xl:"날(t) — 첫날만 입력 1",H:220,label:"기억이 시간에 따라 바래는 모습"}),kv([["t=1",fmt(H[0],4)],["t=2",fmt(H[1],4)],["t=5",fmt(H[4],4)],["t=12",fmt(H[11],5)]]),
   verdict(wh<0.9?"첫날 신호가 날마다 w_h와 tanh를 곱하며 빠르게 바랩니다. 5일 뒤 "+fmt(H[4],4)+" — 오래 기억하려면 w_h가 1에 가까워야 합니다.":"w_h가 1 가까이 크면 기억이 오래 남습니다. 하지만 학습 중 이런 값을 안정적으로 유지하기 어렵습니다 — LSTM이 문(gate)으로 이 문제를 풉니다.",wh>=0.9))}run()};
X.data=function(p){var y=D.y,sp=D.split,base=D.base,t=testSeries(),names=Object.keys(base),c=["#94a3b8","#f59e0b","#2563eb"];
 var full=y.map(function(v){return v}),ser=[["실제 승객 수",full,"#0f172a",2]];names.forEach(function(n,i){ser.push([n,new Array(sp).fill(NaN).concat(base[n]),c[i]])});
 p.append(lines(ser,{yl:"승객(천 명)",lo:100,hi:650,dec:0,xt:[1,60,sp,y.length],xl:"달 (1949-01부터)",label:"항공 승객과 기준선"}),
  tbl(["기준선","시험 RMSE(천 명)","평균 % 오차"],names.map(function(n){var e=0;for(var i=0;i<t.length;i++)e+=Math.abs(base[n][i]-t[i])/t[i];return [n,fmt(rm(base[n],t),1),fmt(e/t.length*100,1)+"%"]})),
  verdict("1949년부터 매년 늘고, 여름마다 솟는 계절 무늬가 있습니다. '작년 같은 달 × 1년 성장률' 같은 간단한 기준선이 이미 꽤 잘 맞힙니다. 신경망은 이 기준선을 넘어야 의미가 있습니다.",true))};
function predChart(p,keys){var t=testSeries(),c={"창 회귀":"#64748b","SimpleRNN":"#f59e0b","LSTM":"#0f766e","GRU":"#2563eb","작년 같은 달 × 성장률":"#9333ea"};
 var ser=[["실제",t,"#0f172a",3]];keys.forEach(function(k){ser.push([k,D.P[k]||D.base[k],c[k]||"#999"])});
 p.append(lines(ser,{yl:"승객(천 명)",lo:300,hi:650,dec:0,xt:[1,12,23],xl:"시험 달 (1959-01부터)",label:"시험 기간 예측"}))}
X.window=function(p){predChart(p,["창 회귀","작년 같은 달 × 성장률"]);var t=testSeries();p.append(kv([["창 회귀 RMSE",fmt(rm(D.P["창 회귀"],t),1)],["기준선 RMSE",fmt(rm(D.base["작년 같은 달 × 성장률"],t),1)]]),
 verdict("지난 12달을 펴서 일차식으로 섞는 창 회귀도 계절 무늬를 따라갑니다. 다만 '어느 달이 먼저인지'는 자리로만 알 뿐, 순서를 따라 기억을 쌓지는 않습니다.",true))};
X.rnn=function(p){var t=testSeries(),k=["SimpleRNN","LSTM","GRU","창 회귀"];predChart(p,["SimpleRNN","LSTM","GRU","창 회귀"]);
 var rows=k.map(function(n){return [n,Math.min(1,rm(D.P[n],t)/100),n==="창 회귀"?"#0f766e":"#f59e0b"]}).concat([["기준선(성장률)",rm(D.base["작년 같은 달 × 성장률"],t)/100,"#9333ea"]]);
 p.append(dbars(rows),h("p",{class:"note",text:"막대 길이 = 시험 RMSE ÷ 100 (짧을수록 좋음) · 값: "+k.map(function(n){return n+" "+fmt(rm(D.P[n],t),1)}).join(", ")+", 기준선 "+fmt(rm(D.base["작년 같은 달 × 성장률"],t),1)}),
  tbl(["모델","시드별 시험 RMSE"],k.map(function(n){return [n,D.RS[n].map(function(v){return fmt(v,1)}).join(" · ")]})),
  verdict("순환 신경망을 승객 수(로그·표준화)에 그대로 쓰면 시험 기간에 크게 빗나갑니다. 시험 기간의 승객은 학습 때 한 번도 못 본 높이인데, tanh로 묶인 순환 신경망은 본 적 없는 높이로 '늘려' 그리지 못합니다. 일차식인 창 회귀는 추세를 이어 갑니다.",false))};
X.diff=function(p){var t=testSeries(),k=["창 회귀","SimpleRNN","LSTM","GRU"],c={"창 회귀":"#64748b","SimpleRNN":"#f59e0b","LSTM":"#0f766e","GRU":"#2563eb"},ser=[["실제",t,"#0f172a",3]];
 k.forEach(function(n){ser.push([n,D.PD[n],c[n]])});p.append(lines(ser,{yl:"승객(천 명)",lo:300,hi:650,dec:0,xt:[1,12,24],xl:"시험 달 (1959-01부터)",label:"차이를 맞힌 예측"}));
 var rows=k.map(function(n){return [n,Math.min(1,rm(D.PD[n],t)/100),c[n]]}).concat([["기준선(성장률)",rm(D.base["작년 같은 달 × 성장률"],t)/100,"#9333ea"],["기준선(평균 변화)",D.bg2/100,"#a855f7"]]);
 p.append(dbars(rows),tbl(["모델","그대로 맞히기 RMSE","차이를 맞히기 RMSE","시드별(차이)"],k.map(function(n){return [n,fmt(rm(D.P[n],t),1),fmt(rm(D.PD[n],t),1),D.RD[n].map(function(v){return fmt(v,1)}).join(" · ")]})),
  verdict("작년 같은 달과의 차이(≈ 1년 성장률)를 맞히게 바꾸자, 순환 신경망도 첫 기준선(34.2)을 넘었습니다. 하지만 '학습 기간 평균 변화를 그대로' 쓰는 기준선("+fmt(D.bg2,1)+")은 창 회귀만 넘었습니다. 복잡한 모델은 기준선과 단순한 모델을 넘었을 때만 의미가 있습니다.",true))};
X.bptt=function(p){var G=D.G,T=G.SimpleRNN.length,r1=G.SimpleRNN[0]/G.SimpleRNN[T-1],r2=G.LSTM[0]/G.LSTM[T-1];
 p.append(lines([["SimpleRNN",G.SimpleRNN,"#f59e0b",3],["LSTM",G.LSTM,"#0f766e",3]],{log:true,yl:"기울기 크기 (로그)",xt:[1,10,20,30,40],xl:"입력한 날 (40 = 마지막 날)",label:"시간 역전파 기울기"}),
 kv([["SimpleRNN 39일 전 ÷ 마지막 날",sci(r1)],["LSTM 39일 전 ÷ 마지막 날",sci(r2)]]),
 verdict("학습 전 상태에서는 두 신경망 모두 시간을 거슬러 오를수록 기울기가 수백 분의 1로 줄어듭니다. 기울기가 닿지 않는 날의 일은 배우기 어렵습니다. 차이는 학습하면서 생깁니다 — LSTM은 잊음 문을 1에 가깝게 배워 필요한 날까지 기억과 기울기를 보낼 수 있습니다(다음 단계).",true))};
X.memory=function(p){var M=D.MEM,rows=[],c={"SimpleRNN":"#f59e0b","LSTM":"#0f766e","GRU":"#2563eb","기준선":"#94a3b8"};[20,60].forEach(function(T){["SimpleRNN","LSTM","GRU","기준선"].forEach(function(n){rows.push([T+"일 "+n,Math.min(1,M[n+"|"+T]/0.2),c[n]])})});
 p.append(dbars(rows),h("p",{class:"note",text:"막대 길이 = 시험 MSE ÷ 0.2 (짧을수록 좋음) · 기준선 = 늘 1이라고 답하기"}),
  tbl(["거리","SimpleRNN","LSTM","GRU","기준선"],[20,60].map(function(T){return [T+"일",fmt(M["SimpleRNN|"+T],4),fmt(M["LSTM|"+T],4),fmt(M["GRU|"+T],4),fmt(M["기준선|"+T],4)]})),
  verdict("20일 과제는 셋 다 풉니다. 60일이 되면 SimpleRNN은 기준선(늘 1이라고 답하기)과 거의 같아져 앞쪽 표시를 기억하지 못하고, 문으로 기억을 지키는 LSTM·GRU는 오차를 크게 줄입니다.",true))};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
