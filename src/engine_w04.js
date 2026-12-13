/* 4주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W04)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W04||{};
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

/* 1 한 방향으로 내려가기: b를 최적값에 두고 w만 */
X.gd1=function(p){var S=ystats(),opt=fit(S.xs,S.y),ws=opt[0],bs=opt[1],Jmin=J(S.xs,S.y,ws,bs),res=h("div",{class:"res"});
 var eta=slider("학습률 η",0.05,1.2,0.05,0.3,function(v){return fmt(v,2)},run),w0=slider("시작 w",-2,4,0.5,-1.5,function(v){return fmt(v,1)},run);
 p.append(h("div",{class:"ctls"},[eta.el,w0.el]),res);eta.init();w0.init();
 function run(){var e=eta.get(),w=w0.get(),path=[w];for(var t=0;t<30;t++){var g=2*(w-ws);w=w-e*g;path.push(w);if(Math.abs(w)>50)break}
  var Wd=560,H=260,L=50,R=12,T=12,B=34,lo=-2.5,hi=4.5,Jhi=J(S.xs,S.y,lo,bs)+1,Xf=function(v){return L+(Wd-L-R)*(v-lo)/(hi-lo)},Yf=function(j){return T+(H-T-B)*(1-Math.min(j,Jhi)/Jhi)},g="",d="";
  for(var v=lo;v<=hi+1e-9;v+=0.05)d+=(d?"L":"M")+Xf(v).toFixed(1)+" "+Yf(J(S.xs,S.y,v,bs)).toFixed(1);
  g+=E("path",{d:d,fill:"none",stroke:"#94a3b8","stroke-width":2})+E("line",{x1:Xf(ws),x2:Xf(ws),y1:T,y2:H-B,stroke:"#0f766e","stroke-dasharray":"4 4"})+E("text",{x:Xf(ws)+4,y:T+12,"font-size":11,fill:"#0f766e"},"가장 낮은 곳 w = "+fmt(ws,3));
  for(var i=0;i<path.length-1&&i<12;i++){var a=path[i],c=path[i+1];if(c<lo-3||c>hi+3)break;g+=E("line",{x1:Xf(a),y1:Yf(J(S.xs,S.y,a,bs)),x2:Xf(c),y2:Yf(J(S.xs,S.y,c,bs)),stroke:"#ea580c","stroke-width":1.6,"marker-end":""})}
  path.slice(0,13).forEach(function(a,i){if(a<lo||a>hi)return;g+=E("circle",{cx:Xf(a),cy:Yf(J(S.xs,S.y,a,bs)),r:i?4:6,fill:i?"#ea580c":"#fff",stroke:"#ea580c","stroke-width":2})});
  [-2,0,2,4].forEach(function(t){g+=E("text",{x:Xf(t),y:H-B+16,"text-anchor":"middle","font-size":11,fill:"#64748b"},t)});g+=E("text",{x:(L+Wd)/2,y:H-4,"text-anchor":"middle","font-size":12,fill:"#334155"},"기울기 w (절편 b는 가장 좋은 값 "+fmt(bs,2)+"에 고정)");
  var rows=path.slice(0,6).map(function(a,i){return [i,fmt(a,3),fmt(J(S.xs,S.y,a,bs),4),i<path.length-1?fmt(2*(a-ws),3):""]});
  var last=path[path.length-1],ok=Math.abs(last-ws)<1e-3,bounce=Math.abs(e-1)<1e-9,div=e>1;
  res.innerHTML="";res.append(h("div",{class:"svgbox",html:svg(Wd,H,g,"한 방향 경사하강 경로")}),tbl(["걸음","w","J(w)","기울기 dJ/dw"],rows),
   verdict(div?"η가 1보다 커서 <b>한 걸음마다 골짜기를 넘어가 점점 멀어집니다(발산)</b>.":bounce?"η = 1이면 <b>골짜기 양쪽을 똑같은 높이로 영원히 오갑니다</b>. 조금만 더 크면 발산합니다.":ok?(Math.abs(e-0.5)<1e-9?"η = 0.5면 <b>한 걸음에 바닥</b>에 닿습니다. 이 손실 면의 굽은 정도(2)에 딱 맞는 걸음입니다.":"30걸음 안에 바닥(w = "+fmt(ws,3)+")에 닿았습니다. η가 작을수록 걸음 수가 늘어납니다."):"아직 바닥에 닿지 못했습니다. η를 키워 보세요.",ok))}
 run()};

