/* 2주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W02)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W02||{};
function h(tag,attrs,kids){var e=document.createElement(tag);if(attrs)for(var k in attrs){if(k==="html")e.innerHTML=attrs[k];else if(k==="text")e.textContent=attrs[k];else if(k.slice(0,2)==="on")e.addEventListener(k.slice(2),attrs[k]);else e.setAttribute(k,attrs[k]);}
 (kids||[]).forEach(function(c){if(c!=null)e.appendChild(typeof c==="string"?document.createTextNode(c):c)});return e}
function fmt(x,d){d=d==null?2:d;var v=(Math.round(x*Math.pow(10,d))/Math.pow(10,d)).toFixed(d);return /^-0\.?0*$/.test(v)?v.slice(1):v}
function pct(x,d){return (x*100).toFixed(d==null?1:d)+"%"}
function slider(label,min,max,step,val,show,cb){var out=h("output",{}),inp=h("input",{type:"range",min:min,max:max,step:step,value:val,"aria-label":label});
 var w=h("label",{class:"ctl"},[h("span",{class:"ctl-l",text:label}),inp,out]);function upd(){out.textContent=show(+inp.value);cb&&cb()}inp.addEventListener("input",upd);
 return {el:w,get:function(){return +inp.value},set:function(v){inp.value=v;upd()},init:function(){out.textContent=show(+inp.value)}}}
function btn(label,cb,cls){return h("button",{type:"button",class:"btn"+(cls?" "+cls:""),onclick:cb,text:label})}
function bars(rows,max){var box=h("div",{class:"bars"});max=max||1;rows.forEach(function(r){var w=Math.max(0,Math.min(100,r[1]/max*100));
 box.appendChild(h("div",{class:"bar-row"},[h("span",{class:"bar-l",html:r[0]}),h("span",{class:"bar-t"},[h("span",{class:"bar-f "+(r[2]||""),style:"width:"+w+"%"})]),h("span",{class:"bar-v",text:r[3]})]))});return box}
function verdict(txt,ok){return h("p",{class:"verdict "+(ok?"ok":"warn"),html:txt,"aria-live":"polite"})}
function kv(pairs){return h("div",{class:"kv"},pairs.map(function(p){return h("div",{},[h("span",{text:p[0]}),h("b",{text:p[1]})])}))}
function E(n,a,inner){var s="<"+n;for(var k in a)s+=" "+k+'="'+a[k]+'"';return s+(inner==null?"/>":">"+inner+"</"+n+">")}
function svg(W,H,inner,label){return '<svg class="plot" viewBox="0 0 '+W+" "+H+'" role="img" aria-label="'+label+'">'+inner+"</svg>"}
function step(u){return u>=0?1:0}
function sig(u){return 1/(1+Math.exp(-u))}
var XOR=[[0,0,0],[0,1,1],[1,0,1],[1,1,0]];

/* 단위 정사각형 그림판 (XOR) */
function unitPlot(lines,region){var W=360,Hh=360,m=40,s=(W-2*m)/1.6,o=-0.3,X=function(v){return m+(v-o)*s},Y=function(v){return Hh-m-(v-o)*s},g="";
 if(region){var n=48;for(var i=0;i<n;i++)for(var j=0;j<n;j++){var x=o+1.6*(i+.5)/n,y=o+1.6*(j+.5)/n;if(region(x,y))g+=E("rect",{x:X(o+1.6*i/n).toFixed(1),y:Y(o+1.6*(j+1)/n).toFixed(1),width:(s*1.6/n+.6).toFixed(1),height:(s*1.6/n+.6).toFixed(1),fill:"#fce7f3"})}}
 g+=E("rect",{x:m,y:m,width:W-2*m,height:Hh-2*m,fill:"none",stroke:"#e3e6ea"});
 [0,1].forEach(function(v){g+=E("text",{x:X(v),y:Hh-m+18,"text-anchor":"middle","font-size":12,fill:"#5b6470"},v)+E("text",{x:m-10,y:Y(v)+4,"text-anchor":"end","font-size":12,fill:"#5b6470"},v)});
 g+='<clipPath id="uc"><rect x="'+m+'" y="'+m+'" width="'+(W-2*m)+'" height="'+(Hh-2*m)+'"/></clipPath>';
 lines.forEach(function(L){var w=L[0],b=L[1],p;if(Math.abs(w[1])>1e-9)p=[[o,-(w[0]*o+b)/w[1]],[o+1.6,-(w[0]*(o+1.6)+b)/w[1]]];else if(Math.abs(w[0])>1e-9)p=[[-b/w[0],o],[-b/w[0],o+1.6]];else return;
  g+=E("line",{x1:X(p[0][0]),y1:Y(p[0][1]),x2:X(p[1][0]),y2:Y(p[1][1]),stroke:L[2]||"#1f2328","stroke-width":3,"clip-path":"url(#uc)","stroke-dasharray":L[3]||""})});
 XOR.forEach(function(q){g+=E("circle",{cx:X(q[0]),cy:Y(q[1]),r:13,fill:q[2]?"#db2777":"#0f766e",stroke:"#fff","stroke-width":2})+E("text",{x:X(q[0]),y:Y(q[1])+5,"text-anchor":"middle","font-size":13,fill:"#fff","font-weight":700},q[2])});
 return svg(W,Hh,g,"XOR 네 점과 경계")}

