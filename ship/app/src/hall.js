// a place to walk in: real geometry, light worked out beforehand, reflections taken where you stand
import * as THREE from 'three'; import {People} from './people.js'; import {gunzipSync} from 'three/addons/libs/fflate.module.js'; import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js';
const G=THREE, V3=G.Vector3, G3={glslVersion:G.GLSL3};
export const U={uT:{value:0},uEye:{value:new V3()},uMapL:{value:null},uK:{value:new G.Vector2(24,16)},uCube:{value:null},uCubeB:{value:null},uC0:{value:new V3()},uC1:{value:new V3()},uB0:{value:[new V3(),new V3()]},uB1:{value:[new V3(),new V3()]},uSplit:{value:new G.Vector4()},uProbe:{value:null},uPO:{value:new V3()},uPN:{value:new V3()},uPD:{value:new V3()},uLod:{value:7},uCap:{value:0},uSeen:{value:1},uSea:{value:new G.Vector4(1.2,5.2,0,1)},uSky:{value:[0,1,2,3,4,5].map(()=>new V3())},uSkP:{value:new G.Vector4(5.5,-12.6,1,0)},uSunD:{value:new V3(0,1,0)},uWash:{value:new V3(1,1,1)}};
const COMMON=/*glsl*/`precision highp float; precision highp sampler2D; precision highp sampler3D; precision highp samplerCube;
uniform vec3 uEye,uC0,uC1,uB0[2],uB1[2],uPO,uPN,uPD; uniform vec2 uK; uniform vec4 uSplit,uSea,uSkP; uniform vec3 uSky[6],uSunD,uWash; uniform float uT,uLod,uCap,uSeen; uniform samplerCube uCube,uCubeB; uniform sampler3D uProbe;
vec3 dec(vec3 e){ return (exp2(clamp(e,0.,1.)*log2(1.+uK.x*uK.y))-1.)/uK.x; }
vec3 lin(vec3 c){ return pow(c,vec3(2.2)); }
float lum(vec3 c){ return dot(c,vec3(.3,.6,.1)); }
float hash(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); }
float ns(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*(3.-2.*f); return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+vec2(1,1)),f.x),f.y); }
float caus(vec2 p,float t){ mat2 m=mat2(-2.,-1.,3.,-2.)*.33; vec3 a=vec3(p*.9,t*.55); float d=1.; for(int i=0;i<3;i++){ a.xy=m*(a.xy+vec2(.31,.17)*a.z); a.z*=1.13; vec2 f=fract(a.xy+a.z*.21)-.5; d=min(d,length(f)); } return pow(d*1.9,5.)*7.; }
`;
const REFL=/*glsl*/`
vec3 boxed(vec3 p,vec3 r,vec3 c,vec3 lo,vec3 hi){ vec3 a=(hi-p)/r,b=(lo-p)/r,m=max(a,b); float t=max(.05,min(min(m.x,m.y),m.z)); return p+r*t-c; }
vec3 refl(vec3 p,vec3 r,float rough){ if(uCap>.5) return vec3(0.); float l=sqrt(rough)*uLod*.86; float k=smoothstep(uSplit.x,uSplit.y,abs(p.x)); vec3 a=vec3(0.);
 if(k<1.) a=textureLod(uCube,boxed(p,r,uC0,uB0[0],uB0[1])*vec3(-1.,1.,1.),l).rgb*(1.-k); if(k>0.) a+=textureLod(uCubeB,boxed(p,r,uC1,uB1[0],uB1[1])*vec3(-1.,1.,1.),l).rgb*k; return a; }
vec2 brdf(float nv,float r){ vec4 q=r*vec4(-1.,-.0275,-.572,.022)+vec4(1.,.0425,1.04,-.04); float a=min(q.x*q.x,exp2(-9.28*nv))*q.x+q.y; return vec2(-1.04,1.04)*a+q.zw; }
`;
// the film: AgX with a little more contrast, the same curve the light was judged on
export const FILM=/*glsl*/`
vec3 agx(vec3 v){ const mat3 I=mat3(.842479062253094,.0423282422610123,.0423756549057051,.0784335999999992,.878468636469772,.0784336,.0792237451477643,.0791661274605434,.879142973793104); const mat3 O=mat3(1.19687900512017,-.0528968517574562,-.0529716355144438,-.0980208811401368,1.15190312990417,-.0980434501171241,-.0990297440797205,-.0989611768448433,1.15107367264116);
 v=I*max(v,1e-6); v=clamp((log2(v)+12.47393)/16.5,0.,1.); vec3 a=v*v,b=a*a; v=15.5*b*a-40.14*b*v+31.96*b-6.868*a*v+.4298*a+.1191*v-.00232; float l=dot(v,vec3(.2126,.7152,.0722)); v=pow(max(v,0.),vec3(1.22))*1.04; l=dot(v,vec3(.2126,.7152,.0722)); v=l+(v-l)*1.22; return clamp(O*v,0.,1.); }`;
