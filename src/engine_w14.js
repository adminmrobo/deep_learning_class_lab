/* 14주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W04)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W14||{};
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








X.corpus=function(p){p.append(h("pre",{class:"codebox",style:"white-space:pre-wrap;max-height:220px;overflow:auto",text:D.head}),
 verdict("정답 표시가 따로 없습니다. 글 자체에서 '이 글자 다음엔 무슨 글자가 오나'를 맞히는 문제가 저절로 생깁니다. 이것이 GPT의 사전학습입니다(자기 지도 학습).",true))};
X.bigram=function(p){p.append(dbars([["무작위로 고르기(log V)",D.logV/5,"#94a3b8"],["바이그램(앞 글자 하나)",D.bigram/5,"#f59e0b"]]),h("p",{class:"note",text:"막대 = 검증 손실 ÷ 5 (짧을수록 좋음) · 무작위 "+fmt(D.logV,3)+", 바이그램 "+fmt(D.bigram,3)}),
 verdict("앞 글자 하나만 세어도 무작위보다 훨씬 잘 맞힙니다('답' 다음엔 '변'). 하지만 '갈치 환불'처럼 몇 글자 전의 단어를 기억해야 하는 곳은 못 맞힙니다.",true))};
X.gpt=function(p){p.append(dbars([["무작위",D.logV/5,"#94a3b8"],["바이그램",D.bigram/5,"#f59e0b"],["작은 GPT",D.val/5,"#0f766e"]]),kv([["작은 GPT 매개변수",D.nparam.toLocaleString()],["검증 손실",fmt(D.val,3)]]),
 verdict("앞 글자 64개를 모두 보는 작은 GPT는 검증 손실을 "+fmt(D.bigram,3)+" → "+fmt(D.val,3)+"로 낮췄습니다. 문의에 나온 물고기 이름과 종류를 기억해 답변에 이어 쓰기 때문입니다.",true))};
X.sample=function(p){var cur="1.0",box=h("div",{}),bs=h("div",{class:"btns"});["0.3","1.0","2.0"].forEach(function(t){bs.appendChild(btn("온도 "+t,function(){cur=t;run()}))});p.append(h("p",{class:"note",text:"문의: 전복 상해서 왔어요 → 작은 GPT의 답(시드 4개)"}),bs,box);
 function run(){Array.prototype.forEach.call(bs.children,function(b){b.classList.toggle("on",b.textContent==="온도 "+cur)});box.innerHTML="";box.append(h("ol",{},D.samples[cur].map(function(s){return h("li",{text:s})})),
  verdict(cur==="0.3"?"온도가 낮으면 가장 그럴듯한 답만 되풀이합니다. 안전하지만 단조롭습니다.":cur==="1.0"?"온도 1은 학습한 확률 그대로 뽑습니다. 이 작은 말뭉치에서는 대부분 학습한 답 그대로입니다.":"온도가 높으면 확률이 낮은 글자도 뽑혀 '죄장이', '시냈' 같은 엉뚱한 말이 섞입니다.",cur!=="2.0"))}run()};
X.scale=function(p){var S=D.scale,W=560,H=260,L=58,R=16,T=16,B=36,xs=S.map(function(r){return Math.log10(r[0])}),x0=3.7,x1=5.7,y0=0.13,y1=0.25,g="";
 var Xf=function(v){return L+(W-L-R)*(v-x0)/(x1-x0)},Yf=function(v){return T+(H-T-B)*(1-(v-y0)/(y1-y0))};
 [4,5].forEach(function(e){g+=E("text",{x:Xf(e),y:H-B+16,"text-anchor":"middle","font-size":11,fill:"#64748b"},"10^"+e)});[0.15,0.2,0.25].forEach(function(v){g+=E("line",{x1:L,x2:W-R,y1:Yf(v),y2:Yf(v),stroke:"#e2e8f0"})+E("text",{x:L-6,y:Yf(v)+4,"text-anchor":"end","font-size":11,fill:"#64748b"},fmt(v,2))});
 var d="";S.forEach(function(r,i){d+=(i?"L":"M")+Xf(xs[i]).toFixed(1)+" "+Yf(r[1]).toFixed(1);g+=E("circle",{cx:Xf(xs[i]),cy:Yf(r[1]),r:5,fill:"#0f766e"})+E("text",{x:Xf(xs[i])+6,y:Yf(r[1])-8,"font-size":11,fill:"#334155"},fmt(r[1],3))});
 g+=E("path",{d:d,fill:"none",stroke:"#0f766e","stroke-width":2})+E("text",{x:(L+W)/2,y:H-4,"text-anchor":"middle","font-size":12,fill:"#334155"},"매개변수 수 (로그 눈금)")+E("text",{x:L+6,y:T+10,"font-size":12,fill:"#334155"},"검증 손실");
 p.append(h("div",{class:"svgbox",html:svg(W,H,g,"크기와 손실")}),verdict("같은 800걸음에서 매개변수를 7천 → 36만으로 키우면 손실이 0.233 → 0.150으로 줄지만, 갈수록 줄어드는 폭이 작아집니다. 이 작은 말뭉치는 이미 거의 다 배웠기 때문입니다. 큰 모델은 큰 데이터와 짝입니다(7주와 같은 교훈).",true))};
X.icl=function(p){var I=D.icl,rows=[];["1","2","4","6"].forEach(function(k){rows.push(["예시 "+k+"개 — 정확도",I[k][0],"#0f766e"]);rows.push(["예시 "+k+"개 — 확신",I[k][1],"#94a3b8"])});
 rows.push(["예시에 없는 질문 — 정확도",D.hal[0],"#ea580c"]);rows.push(["예시에 없는 질문 — 확신",D.hal[1],"#fdba74"]);
 p.append(dbars(rows),verdict("이 작은 모델은 예시가 하나일 때만 따라 했고, 예시가 많아지자 어느 것을 따라야 할지 헷갈렸습니다. 문맥 안 학습은 큰 모델에서 뚜렷해지는 능력입니다(GPT-3). 그리고 예시에 없는 것을 물어도 '모르겠다' 대신 답을 지어냈습니다 — 정확도 0, 확신은 예시 4개일 때와 비슷한 "+fmt(D.hal[1],3)+".",false))};
X.feedback=function(p){p.append(dbars([["하나만 뽑기",D.fb[0]/3,"#94a3b8"],["8개 뽑아 가장 좋은 것",D.fb[1]/3,"#0f766e"]]),h("p",{class:"note",text:"막대 = 평균 점수 ÷ 3 (3점 만점)"}),tbl(["문의","첫 답","8개 중 최고"],D.fbex.map(function(r){return [r[0],r[1]+" ("+r[2]+"점)",r[3]+" ("+r[4]+"점)"]})),
 verdict("채점 규칙으로 여러 답 중 좋은 것을 고르자 평균 "+fmt(D.fb[0],2)+" → "+fmt(D.fb[1],2)+"점이 되었습니다. 그런데 '사흘 늦어 안에 다.'처럼 말이 안 되는 답도 3점입니다 — 채점 규칙의 빈틈을 노린 답(보상 해킹)입니다. 실제 ChatGPT는 사람의 선호로 보상 모델을 학습해 이 빈틈을 줄입니다.",false))};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
