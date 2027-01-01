/* 5주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W04)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W05||{};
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
var ETAS=[0.001,0.003,0.01,0.03,0.05,0.08,0.1,0.3,0.5,1,2],ONAME=["SGD","모멘텀","네스테로프","AdaGrad","RMSProp","Adam"];
function optStep(name,p,s,t,e,xx,y){var g=function(q){return grad(xx,y,q[0],q[1])};
 if(name==="SGD"){var a=g(p);return [p[0]-e*a[0],p[1]-e*a[1]]}
 if(name==="모멘텀"){var a=g(p),v=s.v||[0,0];s.v=[0.9*v[0]-e*a[0],0.9*v[1]-e*a[1]];return [p[0]+s.v[0],p[1]+s.v[1]]}
 if(name==="네스테로프"){var v=s.v||[0,0],a=g([p[0]+0.9*v[0],p[1]+0.9*v[1]]);s.v=[0.9*v[0]-e*a[0],0.9*v[1]-e*a[1]];return [p[0]+s.v[0],p[1]+s.v[1]]}
 var a=g(p),G=s.G||[0,0];
 if(name==="AdaGrad"){s.G=[G[0]+a[0]*a[0],G[1]+a[1]*a[1]];return [p[0]-e/(Math.sqrt(s.G[0])+1e-8)*a[0],p[1]-e/(Math.sqrt(s.G[1])+1e-8)*a[1]]}
 if(name==="RMSProp"){s.G=[0.9*G[0]+0.1*a[0]*a[0],0.9*G[1]+0.1*a[1]*a[1]];return [p[0]-e/(Math.sqrt(s.G[0])+1e-8)*a[0],p[1]-e/(Math.sqrt(s.G[1])+1e-8)*a[1]]}
 var m=s.m||[0,0],V=s.V||[0,0];s.m=[0.9*m[0]+0.1*a[0],0.9*m[1]+0.1*a[1]];s.V=[0.999*V[0]+0.001*a[0]*a[0],0.999*V[1]+0.001*a[1]*a[1]];
 var c1=1-Math.pow(0.9,t),c2=1-Math.pow(0.999,t);return [p[0]-e*(s.m[0]/c1)/(Math.sqrt(s.V[0]/c2)+1e-8),p[1]-e*(s.m[1]/c1)/(Math.sqrt(s.V[1]/c2)+1e-8)]}

/* 1 최적화기 여섯 */
X.opt=function(p){var xx=D.x,y=D.y,o=fit(xx,y),Jm=J(xx,y,o[0],o[1]),cur="Adam",res=h("div",{class:"res"}),bs=h("div",{class:"btns"});
 ONAME.forEach(function(n){bs.appendChild(btn(n,function(){cur=n;sl.set(ETAS.indexOf(D.eta[n]))}))});
 var sl=slider("학습률 η",0,ETAS.length-1,1,ETAS.indexOf(D.eta[cur]),function(v){return String(ETAS[v])+(ETAS[v]===D.eta[cur]?" (가장 좋은 값)":"")},run);
 p.append(bs,h("div",{class:"ctls"},[sl.el]),res);sl.init();
 var m2=0,m1=0;xx.forEach(function(v){m2+=v*v;m1+=v});m2/=xx.length;m1/=xx.length;var tr=m2+1,dt=m2-m1*m1,l1=(tr+Math.sqrt(tr*tr-4*dt))/2,l2=(tr-Math.sqrt(tr*tr-4*dt))/2,th=Math.atan2(l1-m2,m1),c=Math.cos(th),s=Math.sin(th);
 function run(){Array.prototype.forEach.call(bs.children,function(b,i){b.classList.toggle("on",ONAME[i]===cur)});
  var e=ETAS[sl.get()],q=[0,0],st={},path=[[0,0]],Js=[],div=false;
  for(var t=1;t<=300;t++){q=optStep(cur,q,st,t,e,xx,y);path.push(q);var j=J(xx,y,q[0],q[1]);Js.push(j);if(!isFinite(j)||j>1e6){div=true;break}}
  var wr=[-1,5],br=[-9,7],Wd=560,H=300,L=50,R=12,T=12,B=36,Xf=function(v){return L+(Wd-L-R)*(v-wr[0])/(wr[1]-wr[0])},Yf=function(v){return T+(H-T-B)*(1-(v-br[0])/(br[1]-br[0]))},g="";
  [0.02,0.1,0.4,1.5,5,15].forEach(function(lv){var d="";for(var k=0;k<=72;k++){var a=k/72*2*Math.PI,u=Math.sqrt(lv/l1)*Math.cos(a),v=Math.sqrt(lv/l2)*Math.sin(a);d+=(k?"L":"M")+Xf(o[0]+u*c-v*s).toFixed(1)+" "+Yf(o[1]+u*s+v*c).toFixed(1)}g+=E("path",{d:d+"Z",fill:"none",stroke:"#cbd5e1","stroke-width":1.2})});
  var d="";path.forEach(function(q,i){d+=(i?"L":"M")+Math.max(-50,Math.min(Wd+50,Xf(q[0]))).toFixed(1)+" "+Math.max(-50,Math.min(H+50,Yf(q[1]))).toFixed(1)});
  g+=E("circle",{cx:Xf(o[0]),cy:Yf(o[1]),r:5,fill:"#0f766e"})+E("path",{d:d,fill:"none",stroke:"#ea580c","stroke-width":1.5})+E("circle",{cx:Xf(0),cy:Yf(0),r:5,fill:"#fff",stroke:"#ea580c","stroke-width":2});
  g+=E("text",{x:(L+Wd)/2,y:H-6,"text-anchor":"middle","font-size":12,fill:"#334155"},"기울기 w")+E("text",{x:L+6,y:T+14,"font-size":12,fill:"#334155"},"절편 b");
  var near=Js.findIndex(function(j){return j<Jm+0.01});
  res.innerHTML="";res.append(h("div",{class:"two"},[h("div",{class:"svgbox",html:svg(Wd,H,g,cur+" 경로")}),
   lines(ONAME.map(function(n,i){return [n+" (η="+D.eta[n]+")",D.J[n],n===cur?"#ea580c":["#94a3b8","#0f766e","#2563eb","#9333ea","#64748b","#f59e0b"][i],n===cur?3.2:1.6]}),{log:true,yl:"손실 J (로그, 저마다 가장 좋은 η)",xl:"걸음",xt:[1,100,200,300],H:300,label:"최적화기별 손실 곡선"})]),
   kv([["최적화기",cur],["η",String(e)],["300걸음 뒤 J",div?"발산":fmt(Js[Js.length-1],4)],["바닥 근처(J < 최솟값+0.01)까지",div?"발산":near>=0?(near+1)+"걸음":"못 감"]]),
   verdict(div?"이 η에서는 발산합니다. 적응형 최적화기도 η가 지나치면 튕겨 나갑니다.":{"SGD":"SGD는 가장 좋은 η에서도 300걸음 안에 바닥에 못 갑니다. 비스듬한 골짜기를 따라 기어가기 때문입니다.","모멘텀":"모멘텀은 골짜기를 따라 쌓인 관성으로 <b>가장 빨리(66걸음)</b> 바닥 근처에 닿았습니다. 지그재그는 서로 상쇄되고 골짜기 방향 움직임만 쌓입니다.","네스테로프":"네스테로프는 모멘텀과 비슷하지만, 미리 가 본 자리의 기울기로 브레이크를 걸어 덜 넘어갑니다. 이 골짜기에서는 큰 η에서 오히려 불안정했습니다.","AdaGrad":"AdaGrad는 기울기 제곱을 계속 더해 나누기 때문에 <b>걸음이 점점 0으로 줄어</b> 바닥 전에 멈춰 갑니다.","RMSProp":"RMSProp은 최근 기울기만 기억해 걸음이 죽지 않지만, 관성이 없어 바닥 근처에서 흔들립니다.","Adam":"Adam은 모멘텀(관성) + RMSProp(방향별 걸음)을 합쳐 바닥에 닿았습니다. 다만 이 골짜기는 w와 b가 얽힌 <b>비스듬한</b> 골짜기라 방향별 조절의 이득이 크지 않습니다."}[cur],!div&&near>=0))}
 run()};