var X={};
/* 1 직선 하나로 XOR */
X.xorline=function(p){var res=h("div",{class:"res"}),pl=h("div",{class:"svgbox"}),best=0;
 var w1=slider("w₁",-2,2,0.1,1,function(v){return fmt(v,1)},run),w2=slider("w₂",-2,2,0.1,1,function(v){return fmt(v,1)},run),b=slider("b",-2.5,2.5,0.1,-0.5,function(v){return fmt(v,1)},run);
 p.append(h("div",{class:"ctls"},[w1.el,w2.el,b.el]),pl,res);[w1,w2,b].forEach(function(s){s.init()});
 function run(){var w=[w1.get(),w2.get()],bb=b.get(),ok=0;XOR.forEach(function(q){if(step(w[0]*q[0]+w[1]*q[1]+bb)===q[2])ok++});best=Math.max(best,ok);
  pl.innerHTML=unitPlot([[w,bb]],function(x,y){return w[0]*x+w[1]*y+bb>=0});res.innerHTML="";
  res.append(kv([["지금 맞힌 점",ok+" / 4"],["지금까지 최고",best+" / 4"]]),verdict(ok===4?"네 점을 모두 맞혔다고요? 다시 확인해 보세요.":best===3?"직선 하나로는 <b>3개가 한계</b>입니다. 분홍 쪽(판정 1)에 (0,1)과 (1,0)을 넣으면 (0,0)이나 (1,1) 중 하나가 따라 들어옵니다.":"분홍 영역이 '1이라고 판정'하는 쪽입니다. 슬라이더로 직선을 옮겨 보세요.",best===3))}
 run()};

