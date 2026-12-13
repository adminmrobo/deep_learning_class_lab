/* 15주 시험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W04)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W15||{};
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




function hbars(rows,mx,unit){var W=560,L=200,R=70,T=10,bh=20,gap=8,s="",H=T*2+rows.length*(bh+gap),X0=function(v){return L+(W-L-R)*Math.min(1,v/mx)};
 rows.forEach(function(r,i){var y=T+i*(bh+gap);s+=E("text",{x:L-8,y:y+14,"text-anchor":"end","font-size":12,fill:"#334155"},r[0])+E("rect",{x:L,y:y,width:Math.max(1,X0(r[1])-L),height:bh,rx:3,fill:r[2]})+E("text",{x:X0(r[1])+6,y:y+14,"font-size":12,fill:"#0f172a"},fmt(r[1],r[3]==null?1:r[3])+(unit||""))});
 return h("div",{class:"svgbox",html:svg(W,H,s,"막대 비교")})}
X.a=function(p){var A=D.a;p.append(hbars([["시아판 보고 (섞은 검증)",A.sia_rep,"#fdba74"],["시아판 실제 미래 24달",A.sia_real,"#ea580c"],["모아판 보고 (1958년 검증)",A.moa_val,"#5eead4"],["모아판 실제 미래 24달",A.moa_real,"#0f766e"],["기준선: 작년 × 평균 변화",A.avg_base,"#64748b"],["기준선: 작년 × 성장률",A.g_base,"#94a3b8"]],36,"명"),
 kv([["시아판 보고 → 실제","×"+fmt(A.sia_real/A.sia_rep,2)],["모아판이 기준선보다 나은 정도",fmt(A.avg_base-A.moa_real,1)+"명"]]),
 verdict("시아판의 보고 숫자(옅은 주황)만 짧습니다. 실제로 온 미래에서는 두 모델 모두 15명대이고, 가장 단순한 기준선(16.5명)보다 1명 남짓 나을 뿐입니다. 숫자를 믿을 수 있는지, 기준선보다 얼마나 나은지를 함께 봐야 합니다.",false))};
X.b=function(p){var B=D.b,bins=30,lo=0,hi=0.08,W=560,H=240,L=40,R=12,T=16,Bm=36,ok=new Array(bins).fill(0),bad=new Array(bins).fill(0);
 function put(arr,v){var i=Math.floor((Math.min(v,hi-1e-9)-lo)/(hi-lo)*bins);arr[Math.max(0,i)]++}
 B.eok.forEach(function(v){put(ok,v)});B.ebad.forEach(function(v){put(bad,v)});var mx=Math.max.apply(null,ok.concat(bad)),bw=(W-L-R)/bins,g="";
 var Xv=function(v){return L+(W-L-R)*(v-lo)/(hi-lo)},Yv=function(c){return T+(H-T-Bm)*(1-c/mx)};
 for(var i=0;i<bins;i++){g+=E("rect",{x:L+i*bw,y:Yv(ok[i]),width:bw-1,height:H-Bm-Yv(ok[i]),fill:"rgba(15,118,110,.55)"})+E("rect",{x:L+i*bw,y:Yv(bad[i]),width:bw-1,height:H-Bm-Yv(bad[i]),fill:"rgba(234,88,12,.45)"})}
 [[B.th_sia,"#ea580c","시아 문턱"],[B.th_moa,"#0f766e","모아 문턱"]].forEach(function(t,k){g+=E("line",{x1:Xv(t[0]),x2:Xv(t[0]),y1:T,y2:H-Bm,stroke:t[1],"stroke-width":2,"stroke-dasharray":"5 3"})+E("text",{x:Xv(t[0])+(k?-4:4),y:T+12+k*14,"text-anchor":k?"end":"start","font-size":11,fill:t[1]},t[2]+" "+fmt(t[0],4))});
 [0,0.02,0.04,0.06,0.08].forEach(function(t){g+=E("text",{x:Xv(t),y:H-Bm+16,"text-anchor":"middle","font-size":11,fill:"#64748b"},fmt(t,2)+(t===0.08?"+":""))});
 g+=E("text",{x:(L+W-R)/2,y:H-4,"text-anchor":"middle","font-size":12,fill:"#334155"},"복원 오차 (처음 보는 자료, 0.08 이상은 맨 오른쪽)");
 p.append(h("div",{},[h("div",{class:"svgbox",html:svg(W,H,g,"정상·불량 복원 오차 분포")}),h("p",{class:"legend",html:'<span style="background:#0f766e"></span>정상 297장 <span style="background:#ea580c"></span>불량 297장'})]),
 kv([["시아판 보고 (문턱을 고른 시험)",fmt(B.sia_rep,3)],["시아판 처음 보는 자료",fmt(B.sia_new,3)],["모아판 처음 보는 자료",fmt(B.moa_new,3)]]),
 verdict("두 문턱은 거의 같은 자리라 이번에는 부풀림이 작았습니다. 그러나 시아판은 시험 정답을 보고 문턱을 골라, 보고 숫자가 처음 보는 자료에서도 나온다는 보장이 없습니다. 불량 사진이 몇 장뿐인 실제 라인이면 차이가 커질 수 있습니다.",false))};
X.c=function(p){var C=D.c;p.append(hbars([["모아판: 질문만 넣기",C.moa_acc,"#ea580c",3],["시아판: 기록 찾아 넣기",C.sia_acc,"#0f766e",3]],1,""),
 kv([["모아판 확신 평균",fmt(C.moa_conf,3)],["모아판 '모른다' 비율","0.000"],["시아판 기록 없는 날 '확인 후 안내'",C.missing+"건 모두"]]),
 verdict("같은 모델입니다. 근거 없이 물으면 200건 모두 날짜를 지어냈고 하나도 맞지 않았습니다. 기록을 찾아 문맥에 넣자 모두 맞았고, 기록이 없을 때는 규칙이 '확인 후 안내'를 냈습니다.",false))};

/* 퀴즈 10문항: 고르기 → 답안지 열기 */
function examQuiz(){var Q=Array.prototype.slice.call(document.querySelectorAll(".xq"));if(!Q.length)return;
 Q.forEach(function(q){Array.prototype.forEach.call(q.querySelectorAll(".opt"),function(b){b.addEventListener("click",function(){if(q.classList.contains("done"))return;
  Array.prototype.forEach.call(q.querySelectorAll(".opt"),function(x){x.classList.remove("pick")});b.classList.add("pick");q.setAttribute("data-pick",b.getAttribute("data-i"))})})});
 var open=document.getElementById("xq-open"),out=document.getElementById("xq-score");if(!open)return;
 open.addEventListener("click",function(){var got=0,ans=0;Q.forEach(function(q){var a=+q.getAttribute("data-ans"),p=q.getAttribute("data-pick"),ops=q.querySelectorAll(".opt");q.classList.add("done");
  if(p!=null){ans++;if(+p===a)got++;ops[+p].classList.add(+p===a?"right":"wrong")}ops[a].classList.add("right");
  var xa=q.querySelector(".xa"),r=q.querySelector(".xr");xa.hidden=false;r.innerHTML=p==null?"<b>답을 고르지 않았습니다.</b>":(+p===a?"<b>정답입니다.</b>":"<b>틀렸습니다.</b> 정답은 초록 보기입니다.")});
  out.innerHTML="여러분: <b>"+got+"</b> / 10 (고른 문항 "+ans+"개) · 시아판 하루 8 / 10 · 모아판 하루 9 / 10";open.disabled=true})}

document.addEventListener("DOMContentLoaded",function(){
 examQuiz();
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
