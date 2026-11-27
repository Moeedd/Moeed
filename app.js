(function(){
var D=document,H=D.documentElement,rm=matchMedia("(prefers-reduced-motion:reduce)").matches,fine=matchMedia("(hover:hover)").matches;
H.className=H.className.replace(" cover","");
D.querySelectorAll(".lg[data-logo]").forEach(function(el){var im=new Image();im.alt=el.textContent;im.onload=function(){el.textContent="";el.appendChild(im)};im.src=el.dataset.logo});
function HS(s){var h=2166136261;for(var i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,16777619)}return h>>>0}
D.querySelectorAll(".art").forEach(function(a){
  var d=a.dataset.d,s=HS(d),n=function(){s=Math.imul(s,1664525)+1013904223>>>0;return s/4294967296},P=[],i,o='<svg viewBox="0 0 400 225" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><text x="18" y="190">'+d[0].toUpperCase()+'</text>';
  for(i=0;i<9;i++)P.push([30+n()*340,25+n()*175]);
  for(i=0;i<9;i++)for(var j=i+1;j<9;j++){var dx=P[i][0]-P[j][0],dy=P[i][1]-P[j][1];if(dx*dx+dy*dy<9500)o+='<line x1="'+P[i][0]+'" y1="'+P[i][1]+'" x2="'+P[j][0]+'" y2="'+P[j][1]+'" stroke="#2C3648" stroke-width="1"/>'}
  var k=Math.floor(n()*9);P.forEach(function(p,i){o+='<circle class="nd" cx="'+p[0]+'" cy="'+p[1]+'" r="'+(i==k?7:3.5)+'" fill="'+(i==k?'#B6FF4A':'#4B566B')+'"/>'});
  a.innerHTML=o+'</svg>'});
D.querySelectorAll(".site,.co").forEach(function(c){c.addEventListener("mousemove",function(e){var r=c.getBoundingClientRect();c.style.setProperty("--mx",e.clientX-r.left+"px");c.style.setProperty("--my",e.clientY-r.top+"px")})});
var hero=D.querySelector(".hero"),cv=D.getElementById("net");
if(!rm&&hero){addEventListener("mousemove",function(e){hero.style.setProperty("--gx",e.clientX+"px");hero.style.setProperty("--gy",e.clientY+"px")})}
if(!rm&&cv){var x=cv.getContext("2d"),W,Hh,N=[],m={x:-999,y:-999},k;
  function rs(){var r=devicePixelRatio||1;W=cv.clientWidth;Hh=cv.clientHeight;cv.width=W*r;cv.height=Hh*r;x.setTransform(r,0,0,r,0,0)}
  rs();addEventListener("resize",rs);
  for(k=0;k<70;k++)N.push({x:Math.random()*W,y:Math.random()*Hh,vx:(Math.random()-.5)*.35,vy:(Math.random()-.5)*.35});
  hero.addEventListener("mousemove",function(e){var r=cv.getBoundingClientRect();m.x=e.clientX-r.left;m.y=e.clientY-r.top});
  (function f(){x.clearRect(0,0,W,Hh);
    N.forEach(function(p,i){p.x+=p.vx;p.y+=p.vy;if(p.x<0||p.x>W)p.vx*=-1;if(p.y<0||p.y>Hh)p.vy*=-1;
      var dx=m.x-p.x,dy=m.y-p.y,dd=Math.sqrt(dx*dx+dy*dy);if(dd<160&&dd>1){p.x+=dx/dd*.6;p.y+=dy/dd*.6}
      x.fillStyle="rgba(182,255,74,.55)";x.beginPath();x.arc(p.x,p.y,1.6,0,6.3);x.fill();
      for(var j=i+1;j<N.length;j++){var q=N[j],a=p.x-q.x,b=p.y-q.y,d=a*a+b*b;if(d<16000){x.strokeStyle="rgba(182,255,74,"+(.16*(1-d/16000))+")";x.beginPath();x.moveTo(p.x,p.y);x.lineTo(q.x,q.y);x.stroke()}}});
    requestAnimationFrame(f)})()}
if(!window.gsap||!window.ScrollTrigger||rm){H.classList.add("nogsap");return}
gsap.registerPlugin(ScrollTrigger);
if(window.Lenis){var L=new Lenis({lerp:.1});L.on("scroll",ScrollTrigger.update);gsap.ticker.add(function(t){L.raf(t*1000)});gsap.ticker.lagSmoothing(0)}
var pt=D.querySelector(".pt");gsap.set(pt,{yPercent:100,y:0});
if(sessionStorage.getItem("sw")){sessionStorage.removeItem("sw");gsap.set(pt,{yPercent:0});gsap.to(pt,{yPercent:-100,duration:.9,ease:"power4.inOut",delay:.05})}
D.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a");if(!a||a.target||e.metaKey||e.ctrlKey||a.hasAttribute("download"))return;
  var u=new URL(a.href,location.href);if(!/^(https?:|file:)/.test(u.protocol)||u.origin!==location.origin||(u.pathname===location.pathname&&u.hash))return;
  e.preventDefault();sessionStorage.setItem("sw","1");gsap.to(pt,{yPercent:0,duration:.7,ease:"power4.inOut",onComplete:function(){location.href=a.href}})});
