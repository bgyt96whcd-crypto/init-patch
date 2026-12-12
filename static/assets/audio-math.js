export const MAX_LEVEL=.08;
export const PRESETS=Object.freeze({sine:[1,0,0,0,0,0,0,0],saw:Array.from({length:8},(_,i)=>1/(i+1)),square:Array.from({length:8},(_,i)=>i%2===0?1/(i+1):0),triangle:Array.from({length:8},(_,i)=>i%2===0?(-1)**(i/2)/(i+1)**2:0)});
export const clamp=(n,min,max)=>Math.max(min,Math.min(max,Number(n)||0));
export const normalize=values=>{const a=Array.from({length:8},(_,i)=>clamp(values[i],-1,1));const d=Math.max(1,a.reduce((s,v)=>s+Math.abs(v),0));return a.map(v=>v/d)};
export const midiFrequency=m=>440*2**((m-69)/12);
export const frequencyMidi=f=>69+12*Math.log2(f/440);
export const noteName=m=>['C','C♯','D','D♯','E','F','F♯','G','G♯','A','A♯','B'][((Math.round(m)%12)+12)%12]+(Math.floor(Math.round(m)/12)-1);
export const waveAt=(phase,coefficients)=>coefficients.reduce((v,a,i)=>v+a*Math.sin(2*Math.PI*phase*(i+1)),0);
// RBJ low-pass, Q=0.5. Web Audio low/highpass Q uses dB: 20*log10(0.5).
export function lowpassResponse(f,cutoff,sampleRate=48000){
 const w=2*Math.PI*cutoff/sampleRate,c=Math.cos(w),alpha=Math.sin(w),a0=1+alpha;
 const b=[(1-c)/2/a0,(1-c)/a0,(1-c)/2/a0],a=[1,-2*c/a0,(1-alpha)/a0],v=2*Math.PI*f/sampleRate;
 const nr=b[0]+b[1]*Math.cos(v)+b[2]*Math.cos(2*v),ni=-b[1]*Math.sin(v)-b[2]*Math.sin(2*v),dr=1+a[1]*Math.cos(v)+a[2]*Math.cos(2*v),di=-a[1]*Math.sin(v)-a[2]*Math.sin(2*v);
 return {magnitude:Math.hypot(nr,ni)/Math.hypot(dr,di),phase:Math.atan2(ni,nr)-Math.atan2(di,dr)};
}