/* 2 손으로 정한 은닉층 */
X.xorhand=function(p){var res=h("div",{class:"res"}),pl=h("div",{class:"svgbox"});
 var b1=slider("b₁ (OR 뉴런의 편향)",-2,1,0.1,-0.4,function(v){return fmt(v,1)},run),b2=slider("b₂ (NAND 뉴런의 편향)",0,3,0.1,1.6,function(v){return fmt(v,1)},run);
 p.append(h("div",{class:"ctls"},[b1.el,b2.el]),pl,res);b1.init();b2.init();
 function f(x,y){var h1=step(x+y+b1.get()),h2=step(-x-y+b2.get());return [h1,h2,step(h1+h2-1.6)]}
 function run(){var ok=0,rows="";XOR.forEach(function(q){var r=f(q[0],q[1]);if(r[2]===q[2])ok++;rows+="<tr><td>("+q[0]+", "+q[1]+")</td><td>"+r[0]+"</td><td>"+r[1]+"</td><td><b>"+r[2]+"</b></td><td>"+q[2]+"</td><td>"+(r[2]===q[2]?"✓":"✗")+"</td></tr>"});
  pl.innerHTML=unitPlot([[[1,1],b1.get(),"#0f766e"],[[-1,-1],b2.get(),"#ea580c","6 4"]],function(x,y){return f(x,y)[2]===1});res.innerHTML="";
  res.append(h("div",{class:"scroll",html:'<table class="tbl"><tr><th>x</th><th>h₁ (OR)</th><th>h₂ (NAND)</th><th>ŷ (AND)</th><th>정답</th><th></th></tr>'+rows+"</table>"}),
   verdict(ok===4?"초록 실선(OR)과 주황 점선(NAND) 사이의 띠(분홍)만 1로 판정합니다. <b>네 점 모두 맞습니다.</b>":"직선이 점을 넘어가 <b>"+(4-ok)+"개</b>가 틀렸습니다. 두 직선이 (0,1)·(1,0)만 띠 안에 두도록 편향을 맞춰 보세요.",ok===4))}
 run()};

/* 3 농어 판정 영역 */
X.perch=function(p){var P=D.perch||{},XY=D.fishxy||[],Y=D.isperch||[],H="4",snap=0,res=h("div",{class:"res"}),pl=h("div",{class:"svgbox"}),hb=h("div",{class:"btns"});
 ["1","2","4","8"].forEach(function(k){hb.appendChild(btn("은닉 뉴런 "+k+"개",function(){H=k;run()}))});
 var es=slider("에포크(학습 진행)",0,9,1,9,function(v){var S=P[H]||[];return S[v]?S[v].ep+"번":""},function(){snap=es.get();run()});
 p.append(hb,h("div",{class:"ctls"},[es.el]),pl,res);es.init();snap=9;
 function net(S,x,y){var hs=[],o=S.b2;for(var j=0;j<S.b1.length;j++){var u=x*S.W1[0][j]+y*S.W1[1][j]+S.b1[j];o+=sig(u)*S.W2[j]}return sig(o)}
 function run(){var S=(P[H]||[])[snap];if(!S)return;Array.prototype.forEach.call(hb.children,function(b,i){b.classList.toggle("on",["1","2","4","8"][i]===H)});es.init();
  var W=560,Hh=400,m={l:44,r:14,t:14,b:40},x0=-1.9,x1=3.4,y0=-1.9,y1=3.6,Xf=function(v){return m.l+(v-x0)/(x1-x0)*(W-m.l-m.r)},Yf=function(v){return Hh-m.b-(v-y0)/(y1-y0)*(Hh-m.t-m.b)},g="",n=60;
  for(var i=0;i<n;i++)for(var j=0;j<n*0.75;j++){var x=x0+(x1-x0)*(i+.5)/n,y=y0+(y1-y0)*(j+.5)/(n*.75);if(net(S,x,y)>=.5)g+=E("rect",{x:Xf(x0+(x1-x0)*i/n).toFixed(1),y:Yf(y0+(y1-y0)*(j+1)/(n*.75)).toFixed(1),width:((W-m.l-m.r)/n+.6).toFixed(1),height:((Hh-m.t-m.b)/(n*.75)+.6).toFixed(1),fill:"#fce7f3"})}
  g+=E("rect",{x:m.l,y:m.t,width:W-m.l-m.r,height:Hh-m.t-m.b,fill:"none",stroke:"#e3e6ea"});
  [-1,0,1,2,3].forEach(function(v){g+=E("text",{x:Xf(v),y:Hh-m.b+16,"font-size":11,"text-anchor":"middle",fill:"#5b6470"},v)+E("text",{x:m.l-6,y:Yf(v)+4,"font-size":11,"text-anchor":"end",fill:"#5b6470"},v)});
  XY.forEach(function(q,i){g+=E("circle",{cx:Xf(q[0]).toFixed(1),cy:Yf(q[1]).toFixed(1),r:5,fill:Y[i]?"#db2777":"#0f766e","fill-opacity":.85,stroke:"#fff","stroke-width":1})});
  g+=E("text",{x:(W+m.l)/2,y:Hh-6,"font-size":12,"text-anchor":"middle",fill:"#5b6470"},"x₁ 길이 (표준화)")+E("text",{x:m.l+6,y:m.t+14,"font-size":12,fill:"#5b6470"},"x₂ 높이 (표준화) · 분홍 바탕 = '농어'라고 판정하는 영역");
  pl.innerHTML=svg(W,Hh,g,"농어 판정 영역과 물고기 159마리");res.innerHTML="";
  res.append(kv([["은닉 뉴런",H+"개"],["에포크",S.ep+"번"],["정확도",pct(S.acc)]]),bars([["이 신경망",S.acc,"c2",pct(S.acc)],["1주 퍼셉트론",.522,"c1","52.2%"],["기준선(농어 아님만)",.648,"c4","64.8%"]],1),
   verdict(S.ep===5000?(H==="1"?"은닉 뉴런 1개는 결국 직선 하나라 75.5%에서 멈춥니다.":"은닉 뉴런 "+H+"개가 직선 "+H+"개를 겹쳐 곡선 영역을 만들었습니다. 1주 퍼셉트론(52.2%)과 기준선(64.8%)을 크게 넘습니다."):"에포크 슬라이더를 오른쪽으로 밀면 학습이 진행되며 영역이 자랍니다.",S.ep===5000&&H!=="1"))}
 run()};

