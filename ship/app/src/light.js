// hours of the day, the sky they make, and the light it throws
import * as THREE from 'three';
const A=2.51,B=.03,C=2.43,D=.59,E=.14;
const toLin=c=>c<=.04045?c/12.92:Math.pow((c+.055)/1.055,2.4);
const inv=y=>{y=Math.min(y,.985); const a=y*C-A,b=y*D-B,c=y*E; return (-b-Math.sqrt(b*b-4*a*c))/(2*a);};   // display colour -> scene light, through the film curve
const hx=(h,g=1)=>[1,3,5].map(i=>inv(toLin(parseInt(h.slice(i,i+2),16)/255))*g);
const deg=Math.PI/180;
// sky: horizon, low, mid, zenith, away from the glow; then the same toward the glow
export const HOURS=[
 {id:'day',  hor:['#cfe2ea','#dcebee'],low:['#a9cde4','#b9d8e8'],mid:['#6fa8d6','#79aedb'],zen:['#2e6db2','#326fb4'],sun:[46,-38],sunC:[5.2,4.75,4.1],amb:1.15,water:[.012,.12,.17],warm:.05,blue:.03,win:.05,stars:0,shadow:1},
 {id:'gold', hor:['#eec9a0','#ffd99b'],low:['#d8bda6','#f6c890'],mid:['#9fabc0','#b9b4ba'],zen:['#56749f','#5c78a2'],sun:[9,-62],sunC:[5.6,3.5,1.75],amb:1.05,water:[.012,.07,.11],warm:.3,blue:.2,win:.5,stars:0,shadow:1},
 {id:'dusk', hor:['#e9ae9f','#f3b79f'],low:['#e8bcb0','#f0bba9'],mid:['#a7a9b8','#b0a9b4'],zen:['#6c788c','#707b8f'],sun:[-3,-118],sunC:[0,0,0],amb:1.55,water:[.030,.045,.072],warm:1,blue:.75,win:1,stars:0,shadow:0},
 {id:'night',hor:['#26344f','#33415a'],low:['#1c2943','#24324d'],mid:['#111b33','#15203a'],zen:['#070d1f','#081024'],sun:[24,-60],sunC:[.10,.13,.2],amb:1.3,water:[.003,.008,.016],warm:1.25,blue:1.1,win:1.15,stars:1,shadow:0},
].map(h=>({...h,hor:h.hor.map(c=>hx(c)),low:h.low.map(c=>hx(c)),mid:h.mid.map(c=>hx(c)),zen:h.zen.map(c=>hx(c))}));
const mix=(a,b,t)=>Array.isArray(a)?a.map((v,i)=>mix(v,b[i],t)):typeof a==='number'?a+(b-a)*t:a;
export const v3=a=>new THREE.Vector3(...a);
export const U={
 uTime:{value:0},uHor:{value:[new THREE.Vector3(),new THREE.Vector3()]},uLow:{value:[new THREE.Vector3(),new THREE.Vector3()]},uMid:{value:[new THREE.Vector3(),new THREE.Vector3()]},uZen:{value:[new THREE.Vector3(),new THREE.Vector3()]},
 uGlow:{value:new THREE.Vector3()},uSun:{value:new THREE.Vector3()},uSunC:{value:new THREE.Vector3()},uCube:{value:Array.from({length:6},()=>new THREE.Vector3())},
 uWater:{value:new THREE.Vector3()},uWarm:{value:1},uBlue:{value:1},uWin:{value:1},uStars:{value:0},uShadowOn:{value:0},uShadowM:{value:new THREE.Matrix4()},uShadow:{value:null},uTone:{value:1},uExp:{value:1},
 uDeck:{value:new THREE.Vector3(0,0,0)},uClip:{value:-1e5},uFade:{value:0},
};
const smooth=(a,b,x)=>{x=Math.min(1,Math.max(0,(x-a)/(b-a)));return x*x*(3-2*x)};
export function skyAt(d,s){ // the same sky as the shader, for the ambient cube
  const h=Math.max(d.y,0),g=Math.pow(Math.max(0,.5+.5*(d.x*s.glow.x+d.z*s.glow.z)/Math.max(1e-3,Math.hypot(d.x,d.z))),1.5);
  const P=k=>mix(s[k][0],s[k][1],g); let c=mix(P('hor'),P('low'),smooth(0,.05,h)); c=mix(c,P('mid'),smooth(.03,.21,h)); return mix(c,P('zen'),smooth(.17,.62,h));
}
const dirs=[]; for(let i=0;i<360;i++){const y=1-(i+.5)/180,r=Math.sqrt(1-y*y),p=i*2.399963;dirs.push(new THREE.Vector3(r*Math.cos(p),y,r*Math.sin(p)));}
const axes=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]].map(a=>v3(a));
export let sunDir=new THREE.Vector3();
export function setHour(t){
  const i=Math.min(HOURS.length-2,Math.floor(t)),f=t-i,a=HOURS[i],b=HOURS[i+1],s={}; for(const k in a) s[k]=mix(a[k],b[k],f);
  const [el,az]=s.sun; const L=v3([Math.cos(el*deg)*Math.cos(az*deg),Math.sin(el*deg),-Math.cos(el*deg)*Math.sin(az*deg)]); s.glow=new THREE.Vector3(L.x,0,L.z).normalize(); sunDir.copy(L);
  for(const [k,u] of [['hor','uHor'],['low','uLow'],['mid','uMid'],['zen','uZen']]) s[k].forEach((c,j)=>U[u].value[j].set(...c));
  U.uGlow.value.copy(s.glow); U.uSun.value.copy(L); const up=smooth(-1,6,el); U.uSunC.value.set(...s.sunC).multiplyScalar(up); U.uWater.value.set(...s.water); U.uWarm.value=s.warm; U.uBlue.value=s.blue; U.uWin.value=s.win; U.uStars.value=s.stars; U.uShadowOn.value=s.shadow;
  const sky=dirs.map(d=>d.y>0?skyAt(d,s):mix(skyAt(new THREE.Vector3(d.x,Math.max(.03,-d.y),d.z),s),s.water,.72));
  axes.forEach((ax,k)=>{const c=[0,0,0];let w=0;dirs.forEach((d,j)=>{const n=d.dot(ax);if(n>0){w+=n;for(let q=0;q<3;q++)c[q]+=sky[j][q]*n;}});U.uCube.value[k].set(c[0]/w,c[1]/w,c[2]/w).multiplyScalar(s.amb);});
  return s;
}
export const GLSL=/*glsl*/`
precision highp float; precision highp sampler2D;
uniform float uTime,uWarm,uBlue,uWin,uStars,uShadowOn,uTone,uExp,uClip,uFade; uniform vec3 uHor[2],uLow[2],uMid[2],uZen[2],uGlow,uSun,uSunC,uCube[6],uWater,uDeck; uniform mat4 uShadowM; uniform highp sampler2D uShadow;
vec3 sky(vec3 d){ float h=max(d.y,0.),g=pow(max(0.,.5+.5*dot(d.xz,uGlow.xz)/max(1e-3,length(d.xz))),1.5);
 vec3 c=mix(mix(uHor[0],uHor[1],g),mix(uLow[0],uLow[1],g),smoothstep(0.,.05,h)); c=mix(c,mix(uMid[0],uMid[1],g),smoothstep(.03,.21,h)); return mix(c,mix(uZen[0],uZen[1],g),smoothstep(.17,.62,h)); }
vec3 env(vec3 d){ return d.y>0.?sky(d):mix(sky(vec3(d.x,-d.y,d.z)),uWater,.72); }
vec3 amb(vec3 n){ vec3 q=n*n; return q.x*(n.x>0.?uCube[0]:uCube[1])+q.y*(n.y>0.?uCube[2]:uCube[3])+q.z*(n.z>0.?uCube[4]:uCube[5]); }
float hash(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
vec3 film(vec3 x){ x*=uExp; return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.); }
vec3 srgb(vec3 c){ return mix(c*12.92,1.055*pow(max(c,1e-5),vec3(1./2.4))-.055,step(.0031308,c)); }
vec4 outc(vec3 c,float a){ return uTone>.5?vec4(srgb(film(c))+(hash(gl_FragCoord.xy)-.5)/255.,a):vec4(c,a); }
float shade(vec3 wp,vec3 n){ if(uShadowOn<.02) return 1.; vec4 s=uShadowM*vec4(wp+n*.35,1.); vec3 p=s.xyz/s.w*.5+.5; if(p.x<0.||p.x>1.||p.y<0.||p.y>1.) return 1.; float r=0.; vec2 e=vec2(1./4096.,1./2048.)*1.1;
 for(int i=0;i<4;i++){ vec2 o=vec2(float(i&1)-.5,float(i>>1)-.5)*e*2.; r+=step(p.z-.0009,texture2D(uShadow,p.xy+o).r); } return mix(1.,r*.25,min(1.,uShadowOn)); }
vec3 lit(vec3 alb,vec3 n,vec3 wp,vec4 bk,float ex){ vec3 e=amb(n)*bk.r; float nl=max(dot(n,uSun),0.); if(nl>0.&&uSunC.r+uSunC.b>0.) e+=uSunC*nl*shade(wp,n)*.55;
 e+=bk.g*bk.g*6.*uWarm*vec3(1.,.60,.30)*ex; e+=bk.b*bk.b*6.*uBlue*vec3(.10,.42,1.)*.8; return alb*e; }
vec3 deckLight(vec3 c,float y){ float in_=smoothstep(uDeck.x-.15,uDeck.x+.05,y)*(1.-smoothstep(uDeck.y-.05,uDeck.y+.15,y)); vec3 dim=mix(vec3(dot(c,vec3(.3,.59,.11))),c,.65)*.44; return mix(c,mix(dim,c*1.65,in_),uDeck.z); }
`;
