import test from 'node:test';
import assert from 'node:assert/strict';
import { PRESETS, coefficients, waveAt, MAX_GAIN, HarmonicEngine } from '../docs/assets/audio-engine.js';

test('presets: sine, eight-term saw, odd-only square', () => {
  assert.deepEqual(PRESETS.sine, [1,0,0,0,0,0,0,0]);
  PRESETS.saw.forEach((v, i) => assert.equal(v, 1/(i+1)));
  PRESETS.square.forEach((v, i) => assert.equal(v, i%2 === 0 ? 1/(i+1) : 0));
});

test('all 256 full/zero combinations respect the digital output ceiling', () => {
  for (let mask=0; mask<256; mask++) {
    const values=coefficients(Array.from({length:8}, (_,i) => (mask >> i)&1));
    assert.ok(values.reduce((a,b)=>a+b,0)<=1+1e-12);
    for(let i=0;i<512;i++) assert.ok(Math.abs(waveAt(i/512,values)*MAX_GAIN)<=0.120000001);
  }
  assert.deepEqual(coefficients([NaN,-1,Infinity]), [0,0,1,0,0,0,0,0]);
});

test('zero amplitudes produce silence; fundamental has expected quarter-cycle peak', () => {
  assert.equal(waveAt(.25,coefficients(PRESETS.sine)),1);
  assert.equal(waveAt(.33,coefficients(Array(8).fill(0))),0);
});

class Param {
  constructor(){this.value=0;this.events=[];}
  setValueAtTime(value,time){this.value=value;this.events.push(['set',value,time]);}
  setTargetAtTime(value,time,tau){this.events.push(['target',value,time,tau]);}
  cancelScheduledValues(time){this.events.push(['cancel',time]);}
}
class Context {
  constructor(){this.state='running';this.currentTime=1;this.destination={};}
  async resume(){}
  createGain(){return {gain:new Param(),connect(){},disconnect(){}};}
  createOscillator(){return {frequency:{value:0},connect(){},disconnect(){},start(t){this.startTime=t;},stop(t){this.stopTime=t;}};}
}

test('audio graph uses exact harmonic frequencies, shared phase start and muted onset', async () => {
  const engine=new HarmonicEngine(Context);
  await engine.play();
  assert.deepEqual(engine.voices.map(v=>v.oscillator.frequency.value),[110,220,330,440,550,660,770,880]);
  assert.ok(engine.voices.every(v=>v.oscillator.startTime===1.025));
  assert.deepEqual(engine.master.gain.events[0],['set',0,1]);
  engine.setVolume(1000);
  assert.equal(engine.volume,100);
  assert.equal(engine.master.gain.events.at(-1)[1],.12);
  engine.setAmplitudes(PRESETS.saw);
  const gains=engine.voices.map(v=>v.gain.gain.events.at(-1)[1]);
  assert.ok(gains.reduce((a,b)=>a+b,0)<=1+1e-12);
  engine.stop();
  assert.equal(engine.active,false);
  assert.equal(engine.voices.length,0);
});

test('rapid Stop/Play never overlaps the previous audible voice set', async () => {
  const engine=new HarmonicEngine(Context);
  await engine.play();
  const old=engine.voices;
  engine.stop();
  await engine.play();
  assert.ok(engine.voices[0].oscillator.startTime>old[0].oscillator.stopTime);
});

test('leaving during a pending resume cancels playback', async () => {
  let release;
  class Delayed extends Context {resume(){return new Promise(resolve=>{release=resolve;});}}
  const engine=new HarmonicEngine(Delayed);
  const pending=engine.play();
  engine.stop();release();
  assert.equal(await pending,false);
  assert.equal(engine.voices.length,0);
});

test('missing Web Audio returns an actionable error', async () => {
  await assert.rejects(new HarmonicEngine(null).play(),/Web Audio/);
});