/* 2 손실 면: 표준화 전/후 */
X.contour=function(p){var S=ystats(),mode="raw",res=h("div",{class:"res"}),bs=h("div",{class:"btns"});
 [["raw","표준화 전 (log 길이 그대로)"],["std","표준화 후"]].forEach(function(m){bs.appendChild(btn(m[1],function(){mode=m[0];eta.set(mode==="raw"?0.05:0.3)}))});
 var eta=slider("학습률 η",0.01,1.05,0.01,0.05,function(v){return fmt(v,2)},run);p.append(bs,h("div",{class:"ctls"},[eta.el]),res);eta.init();
 function run(){Array.prototype.forEach.call(bs.children,function(b,i){b.classList.toggle("on",(i===0)===(mode==="raw"))});
  var xx=mode==="raw"?D.x:S.xs,y=S.y,o=fit(xx,y),Jm=J(xx,y,o[0],o[1]),e=eta.get(),w=0,b=0,path=[[0,0]],stat="";
  var m2=0,m1=0;xx.forEach(function(v){m2+=v*v;m1+=v});m2/=xx.length;m1/=xx.length;var tr=m2+1,dt=m2-m1*m1,l1=(tr+Math.sqrt(tr*tr-4*dt))/2,l2=(tr-Math.sqrt(tr*tr-4*dt))/2;/* H/2의 고윳값 */
  var reach=null;for(var t=1;t<500;t++){var g=grad(xx,y,w,b);w-=e*g[0];b-=e*g[1];path.push([w,b]);var j=J(xx,y,w,b);if(reach==null&&j<Jm+0.01)reach=t;if(!isFinite(j)||j>1e6){stat="div";break}}
  var wr=mode==="raw"?[-1,5]:[-0.6,2.4],br=mode==="raw"?[-9,7]:[-0.5,6.5],Wd=560,H=320,L=50,R=12,T=12,B=36;
  var Xf=function(v){return L+(Wd-L-R)*(v-wr[0])/(wr[1]-wr[0])},Yf=function(v){return T+(H-T-B)*(1-(v-br[0])/(br[1]-br[0]))},g2="";
  /* 같은 높이 선: (Δw,Δb)ᵀ(H/2)(Δw,Δb) = 단계 높이 → 고유벡터 방향 타원 */
  var th=Math.atan2(l1-m2,m1),c=Math.cos(th),s=Math.sin(th);
  [0.02,0.1,0.4,1.5,5,15].forEach(function(lv){var d="";for(var k=0;k<=72;k++){var a=k/72*2*Math.PI,u=Math.sqrt(lv/l1)*Math.cos(a),v=Math.sqrt(lv/l2)*Math.sin(a);var dw=u*c-v*s,db=u*s+v*c;d+=(k?"L":"M")+Xf(o[0]+dw).toFixed(1)+" "+Yf(o[1]+db).toFixed(1)}
   g2+=E("path",{d:d+"Z",fill:"none",stroke:"#cbd5e1","stroke-width":1.2})});
  g2+=E("circle",{cx:Xf(o[0]),cy:Yf(o[1]),r:5,fill:"#0f766e"});
  var d="";path.forEach(function(q,i){var px=Math.max(-50,Math.min(Wd+50,Xf(q[0]))),py=Math.max(-50,Math.min(H+50,Yf(q[1])));d+=(i?"L":"M")+px.toFixed(1)+" "+py.toFixed(1)});
  g2+=E("path",{d:d,fill:"none",stroke:"#ea580c","stroke-width":1.6})+E("circle",{cx:Xf(0),cy:Yf(0),r:5,fill:"#fff",stroke:"#ea580c","stroke-width":2});
  g2+=E("text",{x:(L+Wd)/2,y:H-6,"text-anchor":"middle","font-size":12,fill:"#334155"},"기울기 w")+E("text",{x:L+6,y:T+14,"font-size":12,fill:"#334155"},"절편 b");
  [wr[0],(wr[0]+wr[1])/2,wr[1]].forEach(function(t){g2+=E("text",{x:Xf(t),y:H-B+16,"text-anchor":"middle","font-size":11,fill:"#64748b"},fmt(t,1))});
  [br[0],(br[0]+br[1])/2,br[1]].forEach(function(t){g2+=E("text",{x:L-6,y:Yf(t)+4,"text-anchor":"end","font-size":11,fill:"#64748b"},fmt(t,1))});
  var lim=1/l1,jl=J(xx,y,w,b);
  res.innerHTML="";res.append(h("div",{class:"svgbox",html:svg(Wd,H,g2,"손실 면의 같은 높이 선과 경사하강 경로")}),
   kv([["가장 가파른 방향 굽은 정도",fmt(2*l1,3)],["가장 완만한 방향",fmt(2*l2,3)],["길쭉함(비율)",fmt(l1/l2,0)+"배"],["발산하지 않는 η 한계",fmt(lim,4)],["바닥 근처(J < 최솟값+0.01)까지",stat?"발산":reach?reach+"걸음":"500걸음 안에 못 감"],["500걸음 뒤 J (노트북과 같은 셈)",stat?"∞":fmt(jl,4)]]),
   verdict(stat?"η가 한계 "+fmt(lim,4)+"를 넘었습니다. <b>가파른 방향으로 튕겨 나가 발산</b>합니다.":mode==="raw"?"표준화 전에는 손실 면이 <b>"+fmt(l1/l2,0)+"배 길쭉한 골짜기</b>입니다. 큰 η는 가파른 쪽에서 튕기고, 작은 η는 완만한 쪽에서 기어갑니다.":"표준화하면 같은 높이 선이 <b>원</b>이 됩니다. 어느 방향으로든 같은 걸음이 통해 η를 크게 잡아도 곧장 바닥으로 갑니다.",mode==="std"&&!stat))}
 run()};

