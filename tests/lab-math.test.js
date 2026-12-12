import test from 'node:test';import assert from 'node:assert/strict';
import {PRESETS,normalize,waveAt,lowpassResponse,midiFrequency,frequencyMidi,MAX_LEVEL} from '../static/assets/audio-math.js';
test('triangle has alternating odd 1/n² coefficients',()=>{assert.deepEqual(PRESETS.triangle,[1,0,-1/9,0,1/25,0,-1/49,0])});
test('square has only odd partials, saw has all eight',()=>{assert.equal(PRESETS.square.filter(v=>v!==0).length,4);assert.equal(PRESETS.saw.filter(v=>v!==0).length,8)});
test('signed normalization bounds every waveform peak',()=>{for(const values of Object.values(PRESETS)){const a=normalize(values);assert.ok(a.reduce((s,x)=>s+Math.abs(x),0)<=1+1e-12);for(let i=0;i<10000;i++)assert.ok(Math.abs(waveAt(i/10000,a)*MAX_LEVEL)<=MAX_LEVEL+1e-12)}});
test('normalization rejects nonfinite inputs and clamps',()=>{const a=normalize([NaN,Infinity,-Infinity,2,-2]);assert.ok(a.every(Number.isFinite));assert.ok(a.reduce((s,x)=>s+Math.abs(x),0)<=1+1e-12)});
test('octaves and twelve semitones are frequency ratios',()=>{assert.equal(midiFrequency(69),440);assert.equal(midiFrequency(57),220);assert.equal(midiFrequency(81),880);assert.ok(Math.abs((midiFrequency(70)/440)**12-2)<1e-12);assert.ok(Math.abs(frequencyMidi(110)-45)<1e-12)});
test('fixed Q lowpass has no resonant gain and attenuates upper partials',()=>{for(const cutoff of [40,110,440,1200,8000]){let last=1;for(let f=20;f<20000;f+=20){const r=lowpassResponse(f,cutoff);assert.ok(r.magnitude<=1+1e-10);assert.ok(r.magnitude<=last+1e-10);last=r.magnitude}}});
test('at cutoff Q=.5 gives half amplitude, not a brick wall',()=>assert.ok(Math.abs(lowpassResponse(440,440).magnitude-.5)<1e-10));