/* 2 손글씨 사진 */
function digit(px,size,cls){var s="";for(var i=0;i<64;i++){var v=px[i];if(v)s+=E("rect",{x:i%8,y:Math.floor(i/8),width:1,height:1,fill:"rgb("+Math.round(255-v*15.9)+","+Math.round(255-v*15.9)+","+Math.round(255-v*15.9)+")"})}
 return '<svg viewBox="0 0 8 8" width="'+size+'" height="'+size+'" class="'+(cls||"")+'" style="background:#fff;border:1px solid #e2e8f0;shape-rendering:crispEdges" role="img" aria-label="손글씨 숫자">'+s+"</svg>"}
X.digits=function(p){var I=D.imgs||[],box=h("div",{style:"display:flex;flex-wrap:wrap;gap:8px"});
 I.forEach(function(r){box.appendChild(h("div",{style:"text-align:center;font-size:.8rem;color:#475569",html:digit(r[2],56)+"<br>정답 "+r[0]}))});
 p.append(box,verdict("8×8 = 64개의 밝기(0~16)가 한 장입니다. 신경망은 이것을 <b>한 줄 64개 숫자</b>로 펴서 받습니다. 6주에는 펴지 않고 모양 그대로 보는 방법(합성곱)을 배웁니다.",true))};

