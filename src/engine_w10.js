/* 10주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W04)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W10||{};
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





var DC=["#0f766e","#ea580c","#2563eb","#9333ea","#64748b","#f59e0b","#db2777","#16a34a","#0891b2","#7c2d12"];
function img(a,s){return grid(a,8,s||56,{max:16,label:"사진"})}
X.ae=function(p){var Z=D.Z,xs=Z.map(function(r){return r[0]}),ys=Z.map(function(r){return r[1]}),x0=Math.min.apply(null,xs),x1=Math.max.apply(null,xs),y0=Math.min.apply(null,ys),y1=Math.max.apply(null,ys),W=520,H=380,P=30,s="",on=-1,box=h("div",{}),bs=h("div",{class:"btns"});
 for(var k=0;k<10;k++)(function(k){var b=btn(String(k),function(){on=on===k?-1:k;run()});b.style.borderColor=DC[k];bs.appendChild(b)})(k);
 p.append(h("p",{class:"note",text:"숫자 버튼을 누르면 그 숫자만 진하게 보입니다(정답은 색칠에만 쓰고 학습에는 안 썼습니다)."}),bs,box);
 function run(){s="";Z.forEach(function(r){var X0=P+(W-2*P)*(r[0]-x0)/(x1-x0),Y0=H-P-(H-2*P)*(r[1]-y0)/(y1-y0);s+=E("circle",{cx:X0.toFixed(1),cy:Y0.toFixed(1),r:on<0||on===r[2]?3:2,fill:DC[r[2]],opacity:on<0?0.75:on===r[2]?0.95:0.08})});
  s+=E("text",{x:W/2,y:H-6,"text-anchor":"middle","font-size":12,fill:"#334155"},"잠재 좌표 z₁")+E("text",{x:6,y:16,"font-size":12,fill:"#334155"},"z₂");
  box.innerHTML="";box.append(h("div",{class:"svgbox",html:svg(W,H,s,"잠재 공간 2차원 지도")}),h("p",{class:"legend",html:DC.map(function(c,i){return '<span style="background:'+c+';height:10px"></span>'+i}).join(" ")}),
   verdict("정답을 한 번도 보여 주지 않았는데, 같은 숫자끼리 지도의 비슷한 곳에 모였습니다. 64개 밝기를 2개 숫자로 요약하려다 보니, 되살리는 데 중요한 차이(숫자 모양)가 좌표에 담긴 것입니다.",true))}
 run()};
X.size=function(p){var cur=2,box=h("div",{}),bs=h("div",{class:"btns"});[2,4,8,16].forEach(function(k){bs.appendChild(btn("요약 "+k+"개",function(){cur=k;run()}))});p.append(bs,box);
 function run(){Array.prototype.forEach.call(bs.children,function(b){b.classList.toggle("on",b.textContent==="요약 "+cur+"개")});var row=h("div",{style:"display:flex;flex-wrap:wrap;gap:12px"});
  D.orig.forEach(function(o,i){row.appendChild(h("div",{style:"text-align:center;font-size:.78rem;color:#64748b",html:img(o)+" "+img(D.rec[cur][i])+"<br>원본 · 되살림"}))});
  box.innerHTML="";box.append(row,dbars([[2,D.mse[2]],[4,D.mse[4]],[8,D.mse[8]],[16,D.mse[16]]].map(function(r){return ["요약 "+r[0]+"개",r[1]/0.08,r[0]===cur?"#0f766e":"#94a3b8"]}).concat([["평균 사진(기준선)",D.base/0.08,"#ea580c"]])),
   h("p",{class:"note",text:"막대 길이 = 시험 복원 오차 ÷ 0.08 · 실제 값: 2개 "+fmt(D.mse[2],4)+", 4개 "+fmt(D.mse[4],4)+", 8개 "+fmt(D.mse[8],4)+", 16개 "+fmt(D.mse[16],4)+", 기준선 "+fmt(D.base,4)}),
   verdict("요약을 "+cur+"개로 하면 복원 오차 "+fmt(D.mse[cur],4)+"입니다. 2개만 써도 평균 사진(기준선 "+fmt(D.base,4)+")보다 두 배 가까이 잘 되살리고, 16개면 원본과 거의 같습니다. 요약이 작을수록 세부(획 끝, 굵기)를 버립니다.",true))}run()};
X.anomaly=function(p){var ok=D.eok,bad=D.ebad,th=slider("불량 판정 문턱",0.005,0.08,0.0005,+D.th.toFixed(4),function(v){return fmt(v,4)},run),box=h("div",{});
 var row=h("div",{style:"display:flex;flex-wrap:wrap;gap:12px"});D.bad.forEach(function(b){row.appendChild(h("div",{html:img(b)}))});
 p.append(h("p",{class:"note",text:"불량 라벨 예(3×3 얼룩)"}),row,h("div",{class:"ctls"},[th.el]),box);th.init();
 function run(){var T=th.get(),W=560,H=200,L=30,B=26,bins=32,mx=0.16,cnt=function(a){var c=new Array(bins).fill(0);a.forEach(function(v){c[Math.min(bins-1,Math.floor(v/mx*bins))]++});return c},c1=cnt(ok),c2=cnt(bad),top=Math.max.apply(null,c1.concat(c2)),s="",bw=(W-L-10)/bins;
  for(var i=0;i<bins;i++){s+=E("rect",{x:L+i*bw,y:H-B-(H-B-10)*c1[i]/top,width:bw-1,height:(H-B-10)*c1[i]/top,fill:"#0f766e",opacity:0.6})+E("rect",{x:L+i*bw,y:H-B-(H-B-10)*c2[i]/top,width:bw-1,height:(H-B-10)*c2[i]/top,fill:"#ea580c",opacity:0.55})}
  var tx=L+(W-L-10)*Math.min(1,T/mx);s+=E("line",{x1:tx,x2:tx,y1:6,y2:H-B,stroke:"#0f172a","stroke-dasharray":"4 3"})+E("text",{x:W/2,y:H-6,"text-anchor":"middle","font-size":12,fill:"#334155"},"복원 오차 (0 ~ 0.16)");
  var catchR=bad.filter(function(v){return v>T}).length/bad.length,fa=ok.filter(function(v){return v>T}).length/ok.length;
  box.innerHTML="";box.append(h("div",{class:"svgbox",html:svg(W,H,s,"정상·불량 복원 오차 분포")}),h("p",{class:"legend",html:'<span style="background:#0f766e"></span>정상 시험 사진 <span style="background:#ea580c"></span>불량(얼룩) 사진'}),
   kv([["불량을 잡은 비율",fmt(catchR,3)],["정상을 잘못 잡은 비율",fmt(fa,3)]]),verdict("정상 사진만 배운 오토인코더는 얼룩을 되살리지 못해 오차가 커집니다. 문턱을 낮추면 불량을 더 잡지만 정상도 더 많이 의심합니다. 노트북 기본 문턱(정상 학습용의 95% 지점)에서 불량 0.826을 잡고 정상 0.077을 잘못 잡았습니다.",true))}run()};
X.imagine=function(p){var g=h("div",{style:"display:grid;grid-template-columns:repeat(5,56px);gap:4px"});D.grid.forEach(function(a){g.appendChild(h("div",{html:img(a)}))});
 p.append(h("p",{class:"note",text:"잠재 지도의 5×5 격자 좌표마다 디코더로 그린 사진(왼쪽 위 → 오른쪽 아래)"}),g,verdict("학습용에 없던 좌표에서도 그림이 나옵니다. 숫자 무리 사이의 좌표에서는 두 숫자가 섞인 모양이 나옵니다. 요약 공간이 '떠올리기'의 재료가 됩니다. 다만 흐릿하고 단순합니다 — 그래서 GAN이 나왔습니다.",true))};
X.gan=function(p){var cur="3000",box=h("div",{}),bs=h("div",{class:"btns"});["1","300","1000","3000"].forEach(function(k){bs.appendChild(btn(k+"걸음",function(){cur=k;run()}))});
 var L=D.log;p.append(lines([["감별사 손실",L.map(function(r){return r[1]}),"#0f766e"],["위조범 손실",L.map(function(r){return r[2]}),"#ea580c"],["가짜를 진짜로 본 확률",L.map(function(r){return r[3]}),"#2563eb"]],{yl:"값",lo:0,hi:2,xt:[1,10,20,30],xl:"100걸음 단위",label:"GAN 학습 기록"}),bs,box);
 function run(){Array.prototype.forEach.call(bs.children,function(b){b.classList.toggle("on",b.textContent===cur+"걸음")});var r=h("div",{style:"display:flex;flex-wrap:wrap;gap:6px"});D.snap[cur].forEach(function(a){r.appendChild(h("div",{html:img(a,64)}))});
  box.innerHTML="";box.append(h("p",{class:"note",text:"같은 잡음 8개로 위조범이 그린 가짜 — "+cur+"걸음"}),r,verdict("처음에는 잡음 덩어리였다가 1,000걸음 무렵 숫자 모양이 나타납니다. 두 손실은 한쪽이 내려가면 다른 쪽이 올라가며 시소처럼 오갑니다. GAN은 '손실이 0으로 내려가는' 학습이 아니라 균형을 찾는 경쟁입니다.",true))}run()};
X.judge=function(p){var r=h("div",{style:"display:flex;flex-wrap:wrap;gap:6px"});D.fakes.forEach(function(a){r.appendChild(h("div",{html:img(a,52)}))});
 p.append(r,dbars(D.fdist.map(function(v,i){return ["가짜 → "+i,v/100,v?"#0f766e":"#ea580c"]})),h("p",{class:"note",text:"막대 = 가짜 500장 중 숫자 분류기가 그 숫자로 고른 장수 ÷ 100"}),
  kv([["분류기 확신 — 진짜","0.960"],["분류기 확신 — 가짜","0.805"],["가짜 탐지기 정확도","1.000"]]),
  verdict("가짜 500장 중 8은 0장, 9는 3장뿐입니다. 위조범이 그리기 쉬운 숫자만 그리는 쏠림(모드 붕괴의 한 모습)입니다. 또 이 단순한 가짜는 탐지기가 처음 보는 사진에서도 모두 가려냈습니다. 진짜 딥페이크는 훨씬 정교해 탐지가 어렵습니다.",false))};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