/* 4 역전파 한 번 (손계산과 같은 숫자) */
X.backprop=function(p){var W1=[[0.5,-0.4],[0.3,0.8]],b1=[0.1,-0.2],W2=[0.7,-0.6],b2=0.05,x=[1,0],y=1,st=0;
 var u1=[x[0]*W1[0][0]+x[1]*W1[1][0]+b1[0],x[0]*W1[0][1]+x[1]*W1[1][1]+b1[1]],hh=u1.map(sig),u2=hh[0]*W2[0]+hh[1]*W2[1]+b2,o=sig(u2),Ls=.5*(o-y)*(o-y),
  d2=(o-y)*o*(1-o),d1=[d2*W2[0]*hh[0]*(1-hh[0]),d2*W2[1]*hh[1]*(1-hh[1])],gW2=[hh[0]*d2,hh[1]*d2],gW1=[[x[0]*d1[0],x[0]*d1[1]],[x[1]*d1[0],x[1]*d1[1]]];
 var STEPS=[["① 입력","x = (1, 0), 정답 y = 1"],["② 은닉층 순전파","u⁽¹⁾ = ("+fmt(u1[0],4)+", "+fmt(u1[1],4)+") → h = σ(u⁽¹⁾) = ("+fmt(hh[0],4)+", "+fmt(hh[1],4)+")"],
  ["③ 출력층 순전파","u⁽²⁾ = "+fmt(u2,4)+" → ŷ = "+fmt(o,4)+", E = ½(ŷ − y)² = "+fmt(Ls,4)],["④ 출력층 책임","δ⁽²⁾ = (ŷ − y)·ŷ(1 − ŷ) = "+fmt(d2,4)],
  ["⑤ 책임을 거꾸로","δ⁽¹⁾ = δ⁽²⁾ × W⁽²⁾ × h(1 − h) = ("+fmt(d1[0],4)+", "+fmt(d1[1],4)+")"],["⑥ 고칠 양","∂E/∂W⁽²⁾ = h × δ⁽²⁾ = ("+fmt(gW2[0],4)+", "+fmt(gW2[1],4)+"),  ∂E/∂W⁽¹⁾ 첫 행 = x₁ × δ⁽¹⁾ = ("+fmt(gW1[0][0],4)+", "+fmt(gW1[0][1],4)+")"]];
 var bs=h("div",{class:"btns"}),pl=h("div",{class:"svgbox"}),res=h("div",{class:"res"});
 STEPS.forEach(function(s,i){bs.appendChild(btn(s[0],function(){st=i;run()}))});bs.appendChild(btn("다음 ▶",function(){st=Math.min(5,st+1);run()},"ghost"));
 p.append(bs,pl,res);
 function run(){Array.prototype.forEach.call(bs.children,function(b,i){b.classList.toggle("on",i===st)});
  var W=600,Hh=260,g="",N={x1:[70,80],x2:[70,190],h1:[300,80],h2:[300,190],o:[520,135]},fwd=st>=1,bwd=st>=4;
  function edge(a,b,w,lab,hot,dy){var A=N[a],B=N[b];g+=E("line",{x1:A[0]+28,y1:A[1],x2:B[0]-28,y2:B[1],stroke:hot?"#ea580c":"#94a3b8","stroke-width":hot?3.5:2})+E("text",{x:(A[0]+B[0])/2,y:(A[1]+B[1])/2+(dy||-6),"font-size":12,fill:"#b45309","text-anchor":"middle","font-weight":700},lab)}
  edge("x1","h1",W1[0][0],"0.5",st===1||st===5,-8);edge("x1","h2",W1[0][1],"−0.4",st===1||st===5,-20);edge("x2","h1",W1[1][0],"0.3",false,22);edge("x2","h2",W1[1][1],"0.8",false,16);
  edge("h1","o",W2[0],"0.7",st===2||st===4||st===5);edge("h2","o",W2[1],"−0.6",st===2||st===4||st===5,20);
  function node(k,t1,t2,c){var A=N[k];g+=E("circle",{cx:A[0],cy:A[1],r:28,fill:"#fff",stroke:c||"#0f766e","stroke-width":2.5})+E("text",{x:A[0],y:A[1]-2,"text-anchor":"middle","font-size":13,"font-weight":700},t1)+(t2?E("text",{x:A[0],y:A[1]+14,"text-anchor":"middle","font-size":11,fill:"#5b6470"},t2):"")}
  node("x1","x₁=1");node("x2","x₂=0");node("h1","h₁",fwd?fmt(hh[0],3):"");node("h2","h₂",fwd?fmt(hh[1],3):"");node("o","ŷ",st>=2?fmt(o,3):"","#ea580c");
  if(st>=3)g+=E("text",{x:N.o[0],y:N.o[1]+48,"text-anchor":"middle","font-size":12,fill:"#b91c1c","font-weight":700},"δ⁽²⁾ = "+fmt(d2,4));
  if(bwd){g+=E("text",{x:N.h1[0],y:N.h1[1]-38,"text-anchor":"middle","font-size":12,fill:"#b91c1c","font-weight":700},"δ = "+fmt(d1[0],4))+E("text",{x:N.h2[0],y:N.h2[1]+46,"text-anchor":"middle","font-size":12,fill:"#b91c1c","font-weight":700},"δ = "+fmt(d1[1],4))}
  pl.innerHTML=svg(W,Hh,g,"2-2-1 신경망의 순전파와 역전파");res.innerHTML="";
  res.append(h("p",{class:"note",html:"<b>"+STEPS[st][0]+"</b> "+STEPS[st][1]}),verdict(st<3?"순전파: 왼쪽에서 오른쪽으로 계산합니다.":st<5?"역전파: 책임 δ가 오른쪽에서 왼쪽으로 연결의 세기를 타고 나뉩니다. −0.6 연결을 지나며 부호가 바뀌는 것을 보세요.":"모든 가중치의 고칠 양이 한 번의 거꾸로 훑기로 나왔습니다. 노트북 셀 '손계산 확인'과 같은 숫자입니다.",st>=4))}
 run()};