const VS={
map:`in vec2 l; in vec2 tuv; in vec4 col; in vec4 q; out vec3 vP,vN; out vec2 vL,vT; out vec4 vC; out vec3 vQ; uniform float uUs;
void main(){ vec4 w=modelMatrix*vec4(position,1.); vP=w.xyz; vN=normal; vL=l; vT=tuv/uUs; vC=col;
#ifdef VL
 vQ=dec(q.rgb);
#endif
 gl_Position=projectionMatrix*viewMatrix*w; }`,
};
const LIGHT=`
#ifdef VL
#define GETL vQ
#else
#define GETL dec(texture(uMapL,vL).rgb)
#endif
uniform sampler2D uMapL; out vec4 o;`;
const FS={
tex:`in vec3 vP,vN; in vec2 vL,vT; in vec3 vQ; uniform sampler2D tD,tN; uniform vec4 uCol; uniform float uS; ${LIGHT}
void main(){ vec2 u=vT/uS; vec3 n=normalize(vN),v=normalize(uEye-vP); if(dot(n,v)<0.) n=-n; float dist=length(uEye-vP); vec4 d=texture(tD,u); vec3 m=texture(tN,u).rgb; vec3 a=lin(d.rgb)*uCol.rgb; float r=clamp(m.b*uCol.a*2.,.04,1.);
 vec3 dp1=dFdx(vP),dp2=dFdy(vP); vec2 du1=dFdx(vT),du2=dFdy(vT); vec3 t=cross(dp2,n)*du1.x+cross(n,dp1)*du2.x,b=cross(dp2,n)*du1.y+cross(n,dp1)*du2.y; float im=inversesqrt(max(max(dot(t,t),dot(b,b)),1e-12)); vec2 q=(m.rg*2.-1.)*NK; vec3 nn=normalize(n+(t*q.x+b*q.y)*im);
 vec3 L=GETL; float nv=max(dot(nn,v),.02);
#ifdef WET
 L*=.80+caus(vP.xz*.55+vP.y*.3,uT)*1.1;
#endif
 vec2 e=brdf(nv,r); float so=clamp(lum(L)*1.7+.12,0.,1.); vec3 s=refl(vP,reflect(-v,nn),r); float shape=1.+dot(nn-n,normalize(vec3(.3,.2,-.6)))*.9; o=vec4(a*L*shape+s*(.04*e.x+e.y)*so,1.); }`,
paint:`in vec3 vP,vN; in vec2 vL; in vec4 vC; in vec3 vQ; ${LIGHT}
void main(){ vec3 n=normalize(vN),v=normalize(uEye-vP); if(dot(n,v)<0.) n=-n; vec3 a=lin(vC.rgb),L=GETL; float r=max(vC.a,.012),nv=max(dot(n,v),.02); vec2 e=brdf(nv,r); float so=clamp(lum(L)*1.7+.10,0.,1.); vec3 s=refl(vP,reflect(-v,n),r);
#ifdef METAL
 o=vec4(s*(a*e.x+e.y)*mix(.35,1.,so)+a*L*.12,1.);
#elif defined(PEARL)
 float f=pow(1.-nv,5.); vec3 c=refl(vP,reflect(-v,n),.006); c+=max(c-1.2,0.)*1.5; vec3 sheen=mix(vec3(1.02,.985,1.),vec3(.90,.93,1.06),smoothstep(.2,.95,1.-nv)); o=vec4(a*sheen*L*.96+(s*.05+c*(.085+.80*f))*so,1.);
#else
 o=vec4(a*L+s*(.04*e.x+e.y)*so,1.);
#endif
}`,
water:`in vec3 vP,vN; out vec4 o; void main(){ vec2 q=vP.xz; float t=uT; vec2 e=vec2(.05,0.); 
#define HW(p) (ns((p)*1.7+t*vec2(.35,.22))*.55+ns((p)*3.9-t*vec2(.28,.50))*.28+ns((p)*8.3+t*vec2(.6,-.4))*.12)
 float h=HW(q); float fd=length(uEye-vP),fl=1./(1.+fd*.055); vec3 n=normalize(vec3((h-HW(q+e.xy))*2.6*fl,1.,(h-HW(q+e.yx))*2.6*fl)); vec3 v=normalize(uEye-vP); float f=.02+.98*pow(1.-max(dot(n,v),0.),5.); vec3 r=reflect(-v,n); r.y=abs(r.y); vec3 s=refl(vP,r,.015+.22*(1.-fl)); vec3 g=uSky[5]*uSkP.x*pow(max(dot(r,uSunD),0.),mix(600.,90.,1.-fl))*mix(5.,1.6,1.-fl)*step(uCap,.5); o=vec4(s*f+uWash*TINT*.05+g,clamp(f+.14,0.,1.)); }`,
jet:`in vec3 vP,vN; out vec4 o; void main(){ float a=ns(vec2(vP.y*7.+uT*9.,(vP.x+vP.z)*11.)),b=ns(vec2(vP.y*19.+uT*17.,(vP.x-vP.z)*23.)); float m=.18+.62*smoothstep(.25,.8,a*.6+b*.4); o=vec4(uWash*vec3(.20,.225,.235)*m,m*.85); }`,
film:`in vec3 vP,vN; in vec2 vL,vT; in vec3 vQ; uniform sampler2D tD; uniform float uE; out vec4 o; void main(){ vec2 u=vT; vec2 w=vec2(ns(u*3.+uT*.11),ns(u*3.+9.-uT*.09))-.5; vec3 a=lin(texture(tD,u+w*.10+vec2(uT*.012,-uT*.03)).rgb),b=lin(texture(tD,u*1.02+w*.16+vec2(-uT*.009,uT*.021)).rgb); float k=.65+.6*ns(vec2(u.x*2.-uT*.25,u.y*2.+uT*.18)); o=vec4(max(a,b*.75)*k*uE*1.5,1.); }`,
fall:`in vec3 vP,vN; in vec2 vL,vT; in vec3 vQ; out vec4 o; void main(){ float x=vT.x,z=vT.y,t=uT; float a=ns(vec2(x*9.,z*.55+t*4.2)),b=ns(vec2(x*23.,z*1.1+t*6.1)),c=ns(vec2(x*3.1,z*.22+t*2.3)); float k=smoothstep(.30,.95,a*.5+b*.35+c*.35); float foot=smoothstep(1.6,0.,vP.y-3.1); float m=k*.62+.10+foot*.35*ns(vec2(x*4.,z*3.-t*3.)); vec3 l=mix(vec3(.30,.62,1.),vec3(.85,.95,1.),k)*uWash; o=vec4(l*m*2.1,clamp(m,0.,.92)); }`,
glow:`in vec3 vQ; in vec3 vP,vN; out vec4 o; void main(){ o=vec4(vQ,1.); }`,
glass:`in vec3 vP,vN; out vec4 o; void main(){ vec3 n=normalize(cross(dFdx(vP),dFdy(vP))),v=normalize(uEye-vP); if(dot(n,v)<0.) n=-n; float f=.04+.96*pow(1.-max(dot(n,v),0.),5.); vec3 s=refl(vP,reflect(-v,n),.01); o=vec4(s*f+vec3(.0),clamp(f+.05,0.,1.)); }`,
};
const TILE_V=`in vec4 a0,a1,a2,q; out vec3 vP,vN,vQ; out float vE; 
void main(){ float s=a2.w*0.+q.a*6.2832, along=a0.x*.0; vec3 c=a0.xyz,u=a1.xyz,v=a2.xyz; vec3 k=cross(u,v); float d=dot(c,vec3(cos(uSea.z),0.,sin(uSea.z)));
 float w=uT*6.2832/max(3.,uSea.y); float ph=sin(d*.62-w)+.55*sin(d*1.31+c.y*.9-w*1.7)+.35*sin(c.y*1.7-c.z*.8+w*.6); float g=ph*(.05+.11*clamp(uSea.x,0.,2.5)); float cg=cos(g),sg=sin(g); vec3 u2=u*cg+k*sg,k2=k*cg-u*sg;
 vec3 p=c+u2*position.x*a1.w+v*position.y*a0.w+k2*position.z; vP=p; vN=normalize(u2*normal.x+v*normal.y+k2*normal.z); vQ=dec(q.rgb); vE=max(abs(position.x),abs(position.y)); gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const TILE_F=`in vec3 vP,vN,vQ; out vec4 o; void main(){ vec3 n=normalize(vN),v=normalize(uEye-vP); if(dot(n,v)<0.) n=-n; float nv=max(dot(n,v),.02); vec2 e=brdf(nv,.22); vec3 s=refl(vP,reflect(-v,n),.22); vec3 a=lin(vec3(.955,.80,.835)); o=vec4(a*vQ*(1.05+.25*n.y)+s*(.09*e.x+e.y)*clamp(lum(vQ)*1.5+.1,0.,1.),1.); }`;
const PROP_V=`in vec2 l; in vec4 i0,i1; 
#ifdef SHARED
in vec4 q; in vec3 i2,i3; uniform vec2 uH;
#endif
 uniform sampler2D uLit; uniform int uNv; uniform float uSc; out vec3 vP,vN,vQ,vTint; out vec2 vL; void main(){ float c=cos(i0.w),s=sin(i0.w); mat3 R=mat3(c,0.,-s,0.,1.,0.,s,0.,c); vec3 p=R*(position/uSc)*i1.w+i0.xyz; vP=p; vN=R*normal; vL=l; vTint=i1.rgb; 
#ifdef SHARED
 vQ=q.r*4.*mix(i2,i3,clamp((position.y/uSc-uH.x)/uH.y,0.,1.)); float sw=sin(uT*1.1+i0.x*2.+i0.z*1.7)*.6+sin(uT*2.3+i0.x+p.y*3.)*.4; p.xz+=vec2(.012,.008)*sw*max(0.,p.y-i0.y)*max(0.,p.y-i0.y); vP=p;
#else
 int k=gl_InstanceID*uNv+gl_VertexID; vQ=dec(texelFetch(uLit,ivec2(k%1024,k/1024),0).rgb);
#endif
 gl_Position=projectionMatrix*viewMatrix*vec4(p,1.); }`;
const PROP_F=`in vec3 vP,vN,vQ,vTint; in vec2 vL; uniform sampler2D tP; out vec4 o; void main(){ vec4 t=texture(tP,vL); 
#ifdef LEAF
 if(t.a<.42) discard;
#endif
 vec3 n=normalize(vN),v=normalize(uEye-vP); if(dot(n,v)<0.) n=-n; vec3 a=lin(t.rgb)*vTint;
#ifdef LEAF
 a=mix(vec3(lum(a)),a,.80)*vec3(.94,1.,1.04);
#endif
 vec2 e=brdf(max(dot(n,v),.02),.55); vec3 s=refl(vP,reflect(-v,n),.55); o=vec4(a*vQ*1.05+s*(.04*e.x+e.y)*clamp(lum(vQ)*1.6,0.,1.),1.); }`;
const SKY_V=`out vec3 vD; void main(){ vD=position; vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.); gl_Position=p.xyww; }`;
const SKY_F=`in vec3 vD; out vec4 o;
void main(){ vec3 d=normalize(vD); float h=d.y; float g=max(0.,dot(normalize(vec3(d.x,0.001,d.z)),normalize(vec3(uSunD.x,.001,uSunD.z)))); g=g*g; vec3 lo=mix(uSky[0],uSky[3],g); vec3 c=mix(lo,uSky[1],smoothstep(0.,.32,h)); c=mix(c,uSky[2],smoothstep(.25,.9,h)); float sd=max(dot(d,uSunD),0.);
 if(h>0.){ vec2 q=d.xz/(h+.09); float n=ns(q*.9)*.5+ns(q*2.1)*.3+ns(q*4.7)*.2; c=mix(c,mix(uSky[4],uSky[3]*1.25,g*.7),smoothstep(.52,.80,n)*.75*uSkP.z*smoothstep(.0,.10,h)); c+=uSky[5]*(pow(sd,900.)*3.+pow(sd,24.)*.16); }
 else { vec3 w=uEye+d*((uSkP.y-uEye.y)/min(d.y,-.002)); float D=length(w.xz-uEye.xz); vec2 q=w.xz; float a=ns(q*.22+uT*vec2(.5,.2))+.6*ns(q*.71-uT*vec2(.3,.7))+.4*ns(q*2.3+uT*.9); a/=2.; float f=pow(1.-min(1.,-h*1.25),5.); vec3 deep=vec3(.020,.105,.155)*(.25+uSkP.w)+vec3(.02,.07,.08)*a*(.2+uSkP.w); c=mix(deep,mix(uSky[1],lo,.6)*.92,clamp(f*.75+.10*(a-.5)*smoothstep(400.,10.,D),0.,1.)); c+=uSky[4]*smoothstep(.80,.97,a)*.5*smoothstep(260.,20.,D)*uSkP.w;
  vec3 r=normalize(vec3(d.x,-d.y,d.z)+vec3(a-.5,0.,ns(q*.9+uT*.6)-.5)*.55); c+=uSky[5]*pow(max(dot(r,uSunD),0.),90.)*.35*smoothstep(-.6,-.0,h); }
 o=vec4(c*uSkP.x*mix(uSeen,1.,step(.5,uCap)),1.); }`;
const HOURS={day:{c:[[.80,.90,.95],[.40,.62,.86],[.17,.38,.70],[.86,.92,.95],[1,1,1],[1,.95,.85]],lit:1,cloud:1},gold:{c:[[.80,.62,.52],[.46,.55,.68],[.15,.27,.46],[1.05,.66,.36],[.95,.80,.70],[3.2,1.9,.95]],lit:.5,cloud:.8},dusk:{c:[[.74,.44,.38],[.36,.36,.44],[.10,.13,.20],[1.05,.52,.34],[.72,.46,.44],[1.4,.6,.35]],lit:.12,cloud:.7}};
const QUAD_V=`out vec2 vU; void main(){ vU=position.xy*.5+.5; gl_Position=vec4(position.xy,0.,1.); }`;
export const mk=(vs,fs,u={},o={},d={})=>new G.ShaderMaterial({...G3,vertexShader:COMMON.replace(/precision highp sampler3D;|precision highp samplerCube;/g,'')+vs.replace(/\bout (vec[234]|float) v/g,'centroid out $1 v'),fragmentShader:COMMON+REFL+fs.replace(/\bin (vec[234]|float) v/g,'centroid in $1 v'),uniforms:{...U,...u},defines:d,...o});
export const image=(src,o={})=>fetch(src).then(r=>{ if(!r.ok) throw Error(src); return r.blob(); }).then(b=>createImageBitmap(b,{imageOrientation:'none',premultiplyAlpha:'none',colorSpaceConversion:'none'})).then(i=>{ const t=new G.Texture(i); t.flipY=false; t.colorSpace=G.NoColorSpace; t.wrapS=t.wrapT=o.clamp?G.ClampToEdgeWrapping:G.RepeatWrapping; t.anisotropy=o.an||1; if(o.nomip){t.generateMipmaps=false;t.minFilter=G.LinearFilter;} else t.minFilter=G.LinearMipmapLinearFilter; t.needsUpdate=true; return t; });
const TX={}; const tx=(n,s)=>TX[n+s]??=image(`hall/tx_${n}_${s}.webp`,{an:8});
export const unzip=async b=>{ const u=new Uint8Array(b); if(u[0]!==31||u[1]!==139) return b; if(self.DecompressionStream) try{ return await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); }catch(e){} const o=gunzipSync(u); return o.byteOffset||o.byteLength!==o.buffer.byteLength?o.slice().buffer:o.buffer; };
export async function openBin(url){ const [ab]=await Promise.all([fetch(url).then(r=>{ if(!r.ok) throw Error(url); return r.arrayBuffer(); }).then(unzip),MeshoptDecoder.ready]); const dv=new DataView(ab), n=dv.getUint32(4,true), J=JSON.parse(new TextDecoder().decode(new Uint8Array(ab,8,n))), base=8+n; const raw=([i,c,s],ix)=>{ const [o,l]=J.b[i], src=new Uint8Array(ab,base+o,l), out=new Uint8Array(c*s); if(ix) MeshoptDecoder.decodeIndexBuffer(out,c,s,src); else MeshoptDecoder.decodeVertexBuffer(out,c,s,src); return out; }; return {J,raw}; }
const at=(A,b,n,norm)=>new G.BufferAttribute(new A(b.buffer),n,norm);
export class Hall{
  constructor(gl){ this.gl=gl; this.cam=new G.PerspectiveCamera(70,1,.08,400); this.scene=new G.Scene(); this.scene.matrixWorldAutoUpdate=false; this.halls={}; this.post(); }
  async load(id,cfg){ if(this.halls[id]) return this.halls[id]; return this.halls[id]=this.read(id,cfg).catch(e=>{ this.halls[id]=null; throw e; }); }
  async read(id,cfg){ const [{J,raw},lm,pt]=await Promise.all([openBin(`hall/${id}.bin`),image(`hall/${id}_l.webp`,{clamp:1,nomip:1}),image(`hall/${id}_p.webp`,{clamp:1,an:4})]);
    const g=new G.Group(), h={id,g,J,cfg,lm}, list=[]; const add=(geo,m,o=0)=>{ const x=new G.Mesh(geo,m); x.frustumCulled=false; x.matrixAutoUpdate=false; x.renderOrder=o; g.add(x); return x; };
    for(const m of J.meshes){ const geo=new G.BufferGeometry(); const p=raw(m.p); geo.setAttribute('position',new G.BufferAttribute(Float32Array.from(new Int16Array(p.buffer),(v,i)=>v/(J.ps||600)).filter((v,i)=>i%4<3),3)); geo.setIndex(new G.BufferAttribute(new Uint32Array(raw(m.i,1).buffer),1)); if(m.n) geo.setAttribute('normal',at(Int8Array,raw(m.n),4,true)); if(m.l) geo.setAttribute('l',at(Uint16Array,raw(m.l),2,true)); if(m.u) geo.setAttribute('tuv',at(Int16Array,raw(m.u),2)); if(m.c) geo.setAttribute('col',at(Uint8Array,raw(m.c),4,true)); if(m.q) geo.setAttribute('q',at(Uint8Array,raw(m.q),4,true));
      const d={}; if(m.q) d.VL=1; if(m.kind==='metal') d.METAL=1; if(m.kind==='pearl') d.PEARL=1; let mt;
      if(m.kind==='tex'){ const [a,b]=await Promise.all([tx(m.t,'d'),tx(m.t,'n')]); mt=mk(VS.map,FS.tex,{tD:{value:a},tN:{value:b},uCol:{value:new G.Vector4(...m.col,m.r)},uS:{value:m.s},uUs:{value:m.us}},{side:G.DoubleSide},{...d,...(cfg.wet?.includes(m.name)?{WET:1}:{}),NK:['mosaic','pool','rubber'].includes(m.t)?'.55':m.t==='carpet'?'.5':'.8'}); }
      else if(m.kind==='film') mt=mk(VS.map,FS.film,{tD:{value:await image(`hall/film_${m.t}.webp`,{an:4})},uE:{value:m.e},uUs:{value:m.us}},{side:G.DoubleSide});
      else if(m.kind==='fall'||m.kind==='water') mt=mk(VS.map,m.name==='jet'?FS.jet:FS[m.kind],{uUs:{value:m.us||1}},{side:G.DoubleSide,transparent:true,depthWrite:false,premultipliedAlpha:true,blending:G.CustomBlending,blendSrc:G.OneFactor,blendDst:G.OneMinusSrcAlphaFactor},{TINT:'vec3('+(cfg.water||[.2,.6,.7]).map(x=>x.toFixed(2)).join()+')'});
      else if(m.kind==='glass') mt=mk(VS.map,FS.glass,{uUs:{value:1}},{side:G.DoubleSide,transparent:true,depthWrite:false,premultipliedAlpha:true,blending:G.CustomBlending,blendSrc:G.OneFactor,blendDst:G.OneMinusSrcAlphaFactor});
      else mt=mk(VS.map,m.kind==='glow'?FS.glow:FS.paint,{uUs:{value:1}},{side:G.DoubleSide},d);
      const x=add(geo,mt,{glass:5,water:4,fall:6}[m.kind]||0); x.name=m.name||m.kind; list.push(x); }
    if(J.tiles){ const f=new G.InstancedInterleavedBuffer(new Float32Array(raw(J.tiles.a).buffer),12), geo=new G.InstancedBufferGeometry(); const t=.012,b=.90,P=[[1,0],[0,1],[-1,0],[0,-1]], pos=[],nor=[],ix=[]; const face=(A,n)=>{ const k=pos.length/3; for(const a of A){ pos.push(...a); nor.push(...n); } ix.push(k,k+1,k+2,k,k+2,k+3); };
      face(P.map(([x,y])=>[x*b,y*b,t]),[0,0,1]); P.forEach((p,i)=>{ const r=P[(i+1)%4], n=[(p[0]+r[0])*.62,(p[1]+r[1])*.62,.5]; face([[p[0],p[1],0],[r[0],r[1],0],[r[0]*b,r[1]*b,t],[p[0]*b,p[1]*b,t]],n); }); geo.setAttribute('position',new G.Float32BufferAttribute(pos,3)); geo.setAttribute('normal',new G.Float32BufferAttribute(nor,3)); geo.setIndex(ix); ['a0','a1','a2'].forEach((n,i)=>geo.setAttribute(n,new G.InterleavedBufferAttribute(f,4,i*4))); geo.setAttribute('q',new G.InstancedBufferAttribute(raw(J.tiles.q),4,true)); geo.instanceCount=J.tiles.a[1]; add(geo,mk(TILE_V,TILE_F,{},{side:G.DoubleSide})).name='tiles'; }
    for(const p of J.props){ const geo=new G.InstancedBufferGeometry(); const q=new Int16Array(raw(p.p).buffer); geo.setAttribute('position',new G.BufferAttribute(q,4)); geo.setAttribute('normal',at(Int8Array,raw(p.n),4,true)); geo.setAttribute('l',at(Uint16Array,raw(p.u),2,true)); geo.setIndex(new G.BufferAttribute(new Uint32Array(raw(p.i,1).buffer),1)); geo.setAttribute('i0',new G.InstancedBufferAttribute(Float32Array.from(p.inst.flatMap(a=>a.slice(0,4))),4)); geo.setAttribute('i1',new G.InstancedBufferAttribute(Float32Array.from(p.inst.flatMap(a=>[a[5],a[6],a[7],a[4]])),4)); geo.instanceCount=p.inst.length;
      if(p.sh){ geo.setAttribute('q',at(Uint8Array,raw(p.q),4,true)); for(const [n,k] of [['i2',8],['i3',11]]) geo.setAttribute(n,new G.InstancedBufferAttribute(Float32Array.from(p.inst.flatMap(a=>a.slice(k,k+3))),3)); add(geo,mk(PROP_V,PROP_F,{uH:{value:new G.Vector2(...p.h)},uSc:{value:p.sc},tP:{value:pt}},{side:G.DoubleSide},{LEAF:1,SHARED:1})).name='plants '+p.a; continue; }
      const L=raw(p.q), rows=Math.ceil(L.length/4096), d=new Uint8Array(rows*4096); d.set(L); const t=new G.DataTexture(d,1024,rows); t.needsUpdate=true; add(geo,mk(PROP_V,PROP_F,{uLit:{value:t},uNv:{value:p.nv},uSc:{value:p.sc},tP:{value:pt}},{side:G.DoubleSide},p.leaf?{LEAF:1}:{})).name='prop '+p.a; }
    if(J.probe){ const [nx,ny,nz]=J.probe.n, a=raw(J.probe.a), d=new Uint8Array(nx*ny*nz*6*4); for(let z=0;z<nz;z++) for(let y=0;y<ny;y++) for(let x=0;x<nx;x++) for(let s=0;s<6;s++) for(let c=0;c<4;c++) d[(((s*nz+z)*ny+y)*nx+x)*4+c]=a[(((z*ny+y)*nx+x)*6+s)*4+c]; const t=new G.Data3DTexture(d,nx,ny,nz*6); t.minFilter=t.magFilter=G.LinearFilter; t.needsUpdate=true; h.probe=t; }
    const sky=add(new G.SphereGeometry(100,32,20),mk(SKY_V,SKY_F,{},{side:G.BackSide,depthWrite:false}),-1); sky.name='sky'; h.list=list; if(cfg.people&&!cfg.empty) h.crowd=People.load(cfg.people,cfg.floor).then(c=>{ h.people=c; g.add(c.g); return c; }); return h; }
  show(h){ if(this.h===h) return; const sk=h.cfg.sky, S=HOURS[sk.hour||'day']; S.c.forEach((c,i)=>U.uSky.value[i].set(...c)); U.uSkP.value.set(sk.k,sk.sea,S.cloud,S.lit); U.uSeen.value=h.cfg.seen||1; { const a=(sk.sun?.[0]??-60)*Math.PI/180,e=(sk.sun?.[1]??40)*Math.PI/180; U.uSunD.value.set(Math.cos(a)*Math.cos(e),Math.sin(e),-Math.sin(a)*Math.cos(e)); } U.uWash.value.set(...(h.cfg.wash||[1,1,1])); if(this.h) this.scene.remove(this.h.g); this.h=h; this.scene.add(h.g); const J=h.J; U.uMapL.value=h.lm; U.uK.value.set(...J.k); U.uProbe.value=h.probe; if(J.probe){ const p=J.probe; U.uPO.value.set(p.o[0],p.o[2],-p.o[1]); U.uPD.value.set(p.d[0],p.d[2],-p.d[1]); U.uPN.value.set(...p.n); } if(!h.cubes) this.capture(h); U.uLod.value=Math.log2(h.cfg.crisp||256); this.which(); }
  // a room that is far away gives its memory back
  drop(id){ const p=this.halls[id]; if(!p) return; this.halls[id]=null; p.then(h=>{ if(this.h===h){ this.halls[id]=p; return; } h.gone=1; h.cubes?.forEach(c=>c.rt.dispose()); h.lm.dispose(); h.lm.image?.close?.(); h.probe?.dispose(); h.g.traverse(o=>{ if(!o.isMesh||o.userData.shared) return; o.geometry.dispose(); o.material.uniforms?.uLit?.value?.dispose(); o.material.uniforms?.tP?.value?.dispose(); o.material.dispose(); }); h.g.clear(); }).catch(()=>{}); }
  // reflections: the room drawn once from a few places
  capture(h){ h.cubes=h.cfg.cubes.map(c=>{ const rt=new G.WebGLCubeRenderTarget(h.cfg.crisp||256,{type:G.HalfFloatType,generateMipmaps:true,minFilter:G.LinearMipmapLinearFilter}); const cc=new G.CubeCamera(.1,300,rt); cc.position.set(c.at[0],c.at[2],-c.at[1]); cc.updateMatrixWorld(true); const e=U.uEye.value.clone(); U.uEye.value.copy(cc.position); U.uCap.value=1; const tm=this.gl.toneMapping; this.gl.toneMapping=G.NoToneMapping; const ac=this.gl.autoClear; this.gl.autoClear=true; cc.update(this.gl,this.scene); this.gl.autoClear=ac; this.gl.toneMapping=tm; U.uCap.value=0; U.uEye.value.copy(e); return {rt,tex:rt.texture,at:cc.position.clone(),lo:new V3(c.lo[0],c.lo[2],-c.hi[1]),hi:new V3(c.hi[0],c.hi[2],-c.lo[1])}; }); }
  which(){ const h=this.h; if(!h?.cubes) return; const s=h.cfg.pick(U.uEye.value), a=h.cubes[s[0]], b=h.cubes[s[1]]; U.uCube.value=a.tex; U.uC0.value.copy(a.at); U.uB0.value[0].copy(a.lo); U.uB0.value[1].copy(a.hi); U.uCubeB.value=b.tex; U.uC1.value.copy(b.at); U.uB1.value[0].copy(b.lo); U.uB1.value[1].copy(b.hi); U.uSplit.value.set(...(h.cfg.split||[1e4,2e4]),0,0); }
  post(){ this.rt=new G.WebGLRenderTarget(4,4,{type:G.HalfFloatType,samples:4}); this.bl=[0,1,2,3].map(()=>new G.WebGLRenderTarget(4,4,{type:G.HalfFloatType,depthBuffer:false})); this.fc=new G.OrthographicCamera(-1,1,1,-1,0,1); this.fs=new G.Scene(); this.fq=new G.Mesh(new G.PlaneGeometry(2,2)); this.fq.frustumCulled=false; this.fs.add(this.fq); const f=(fs,u)=>new G.ShaderMaterial({...G3,vertexShader:QUAD_V,fragmentShader:'precision highp float; in vec2 vU; out vec4 o; uniform sampler2D tA,tB; uniform vec2 uPx; uniform float uX,uMix; '+fs,uniforms:{tA:{value:null},tB:{value:null},uPx:{value:new G.Vector2()},uX:{value:0},uMix:{value:1},...u},depthTest:false,depthWrite:false});
    this.down=f(`void main(){ vec3 c=vec3(0.); for(int i=0;i<4;i++){ vec2 d=vec2(float(i&1)*2.-1.,float(i>>1)*2.-1.)*uPx; vec3 s=min(texture(tA,vU+d).rgb,vec3(24.)); if(uX>0.) s*=smoothstep(uX,uX*3.,max(s.r,max(s.g,s.b))); c+=s; } o=vec4(c*.25,1.); }`);
    this.upm=f(`void main(){ vec3 c=vec3(0.); for(int i=0;i<4;i++){ vec2 d=vec2(float(i&1)*2.-1.,float(i>>1)*2.-1.)*uPx; c+=texture(tA,vU+d).rgb; } o=vec4(c*.25*uX,1.); }`); this.upm.blending=G.AdditiveBlending; this.upm.transparent=true;
    this.fin=f(`uniform float uExp; ${FILM} float hash(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); } void main(){ vec3 c=texture(tA,vU).rgb+texture(tB,vU).rgb*.085; vec2 q=vU-.5; c*=(1.-dot(q,q)*.42)*uExp; c=agx(c); o=vec4(c+(hash(gl_FragCoord.xy)-.5)/255.,uMix); }`,{uExp:{value:1}}); this.fin.transparent=true; }
  size(w,h){ if(this.w===w&&this.hh===h) return; this.w=w; this.hh=h; this.rt.setSize(w,h); this.bl.forEach((b,i)=>b.setSize(Math.max(2,w>>(i+1)),Math.max(2,h>>(i+1)))); }
  look(p,az,el,fov,aspect){ const c=this.cam; c.position.copy(p); const a=az*Math.PI/180,e=el*Math.PI/180; c.up.set(0,1,0); c.lookAt(p.x+Math.cos(a)*Math.cos(e),p.y+Math.sin(e),p.z-Math.sin(a)*Math.cos(e)); c.fov=fov; c.aspect=aspect; c.updateProjectionMatrix(); c.updateMatrixWorld(true); U.uEye.value.copy(p); this.which(); }
  // the point of the room under a touch
  pick(u,v){ const gl=this.gl,c=this.cam; if(!this.pk){ this.pk=new G.WebGLRenderTarget(1,1,{depthTexture:new G.DepthTexture(1,1,G.UnsignedIntType)}); this.pk2=new G.WebGLRenderTarget(1,1,{depthBuffer:false}); this.pd=new G.ShaderMaterial({...G3,vertexShader:QUAD_V,fragmentShader:'precision highp float; uniform highp sampler2D tA; out vec4 o; void main(){ float d=texelFetch(tA,ivec2(0),0).r; vec4 e=fract(d*vec4(1.,255.,65025.,16581375.)); e-=e.yzww*vec4(1./255.,1./255.,1./255.,0.); o=e; }',uniforms:{tA:{value:null}},depthTest:false,depthWrite:false}); } const W=this.w,H=this.hh; const off=this.h.g.children.filter(x=>x.renderOrder&&x.visible); off.forEach(x=>x.visible=false); c.setViewOffset(W,H,Math.floor(u*W),Math.floor(v*H),1,1); const ac=gl.autoClear; gl.autoClear=true; gl.setRenderTarget(this.pk); gl.render(this.scene,c); c.clearViewOffset(); off.forEach(x=>x.visible=true); this.fq.material=this.pd; this.pd.uniforms.tA.value=this.pk.depthTexture; gl.setRenderTarget(this.pk2); gl.render(this.fs,this.fc); const b=new Uint8Array(4); gl.readRenderTargetPixels(this.pk2,0,0,1,1,b); gl.setRenderTarget(null); gl.autoClear=ac; const d=b[0]/255+b[1]/65025+b[2]/16581375; if(d>=.99999) return null; return new V3(u*2-1,1-v*2,d*2-1).unproject(c); }
  pass(m,to,a,b,x){ this.fq.material=m; m.uniforms.tA.value=a; m.uniforms.tB.value=b||null; m.uniforms.uX.value=x||0; if(a) m.uniforms.uPx.value.set(1/a.image.width,1/a.image.height); this.gl.setRenderTarget(to); this.gl.render(this.fs,this.fc); }
  render(mix,t,exp=1){ const gl=this.gl; U.uT.value=t; this.h.people?.step(t,U.uEye.value); const s=gl.getDrawingBufferSize(new G.Vector2()); this.size(s.x,s.y); const ac=gl.autoClear; gl.autoClear=false; gl.setRenderTarget(this.rt); gl.setClearColor(0,1); gl.clear(); gl.render(this.scene,this.cam); const b=this.bl; this.pass(this.down,b[0],this.rt.texture,null,1.6); for(let i=1;i<4;i++) this.pass(this.down,b[i],b[i-1].texture); for(let i=3;i>0;i--) this.pass(this.upm,b[i-1],b[i].texture,null,.9);
    this.fin.uniforms.uMix.value=mix; this.fin.uniforms.uExp.value=exp; this.pass(this.fin,null,this.rt.texture,b[0].texture); gl.autoClear=ac; }
}
