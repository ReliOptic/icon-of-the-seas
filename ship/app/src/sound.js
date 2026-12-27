// recorded places, on from the first touch, one touch off
export class Sound{
  constructor(btn){ this.btn=btn; this.on=true; this.want='sea'; this.nodes={}; const go=()=>{ if(!this.ac) this.start(); else if(this.ac.state!=='running'&&this.on&&!this.held) this.ac.resume(); }; for(const e of ['pointerup','touchend','click','keydown']) addEventListener(e,go,{passive:true});
    btn.addEventListener('click',()=>{ this.on=!this.on; btn.setAttribute('aria-pressed',this.on); if(this.ac) this.master.gain.setTargetAtTime(this.on?1:0,this.ac.currentTime,.05); }); }
  start(){ const A=window.AudioContext||window.webkitAudioContext; if(!A) return; this.ac=new A(); this.ac.resume?.(); this.master=this.ac.createGain(); this.master.gain.value=0; this.master.gain.setTargetAtTime(this.on?1:0,this.ac.currentTime,.5); this.master.connect(this.ac.destination); this.btn.hidden=false; this.place(this.want,this.muffle); }
  async node(k){ if(this.nodes[k]) return this.nodes[k]; const n=this.nodes[k]={g:this.ac.createGain(),f:this.ac.createBiquadFilter()}; n.g.gain.value=0; n.f.type='lowpass'; n.f.frequency.value=16000; n.f.connect(n.g).connect(this.master);
    try{ const b=await (await fetch(`snd/${k}.mp3`)).arrayBuffer(); const d=await new Promise((ok,no)=>{const p=this.ac.decodeAudioData(b,ok,no); p?.then?.(ok,no)}); const s=this.ac.createBufferSource(); s.buffer=d; s.loop=true; s.loopStart=.5; s.loopEnd=24.5; s.connect(n.f); s.start(0,.5+Math.random()*20); }catch(e){ delete this.nodes[k]; } return n; }
  place(k,muffle=0){ this.want=k; this.muffle=muffle; if(!this.ac) return; const t=this.ac.currentTime; this.node(k); for(const q in this.nodes){ const n=this.nodes[q]; n.g.gain.cancelScheduledValues(t); n.g.gain.setTargetAtTime(q===k?(muffle?.55:1):0,t,.35); if(q===k) n.f.frequency.setTargetAtTime(muffle?420:16000,t,.3); } }
  hold(h){ this.held=h; if(this.ac) h?this.ac.suspend():this.on&&this.ac.resume(); }
}
