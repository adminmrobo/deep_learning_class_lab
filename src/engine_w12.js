/* 12주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W04)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W12||{};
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







X.torch=function(p){p.append(tbl(["하는 일","3주 텐서플로","12주 파이토치"],[["기울기 기록","with tf.GradientTape() as tape:","requires_grad=True (계산하면 자동 기록)"],["거꾸로 재생","tape.gradient(f, [x, y])","f.backward() → x.grad, y.grad"],["f = x³ + 2xy, x=1, y=2","5, 7, 2","5, 7, 2"]]),
 verdict("같은 식, 같은 숫자입니다. 파이토치는 계산하는 순간 자동으로 기록해 두고 backward 한 번으로 모든 기울기를 채웁니다. 도구가 바뀌어도 2주의 역전파는 그대로입니다.",true))};
X.module=function(p){var st=["① opt.zero_grad() — 지난 기울기 지우기","② loss = loss_fn(net(x), t) — 순전파와 손실","③ loss.backward() — 역전파","④ opt.step() — 가중치 고치기"],cur=0,box=h("div",{}),b=btn("다음 단계 ▶",function(){cur=(cur+1)%4;run()});p.append(b,box);
 function run(){box.innerHTML="";box.append(h("ol",{},st.map(function(s,i){return h("li",{style:i===cur?"font-weight:700;color:#0f766e":"color:#94a3b8",text:s})})),
  tbl(["","3주 Keras","12주 파이토치"],[["가중치 수","231","231"],["학습 방식","model.fit(…) 한 줄","위 네 단계를 3,000번 직접"],["시험 정확도","0.872","0.915"]]),
  verdict("파이토치는 Keras의 fit이 숨기던 네 단계를 직접 씁니다. 번거롭지만 단계마다 무엇이 일어나는지 보이고, 인코더-디코더처럼 흐름이 복잡한 모델을 짜기 쉽습니다. 시험 정확도 차이는 시작값 차이입니다(3주와 같은 이야기).",true))}run()};
X.text=function(p){var inp=h("input",{type:"text",value:"갈치 환불해 주세요",style:"width:100%;font:inherit;padding:8px;border:1px solid #cbd5e1;border-radius:8px","aria-label":"문장 입력"}),box=h("div",{});p.append(inp,box);inp.addEventListener("input",run);
 function run(){var s=inp.value,u=Array.from(new Set(Array.from(s))).sort(),m={};u.forEach(function(c,i){m[c]=i+1});var ids=Array.from(s).map(function(c){return m[c]});
  box.innerHTML="";box.append(h("p",{class:"note",html:"이 문장만으로 만든 사전(글자 → 번호): "+u.map(function(c){return "<b>"+(c===" "?"␣":c)+"</b>→"+m[c]}).join(" · ")}),kv([["글자 수",String(ids.length)],["숫자로",ids.join(", ")]]),
   verdict("글자마다 번호를 붙이면 문장이 숫자 줄이 됩니다. 노트북은 문의 900개 전체로 사전(91종)을 만들고, 짧은 문장은 뒤를 0으로 채워 길이 27로 맞춥니다.",true))}run()};
X.textmodel=function(p){p.append(dbars([["가장 흔한 분류",0.347,"#94a3b8"],["글자 주머니 + 일차식",D.acc_bag,"#2563eb"],["임베딩 + GRU",D.acc_gru,"#0f766e"]]),
 verdict("직접 만든 예문은 '환불', '배송' 같은 열쇠 글자만 보면 갈리는 쉬운 문제라, 순서를 버린 글자 주머니도 100%입니다. 순서를 읽는 GRU가 필요한 것은 같은 글자라도 순서가 뜻을 바꿀 때 — 다음 단계의 '숫자 읽기'처럼 — 입니다.",true))};
var DG="영일이삼사오육칠팔구";function read4(n){var o="";[[1000,"천"],[100,"백"],[10,"십"],[1,""]].forEach(function(r){var d=Math.floor(n/r[0]);n%=r[0];if(d)o+=(d===1&&r[1]?"":DG[d])+r[1]});return o}
function readK(n){if(n===0)return "영";var hi=Math.floor(n/10000),lo=n%10000;return (hi?(hi===1?"":read4(hi))+"만":"")+read4(lo)}
X.num=function(p){var inp=h("input",{type:"number",min:0,max:999999,value:2026,style:"width:200px;font:inherit;padding:8px;border:1px solid #cbd5e1;border-radius:8px","aria-label":"숫자 입력"}),box=h("div",{});p.append(inp,box);inp.addEventListener("input",run);
 function run(){var n=Math.max(0,Math.min(999999,Math.floor(+inp.value||0))),r=readK(n);box.innerHTML="";box.append(kv([["입력(숫자 글자)",String(n).split("").join(" · ")],["출력(한국어 글자)",r.split("").join(" · ")],["길이","입력 "+String(n).length+"자 → 출력 "+r.length+"자"]]),
  verdict("입력과 출력의 길이가 다르고, 같은 숫자 '0'도 자리에 따라 말하지 않거나(305 → 삼백오) '영'이 됩니다. 순서와 자리를 이해해야 하는 번역 문제입니다.",true))}run()};
X.seq2seq=function(p){var P=D.plain,A=D.attn,rows=[];["2","3","4","5","6"].forEach(function(k){rows.push([k+"자리 어텐션 없음",P[k],"#f59e0b"]);rows.push([k+"자리 어텐션",A[k],"#0f766e"])});
 p.append(dbars(rows),tbl(["숫자","정답","어텐션 없음","어텐션"],D.examples.map(function(e){return [e[0],e[1],e[2]===e[1]?e[2]:"<b style='color:#c2410c'>"+e[2]+"</b>",e[3]===e[1]?e[3]:"<b style='color:#c2410c'>"+e[3]+"</b>"]})),
  verdict("어텐션 없는 인코더-디코더는 입력을 마지막 기억 하나에 담아 말합니다. 입력이 길어질수록(6자리) 그 한 줄 요약이 모자라 완전히 맞힌 비율이 0.763으로 떨어집니다. 어텐션은 6자리에서도 0.997입니다.",true))};
X.attention=function(p){var Aw=D.A,src=String(D.n_ex).split(""),said=D.said.split(""),cs=40,L=40,T=30,s="";
 src.forEach(function(d,j){s+=E("text",{x:L+j*cs+cs/2,y:T-10,"text-anchor":"middle","font-size":14,fill:"#0f172a"},d)});
 said.forEach(function(c,i){s+=E("text",{x:L-10,y:T+i*cs+cs/2+5,"text-anchor":"end","font-size":14,fill:"#0f172a"},c);Aw[i].forEach(function(v,j){s+=E("rect",{x:L+j*cs,y:T+i*cs,width:cs-2,height:cs-2,rx:4,fill:"rgba(15,118,110,"+(0.06+0.94*v)+")"})+(v>0.05?E("text",{x:L+j*cs+cs/2-1,y:T+i*cs+cs/2+4,"text-anchor":"middle","font-size":11,fill:v>0.5?"#fff":"#0f172a"},fmt(v,2)):"")})});
 p.append(h("div",{class:"svgbox",html:svg(L+src.length*cs+10,T+said.length*cs+10,s,"어텐션 비율 지도")}),h("p",{class:"note",text:"가로: 입력 숫자 "+D.n_ex+" · 세로: 말한 글자 "+D.said+" · 진할수록 그 숫자를 많이 봄"}),
  verdict("'오'를 말할 때는 5를, '이'를 말할 때는 2를, '칠'을 말할 때는 7을 거의 전부 봅니다. 다만 첫 글자 '삼'은 3이 아니라 끝자리 7을 봤습니다. 각 자리의 기억은 그 자리까지 읽은 내용을 함께 담고 있어, 어텐션 비율이 언제나 사람이 기대하는 자리와 맞지는 않습니다.",true))};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