/* 5 모멘텀 곡선 */
X.momentum=function(p){var M=D.mom||{},pl=h("div",{class:"svgbox"}),res=h("div",{class:"res"}),cols={"0.0":"#94a3b8","0.5":"#0f766e","0.9":"#ea580c"};
 var W=600,Hh=340,m={l:56,r:14,t:14,b:40},lx=function(v){return m.l+Math.log10(v)/Math.log10(5000)*(W-m.l-m.r)},ly0=-4.2,ly1=0,ly=function(v){var l=Math.log10(Math.max(v,1e-4));return Hh-m.b-(l-ly0)/(ly1-ly0)*(Hh-m.t-m.b)},g="";
 [1,10,100,1000,5000].forEach(function(v){g+=E("line",{x1:lx(v),x2:lx(v),y1:m.t,y2:Hh-m.b,stroke:"#eef2f6"})+E("text",{x:lx(v),y:Hh-m.b+16,"font-size":11,"text-anchor":"middle",fill:"#5b6470"},v)});
 [1,0.1,0.01,0.001,0.0001].forEach(function(v){g+=E("line",{x1:m.l,x2:W-m.r,y1:ly(v),y2:ly(v),stroke:v===0.01?"#fbcfe8":"#eef2f6","stroke-dasharray":v===0.01?"5 4":""})+E("text",{x:m.l-6,y:ly(v)+4,"font-size":11,"text-anchor":"end",fill:"#5b6470"},v)});
 ["0.0","0.5","0.9"].forEach(function(k){var c=M[k]||[],d=c.map(function(q,i){return (i?"L":"M")+lx(q[0]).toFixed(1)+" "+ly(q[1]).toFixed(1)}).join("");g+=E("path",{d:d,fill:"none",stroke:cols[k],"stroke-width":3});
  var f=M[k+"_first"];if(f)g+=E("circle",{cx:lx(f),cy:ly(0.01),r:6,fill:cols[k]})});
 g+=E("text",{x:(W+m.l)/2,y:Hh-6,"font-size":12,"text-anchor":"middle",fill:"#5b6470"},"에포크 (로그 눈금)")+E("text",{x:m.l+6,y:m.t+14,"font-size":12,fill:"#5b6470"},"손실 E (로그 눈금) · 분홍 점선 = 0.01");
 pl.innerHTML=svg(W,Hh,g,"모멘텀별 XOR 손실 곡선");
 res.append(bars([["m = 0",M["0.0_first"]||0,"c4",(M["0.0_first"]||"—")+" 에포크"],["m = 0.5",M["0.5_first"]||0,"c2",(M["0.5_first"]||"—")+" 에포크"],["m = 0.9",M["0.9_first"]||0,"c1",(M["0.9_first"]||"—")+" 에포크"]],1500),
  verdict("손실이 0.01 아래로 내려가기까지 걸린 에포크입니다(짧을수록 빠름). m = 0.9는 m = 0보다 약 <b>10배</b> 빠릅니다. 주황 곡선이 중간에 튀는 곳은 관성 때문에 바닥을 지나쳤다가 돌아오는 장면입니다.",true));
 p.append(h("p",{class:"legend",html:'<span style="background:#94a3b8"></span>m = 0 <span style="background:#0f766e"></span>m = 0.5 <span style="background:#ea580c"></span>m = 0.9'}),pl,res)};

