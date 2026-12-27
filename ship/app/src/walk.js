// feet: where they can stand, the way there, and the step itself (ship metres; x bow, y port, z up)
const EYE=1.62, near=(a,b)=>((a-b+540)%360+360)%360-180, deg=180/Math.PI;
export class Nav{
  static async load(url){ const r=await fetch(url); if(!r.ok) throw Error(url); const b=await r.arrayBuffer(), h=new Uint16Array(b,0,4), f=new Float32Array(b.slice(8,24)), n=new Nav(); [n.w,n.h,n.l]=h; [n.x0,n.y0,n.c,n.k]=f; n.s=h[3]; const L=new DataView(b).getUint32(24,true), un=(s,d)=>{ for(let i=0,p=0;i<s.length;i+=2){ d.fill(s[i+1],p,p+s[i]); p+=s[i]; } return d; }; n.d=un(new Uint8Array(b,28,L),new Uint8Array(n.w*n.h*n.l)); n.sw=n.w>>1; n.sh=n.h>>1; n.see=un(new Uint8Array(b,28+L),new Uint8Array(n.sw*n.sh*n.l*Math.ceil(n.s/8))); return n; }
  // is stop k in sight from here
  sight(p,k){ const c=this.cell(p[0],p[1],p[2]); if(c<0) return true; const q=this.w*this.h, l=Math.floor(c/q), r=c-l*q, x=Math.min(this.sw-1,(r%this.w)>>1), y=Math.min(this.sh-1,Math.floor(r/this.w)>>1); return !!(this.see[((l*this.sh+y)*this.sw+x)*Math.ceil(this.s/8)+(k>>3)]>>(k&7)&1); }
  id(x,y,l){ const i=Math.floor((x-this.x0)/this.c), j=Math.floor((y-this.y0)/this.c); return i<0||j<0||i>=this.w||j>=this.h?-1:(l*this.h+j)*this.w+i; }
  at(i){ const p=this.w*this.h, l=Math.floor(i/p), r=i-l*p; return [this.x0+(r%this.w+.5)*this.c,this.y0+(Math.floor(r/this.w)+.5)*this.c,(this.d[i]-1)/this.k,l]; }
  // the cell under a point that is closest in height
  cell(x,y,z){ let best=-1,e=1.2; for(let l=0;l<this.l;l++){ const i=this.id(x,y,l); if(i>=0&&this.d[i]){ const k=Math.abs((this.d[i]-1)/this.k-z); if(k<e){ e=k; best=i; } } } return best; }
  // the closest place to stand to a point seen
  close(x,y,z,max=4){ const R=Math.ceil(max/this.c); let best=-1,e=1e9; for(let l=0;l<this.l;l++) for(let b=-R;b<=R;b++) for(let a=-R;a<=R;a++){ const i=this.id(x+a*this.c,y+b*this.c,l); if(i<0||!this.d[i]) continue; const h=(this.d[i]-1)/this.k, dz=z-h; if(dz<-.6) continue; const k=(a*a+b*b)*this.c*this.c+(dz>3.2?60:dz*dz*.25); if(k<e){ e=k; best=i; } } return best; }
  nb(i,f){ const p=this.w*this.h, r=i%p, x=r%this.w, y=(r-x)/this.w, h=this.d[i]; for(let b=-1;b<2;b++) for(let a=-1;a<2;a++){ if(!a&&!b||x+a<0||y+b<0||x+a>=this.w||y+b>=this.h) continue; for(let l=0;l<this.l;l++){ const j=l*p+(y+b)*this.w+x+a; if(!this.d[j]||Math.abs(this.d[j]-h)>.4*this.k) continue; if(a&&b&&!this.any(x+a,y,h)&&!this.any(x,y+b,h)) continue; f(j,a&&b?1.414:1); } } }
  any(x,y,h){ for(let l=0;l<this.l;l++){ const v=this.d[(l*this.h+y)*this.w+x]; if(v&&Math.abs(v-h)<=.4*this.k) return true; } return false; }
  room_(i){ let n=0; this.nb(i,()=>n++); return n<8?.7:0; }
  path(a,b){ const G=new Float32Array(this.d.length).fill(1e9), P=new Int32Array(this.d.length).fill(-1), T=this.at(b), hq=[], H=i=>{ const q=this.at(i); return Math.hypot(q[0]-T[0],q[1]-T[1])/this.c+Math.abs(q[2]-T[2])*3; }; const push=(i,f)=>{ let k=hq.push([f,i])-1; while(k){ const u=(k-1)>>1; if(hq[u][0]<=f) break; hq[k]=hq[u]; k=u; } hq[k]=[f,i]; }, pop=()=>{ const t=hq[0], e=hq.pop(); if(hq.length){ let k=0; for(;;){ let c=2*k+1; if(c>=hq.length) break; if(c+1<hq.length&&hq[c+1][0]<hq[c][0]) c++; if(hq[c][0]>=e[0]) break; hq[k]=hq[c]; k=c; } hq[k]=e; } return t; };
    G[a]=0; push(a,H(a)); while(hq.length){ const [f,i]=pop(); if(i===b) break; if(f>G[i]+H(i)+.01) continue; this.nb(i,(j,c)=>{ const g=G[i]+c+this.room_(j); if(g<G[j]-1e-4){ G[j]=g; P[j]=i; push(j,g+H(j)); } }); } if(P[b]<0&&a!==b) return null; const r=[b]; while(r[0]!==a) r.unshift(P[r[0]]); // pull the string tight where the floor is open
    const o=[r[0]]; let k=0; while(k<r.length-1){ let e=Math.min(r.length-1,k+160); while(e>k+1&&!this.sees(r[k],r[e])) e--; o.push(r[e]); k=e; } return o.map(i=>this.at(i).slice(0,3)); }
  sees(a,b){ const A=this.at(a),B=this.at(b), n=Math.ceil(Math.hypot(B[0]-A[0],B[1]-A[1])/(this.c*.5)); let z=A[2]; for(let i=1;i<=n;i++){ const c=this.cell(A[0]+(B[0]-A[0])*i/n,A[1]+(B[1]-A[1])*i/n,z); if(c<0) return false; const h=(this.d[c]-1)/this.k; if(Math.abs(h-z)>.4||this.room_(c)&&i>2&&i<n-2&&n>6&&this.tight(c)) return false; z=h; } return Math.abs(z-B[2])<.4; }
  tight(i){ let n=0; this.nb(i,()=>n++); return n<5; }
}
export class Walker{
  constructor(){ this.p=[0,0,0]; this.z=0; this.bob=0; this.v=0; }
  stand(nav,at){ this.nav=nav; const i=nav.close(at[0],at[1],at[2],3); const q=nav.at(i); this.p=[at[0],at[1],q[2]]; if(nav.cell(...this.p)<0) this.p=q.slice(0,3); this.z=this.p[2]; this.way=null; this.v=0; }
  // go: the way there, then what to face
  go(to,face,done){ const n=this.nav, a=n.close(...this.p,2), b=n.close(to[0],to[1],to[2],6); if(a<0||b<0) return false; const w=n.path(a,b); if(!w) return false; w[0]=this.p.slice(); if(w.length<2) w.push(n.at(b)); const L=[0]; for(let i=1;i<w.length;i++) L.push(L[i-1]+Math.hypot(w[i][0]-w[i-1][0],w[i][1]-w[i-1][1])); this.way=w; this.L=L; this.d=0; this.len=L.at(-1); this.top=Math.min(6.5,Math.max(1.7,this.len/4.2)); this.face=face; this.done=done; return true; }
  stop(){ this.way=null; this.face=null; this.done=null; }
  on(d){ const L=this.L,w=this.way; d=Math.min(this.len,Math.max(0,d)); let i=1; while(i<L.length-1&&L[i]<d) i++; const k=L[i]===L[i-1]?1:(d-L[i-1])/(L[i]-L[i-1]); return [w[i-1][0]+(w[i][0]-w[i-1][0])*k,w[i-1][1]+(w[i][1]-w[i-1][1])*k,w[i-1][2]+(w[i][2]-w[i-1][2])*k]; }
  push(dx,dy){ const t=[this.p[0]+dx,this.p[1]+dy], f=(x,y)=>{ const c=this.nav.cell(x,y,this.p[2]); return c>=0&&Math.abs((this.nav.d[c]-1)/this.nav.k-this.p[2])<.42?(this.nav.d[c]-1)/this.nav.k:null; }; let z; if((z=f(t[0],t[1]))!==null) this.p=[t[0],t[1],z]; else if((z=f(t[0],this.p[1]))!==null) this.p=[t[0],this.p[1],z]; else if((z=f(this.p[0],t[1]))!==null) this.p=[this.p[0],t[1],z]; }
  // returns where the head wants to turn: [az, el] or null
  step(dt,still){ let want=null; if(this.way){ const left=this.len-this.d, v=Math.min(this.top,Math.sqrt(2*2.6*Math.max(.02,left))); this.v+=(v-this.v)*Math.min(1,dt*(v>this.v?2.6:12)); if(still) this.d=this.len; else this.d=Math.min(this.len,this.d+this.v*dt); const q=this.on(this.d), c=this.nav.cell(q[0],q[1],q[2]); this.p=[q[0],q[1],c<0?q[2]:(this.nav.d[c]-1)/this.nav.k]; const ah=this.on(this.d+Math.min(2.4,1+this.v*.5)); if(this.face&&left<Math.max(1.6,this.top*.9)) want=this.look(this.face); else if(left>.8) want=[Math.atan2(ah[1]-q[1],ah[0]-q[0])*deg,0]; if(this.len-this.d<.02){ if(this.face) want=this.look(this.face); this.way=null; const f=this.done; this.done=null; f?.(); } } else this.v*=Math.max(0,1-dt*10); this.z+=(this.p[2]-this.z)*(1-Math.exp(-dt*9)); if(still) this.z=this.p[2]; this.bob+=this.v*dt*1.9; return want; }
  look(t){ const d=[t[0]-this.p[0],t[1]-this.p[1],t[2]-this.p[2]-EYE]; return [Math.atan2(d[1],d[0])*deg,Math.atan2(d[2],Math.hypot(d[0],d[1]))*deg]; }
  eye(still){ const a=still?0:Math.min(1,this.v/1.5)*.016; return [this.p[0],this.p[1],this.z+EYE+Math.sin(this.bob*Math.PI)*a]; }
}
export {near};
