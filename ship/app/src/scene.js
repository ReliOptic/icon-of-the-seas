import {unzip} from './hall.js';
import * as THREE from 'three'; import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js'; import {MeshoptDecoder} from 'three/addons/libs/meshopt_decoder.module.js'; import {U,GLSL,sunDir} from './light.js';
const G=THREE;
const VERT=/*glsl*/`
#ifdef INST
attribute vec3 iPos; attribute vec3 iRST; attribute vec3 iLit;
#endif
attribute vec4 color; attribute vec4 _bake; varying vec4 vCol,vBk; varying vec3 vP,vN; varying vec2 vUv; 
void main(){ vCol=color; vBk=_bake; vUv=uv; vec4 p=modelMatrix*vec4(position,1.); vec3 n=normalize(mat3(modelMatrix)*normal);
#ifdef INST
 float c=cos(iRST.x),s=sin(iRST.x); mat3 R=mat3(c,0.,-s,0.,1.,0.,s,0.,c); p.xyz=R*p.xyz*iRST.y+iPos; n=R*n; vBk=vec4(iLit*mix(vec3(1.),vec3(vBk.r),vec3(1.,.5,.5)),vBk.a);
 if(iRST.z>.5&&color.r>.8){ vCol.rgb*=iRST.z<1.5?vec3(.55,.86,.92):iRST.z<2.5?vec3(1.,.86,.62):vec3(.86,.93,.70); }
#endif
 vP=p.xyz; vN=n; gl_Position=projectionMatrix*viewMatrix*p; }`;