/* 6 소프트맥스 */
X.softmax=function(p){var res=h("div",{class:"res"}),names=["도미","농어","빙어"],sel=h("select",{"aria-label":"정답 종"});names.forEach(function(n,i){sel.appendChild(h("option",{value:i,text:"정답: "+n}))});
 var z=[slider("도미 점수 z₁",-4,6,0.1,2,function(v){return fmt(v,1)},run),slider("농어 점수 z₂",-4,6,0.1,1,function(v){return fmt(v,1)},run),slider("빙어 점수 z₃",-4,6,0.1,-1,function(v){return fmt(v,1)},run)];
 sel.addEventListener("change",run);p.append(h("div",{class:"ctls"},z.map(function(s){return s.el})),h("div",{class:"selrow"},[sel,btn("세 점수에 똑같이 +1",function(){z.forEach(function(s){s.set(Math.min(6,s.get()+1))})},"ghost")]),res);z.forEach(function(s){s.init()});
 function run(){var v=z.map(function(s){return s.get()}),mx=Math.max.apply(null,v),e=v.map(function(a){return Math.exp(a-mx)}),S=e.reduce(function(a,b){return a+b}),pp=e.map(function(a){return a/S}),k=+sel.value,L=-Math.log(pp[k]+1e-12);
  res.innerHTML="";res.append(bars(names.map(function(n,i){return [n+" 확률 p"+(i+1),pp[i],i===k?"c1":"c2",fmt(pp[i],3)]}),1),
   kv([["확률의 합",fmt(pp[0]+pp[1]+pp[2],3)],["교차 엔트로피 L",fmt(L,3)],["출력층 책임 p − y",pp.map(function(a,i){return fmt(a-(i===k?1:0),3)}).join(", ")]]),
   verdict(pp[k]===Math.max.apply(null,pp)?"정답 종의 확률이 가장 커서 판정이 맞습니다. 그래도 확률이 1보다 작으면 손실은 0이 아니고, 책임 p − y가 정답 쪽 점수를 더 올리라고 알려 줍니다.":"판정이 틀렸습니다(정답 종의 확률이 가장 크지 않음). 정답 확률이 작을수록 −log가 커져 손실이 크게 뜁니다.",pp[k]===Math.max.apply(null,pp)))}
 run()};