/* 3 배치 크기 */
X.batch=function(p){var B=D.batch||{},names=Object.keys(B),upd={"배치":1,"미니배치":10,"확률적":158};
 p.append(lines(names.map(function(k,i){return [k+" (에포크당 "+upd[k]+"번 고침)",B[k],COL[i]]}),{log:true,yl:"손실 J (로그 눈금)",label:"배치 크기별 학습 곡선"}),
  tbl(["방식","한 번 고칠 때 보는 물고기","에포크당 고침","1에포크 뒤 J","30에포크 뒤 J"],names.map(function(k){return [k,k==="배치"?"158마리 전부":k==="미니배치"?"16마리":"1마리",upd[k],fmt(B[k][0],4),fmt(B[k][B[k].length-1],4)]})),
  verdict("에포크(물고기 전체를 한 번 훑기) 수가 같아도 <b>고치는 횟수</b>가 다릅니다. 배치는 한 에포크에 한 번만 고쳐 1에포크 뒤 J가 "+fmt(B["배치"][0],2)+"로 아직 높고, 미니배치·확률적은 금세 내려갑니다.",true))};

/* 4 학습률 일정 */
X.sched=function(p){var S=D.sched||{},LR=D.lr||{},names=Object.keys(S),on=names.slice(),box=h("div",{}),bs=h("div",{class:"btns"});
 names.forEach(function(k,i){bs.appendChild(btn(k,function(e){var j=on.indexOf(k);if(j>=0&&on.length>1)on.splice(j,1);else if(j<0)on.push(k);run()}))});p.append(bs,box);
 function sd(a){var m=a.reduce(function(s,v){return s+v},0)/a.length;return [m,Math.sqrt(a.reduce(function(s,v){return s+(v-m)*(v-m)},0)/a.length)]}
 function run(){Array.prototype.forEach.call(bs.children,function(b,i){b.classList.toggle("on",on.indexOf(names[i])>=0)});var ser=names.map(function(k,i){return [k,S[k],COL[i]]}).filter(function(s){return on.indexOf(s[0])>=0});
  box.innerHTML="";box.append(h("div",{class:"two"},[lines(names.map(function(k,i){return [k,LR[k],COL[i]]}).filter(function(s){return on.indexOf(s[0])>=0}),{yl:"학습률 η",dec:3,H:220,label:"에포크별 학습률"}),
   lines(ser,{log:true,yl:"손실 J (로그 눈금)",H:220,label:"학습률 일정별 손실"})]),
   tbl(["일정","마지막 5에포크 J 평균","흔들림(표준편차)"],names.map(function(k){var r=sd(S[k].slice(-5));return [k,fmt(r[0],5),fmt(r[1],5)]})),
   verdict("확률적 경사하강(한 마리씩)은 걸음마다 방향이 조금씩 틀려 <b>고정 η에서는 바닥 근처를 계속 흔들립니다</b>. 학습률을 줄여 가면 흔들림이 "+fmt(sd(S["고정"].slice(-5))[1],5)+" → "+fmt(sd(S["코사인"].slice(-5))[1],5)+"로 줄어듭니다.",true))}
 run()};