addEventListener("pageshow",function(e){if(e.persisted)gsap.set(pt,{yPercent:100})});
function split(el){var t=el.textContent.trim();el.setAttribute("aria-label",t);
  el.innerHTML=t.split(" ").map(function(w){return '<span class="wd" aria-hidden="true">'+w.split("").map(function(c){return '<span class="ch">'+c+"</span>"}).join("")+"</span>"}).join(" ");return el.querySelectorAll(".ch")}
D.querySelectorAll("[data-chars]").forEach(function(el){
  var c=split(el),big=el.classList.contains("name"),rl=el.classList.contains("role");
  gsap.set(c,{yPercent:115,rotate:big?0:4});el.style.visibility="visible";
  ScrollTrigger.create({trigger:el,start:"top 92%",once:true,onEnter:function(){gsap.to(c,{yPercent:0,rotate:0,duration:big?1.1:.8,stagger:big?.07:rl?.03:.022,ease:"power4.out",delay:big?.3:rl?.9:0})}})});
D.querySelectorAll("[data-scrub]").forEach(function(el){
  var t=el.textContent.trim();el.setAttribute("aria-label",t);
  el.innerHTML=t.split(" ").map(function(w){return '<span class="sw" aria-hidden="true">'+w+"</span>"}).join(" ");
  gsap.to(el.querySelectorAll(".sw"),{opacity:1,stagger:.12,ease:"none",scrollTrigger:{trigger:el,start:"top 85%",end:"bottom 55%",scrub:.6}})});
D.querySelectorAll(".flow span,.term").forEach(function(el){el.classList.add("fu")});
ScrollTrigger.batch(".fu",{start:"top 92%",once:true,onEnter:function(b){gsap.fromTo(b,{y:34,opacity:0},{y:0,opacity:1,duration:.9,stagger:.09,ease:"power3.out",clearProps:"transform"})}});
var nm=D.querySelector(".name");
if(nm)gsap.to(nm,{yPercent:-10,ease:"none",scrollTrigger:{trigger:".hero",start:"top top",end:"bottom top",scrub:true}});
gsap.to("#pg",{scaleX:1,ease:"none",scrollTrigger:{start:0,end:"max",scrub:.2}});
var mq=D.querySelector(".logos .in");
if(mq){var tw=gsap.to(mq,{xPercent:-50,ease:"none",duration:38,repeat:-1});
  ScrollTrigger.create({onUpdate:function(s){tw.timeScale(1+Math.min(Math.abs(s.getVelocity())/260,7));gsap.to(tw,{timeScale:1,duration:1.2,overwrite:true})}})}
if(fine){
  var ring=D.querySelector(".ring"),dot=D.querySelector(".dot"),lbl=ring.firstElementChild;
  var rx=gsap.quickTo(ring,"x",{duration:.55,ease:"power3"}),ry=gsap.quickTo(ring,"y",{duration:.55,ease:"power3"}),dx2=gsap.quickTo(dot,"x",{duration:.12}),dy2=gsap.quickTo(dot,"y",{duration:.12});
  addEventListener("mousemove",function(e){rx(e.clientX);ry(e.clientY);dx2(e.clientX);dy2(e.clientY);gsap.to([ring,dot],{opacity:1,duration:.3,overwrite:"auto"})});
  D.addEventListener("mouseover",function(e){var t=e.target.closest&&e.target.closest("a,button,summary");
    if(!t){gsap.to(ring,{scale:1,backgroundColor:"rgba(0,0,0,0)",borderColor:"#E9ECF2",duration:.3});gsap.to(lbl,{opacity:0,duration:.15});return}
    var c=t.dataset.cursor;
    if(c){lbl.textContent=c;gsap.to(ring,{scale:2,backgroundColor:"#B6FF4A",borderColor:"#B6FF4A",duration:.3});gsap.to(lbl,{opacity:1,duration:.2,delay:.05})}
    else gsap.to(ring,{scale:1.5,duration:.3})});
  D.querySelectorAll(".mag").forEach(function(b){var bx=gsap.quickTo(b,"x",{duration:.6,ease:"elastic.out(1,.5)"}),by=gsap.quickTo(b,"y",{duration:.6,ease:"elastic.out(1,.5)"});
    b.addEventListener("mousemove",function(e){var r=b.getBoundingClientRect();bx((e.clientX-r.left-r.width/2)*.3);by((e.clientY-r.top-r.height/2)*.4)});
    b.addEventListener("mouseleave",function(){bx(0);by(0)})})}
if(D.fonts&&D.fonts.ready)D.fonts.ready.then(function(){ScrollTrigger.refresh()});
})();
