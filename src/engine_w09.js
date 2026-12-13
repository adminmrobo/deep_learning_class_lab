/* 9주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W04)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W09||{};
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




X.family=function(p){var F=D.family,names=Object.keys(F),W=560,L=150,R=110,T=10,bh=24,gap=10,H=T*2+names.length*(bh+gap),s="",lo=6,hi=8.3,Xf=function(v){return L+(W-L-R)*(Math.log10(v)-lo)/(hi-lo)};
 names.forEach(function(n,i){var y=T+i*(bh+gap),v=F[n][0];s+=E("text",{x:L-8,y:y+16,"text-anchor":"end","font-size":12,fill:"#334155"},n)+E("rect",{x:L,y:y,width:Xf(v)-L,height:bh,rx:4,fill:COL[i]})+E("text",{x:Xf(v)+6,y:y+16,"font-size":12,fill:"#0f172a"},Math.round(v/1e4).toLocaleString()+"만 · 합성곱 "+F[n][1])});
 p.append(h("div",{class:"svgbox",html:svg(W,H,s,"계보별 매개변수 수(로그 눈금)")}),tbl(["모델","핵심 생각","ImageNet 상위 5 오류율(논문 보고)"],[["AlexNet (2012)","ReLU · 드롭아웃 · GPU 두 대","15.3%"],["VGG16 (2014)","3×3만 깊게 쌓기","7.3%"],["GoogLeNet (2014)","1×1로 줄인 여러 갈래(인셉션)","6.7%"],["ResNet (2015)","지름길(잔차 연결)로 152층","3.57%"],["MobileNetV2 (2018)","휴대폰용 — 가볍게","(분류 72% 상위 1 정확도)"]]),
  verdict("매개변수는 VGG16에서 정점(1억 3,836만 개)을 찍고, 이후 모델은 <b>더 깊어지면서도 더 가벼워졌습니다</b>. 크기보다 구조의 생각(3×3, 1×1, 지름길)이 성능을 바꿨습니다.",true))};
X.vgg=function(p){var sC=slider("채널 수 C",16,512,16,64,String,run),res=h("div",{class:"res"});p.append(h("div",{class:"ctls"},[sC.el]),res);sC.init();
 function run(){var C=sC.get(),a=49*C*C,b=27*C*C,c5=25*C*C,b2=18*C*C;res.innerHTML="";res.append(kv([["5×5 한 번",c5.toLocaleString()],["3×3 두 번 (같은 범위 5)",b2.toLocaleString()],["7×7 한 번",a.toLocaleString()],["3×3 세 번 (같은 범위 7)",b.toLocaleString()]]),
  verdict("같은 범위를 보면서 매개변수는 5×5 대비 "+fmt(b2/c5*100,0)+"%, 7×7 대비 "+fmt(b/a*100,0)+"%입니다. 채널 수와 상관없이 비율은 같습니다. 게다가 층마다 ReLU가 하나씩 더 들어가 더 복잡한 모양을 배웁니다.",true))}run()};
X.onebyone=function(p){var sI=slider("입력 채널",32,512,32,192,String,run),sM=slider("1×1로 줄일 채널",4,128,4,16,String,run),sO=slider("출력 필터(5×5)",8,128,8,32,String,run),res=h("div",{class:"res"});
 p.append(h("div",{class:"ctls"},[sI.el,sM.el,sO.el]),res);[sI,sM,sO].forEach(function(s){s.init()});
 function run(){var H=28,Ci=sI.get(),M=sM.get(),Co=sO.get(),dir=H*H*Co*25*Ci,bot=H*H*M*Ci+H*H*Co*25*M;res.innerHTML="";res.append(kv([["바로 5×5",(dir/1e6).toFixed(1)+"백만 번"],["1×1 → 5×5",(bot/1e6).toFixed(1)+"백만 번"],["줄어든 배수",fmt(dir/bot,1)+"배"]]),
  verdict("28×28 지도 위에서 곱셈 횟수입니다. 1×1 합성곱은 자리마다 채널만 섞어 "+Ci+"채널을 "+M+"채널로 줄입니다. 줄인 뒤 5×5를 쓰면 곱셈이 "+fmt(dir/bot,1)+"배 줄어듭니다. 너무 많이 줄이면 정보가 빠지므로 균형을 잡습니다.",true))}run()};
X.resnet=function(p){var Rr=D.R,k=Object.keys(Rr),c={"일반 20층":"#94a3b8","잔차 20층":"#0f766e","일반 50층":"#f59e0b","잔차 50층":"#2563eb"},rows=[];
 k.forEach(function(n){rows.push([n+" 10에포크",Rr[n][0],c[n]]);rows.push([n+" 40에포크",Rr[n][1],c[n]])});
 p.append(h("p",{class:"note",text:"학습 정확도(학습용 300장)"}),dbars(rows),tbl(["모델","10에포크 학습","40에포크 학습","40에포크 검증"],k.map(function(n){return [n,fmt(Rr[n][0],3),fmt(Rr[n][1],3),fmt(Rr[n][2],3)]})),
  verdict("같은 매개변수 수인데 지름길만 다릅니다. 50층 일반 신경망은 40에포크 내내 찍기 수준(0.117)에 머물렀고, 잔차 50층은 학습용 1.000까지 배웠습니다(검증 0.914). 깊이를 늘려도 배울 수 있게 한 것이 ResNet의 발견입니다.",true))};
X.source=function(p){var box=h("div",{style:"display:flex;flex-wrap:wrap;gap:14px"});D.cams.forEach(function(r){box.appendChild(h("div",{style:"text-align:center;font-size:.8rem;color:#475569",html:grid(r[1],8,64,{max:16,label:"옛 카메라"})+" "+grid(r[2],8,64,{max:16,label:"새 카메라"})+"<br>정답 "+r[0]}))});
 p.append(h("p",{class:"note",text:"왼쪽: 옛 카메라 · 오른쪽: 같은 숫자를 새 카메라로 찍은 것(대비가 흐리고 잡음)"}),box,kv([["옛 카메라 시험",fmt(D.acc[0],3)],["새 카메라에 그대로",fmt(D.acc[1],3)]]),
  verdict("옛 카메라 사진 800장으로 배운 모델은 옛 시험 사진에서 "+fmt(D.acc[0],3)+"이지만, 새 카메라 사진에는 "+fmt(D.acc[1],3)+"로 떨어집니다. 새 카메라 사진에 정답을 붙이는 일은 비쌉니다. 몇 장만으로 고칠 수 있을까요?",false))};
function groups(p,T,ns,label){var rows=[],c={"처음부터":"#94a3b8","눈 고정":"#0f766e","미세 조정":"#2563eb"};ns.forEach(function(n){["처음부터","눈 고정","미세 조정"].forEach(function(m){rows.push([n+"장 "+m,T[m+"|"+n],c[m]])})});p.append(dbars(rows))}
X.transfer=function(p){var T=D.TL;groups(p,T,[20,50,150]);p.append(verdict("정답 20장이면 처음부터 "+fmt(T["처음부터|20"],3)+", 빌린 눈 "+fmt(T["눈 고정|20"],3)+"·"+fmt(T["미세 조정|20"],3)+"입니다. 정답이 적을수록 빌린 경험의 덕이 크고, 150장이 되면 차이가 줄어듭니다.",true))};
X.negative=function(p){var T=D.NEG;groups(p,T,[10,30]);p.append(verdict("원래 일(0~4)이 새 일(5~9)과 겹치지 않으면, 빌린 눈은 오히려 방해가 됩니다. 정답 30장에서 처음부터 "+fmt(T["처음부터|30"],3)+", 눈 고정 "+fmt(T["눈 고정|30"],3)+"입니다(부정적 전이). 빌려 올 경험은 넓고 새 일과 닮아야 합니다.",false))};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
