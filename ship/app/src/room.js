// a room: a rendered picture all round the eye, wrapped inside a sphere that stands in the ship's own directions
import * as THREE from 'three';
const G=THREE;
export class Room{
  constructor(gl){ this.gl=gl; this.cam=new G.PerspectiveCamera(70,1,.1,10); this.scene=new G.Scene(); const blank=new G.DataTexture(new Uint8Array([20,28,43,255]),1,1); blank.needsUpdate=true; this.blank=blank;
    this.U={tA:{value:blank},tB:{value:blank},tM:{value:blank},uH:{value:0},uA:{value:0},uT:{value:0},uMask:{value:0},uOne:{value:1}};
    this.m=new G.Mesh(new G.SphereGeometry(4,64,40),new G.ShaderMaterial({side:G.BackSide,depthTest:false,depthWrite:false,transparent:true,uniforms:this.U,vertexShader:`varying vec3 d; void main(){ d=position; gl_Position=projectionMatrix*mat4(mat3(viewMatrix))*vec4(position,1.); }`,
    fragmentShader:`precision highp float; varying vec3 d; uniform sampler2D tA,tB,tM; uniform float uH,uA,uT,uMask,uOne; const float PI=3.14159265;
     float n(vec2 p){ return sin(p.x*1.7+sin(p.y*1.3+uT*.9))*.5+sin(p.y*2.1-p.x*.6+uT*1.3)*.5; }
     void main(){ vec3 v=normalize(d); float lat=asin(clamp(v.y,-1.,1.))*180./PI; float lon=uH-atan(-v.z,v.x); lon=mod(lon+PI,2.*PI); vec2 uv=vec2(lon/(2.*PI),clamp((lat+70.)/140.,.0015,.9985));
      vec2 mk=uMask>.5?texture2D(tM,uv).rg:vec2(0.); vec2 u0=uv;
      if(mk.r>.02&&v.y<-.004){ vec2 g=v.xz/-v.y; float k=mk.r/(1.+length(g)*.22); uv+=vec2(n(g*2.6),n(g.yx*2.3+4.))*vec2(.0013,.0021)*k; if(texture2D(tM,uv).r<.5) uv=mix(u0,uv,.25); }
      vec4 c; if(uOne>.5) c=texture2D(tA,uv); else if(uv.x<.5) c=texture2D(tA,vec2(clamp(uv.x*2.,.0002,.9998),uv.y)); else c=texture2D(tB,vec2(clamp(uv.x*2.-1.,.0002,.9998),uv.y));
      if(mk.g>.02){ float w=sin(uv.x*62.+uv.y*23.-uT*1.15+sin(uv.y*31.+uT*.35)*1.3); c.rgb*=1.+mk.g*(.42*w+.10*sin(uv.x*171.-uT*1.9)); }
      if(mk.r>.02&&v.y<-.02){ vec2 g=v.xz/-v.y; c.rgb*=1.+mk.r*.07*n(g*4.2+1.)/(1.+length(g)*.1); }
      gl_FragColor=vec4(c.rgb,uA); }`})); this.m.frustumCulled=false; this.scene.add(this.m); this.kept=new Map(); }
  tex(src,mip){ return new Promise((ok,no)=>new G.TextureLoader().load(src,t=>{ t.colorSpace=G.NoColorSpace; t.wrapS=t.wrapT=G.ClampToEdgeWrapping; t.minFilter=G.LinearFilter; t.generateMipmaps=false; ok(t); },undefined,no)); }
  near(id){ let k=this.kept.get(id); if(!k){ k={low:this.tex(`room/${id}_s.webp`).then(t=>[t]).catch(()=>null)}; this.kept.set(id,k); } return k; }
  async open(id,h0){ const k=this.near(id); this.id=id; const low=await k.low; if(this.id!==id) return; if(low&&!k.high) this.put(low,h0); if(k.high) this.put(k.high,h0); if(k.mask) this.mask(k.mask); else this.U.uMask.value=0;
    if(!k.high&&!k.loading){ k.loading=1; Promise.all([this.tex(`room/${id}_a.webp`),this.tex(`room/${id}_b.webp`),id==='park'?null:this.tex(`room/${id}_m.webp`).catch(()=>null)]).then(([a,b,m])=>{ k.loading=0; this.gl.initTexture(a); this.gl.initTexture(b); k.high=[a,b]; k.mask=m; if(this.id===id){ this.put(k.high,h0); this.mask(m); } this.trim(id); this.onhigh?.(id); }).catch(()=>{k.loading=0}); } }
  mask(m){ this.U.tM.value=m||this.blank; this.U.uMask.value=m?1:0; }
  put(t,h0){ this.U.uOne.value=t.length<2?1:0; this.U.tA.value=t[0]; this.U.tB.value=t[1]||this.blank; this.U.uH.value=h0*Math.PI/180; }
  trim(id){ const full=[...this.kept].filter(([k,v])=>v.high&&k!==id); while(full.length>1){ const [,v]=full.shift(); v.high.forEach(t=>t.dispose()); v.mask?.dispose(); v.high=v.mask=null; } }
  look(az,el,fov,aspect){ const c=this.cam,a=az*Math.PI/180,e=el*Math.PI/180; c.fov=fov; c.aspect=aspect; c.updateProjectionMatrix(); c.lookAt(Math.cos(a)*Math.cos(e),Math.sin(e),-Math.sin(a)*Math.cos(e)); c.updateMatrixWorld(); }
  render(alpha,t){ this.U.uA.value=alpha; this.U.uT.value=t; this.gl.render(this.scene,this.cam); }
}