const HEAD=GLSL+`varying vec4 vCol,vBk; varying vec3 vP,vN; varying vec2 vUv;
#define CLIP if(vP.y<uClip) discard;
vec3 lin(vec3 c){ return pow(c,vec3(2.2)); }
vec3 gloss(vec3 c,vec3 n,vec3 v,float rough,float ao,float f0){ float k=1.-rough; vec3 r=reflect(-v,n); float f=f0+(1.-f0)*pow(1.-max(dot(n,v),0.),5.)*k; c=mix(c,env(r)*ao,f*k); if(uSunC.r+uSunC.b>0.){ vec3 h=normalize(v+uSun); float a=rough*rough+.002,d=max(dot(n,h),0.); d=d*d*(a*a-1.)+1.; c+=uSunC*min(12.,a*a/(3.14*d*d))*.05*max(dot(n,uSun),0.)*ao; } return c; }`;
const FR={
paint:`void main(){ CLIP vec3 n=normalize(vN),v=normalize(cameraPosition-vP); if(dot(n,v)<0.) n=-n; vec3 a=lin(vCol.rgb); vec3 c=lit(a,n,vP,vBk,1.); c=gloss(c,n,v,vCol.a,vBk.r,.04);
 float e=vBk.a; if(e>.01){ float h=hash(floor(vP.xz/2.6)+floor(vP.y)); c+=vec3(1.,.56,.24)*e*e*uWin*1.25*(.6+.5*h); } gl_FragColor=outc(deckLight(c,vP.y),1.); }`,
teak:`uniform sampler2D tTeak; void main(){ CLIP vec3 n=normalize(vN),v=normalize(cameraPosition-vP); if(dot(n,v)<0.) n=-n; vec3 t=lin(texture2D(tTeak,abs(n.y)>.5?vP.xz/2.4:vec2(vP.x+vP.z,vP.y)/2.4).rgb)/vec3(.44,.26,.135); vec3 c=lit(lin(vCol.rgb)*t,n,vP,vBk,1.); c=gloss(c,n,v,vCol.a,vBk.r,.04); gl_FragColor=outc(deckLight(c,vP.y),1.); }`,
win:`uniform sampler2D tCab; void main(){ CLIP vec3 n=normalize(vN),v=normalize(cameraPosition-vP); vec3 t=lin(texture2D(tCab,vUv).rgb); vec2 id=vec2(floor((vP.x+168.4)/2.9),floor(vP.y/2.6)+(vN.z>0.?40.:0.)); float h=hash(id*.37+1.7),h2=hash(id*.71+9.2);
 float on=h<.13?.05:.50+.75*h2; vec3 warm=mix(vec3(1.15,.76,.44),vec3(1.05,.88,.70),step(.84,h2)); float lt=dot(t,vec3(.3,.6,.1)); vec3 c=t/(1.+2.4*lt)*uWin*on*2.15*warm; vec3 e=amb(n)*vBk.r; c+=t*e*.55+lit(vec3(.015),n,vP,vBk,1.);
 float f=.045+.95*pow(1.-max(dot(n,v),0.),5.); vec3 r=reflect(-v,n); float k=vCol.a<.2?1.:.55; c=mix(c,env(r)*mix(.5,1.,vBk.r),min(1.,f*1.6)*k); 
 if(uSunC.r>0.){ vec3 hh=normalize(v+uSun); c+=uSunC*pow(max(dot(n,hh),0.),900.)*1.5*k*shade(vP,n); } gl_FragColor=outc(deckLight(c,vP.y),1.); }`,
name:`uniform sampler2D tName; void main(){ CLIP float a=texture2D(tName,vUv).r; if(a<.02) discard; vec3 n=normalize(vN),v=normalize(cameraPosition-vP); vec3 c=lit(lin(vec3(.105,.16,.32)),n,vP,vBk,1.); c=gloss(c,n,v,.35,vBk.r,.04); gl_FragColor=outc(deckLight(c,vP.y),a); }`,
pool:`uniform sampler2D tSea; void main(){ CLIP vec3 v=normalize(cameraPosition-vP); vec2 s=texture2D(tSea,vP.xz/9.+uTime*vec2(.012,.02)).rg+texture2D(tSea,vP.zx/6.-uTime*vec2(.017,.011)).rg-1.; vec3 n=normalize(vec3(-s.x*.35,1.,-s.y*.35)); float ca=pow(clamp(1.-abs(s.x+s.y)*1.4,0.,1.),4.);
 vec3 a=lin(vec3(.13,.66,.76)); vec3 e=amb(vec3(0.,1.,0.))*vBk.r; float sh=shade(vP,vec3(0.,1.,0.)); vec3 c=a*(e+uSunC*max(uSun.y,0.)*sh*.55*(.75+.8*ca)); c+=vec3(.05,.62,.80)*uBlue*(.42+.5*ca)*vCol.g*1.2+a*vBk.g*vBk.g*4.*uWarm*vec3(1.,.66,.36)*.5; c=gloss(c,n,v,.03,vBk.r,.02); gl_FragColor=outc(deckLight(c,vP.y),1.); }`,
glass:`void main(){ CLIP vec3 n=normalize(vN),v=normalize(cameraPosition-vP); if(dot(n,v)<0.) n=-n; float f=.05+.95*pow(1.-max(dot(n,v),0.),5.); vec3 r=env(reflect(-v,n))*mix(.5,1.,vBk.r); vec3 b=lit(lin(vec3(.62,.76,.78)),n,vP,vBk,.6); float a=clamp(.16+f,0.,1.); vec3 c=mix(b,r,clamp(f*1.3,0.,1.)); gl_FragColor=outc(deckLight(c,vP.y),a); }`,
dome:`void main(){ CLIP vec3 n=normalize(vN),v=normalize(cameraPosition-vP); if(dot(n,v)<0.) n=-n; vec3 fn=normalize(cross(dFdx(vP),dFdy(vP))); if(dot(fn,v)<0.) fn=-fn; vec3 m=normalize(mix(n,fn,.6)); float f=.07+.93*pow(1.-max(dot(m,v),0.),4.); vec3 r=env(reflect(-v,m)); float h=clamp((vP.y-40.)/16.,0.,1.); vec3 g=lit(vec3(.012,.035,.075),n,vP,vBk,1.);
 vec3 in_=mix(vec3(.80,.36,.13),vec3(.05,.17,.34),smoothstep(.02,.42,h)); g+=in_*uWin*(.30*(1.-h)+.05)*(.65+.6*hash(floor(vP.xz/3.1))); g=mix(g,r,clamp(f*1.5,0.,1.)); if(uSunC.r>0.){ vec3 hh=normalize(v+uSun); g+=uSunC*pow(max(dot(m,hh),0.),400.)*1.2; } gl_FragColor=outc(deckLight(g,vP.y),1.); }`,
leaf:`uniform sampler2D tLeaf; void main(){ CLIP vec4 t=texture2D(tLeaf,vUv); if(t.a<.4) discard; vec3 n=normalize(vN),v=normalize(cameraPosition-vP); vec3 a=lin(t.rgb)*1.5; vec3 c=lit(a,normalize(n+vec3(0.,.5,0.)),vP,vBk,1.3); c+=a*uSunC*.12*pow(max(dot(-v,uSun),0.),3.); gl_FragColor=outc(deckLight(c,vP.y),1.); }`,
};
const DEPTH=`varying vec2 vUv; varying vec3 vP;
#ifdef LEAF
uniform sampler2D tLeaf;
#endif
void main(){
#ifdef LEAF
 if(texture2D(tLeaf,vUv).a<.4) discard;
#endif
 gl_FragColor=vec4(1.); }`;
