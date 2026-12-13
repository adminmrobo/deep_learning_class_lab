/* 6주 실험 엔진 — 숫자는 노트북 셀을 그대로 실행해 뽑은 값(W04)을 쓰거나, 같은 식으로 브라우저에서 계산합니다. */
(function(){
"use strict";
var D=window.W06||{};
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
var DX=[-2,-1,0,1,2];
function shiftImg(px,dx){var o=[];for(var r=0;r<8;r++)for(var c=0;c<8;c++){var sc=c-dx;o.push(sc>=0&&sc<8?px[r*8+sc]:0)}return o}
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

/* 1 한 픽셀 옮기기 */
X.shift=function(p){var im=D.imgs[0],dx=slider("옆으로 옮기기",-2,2,1,0,function(v){return (v>0?"+":"")+v+"픽셀"},run),res=h("div",{class:"res"});p.append(h("div",{class:"ctls"},[dx.el]),res);dx.init();
 function run(){var d=dx.get(),a=im[1],b=shiftImg(a,d),same=0;for(var i=0;i<64;i++)if(a[i]===b[i])same++;
  res.innerHTML="";res.append(h("div",{class:"two"},[h("div",{html:"<h4>원래 사진 (정답 "+im[0]+")</h4>"+grid(a,8,200,{max:16,label:"원래 사진"})}),h("div",{html:"<h4>"+(d>0?"+":"")+d+"픽셀 옮긴 사진</h4>"+grid(b,8,200,{max:16,label:"옮긴 사진"})})]),
   kv([["64개 중 값이 그대로인 자리",same+"개"],["MLP 시험 정확도(997장 모두 옮김)",fmt(D.mlp[d],3)]]),
   verdict(d===0?"옮기지 않은 시험용에서 MLP는 "+fmt(D.mlp[0],3)+"입니다.":"사람 눈에는 같은 숫자인데, 펴서 넣는 MLP에게는 64개 입력이 대부분 바뀐 <b>전혀 다른 사진</b>입니다. 정확도가 "+fmt(D.mlp[0],3)+" → <b>"+fmt(D.mlp[d],3)+"</b>로 떨어집니다.",d===0))}
 run()};

/* 2 합성곱 손계산 */
var KS={"세로 경계":[[1,0,-1],[1,0,-1],[1,0,-1]],"가로 경계":[[1,1,1],[0,0,0],[-1,-1,-1]],"흐리게(평균)":[[1/9,1/9,1/9],[1/9,1/9,1/9],[1/9,1/9,1/9]]};
X.conv=function(p){var kn="세로 경계",x=[].concat.apply([],D.x0),res=h("div",{class:"res"}),bs=h("div",{class:"btns"});
 Object.keys(KS).forEach(function(k){bs.appendChild(btn(k,function(){kn=k;run()}))});
 var si=slider("창 위치 — 세로",0,5,1,0,function(v){return v},run),sj=slider("창 위치 — 가로",0,5,1,2,function(v){return v},run);p.append(bs,h("div",{class:"ctls"},[si.el,sj.el]),res);si.init();sj.init();
 function run(){Array.prototype.forEach.call(bs.children,function(b){b.classList.toggle("on",b.textContent===kn)});var k=KS[kn],i=si.get(),j=sj.get(),z=conv(x,k,false),terms=[],sum=0;
  for(var m=0;m<3;m++)for(var q=0;q<3;q++){var v=x[(i+m)*8+j+q],w=k[m][q];sum+=v*w;if(w!==0)terms.push(v+"×"+(Math.abs(w-1/9)<1e-9?"⅑":w<0?"("+String(w).replace("-","−")+")":w))}
  res.innerHTML="";res.append(h("div",{class:"two"},[h("div",{html:"<h4>입력 8×8 (밝기 0~16)</h4>"+grid(x,8,260,{max:16,text:true,box:[i,j,3],label:"입력과 창"})}),
   h("div",{html:"<h4>출력 6×6 — "+kn+"</h4>"+grid(z,6,260,{signed:true,text:true,dec:kn.indexOf("흐리게")===0?1:0,box:[i,j,1],label:"합성곱 출력"})})]),
   h("p",{class:"note",html:"필터 "+JSON.stringify(k.map(function(r){return r.map(function(w){return Math.abs(w-1/9)<1e-9?"⅑":w})})).replace(/"/g,"")+"<br>z("+i+", "+j+") = "+terms.join(" + ")+" = <b>"+fmt(sum,kn.indexOf("흐리게")===0?2:0)+"</b>"}),
   verdict("초록 창 안의 9개 픽셀과 필터를 자리끼리 곱해 더한 값이 오른쪽 초록 자리 하나가 됩니다. 창을 한 픽셀씩 밀면 6×6 지도가 완성됩니다. 주황은 양수, 파랑은 음수입니다.",true))}
 run()};

/* 3 출력 크기 */
X.size=function(p){var sN=slider("입력 크기 N",5,32,1,8,String,run),sK=slider("필터 K",1,7,2,3,String,run),sS=slider("보폭 S",1,3,1,1,String,run),sP=slider("패딩 P",0,3,1,0,String,run),res=h("div",{class:"res"});
 p.append(h("div",{class:"ctls"},[sN.el,sK.el,sS.el,sP.el]),res);[sN,sK,sS,sP].forEach(function(s){s.init()});
 function run(){var N=sN.get(),K=sK.get(),S=sS.get(),P=sP.get(),O=Math.floor((N+2*P-K)/S)+1,M=N+2*P,cs=Math.min(14,300/M),s="";
  for(var r=0;r<M;r++)for(var c=0;c<M;c++){var pad=r<P||c<P||r>=M-P||c>=M-P;s+=E("rect",{x:c*cs,y:r*cs,width:cs-1,height:cs-1,fill:pad?"#fef3c7":"#e2e8f0"})}
  if(O>0){for(var a=0;a<Math.min(O,3);a++)s+=E("rect",{x:a*S*cs,y:0,width:K*cs-1,height:K*cs-1,fill:"none",stroke:["#0f766e","#ea580c","#2563eb"][a],"stroke-width":2})}
  res.innerHTML="";res.append(h("div",{class:"svgbox",html:svg(M*cs+2,M*cs+2,s,"패딩과 창 위치")}),
   h("p",{class:"note",html:"노랑 = 패딩(0으로 채움), 테두리 = 처음 세 번의 창 위치(보폭 "+S+"픽셀씩)"}),
   kv([["계산","⌊("+N+" + 2×"+P+" − "+K+") / "+S+"⌋ + 1"],["출력 크기",O>0?O+" × "+O:"없음"]]),
   verdict(O<=0?"필터가 입력보다 커서 창을 놓을 자리가 없습니다.":O===N?"출력이 입력과 같은 크기입니다(패딩 'same'). 층을 여러 번 쌓아도 사진이 줄지 않습니다.":"입력 "+N+" → 출력 "+O+". 보폭을 키우면 크게 줄고, 패딩을 두르면 덜 줄어듭니다.",O>0))}
 run()};

/* 4 매개변수 수 */
X.channel=function(p){var sK=slider("필터 크기 K",1,7,2,3,String,run),sI=slider("입력 채널",1,64,1,1,String,run),sO=slider("필터 장수",1,64,1,8,String,run),sN=slider("사진 크기",8,224,8,8,String,run),res=h("div",{class:"res"});
 p.append(h("div",{class:"ctls"},[sK.el,sI.el,sO.el,sN.el]),res);[sK,sI,sO,sN].forEach(function(s){s.init()});
 function run(){var K=sK.get(),C=sI.get(),F=sO.get(),N=sN.get(),cp=(K*K*C+1)*F,O=N-K+1,dp=(N*N*C+1)*O*O*F;
  res.innerHTML="";res.append(kv([["합성곱 매개변수 (K·K·C+1)·F",cp.toLocaleString()],["같은 출력("+F+"장 × "+O+"×"+O+")을 Dense로",dp.toLocaleString()],["Dense ÷ 합성곱",dp/cp>=1e4?sci(dp/cp)+"배":Math.round(dp/cp).toLocaleString()+"배"]]),
   verdict("합성곱은 같은 필터를 사진 어디서나 다시 써서(가중치 공유) 사진 크기와 상관없이 매개변수 수가 같습니다. 사진 크기를 224로 키워 보세요. Dense는 수십억 개가 됩니다.",true))}
 run()};

/* 5 풀링 */
X.pool=function(p){var x=[].concat.apply([],D.x0),mode="max",dx=0,res=h("div",{class:"res"}),bs=h("div",{class:"btns"});
 [["max","최대 풀링"],["mean","평균 풀링"]].forEach(function(m){bs.appendChild(btn(m[1],function(){mode=m[0];run()}))});bs.appendChild(btn("사진 1픽셀 옮기기 켜기/끄기",function(){dx=dx?0:1;run()},"ghost"));p.append(bs,res);
 function pool(z){var o=[];for(var i=0;i<3;i++)for(var j=0;j<3;j++){var a=[z[(2*i)*6+2*j],z[(2*i)*6+2*j+1],z[(2*i+1)*6+2*j],z[(2*i+1)*6+2*j+1]];o.push(mode==="max"?Math.max.apply(null,a):(a[0]+a[1]+a[2]+a[3])/4)}return o}
 function cos(a,b){var s=0,p2=0,q2=0;for(var i=0;i<a.length;i++){s+=a[i]*b[i];p2+=a[i]*a[i];q2+=b[i]*b[i]}return s/Math.sqrt(p2*q2)}
 function run(){Array.prototype.forEach.call(bs.children,function(b,i){if(i<2)b.classList.toggle("on",(i===0)===(mode==="max"));else b.classList.toggle("on",!!dx)});
  var xs=shiftImg(x,dx),z0=conv(x,KS["세로 경계"],false).map(function(v){return Math.max(0,v)}),z1=conv(xs,KS["세로 경계"],false).map(function(v){return Math.max(0,v)}),p0=pool(z0),p1=pool(z1),z=dx?z1:z0,pp=dx?p1:p0;
  res.innerHTML="";res.append(h("div",{class:"two"},[h("div",{html:"<h4>세로 경계 지도(ReLU 뒤) 6×6</h4>"+grid(z,6,240,{max:40,text:true,label:"특징 지도"})}),h("div",{html:"<h4>"+(mode==="max"?"최대":"평균")+" 풀링 2×2 → 3×3</h4>"+grid(pp,3,240,{max:40,text:true,dec:mode==="max"?0:1,label:"풀링 결과"})})]),
   kv([["원본 ↔ 1픽셀 옮김: 픽셀",fmt(cos(x,shiftImg(x,1)),3)],["경계 지도",fmt(cos(z0,z1),3)],["경계 지도 + "+(mode==="max"?"최대":"평균")+" 풀링",fmt(cos(p0,p1),3)]]),
   verdict("합성곱 지도는 사진이 옮겨지면 <b>함께 옮겨집니다</b>(그래서 지도끼리의 닮음은 오히려 낮아짐). 2×2 풀링은 '이 근처에 경계가 있다'만 남겨서, 1픽셀 이동 뒤에도 요약이 비슷하게 유지됩니다.",true))}
 run()};

/* 6 CNN 대 MLP */
X.cnn=function(p){var rows=[];DX.forEach(function(d){rows.push([(d>0?"+":"")+d+" MLP",D.mlp[d],"#94a3b8"]);rows.push([(d>0?"+":"")+d+" CNN",D.cnn[d],"#0f766e"])});
 p.append(kv([["MLP 가중치",D.pcount[0].toLocaleString()],["CNN 가중치",D.pcount[1].toLocaleString()]]),dbars(rows),
  verdict("옮기지 않은 사진에서는 둘 다 약 0.95입니다. CNN은 가중치가 MLP의 40%인데도 1픽셀 옮긴 사진에서 0.69·0.61로 MLP(0.33·0.44)보다 덜 무너집니다. 하지만 2픽셀이면 CNN도 크게 흔들립니다.",true))};

/* 7 데이터 증강 */
X.aug=function(p){var A=D.aug,rows=[];DX.forEach(function(d){rows.push([(d>0?"+":"")+d+" MLP+증강",A.MLP[d],"#94a3b8"]);rows.push([(d>0?"+":"")+d+" CNN+증강",A.CNN[d],"#0f766e"])});
 p.append(dbars(rows),verdict("옮긴 사진을 학습에 섞자 MLP와 CNN 모두 ±2픽셀에서도 0.90 이상을 지켰습니다. 8×8처럼 작은 사진에서는 <b>구조보다 데이터 증강이 더 크게</b> 도왔습니다. 사진이 커지면 CNN의 가중치 이점이 결정적이 됩니다(7주).",true))};

/* 8 배운 필터와 특징 지도 */
X.filters=function(p){var cur=0,res=h("div",{class:"res"}),bs=h("div",{class:"btns"});
 D.imgs.slice(0,8).forEach(function(im,i){bs.appendChild(btn("사진 "+(i+1)+" (정답 "+im[0]+")",function(){cur=i;run()}))});p.append(bs,res);
 function run(){Array.prototype.forEach.call(bs.children,function(b,i){b.classList.toggle("on",i===cur)});var px=D.imgs[cur][1].map(function(v){return v/16}),wrap=h("div",{style:"display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:10px"});
  D.W1.forEach(function(k,f){var z=conv(px,k,true).map(function(v){return Math.max(0,v+D.b1[f])});
   wrap.appendChild(h("div",{style:"text-align:center;font-size:.8rem;color:#475569",html:"필터 "+f+"<br>"+grid([].concat.apply([],k),3,60,{signed:true,label:"필터"})+"<br>"+grid(z,8,96,{label:"특징 지도"})}))});
  res.innerHTML="";res.append(h("div",{html:"<h4>입력 (정답 "+D.imgs[cur][0]+")</h4>"+grid(D.imgs[cur][1],8,120,{max:16,label:"입력 사진"})}),wrap,
   verdict("위: CNN 첫 층이 스스로 배운 3×3 필터(주황 +, 파랑 −). 아래: 그 필터로 훑은 특징 지도(진할수록 큼). 사람이 정해 주지 않았는데도 위가 밝고 아래가 어두운 '가로 경계' 같은 필터가 생겼습니다.",true))}
 run()};

document.addEventListener("DOMContentLoaded",function(){
 Array.prototype.forEach.call(document.querySelectorAll(".panel[data-exp]"),function(el){var f=X[el.getAttribute("data-exp")];if(f)f(el)});
 Array.prototype.forEach.call(document.querySelectorAll(".copybtn"),function(b){b.addEventListener("click",function(){var pre=document.getElementById(b.getAttribute("data-for"));
  var t=Array.prototype.map.call(pre.querySelectorAll(".ln"),function(l){return l.textContent}).join("\n");
  (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent="복사됨 ✓"},function(){b.textContent="직접 선택해 복사하세요"})})});
});
})();