/* 3 학습 이력 */
X.history=function(p){var h0=(D.H||{})["규제 없음"],mode="loss",box=h("div",{}),bs=h("div",{class:"btns"});
 [["loss","손실"],["accuracy","정확도"]].forEach(function(m){bs.appendChild(btn(m[1],function(){mode=m[0];run()}))});p.append(bs,box);
 function run(){Array.prototype.forEach.call(bs.children,function(b,i){b.classList.toggle("on",(i===0)===(mode==="loss"))});var vl=h0.val_loss,best=vl.indexOf(Math.min.apply(null,vl));
  box.innerHTML="";box.append(lines([["학습용 300장",h0[mode],"#2563eb"],["검증용 500장",h0["val_"+mode],"#ea580c"]],mode==="loss"?{log:true,yl:"손실 (로그 눈금)",xt:[1,best+1,100,200],label:"학습 이력 손실"}:{yl:"정확도",lo:0.5,hi:1,xt:[1,best+1,100,200],label:"학습 이력 정확도"}),
   kv([["검증 손실 최저",(best+1)+"에포크 · "+fmt(vl[best],3)],["200에포크 학습 손실",fmt(h0.loss[199],4)],["200에포크 검증 손실",fmt(vl[199],3)],["200에포크 검증 정확도",fmt(h0.val_accuracy[199],3)]]),
   verdict(best+1+"에포크 뒤로 학습 손실은 계속 0으로 내려가는데 검증 손실은 "+fmt(vl[best],3)+" → "+fmt(vl[199],3)+"로 <b>다시 올라갑니다</b>. 정확도는 그대로인데 틀린 사진에 더 확신하게 된 것입니다 — 외우기 시작한 신호(과적합)입니다.",false))}
 run()};

function curves(p,keys,metric,o){var H=D.H||{};p.append(lines(keys.map(function(k,i){return [k,H[k][metric],COL[i]]}),o),
 tbl(["설정","학습 정확도","검증 정확도","검증 손실(마지막)","검증 손실(최저)"],keys.map(function(k){var x=H[k],n=x.loss.length-1;return [k,fmt(x.accuracy[n],3),fmt(x.val_accuracy[n],3),fmt(x.val_loss[n],3),fmt(Math.min.apply(null,x.val_loss),3)]})))}
/* 4 L2·L1 */
X.l2=function(p){curves(p,["규제 없음","L2 λ=0.0001","L2 λ=0.001","L2 λ=0.01","L1 λ=1e-4"],"val_loss",{log:true,yl:"검증 손실 (로그 눈금)",xt:[1,50,100,150,200],label:"규제별 검증 손실"});
 p.append(verdict("L2 λ = 0.0001·0.001은 검증 손실이 0.253 → 0.218·0.230으로 덜 올라갔습니다. λ = 0.01의 0.388에는 벌점 0.168이 들어 있습니다(빼면 0.220). 검증 정확도 차이는 1%포인트 안쪽입니다.",true))};
/* 5 드롭아웃 */
X.dropout=function(p){var rate=slider("끄는 비율 p",0,0.9,0.1,0.5,function(v){return fmt(v,1)},draw),mask=h("div",{});p.append(h("div",{class:"ctls"},[rate.el]),mask,h("div",{class:"btns"},[btn("다시 뽑기(다음 미니배치)",draw)]));rate.init();
 function draw(){var q=rate.get(),W=560,Hh=120,s="",on=0;for(var i=0;i<16;i++){var keep=Math.random()>=q;if(keep)on++;var x=30+i*32;s+=E("circle",{cx:x,cy:40,r:12,fill:keep?"#0f766e":"#e2e8f0",stroke:"#334155"})+E("text",{x:x,y:76,"text-anchor":"middle","font-size":11,fill:"#334155"},keep?fmt(1/(1-q),1):"0")}
  s+=E("text",{x:30,y:104,"font-size":12,fill:"#334155"},"켜진 뉴런 "+on+"/16 · 남은 뉴런 출력은 1/(1 − p) = "+fmt(1/(1-q),2)+"배");mask.innerHTML=svg(W,Hh,s,"드롭아웃 마스크")}
 draw();curves(p,["규제 없음","드롭아웃 0.2","드롭아웃 0.5"],"val_loss",{log:true,yl:"검증 손실 (로그 눈금)",xt:[1,50,100,150,200],label:"드롭아웃별 검증 손실"});
 p.append(verdict("드롭아웃 0.5는 학습 정확도를 0.997로 조금 낮추는 대신 검증 손실을 0.253 → 0.215로 낮췄습니다. 매번 다른 뉴런 묶음으로 배우게 해 특정 뉴런에 기대는 '외우기'를 막습니다.",true))};