export const DECKS={5:12.6,6:16.5,7:20.5,8:23.4,9:26.25,10:29.1,11:31.95,12:34.8,14:37.65,15:40.5,16:43.9,17:47.2,18:50.4,19:53.4,20:56.4};
const tex=(src,o={})=>new Promise((ok,no)=>new G.TextureLoader().load(src,t=>{t.wrapS=t.wrapT=o.clamp?G.ClampToEdgeWrapping:G.RepeatWrapping;t.colorSpace=G.NoColorSpace;t.anisotropy=o.an||4;t.generateMipmaps=true;t.minFilter=G.LinearMipmapLinearFilter;ok(t)},undefined,no));
export async function buildShip(gl){
  const [gltf,inst,teak,cab,name,sea,leaf]=await Promise.all([fetch('ship.bin').then(r=>{ if(!r.ok) throw Error('ship'); return r.arrayBuffer(); }).then(unzip).then(b=>new GLTFLoader().setMeshoptDecoder(MeshoptDecoder).parseAsync(b,'')),fetch('props.json').then(r=>r.json()),tex('teak.jpg',{an:8}),tex('cabins.jpg',{an:8,clamp:1}),tex('name.png',{an:8,clamp:1}),tex('sea.webp',{an:8}),tex('leaf.webp',{clamp:1})]);
  const T={tTeak:{value:teak},tCab:{value:cab},tName:{value:name},tSea:{value:sea},tLeaf:{value:leaf}};
  const mat=(k,o={})=>new G.ShaderMaterial({vertexShader:VERT,fragmentShader:HEAD+FR[k],uniforms:{...U,...T},side:G.DoubleSide,...o});
  const dep=(o={})=>new G.ShaderMaterial({vertexShader:VERT,fragmentShader:DEPTH,uniforms:{...U,...T},side:G.DoubleSide,...o});
  const M={paint:mat('paint'),teak:mat('teak'),win:mat('win'),name:mat('name',{transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-1}),pool:mat('pool'),glass:mat('glass',{transparent:true,depthWrite:false}),dome:mat('dome'),
    ip:mat('paint',{defines:{INST:1}}),il:mat('leaf',{defines:{INST:1},alphaToCoverage:false}),d:dep(),di:dep({defines:{INST:1}}),dl:dep({defines:{INST:1,LEAF:1}})};
  const ship=new G.Group(), meshes=[]; gltf.scene.updateMatrixWorld(true);
  gltf.scene.traverse(o=>{ if(!o.isMesh) return; const g=o.geometry; if(!g.attributes.uv){g.setAttribute('uv',new G.BufferAttribute(new Uint8Array(g.attributes.position.count*2),2));}
    const nm=o.name; let m;
    if(nm==='paint'){ // an anchor in each pocket by the name
      const P=g.attributes.position, c=g.attributes.color, v=new G.Vector3(); for(const k of [1,-1]){ const L=[]; for(let i=0;i<P.count;i++){ o.localToWorld(v.fromBufferAttribute(P,i)); if(v.x>131.6&&v.x<137.2&&v.y>2&&v.y<7.5&&v.z*k>0&&(!c||c.getX(i)<.2)) L.push(v.clone()); } if(L.length<4) continue;
        const m=L.reduce((a,q)=>a.add(q),new G.Vector3()).divideScalar(L.length), lo=L.filter(q=>q.y<m.y-1), hi=L.filter(q=>q.y>m.y+1), av=A=>A.reduce((a,q)=>a.add(q),new G.Vector3()).divideScalar(A.length), up=av(hi).sub(av(lo)).normalize(), fw=L.filter(q=>q.x>m.x+1), bk=L.filter(q=>q.x<m.x-1), sd=av(fw).sub(av(bk)); sd.addScaledVector(up,-sd.dot(up)).normalize(); const n=new G.Vector3().crossVectors(sd,up); if(n.z*k<0) n.negate();
        const T=[[-.17,-1.5,.17,-1.5,.14,1.5,-.14,1.5],[-.8,1.05,.8,1.05,.8,1.3,-.8,1.3],[0,-1.75,1.5,-.75,1.5,-.35,0,-1.25],[0,-1.75,-1.5,-.75,-1.5,-.35,0,-1.25],[1.15,-.75,1.75,-.75,1.6,.15,1.5,.15],[-1.15,-.75,-1.75,-.75,-1.6,.15,-1.5,.15]], V=[], I=[];
        for(const q of T){ const b=V.length/3; for(let i=0;i<8;i+=2){ const w=m.clone().addScaledVector(sd,q[i]).addScaledVector(up,q[i+1]).addScaledVector(n,.28); V.push(w.x,w.y,w.z); } I.push(b,b+1,b+2,b,b+2,b+3); }
        const ag=new G.BufferGeometry(); ag.setAttribute('position',new G.Float32BufferAttribute(V,3)); ag.setIndex(I); ship.add(new G.Mesh(ag,new G.MeshBasicMaterial({color:'#7b8392',side:G.DoubleSide}))); } }
    if(nm.startsWith('i_')){ const [,k,part]=nm.split('_'), L=inst[k], n=L.length, ig=new G.InstancedBufferGeometry(); ig.index=g.index; for(const a in g.attributes) ig.setAttribute(a,g.attributes[a]);
      const p=new Float32Array(n*3),r=new Float32Array(n*3),l=new Uint8Array(n*3); L.forEach((q,i)=>{p.set(q.slice(0,3),i*3);r.set(q.slice(3,6),i*3);l.set(q.slice(6,9),i*3)}); ig.setAttribute('iPos',new G.InstancedBufferAttribute(p,3)); ig.setAttribute('iRST',new G.InstancedBufferAttribute(r,3)); ig.setAttribute('iLit',new G.InstancedBufferAttribute(l,3,true)); ig.instanceCount=n;
      m=new G.Mesh(ig,part==='leaf'?M.il:M.ip); m.userData={small:k==='chair'||k==='lounger',depth:part==='leaf'?M.dl:M.di}; }
    else { if(nm==='paint'){ const c=g.attributes.color, w=[.655,.835,.925]; for(let i=0;i<c.count;i++) if(Math.abs(c.getX(i)-.827)<.012&&Math.abs(c.getY(i)-.890)<.012&&Math.abs(c.getZ(i)-.918)<.012){ c.setX(i,w[0]); c.setY(i,w[1]); c.setZ(i,w[2]); } }
      m=new G.Mesh(g,M[nm]); m.userData={depth:M.d}; if(nm==='glass'||nm==='name') m.userData.noShadow=1; if(nm==='name') m.renderOrder=1; if(nm==='glass') m.renderOrder=3; if(nm==='dome') m.userData.noShadow=0; }
    m.name=nm; m.frustumCulled=false; m.matrixAutoUpdate=false; m.matrix.copy(o.matrixWorld); m.matrixWorld.copy(o.matrixWorld); meshes.push(m); ship.add(m); });
  ship.matrixAutoUpdate=false;
  return {ship,meshes,sea,T,M};
}
export function buildSky(){ const m=new G.Mesh(new G.SphereGeometry(1,48,32),new G.ShaderMaterial({side:G.BackSide,depthWrite:false,depthTest:false,uniforms:U,vertexShader:`varying vec3 d; void main(){ d=position; vec4 p=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.); gl_Position=p.xyww; }`,
  fragmentShader:GLSL+`varying vec3 d; void main(){ vec3 v=normalize(d); vec3 c=sky(v); if(uSunC.r>.5){ float s=max(dot(v,uSun),0.); c+=uSunC*(pow(s,2600.)*3.+pow(s,220.)*.10+pow(s,14.)*.025); }
   if(uStars>.01&&v.y>0.){ vec2 q=vec2(atan(v.z,v.x)*80.,asin(v.y)*80.); vec2 i=floor(q),f=fract(q)-.5; float h=hash(i); if(h>.955){ vec2 o=vec2(hash(i+3.1),hash(i+7.7))*.6-.3; float r=length((f-o)*vec2(cos(asin(v.y)),1.)); c+=vec3(.8,.88,1.)*exp(-r*r*260.)*(h-.955)*26.*uStars*smoothstep(.02,.25,v.y); }
     float mm=dot(v,uSun); if(uSunC.r<.5){ c+=vec3(.9,.95,1.)*smoothstep(.99992,.99995,mm)*1.6*uStars+vec3(.25,.33,.5)*pow(max(mm,0.),900.)*.35*uStars; } }
   gl_FragColor=outc(c,1.); }`})); m.frustumCulled=false; m.renderOrder=-10; return m; }
