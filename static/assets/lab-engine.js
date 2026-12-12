import {clamp,normalize,MAX_LEVEL} from './audio-math.js';
export class LabEngine {
 constructor({filter=false,Context=globalThis.AudioContext||globalThis.webkitAudioContext}={}){this.Context=Context;this.filtered=filter;this.frequency=110;this.level=30;this.values=[1,0,0,0,0,0,0,0];this.cutoff=1200;this.bypass=false;this.active=false;this.generation=0;this.nextStart=0;this.nodes=null;this.onStop=()=>{}}
 async play(){
  const generation=++this.generation;
  if(!this.Context)throw new Error('Web Audio unavailable');
  if(!this.context||this.context.state==='closed'){
   this.context=new this.Context();this.context.onstatechange=()=>{if(this.active&&this.context.state!=='running')this.stop()};
  }
  await this.context.resume();if(generation!==this.generation)return false;
  if(this.context.state!=='running')throw new Error('Audio context suspended');if(this.active)return true;
  const ctx=this.context,start=Math.max(ctx.currentTime+.02,this.nextStart),input=ctx.createGain(),filter=ctx.createBiquadFilter(),dry=ctx.createGain(),wet=ctx.createGain(),master=ctx.createGain(),analyser=ctx.createAnalyser();
  filter.type='lowpass';filter.frequency.value=this.cutoff;filter.Q.value=20*Math.log10(.5);
  dry.gain.value=this.filtered&&!this.bypass?0:1;wet.gain.value=this.filtered&&!this.bypass?1:0;
  input.connect(dry);input.connect(filter);filter.connect(wet);dry.connect(master);wet.connect(master);master.connect(analyser);analyser.connect(ctx.destination);
  analyser.fftSize=8192;analyser.smoothingTimeConstant=.35;analyser.minDecibels=-100;analyser.maxDecibels=0;
  master.gain.value=0;master.gain.setTargetAtTime(this.level/100*MAX_LEVEL,start,.025);
  const voices=normalize(this.values).map((value,i)=>{const osc=ctx.createOscillator(),gain=ctx.createGain();osc.type='sine';osc.frequency.value=this.frequency*(i+1);gain.gain.value=value;osc.connect(gain);gain.connect(input);osc.start(start);return {osc,gain}});
  this.nodes={input,filter,dry,wet,master,analyser,voices};this.active=true;return true;
 }
 update({frequency=this.frequency,level=this.level,values=this.values,cutoff=this.cutoff,bypass=this.bypass}={}){
  this.frequency=clamp(frequency,20,2000);this.level=clamp(level,0,100);this.values=values.map(v=>clamp(v,-1,1));this.cutoff=clamp(cutoff,40,8000);this.bypass=!!bypass;
  if(!this.nodes)return;const now=this.context.currentTime,n=this.nodes,a=normalize(this.values);
  n.voices.forEach((v,i)=>{v.osc.frequency.setTargetAtTime(this.frequency*(i+1),now,.02);v.gain.gain.setTargetAtTime(a[i],now,.02)});
  n.master.gain.setTargetAtTime(this.level/100*MAX_LEVEL,now,.02);n.filter.frequency.setTargetAtTime(this.cutoff,now,.025);
  const wet=this.filtered&&!this.bypass?1:0;n.wet.gain.setTargetAtTime(wet,now,.025);n.dry.gain.setTargetAtTime(1-wet,now,.025);
 }
 stop(){
  ++this.generation;this.active=false;const n=this.nodes;this.nodes=null;this.onStop();if(!n)return;
  const ctx=this.context,disconnect=()=>{for(const v of n.voices){v.osc.disconnect();v.gain.disconnect()}for(const key of ['input','filter','dry','wet','master','analyser'])n[key].disconnect()};
  if(ctx.state==='running'){this.nextStart=ctx.currentTime+.16;n.master.gain.cancelScheduledValues(ctx.currentTime);n.master.gain.setTargetAtTime(0,ctx.currentTime,.012);n.voices.forEach(v=>v.osc.stop(ctx.currentTime+.15));n.voices[0].osc.onended=disconnect}else{n.voices.forEach(v=>v.osc.stop());disconnect()}
 }
}