/* 5 층마다 기울기 크기 */
X.grads=function(p){var G=D.grads||{},names=Object.keys(G),cur=0,res=h("div",{class:"res"}),bs=h("div",{class:"btns"});
 names.forEach(function(k,i){bs.appendChild(btn(k.replace("glorot_normal","Glorot").replace("he_normal","He"),function(){cur=i;run()}))});p.append(bs,res);
 function run(){Array.prototype.forEach.call(bs.children,function(b,i){b.classList.toggle("on",i===cur)});var g=G[names[cur]],W=560,H=260,L=58,R=12,T=12,B=40,lo=-8,hi=1.5;
  var Y=function(v){return T+(H-T-B)*(1-(Math.log10(Math.max(v,1e-9))-lo)/(hi-lo))},bw=(W-L-R)/g.length,s="";
  for(var e=lo;e<=1;e++){s+=E("line",{x1:L,x2:W-R,y1:Y(Math.pow(10,e)),y2:Y(Math.pow(10,e)),stroke:"#e2e8f0"})+E("text",{x:L-6,y:Y(Math.pow(10,e))+4,"text-anchor":"end","font-size":11,fill:"#64748b"},"10^"+e)}
  g.forEach(function(v,i){var x=L+i*bw+3,y=Y(v);s+=E("rect",{x:x,y:y,width:bw-6,height:H-B-y,rx:3,fill:i===g.length-1?"#94a3b8":v<1e-4?"#dc2626":v>1?"#ea580c":"#0f766e"})+E("text",{x:x+(bw-6)/2,y:H-B+14,"text-anchor":"middle","font-size":11,fill:"#64748b"},i===g.length-1?"출력":(i+1))});
  s+=E("text",{x:(L+W)/2,y:H-4,"text-anchor":"middle","font-size":12,fill:"#334155"},"층 (1 = 입력에 가장 가까운 층)");
  var r=g[0]/g[g.length-2];
  res.innerHTML="";res.append(h("div",{class:"svgbox",html:svg(W,H,s,"층마다 기울기 크기(로그 눈금)")}),kv([["첫 층 기울기",sci(g[0])],["마지막 은닉층",sci(g[g.length-2])],["첫 층 ÷ 마지막 은닉층",sci(r)]]),
   verdict(r<1e-3?"앞쪽 층의 기울기가 뒤쪽의 <b>"+sci(r)+"배</b>입니다. 앞 층은 거의 고쳐지지 않습니다(<b>기울기 소실</b>).":r<0.1?"앞으로 갈수록 기울기가 꾸준히 줄어 첫 층은 마지막 은닉층의 <b>"+fmt(r,3)+"배</b>입니다. 층을 더 쌓으면 더 작아집니다(<b>소실이 시작되는 중</b>).":r>3?"앞쪽으로 갈수록 기울기가 <b>커집니다</b>. 층이 더 깊으면 걸음이 폭발할 수 있습니다(<b>기울기 폭주</b>) — 이 경우 tanh가 ±1 근처에 붙어(포화) 학습도 잘 안 됩니다.":"층마다 기울기 크기가 <b>비슷한 범위</b>에 있습니다. 모든 층이 고르게 배울 수 있습니다.",r>=1e-3&&r<=3))}
 run()};