export function buildSea(sea,refl,reflM){ const g=new G.RingGeometry(.01,1,96,40); { const p=g.attributes.position; for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),r=Math.hypot(x,y),k=Math.pow(r,3)*9000/Math.max(r,1e-6);p.setXY(i,x*k,y*k);} } g.rotateX(-Math.PI/2);
  const m=new G.Mesh(g,new G.ShaderMaterial({uniforms:{...U,tSea:{value:sea},tRefl:refl,uReflM:reflM},vertexShader:`uniform mat4 uReflM; varying vec4 vR; varying vec3 vP; void main(){ vec4 p=modelMatrix*vec4(position,1.); vP=p.xyz; vR=uReflM*p; gl_Position=projectionMatrix*viewMatrix*p; }`,
  fragmentShader:GLSL+`uniform sampler2D tSea,tRefl; varying vec4 vR; varying vec3 vP; 
  float bowY(float x){ float s=0.,Le=98.,u=(x-(340.-Le))/Le; return u<=0.?24.2:24.2*pow(max(0.,1.-pow(min(u,1.),1.75)),1.08); }
  void main(){ vec3 V=cameraPosition-vP; float D=length(V); V/=D; vec2 p=vP.xz; float t=uTime;
   vec2 a=texture2D(tSea,p/64.+t*vec2(.013,.006)).rg*2.-1., b=texture2D(tSea,p.yx/27.+t*vec2(-.019,.021)).rg*2.-1., c=texture2D(tSea,p/9.5+t*vec2(.05,-.043)).rg*2.-1., e=texture2D(tSea,p/310.-t*vec2(.002,.0035)).rg*2.-1.;
   float n1=1./(1.+D*.0016),n2=1./(1.+D*.007); vec2 s=e*.055+a*.075*n1+b.yx*.055*n1+c*.05*n2;
   vec3 N=normalize(vec3(-s.x,1.,-s.y)); float nv=max(dot(N,V),0.02); float F=.02+.98*pow(1.-nv,5.); F*=mix(1.,.80,smoothstep(.25,.0,V.y));
   vec3 R=reflect(-V,N); R.y=abs(R.y)+.015; vec3 rc=sky(normalize(R));
   vec2 uv=vR.xy/vR.w*.5+.5; vec2 f=normalize(V.xz+1e-5); float sf=dot(s,f),sp=dot(s,vec2(-f.y,f.x)); 
   vec4 q=vec4(0.); float w=0.; for(int i=0;i<4;i++){ float k=(float(i)+.5)/4.; vec2 o=vec2(sp*.16,-(sf*.62)*(.35+k*1.1)-.012*k); vec4 z=texture2D(tRefl,clamp(uv+o,.001,.999)); q+=z; w+=1.; } q/=w;
   rc=mix(rc,q.rgb/max(q.a,.001),q.a);
   vec3 body=uWater*(.55+.9*max(0.,s.x*3.+.3)); vec3 col=mix(body,rc,clamp(F*1.12,0.,1.));
   if(uSunC.r+uSunC.b>0.){ vec3 H=normalize(V+uSun); float d=max(dot(N,H),0.); float g=pow(d,1400.)*9.+pow(d,220.)*.35; col+=uSunC*g*(1.-q.a)*.6; }
   float x=vP.x+182.; float hy=x<20.?mix(20.5,24.2,clamp(x/20.,0.,1.)):bowY(x); float dd=x<0.||x>341.?1e3:abs(vP.z)-hy; dd=min(dd,1e3); if(x<0.&&abs(vP.z)<20.) dd=-x; float fo=smoothstep(2.4,0.,dd+(b.x+c.y)*1.1)*step(-1.5,dd); col=mix(col,(amb(vec3(0.,1.,0.))*.8+vec3(1.,.6,.3)*uWarm*.10),fo*.42);
   float fog=1.-exp(-pow(D/7500.,2.)); col=mix(col,sky(normalize(vec3(-V.x,.004,-V.z)))*.93,fog*.85); gl_FragColor=outc(col,1.); }`})); m.frustumCulled=false; m.renderOrder=-5; return m; }