/* 6 조기 종료 */
X.early=function(p){var a=D.H["규제 없음"].val_loss,e=D.H["조기 종료"].val_loss,best=e.indexOf(Math.min.apply(null,e));
 p.append(lines([["규제 없음(200에포크까지)",a,"#94a3b8"],["조기 종료(멈춘 곳까지)",e,"#ea580c",3]],{log:true,yl:"검증 손실 (로그 눈금)",xt:[1,best+1,e.length,200],label:"조기 종료"}),
  kv([["가장 좋았던 에포크",(best+1)],["멈춘 에포크",e.length+" (참을성 15)"],["되돌린 검증 손실",fmt(e[best],3)],["아낀 에포크",(200-e.length)+""]]),
  verdict("검증 손실이 15에포크 연속 나아지지 않자 "+e.length+"에포크에서 멈추고, 가장 좋았던 "+(best+1)+"에포크의 가중치로 되돌렸습니다. 학습 시간은 1/5로 줄고 검증 손실은 가장 낮습니다.",true))};
/* 7 배치 정규화 */
X.bn=function(p){var H=D.H;p.append(lines([["10층 시그모이드",H["10층 시그모이드"].val_accuracy,"#94a3b8"],["10층 시그모이드 + 배치 정규화",H["10층 시그모이드 + 배치 정규화"].val_accuracy,"#0f766e",3]],{yl:"검증 정확도",lo:0,hi:1,xt:[1,10,30,60],base:0.1,basel:"찍기 0.1",label:"배치 정규화 유무"}),
  verdict("4주에 못 배우던 10층 시그모이드가 60에포크 내내 0.094(찍기 수준)에 머문 반면, 층마다 배치 정규화를 넣으니 0.928까지 올라갔습니다. 층 입력을 미니배치마다 평균 0·분산 1로 다시 맞춰 기울기가 앞 층까지 닿게 한 덕입니다.",true))};
/* 8 혼동 행렬 */
X.final=function(p){var C=D.C,W=420,L=40,T=34,cs=34,s="",mx=0;C.forEach(function(r,i){r.forEach(function(v,j){if(i!==j)mx=Math.max(mx,v)})});
 for(var i=0;i<10;i++){s+=E("text",{x:L-10,y:T+i*cs+cs/2+4,"text-anchor":"end","font-size":12,fill:"#334155"},i)+E("text",{x:L+i*cs+cs/2,y:T-8,"text-anchor":"middle","font-size":12,fill:"#334155"},i);
  for(var j=0;j<10;j++){var v=C[i][j],f=i===j?"rgba(15,118,110,"+(0.15+0.85*v/110)+")":v?"rgba(234,88,12,"+(0.2+0.8*v/mx)+")":"#f8fafc";s+=E("rect",{x:L+j*cs,y:T+i*cs,width:cs-2,height:cs-2,rx:3,fill:f})+(v?E("text",{x:L+j*cs+cs/2-1,y:T+i*cs+cs/2+4,"text-anchor":"middle","font-size":11,fill:i===j?"#fff":"#0f172a"},v):"")}}
 s+=E("text",{x:L+5*cs,y:T+10*cs+18,"text-anchor":"middle","font-size":12,fill:"#334155"},"예측한 숫자 →")+E("text",{x:10,y:T-8,"font-size":12,fill:"#334155"},"정답↓");
 var wb=h("div",{style:"display:flex;flex-wrap:wrap;gap:8px"});(D.wrong||[]).forEach(function(r){wb.appendChild(h("div",{style:"text-align:center;font-size:.78rem;color:#475569",html:digit(r[2],52)+"<br>"+r[0]+" → <b style='color:#c2410c'>"+r[1]+"</b>"}))});
 p.append(h("div",{class:"svgbox",html:svg(W,T+10*cs+26,s,"시험용 997장 혼동 행렬")}),h("h4",{text:"틀린 사진(정답 → 예측)"}),wb,
  verdict("가장 많이 헷갈린 짝은 4 → 7(5장), 8 → 1(4장), 1 → 8(3장)입니다. 8×8로 줄인 사진에서는 획이 비슷한 숫자끼리 겹칩니다. 틀린 사진을 직접 보면 사람도 헷갈릴 만한 것이 섞여 있습니다.",true))};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