/* 6 초기화: 층별 출력 크기 + 학습 결과 */
X.init=function(p){var A=D.astd||{},T=D.train||{},names=Object.keys(A),lab={"Var(w) = 1":"tanh + N(0,1)","Var(w) = 2/(n_in + n_out)":"tanh + Glorot","ReLU에 Glorot":"ReLU + Glorot","Var(w) = 2/n_in":"ReLU + He"};
 p.append(lines(names.map(function(k,i){return [lab[k]||k,A[k],COL[i]]}),{log:true,lo:1e-4,hi:3,yl:"층 출력의 표준편차 (로그 눈금)",xl:"층 (20층 신경망, 폭 64)",xt:[1,5,10,15,20],label:"층별 신호 크기"}),
  h("h4",{text:"10층 신경망을 300에포크 학습한 정확도(시작값 세 번의 평균, 점은 각 회)"}));
 var tn=Object.keys(T),W=560,H=40+tn.length*34,L=170,R=50,s="",X0=function(v){return L+(W-L-R)*v};
 s+=E("line",{x1:X0(0.354),x2:X0(0.354),y1:8,y2:H-14,stroke:"#94a3b8","stroke-dasharray":"4 4"})+E("text",{x:X0(0.354)+4,y:H-4,"font-size":11,fill:"#64748b"},"기준선 0.354");
 tn.forEach(function(k,i){var y=14+i*34,v=T[k][1];s+=E("text",{x:L-8,y:y+15,"text-anchor":"end","font-size":12,fill:"#334155"},k.replace("glorot_normal","Glorot").replace("he_normal","He").replace("N01","N(0,1)"))+E("rect",{x:L,y:y,width:X0(v)-L,height:20,rx:3,fill:v>0.9?"#0f766e":v>0.6?"#f59e0b":"#dc2626",opacity:.85})+E("text",{x:X0(Math.max.apply(null,[v].concat(T[k][2])))+10,y:y+15,"font-size":12,fill:"#0f172a"},fmt(v,3));
  T[k][2].forEach(function(a){s+=E("circle",{cx:X0(a),cy:y+10,r:4,fill:"#fff",stroke:"#0f172a","stroke-width":1.4})})});
 p.append(h("div",{class:"svgbox",html:svg(W,H,s,"초기화와 활성함수 조합별 학습 정확도")}),
  verdict("신호 크기를 층마다 지키는 짝 — <b>tanh에는 Glorot, ReLU에는 He</b> — 이 깊은 층에서도 학습이 됩니다. 시그모이드는 Glorot을 써도 10층에서는 기준선에 머물렀고, ReLU + He도 세 번 중 한 번은 시작값 운이 나빠 멈췄습니다(죽은 ReLU).",true))};

/* 7 사전 학습 */
X.pretrain=function(p){var P=D.pre||{},names=Object.keys(P);
 p.append(lines(names.map(function(k,i){return [k,P[k],i?"#0f766e":"#94a3b8"]}),{yl:"학습용 정확도",lo:0.3,hi:0.7,xt:[1,50,100,150,200],base:0.354,label:"사전 학습 유무별 정확도 곡선"}),
  tbl(["시작","20에포크","50에포크","200에포크"],names.map(function(k){var c=P[k];return [k,fmt(c[19],3),fmt(c[49],3),fmt(c[c.length-1],3)]})),
  verdict("작은 무작위 값으로 시작한 4층 시그모이드 신경망은 200에포크 내내 기준선(가장 흔한 종만 답하기)에 갇혔고, 층마다 먼저 '요약'을 배워 둔 신경망은 빠져나왔습니다. <b>좋은 시작점</b>이 학습을 바꾼다는 2006년의 발견입니다.",true))};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