/* 7 물고기 7종 */
X.fish7=function(p){var KO={Bream:"도미",Parkki:"파르키",Perch:"농어",Pike:"강꼬치",Roach:"로치",Smelt:"빙어",Whitefish:"화이트피시"},SP=(D.sp||[]).map(function(s){return KO[s]||s}),T=D.t_te||[],H="16",res=h("div",{class:"res"}),hb=h("div",{class:"btns"});
 ["0","16"].forEach(function(k){hb.appendChild(btn("은닉 뉴런 "+k+"개",function(){H=k;run()}))});
 var th=slider("확신 문턱 (이 값 이상이면 기계가 판정)",0,0.99,0.01,0.9,function(v){return fmt(v,2)},run);
 p.append(hb,h("div",{class:"ctls"},[th.el]),res);th.init();
 function run(){Array.prototype.forEach.call(hb.children,function(b,i){b.classList.toggle("on",["0","16"][i]===H)});var P=(D.p_te||{})[H]||[],A=(D.acc||{})[H]||[0,0],n=T.length;
  var conf=SP.map(function(){return SP.map(function(){return 0})}),auto=0,ac=0;P.forEach(function(pr,i){var k=pr.indexOf(Math.max.apply(null,pr));conf[T[i]][k]++;if(Math.max.apply(null,pr)>=th.get()){auto++;if(k===T[i])ac++}});
  var tb='<table class="tbl"><tr><th>정답 \\ 판정</th>'+SP.map(function(s){return "<th>"+s+"</th>"}).join("")+"</tr>"+conf.map(function(r,i){return "<tr><th>"+SP[i]+"</th>"+r.map(function(c,j){return '<td style="text-align:center;'+(c?(i===j?"background:#dcfce7;font-weight:700":"background:#fee2e2;font-weight:700"):"color:#cbd5e1")+'">'+c+"</td>"}).join("")+"</tr>"}).join("")+"</table>";
  res.innerHTML="";res.append(bars([["기준선(농어로만)",D.base_te||0,"c4",pct(D.base_te||0)],["학습용 정확도",A[0],"c3",pct(A[0])],["시험용 정확도",A[1],"c2",pct(A[1])]],1),
   h("div",{class:"scroll",html:tb}),kv([["기계가 판정",auto+" / "+n+" ("+pct(auto/n)+")"],["그중 정확도",auto?pct(ac/auto):"—"],["사람에게 넘김",(n-auto)+"마리"]]),
   verdict("시험용 "+n+"마리 기준. 초록 바탕은 맞힌 수, 빨간 바탕은 틀린 수입니다. 문턱을 올리면 기계가 맡는 물고기는 줄고, 맡은 것의 정확도는 올라갑니다. 문턱은 '틀린 상자의 손해'와 '사람의 수고'를 저울질해 정합니다.",true))}
 run()};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
