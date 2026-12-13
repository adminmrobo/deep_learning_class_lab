/* 3주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W03)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W03||{};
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
function esc(s){return String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;")}
var X={};

/* 1 손코드 대 Keras */
X.compare=function(p){var A=(D.np_code||"").split("\n"),B=(D.k_code||"").split("\n");
 var tag=[[/sigmoid\(X @ self\.W1|Dense\(16/,"#dcfce7","은닉층 순전파"],[/self\.o = sigmoid|Dense\(7/,"#e0f2fe","출력층 순전파"],[/losses\.append|loss=/,"#fef3c7","손실"],
  [/d2 = |d1 = |return \[X\.T|model\.fit/,"#fce7f3","역전파(기울기)"],[/self\.v\[i\] =|p \+= self\.v|SGD\(/,"#ede9fe","모멘텀으로 고치기"]];
 function pane(L,title){var n=0,html=L.map(function(l){var c="";tag.forEach(function(t){if(t[0].test(l))c=t[1]});if(l.trim())n++;return '<span class="ln" style="'+(c?"background:"+c+";color:#0f172a":"")+'">'+esc(l)+"</span>"}).join("");
  return h("div",{},[h("h4",{text:title+" — 빈 줄 빼고 "+n+"줄"}),h("pre",{class:"codebox",html:html,style:"max-height:420px;overflow:auto"})])}
 p.append(h("p",{class:"legend",html:tag.map(function(t){return '<span style="background:'+t[1]+';width:14px;height:14px;border:1px solid #cbd5e1"></span>'+t[2]}).join(" ")}),h("div",{class:"cmp"},[pane(A,"2주 NumPy 손코드 (MLP 클래스)"),pane(B,"3주 Keras (7종 분류기 전체)")]),
  verdict("같은 색끼리 같은 일을 합니다. 분홍(역전파)이 오른쪽에서는 <b>model.fit 한 줄</b> 안으로 들어갔습니다. 사라진 것이 아니라 자동 미분이 대신합니다.",true))};

/* 2 텐서 모양 */
X.tensor=function(p){var EX=[["스칼라: 물고기 한 마리의 무게",[]],["벡터: 한 마리의 특징 6개",[6]],["행렬: 물고기 표",[159,6]],["3차 텐서: 손글씨 사진 묶음",[32,28,28]],["4차 텐서: 채널까지",[32,28,28,1]]],cur=2,res=h("div",{class:"res"}),bs=h("div",{class:"btns"});
 EX.forEach(function(e,i){bs.appendChild(btn(e[0].split(":")[0],function(){cur=i;shape=e[1].slice();run()}))});var shape=EX[cur][1].slice();
 var RS=[[159,6],[6,159],[159,2,3],[954],[3,53,6]];var rb=h("div",{class:"btns"});RS.forEach(function(s){rb.appendChild(btn("("+s.join(", ")+")",function(){if(cur===2){shape=s.slice();run()}},"ghost"))});
 p.append(bs,h("p",{class:"note",text:"물고기 표를 골랐을 때 아래 버튼으로 모양을 바꿔 보세요(reshape)."}),rb,res);
 function run(){Array.prototype.forEach.call(bs.children,function(b,i){b.classList.toggle("on",i===cur)});var n=shape.reduce(function(a,b){return a*b},1);
  var W=520,Hh=150,g="",d=shape.length,cs=Math.min(22,Math.max(8,140/Math.max(1,(shape[d-1]||1)>12?12:(shape[d-1]||1))));
  if(d===0)g+=E("rect",{x:240,y:55,width:40,height:40,rx:4,fill:"#fde68a",stroke:"#b45309"});
  else{var cols=Math.min(shape[d-1],12),rows=d>=2?Math.min(shape[d-2],5):1,stack=d>=3?Math.min(shape[0],4):1;
   for(var s=stack-1;s>=0;s--)for(var r=0;r<rows;r++)for(var c=0;c<cols;c++)g+=E("rect",{x:150+c*cs+s*10,y:30+r*cs-s*10,width:cs-2,height:cs-2,rx:2,fill:s?"#e0f2fe":"#fde68a",stroke:"#b45309","stroke-width":.6});
   g+=E("text",{x:20,y:Hh-10,"font-size":12,fill:"#5b6470"},"(앞쪽 일부만 그림)")}
  res.innerHTML="";res.append(h("div",{class:"svgbox",html:svg(W,Hh,g,"텐서 모양 그림")}),kv([["차수(축의 개수)",String(d)],["모양",d?"("+shape.join(", ")+(d===1?",":"")+")":"()"],["전체 숫자 수",String(n)]]),
   verdict(cur===2&&n===954?"모양을 바꿔도 숫자 954개는 그대로입니다. 늘어놓는 방식만 달라집니다. 다만 (6, 159)는 '물고기'와 '특징' 축이 뒤바뀌어 뜻이 달라집니다.":"축이 하나 늘 때마다 차수가 1 오릅니다.",true))}
 run()};

/* 3 실행 시간 */
X.speed=function(p){var S=D.speed||[0,0];p.append(bars([["즉시 실행",S[0],"c4",S[0]+" ms"],["그래프(tf.function)",S[1],"c2",S[1]+" ms"]],Math.max(S[0],S[1])*1.05),
 verdict("작은 층 50개를 지나는 계산을 100번 반복한 시간(노트북 측정). 약 <b>"+(S[0]/S[1]).toFixed(1)+"배</b> 차이가 났고, 계산 결과는 같았습니다. 실행 시간은 컴퓨터마다 다릅니다.",true))};

/* 4 자동 미분 계산 그래프 */
X.tape=function(p){var res=h("div",{class:"res"}),xs=slider("x",-2,3,0.1,1,function(v){return fmt(v,1)},run),ys=slider("y",-2,3,0.1,2,function(v){return fmt(v,1)},run),back=false;
 var tb=btn("거꾸로 재생 ◀",function(){back=!back;tb.classList.toggle("on",back);run()});
 p.append(h("div",{class:"ctls"},[xs.el,ys.el]),h("div",{class:"btns"},[tb]),res);xs.init();ys.init();
 function run(){var x=xs.get(),y=ys.get(),a=x*x*x,bq=x*y,c=2*bq,f=a+c,dfdx=3*x*x+2*y,dfdy=2*x;
  var W=600,Hh=250,g="",N={x:[60,70],y:[60,190],a:[230,60],b:[230,170],c:[380,170],f:[530,115]};
  function nd(k,t,v,gr){var A=N[k];g+=E("circle",{cx:A[0],cy:A[1],r:32,fill:"#fff",stroke:k==="f"?"#ea580c":"#0f766e","stroke-width":2.5})+E("text",{x:A[0],y:A[1]-4,"text-anchor":"middle","font-size":13,"font-weight":700},t)+E("text",{x:A[0],y:A[1]+13,"text-anchor":"middle","font-size":12,fill:"#5b6470"},fmt(v,2));
   if(back&&gr!=null)g+=E("text",{x:A[0],y:A[1]+50,"text-anchor":"middle","font-size":12,fill:"#b91c1c","font-weight":700},"∂f/∂ = "+fmt(gr,2))}
  function ed(a,b,lab){var A=N[a],B=N[b];g+=E("line",{x1:A[0]+32,y1:A[1],x2:B[0]-32,y2:B[1],stroke:back?"#ea580c":"#94a3b8","stroke-width":2.5,"stroke-dasharray":back?"6 4":""});if(back&&lab)g+=E("text",{x:(A[0]+B[0])/2,y:(A[1]+B[1])/2-8,"text-anchor":"middle","font-size":11,fill:"#b45309"},lab)}
  ed("x","a","× 3x²");ed("x","b","× y");ed("y","b","× x");ed("b","c","× 2");ed("a","f","× 1");ed("c","f","× 1");
  nd("x","x",x,dfdx);nd("y","y",y,dfdy);nd("a","x³",a,1);nd("b","x·y",bq,2);nd("c","2xy",c,1);nd("f","f",f,1);
  res.innerHTML="";res.append(h("div",{class:"svgbox",html:svg(W,Hh,g,"f = x³ + 2xy의 계산 그래프")}),kv([["f",fmt(f,2)],["∂f/∂x = 3x² + 2y",fmt(dfdx,2)],["∂f/∂y = 2x",fmt(dfdy,2)]]),
   verdict(back?"거꾸로 재생: f에서 1로 출발해 선마다 적힌 국소 기울기를 곱해 내려갑니다. x에는 두 갈래(3x²와 2·y)가 더해져 "+fmt(dfdx,2)+"가 됩니다.":"앞으로 계산: 회색 선을 따라 값이 왼쪽에서 오른쪽으로 갑니다. '거꾸로 재생'을 눌러 보세요.",true))}
 run()};

/* 5 회귀 */
X.reg=function(p){var R=D.reg||{},zoom=false,res=h("div",{class:"res"}),pl=h("div",{class:"svgbox"}),zb=btn("작은 물고기 확대 (길이 30cm 이하)",function(){zoom=!zoom;zb.classList.toggle("on",zoom);run()});
 p.append(h("div",{class:"btns"},[zb]),h("p",{class:"legend",html:'<span style="background:#0f766e"></span>직선 <span style="background:#ea580c"></span>로그-로그 곡선'}),pl,res);
 function run(){var W=600,Hh=380,m={l:60,r:14,t:14,b:40},x0=zoom?7:6,x1=zoom?30:66,y0=zoom?-450:-450,y1=zoom?700:1800,Xf=function(v){return m.l+(v-x0)/(x1-x0)*(W-m.l-m.r)},Yf=function(v){return Hh-m.b-(v-y0)/(y1-y0)*(Hh-m.t-m.b)},g="";
  g+='<clipPath id="rc"><rect x="'+m.l+'" y="'+m.t+'" width="'+(W-m.l-m.r)+'" height="'+(Hh-m.t-m.b)+'"/></clipPath>';
  var yt=zoom?[-400,-200,0,200,400,600]:[-400,0,400,800,1200,1600],xt=zoom?[10,15,20,25,30]:[10,20,30,40,50,60];
  yt.forEach(function(v){g+=E("line",{x1:m.l,x2:W-m.r,y1:Yf(v),y2:Yf(v),stroke:v?"#eef2f6":"#94a3b8"})+E("text",{x:m.l-6,y:Yf(v)+4,"font-size":11,"text-anchor":"end",fill:"#5b6470"},v)});
  xt.forEach(function(v){g+=E("text",{x:Xf(v),y:Hh-m.b+16,"font-size":11,"text-anchor":"middle",fill:"#5b6470"},v)});
  (R.L||[]).forEach(function(l,i){if(l>=x0&&l<=x1)g+=E("circle",{cx:Xf(l).toFixed(1),cy:Yf(R.W[i]).toFixed(1),r:4,fill:"#64748b","fill-opacity":.6})});
  function curve(arr,col){var d="";(R.xs||[]).forEach(function(x,i){d+=(i?"L":"M")+Xf(x).toFixed(1)+" "+Yf(arr[i]).toFixed(1)});g+=E("path",{d:d,fill:"none",stroke:col,"stroke-width":3,"clip-path":"url(#rc)"})}
  curve(R.lin||[],"#0f766e");curve(R.log||[],"#ea580c");
  g+=E("text",{x:(W+m.l)/2,y:Hh-6,"font-size":12,"text-anchor":"middle",fill:"#5b6470"},"길이 (cm)")+E("text",{x:m.l+6,y:m.t+14,"font-size":12,fill:"#5b6470"},"무게 (g) · 0 아래는 있을 수 없는 무게");
  pl.innerHTML=svg(W,Hh,g,"물고기 길이와 무게, 두 회귀선");res.innerHTML="";
  res.append(h("div",{class:"scroll",html:'<table class="tbl"><tr><th>잣대</th><th>직선</th><th>로그-로그</th><th>더 나은 쪽</th></tr><tr><td>RMSE (g)</td><td>140.9</td><td>298.5</td><td>직선</td></tr><tr><td>평균 % 오차</td><td>168.9%</td><td>29.5%</td><td>로그-로그</td></tr><tr><td>음수 무게 예측</td><td>19마리</td><td>0마리</td><td>로그-로그</td></tr><tr><td>200g 미만 RMSE</td><td>86.0 g</td><td>17.8 g</td><td>로그-로그</td></tr></table>'}),
   verdict(zoom?"작은 물고기 구간에서 직선(초록)은 0 아래로 내려갑니다. 로그-로그 곡선(주황)은 점들을 따라 휘어집니다.":"큰 물고기(오른쪽 위)에서는 직선이 오차를 덜 냅니다. RMSE는 큰 오차를 제곱해 평균하므로 큰 물고기에 끌려갑니다.",zoom))}
 run()};

/* 6 Keras 학습 곡선 */
X.keras=function(p){var Hs=D.hist||[],A=D.acc||[0,0],W=600,Hh=300,m={l:50,r:50,t:14,b:40},lx=function(v){return m.l+Math.log10(v)/Math.log10(3000)*(W-m.l-m.r)},
 ly=function(v){return Hh-m.b-(Math.min(v,2.2)/2.2)*(Hh-m.t-m.b)},la=function(v){return Hh-m.b-v*(Hh-m.t-m.b)},g="";
 [1,10,100,1000,3000].forEach(function(v){g+=E("line",{x1:lx(v),x2:lx(v),y1:m.t,y2:Hh-m.b,stroke:"#eef2f6"})+E("text",{x:lx(v),y:Hh-m.b+16,"font-size":11,"text-anchor":"middle",fill:"#5b6470"},v)});
 [0,.5,1].forEach(function(v){g+=E("text",{x:W-m.r+6,y:la(v)+4,"font-size":11,fill:"#0f766e"},pct(v,0))});[0,1,2].forEach(function(v){g+=E("text",{x:m.l-6,y:ly(v)+4,"font-size":11,"text-anchor":"end",fill:"#ea580c"},v)});
 g+=E("path",{d:Hs.map(function(q,i){return (i?"L":"M")+lx(q[0]).toFixed(1)+" "+ly(q[1]).toFixed(1)}).join(""),fill:"none",stroke:"#ea580c","stroke-width":3});
 g+=E("path",{d:Hs.map(function(q,i){return (i?"L":"M")+lx(q[0]).toFixed(1)+" "+la(q[2]).toFixed(1)}).join(""),fill:"none",stroke:"#0f766e","stroke-width":3});
 g+=E("text",{x:(W+m.l)/2,y:Hh-6,"font-size":12,"text-anchor":"middle",fill:"#5b6470"},"에포크 (로그 눈금)");
 p.append(h("p",{class:"legend",html:'<span style="background:#ea580c"></span>학습용 손실(왼쪽 눈금) <span style="background:#0f766e"></span>학습용 정확도(오른쪽 눈금)'}),h("div",{class:"svgbox",html:svg(W,Hh,g,"Keras 학습 곡선")}),
  bars([["2주 NumPy 손코드 — 시험용",.936,"c2","93.6%"],["3주 Keras — 시험용",A[1],"c1",pct(A[1])],["둘 다 — 학습용",A[0],"c4",pct(A[0])]],1),
  verdict("같은 구조(가중치 231개)·같은 학습률·같은 나누기인데 시작 가중치가 달라 시험용에서 3마리 차이가 났습니다. 학습용은 둘 다 100%입니다.",false))};

/* 7 브라우저 선별기 */
X.deploy=function(p){var N=D.net||{},KO={Bream:"도미",Parkki:"파르키",Perch:"농어",Pike:"강꼬치",Roach:"로치",Smelt:"빙어",Whitefish:"화이트피시"},res=h("div",{class:"res"});
 var s=[slider("무게 (g)",5,1600,5,500,function(v){return v+" g"},run),slider("길이 1 (cm)",7,60,0.5,29,function(v){return fmt(v,1)},run),slider("길이 2 (cm)",8,64,0.5,31.5,function(v){return fmt(v,1)},run),
  slider("길이 3 (cm)",8,68,0.5,35,function(v){return fmt(v,1)},run),slider("높이 (cm)",1.5,19,0.1,13.8,function(v){return fmt(v,1)},run),slider("너비 (cm)",1,8.2,0.1,4.9,function(v){return fmt(v,1)},run)];
 var pre=h("div",{class:"btns"});[["도미 같은",[500,29,31.5,35,13.8,4.9]],["농어 같은",[250,24,26,27.8,7.2,4.4]],["강꼬치 같은",[700,44,47,50.3,7.8,5.3]],["빙어 같은",[10,10.5,11,12,2,1.2]],["학습에 없던 조합(짧고 무거움)",[1500,15,16,17,4,2]]].forEach(function(q){pre.appendChild(btn(q[0],function(){q[1].forEach(function(v,i){s[i].set(v)})},"ghost"))});
 p.append(pre,h("div",{class:"ctls"},s.map(function(x){return x.el})),res);s.forEach(function(x){x.init()});
 function sig(u){return 1/(1+Math.exp(-u))}
 function run(){var x=s.map(function(q){return q.get()}),xt=x.map(function(v,i){return (v-N.mu[i])/N.sd[i]}),hh=[],z=[];
  for(var j=0;j<N.b1.length;j++){var u=N.b1[j];for(var i=0;i<6;i++)u+=xt[i]*N.W1[i][j];hh.push(sig(u))}
  for(var k=0;k<7;k++){var v=N.b2[k];for(j=0;j<hh.length;j++)v+=hh[j]*N.W2[j][k];z.push(v)}var mx=Math.max.apply(null,z),e=z.map(function(a){return Math.exp(a-mx)}),S=e.reduce(function(a,b){return a+b}),pp=e.map(function(a){return a/S});
  var best=pp.indexOf(Math.max.apply(null,pp)),far=xt.some(function(v){return Math.abs(v)>3});
  res.innerHTML="";res.append(bars(N.sp.map(function(sn,i){return [KO[sn]||sn,pp[i],i===best?"c1":"c2",fmt(pp[i],3)]}),1),
   kv([["판정",KO[N.sp[best]]||N.sp[best]],["표준화한 값의 범위",fmt(Math.min.apply(null,xt),1)+" ~ "+fmt(Math.max.apply(null,xt),1)]]),
   verdict(far?"표준화한 값이 ±3을 넘는 특징이 있습니다. <b>학습 때 거의 본 적 없는 물고기</b>입니다. 모델은 그래도 한 종을 고르지만, 현장에서는 이런 입력을 경고로 걸러야 합니다.":"노트북에서 학습한 가중치 231개와 학습용 평균·표준편차로 이 브라우저가 직접 계산한 확률입니다.",!far))}
 run()};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
