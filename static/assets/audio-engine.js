export const FUNDAMENTAL = 110;
export const MAX_GAIN = 0.12;
export const PRESETS = Object.freeze({
  sine: [1, 0, 0, 0, 0, 0, 0, 0],
  saw: Array.from({ length: 8 }, (_, i) => 1 / (i + 1)),
  square: Array.from({ length: 8 }, (_, i) => i % 2 === 0 ? 1 / (i + 1) : 0)
});

export function coefficients(amplitudes) {
  const clean = Array.from({ length: 8 }, (_, i) => Math.max(0, Math.min(1, Number(amplitudes[i]) || 0)));
  const divisor = Math.max(1, clean.reduce((sum, a) => sum + a, 0));
  return clean.map(a => a / divisor);
}

export function waveAt(phase, values) {
  return values.reduce((sum, a, i) => sum + a * Math.sin(2 * Math.PI * phase * (i + 1)), 0);
}

// Every harmonic stays nonnegative; all gains share the same smoothing constant.
// Their sum is <= 1 even during transitions. Master gain never exceeds 0.12.
// The amplitude ceiling therefore holds independently of waveform or phase.
export class HarmonicEngine {
  constructor(Context = globalThis.AudioContext || globalThis.webkitAudioContext) {
    this.Context = Context;
    this.context = null;
    this.voices = [];
    this.master = null;
    this.amplitudes = [...PRESETS.sine];
    this.volume = 35;
    this.active = false;
    this.generation = 0;
    this.nextStartTime = 0;
    this.onInterruption = null;
  }

  async play() {
    if (!this.Context) throw new Error('В этом браузере нет Web Audio. Попробуйте современный Safari, Firefox или Chrome.');
    const generation = ++this.generation;
    if (!this.context || this.context.state === 'closed') {
      this.context = new this.Context();
      this.context.onstatechange = () => {
        if (this.active && this.context.state !== 'running') {
          this.stop();
          this.onInterruption?.();
        }
      };
    }
    // Called directly from a click, as required by mobile autoplay policies.
    await this.context.resume();
    if (generation !== this.generation) return false;
    if (this.context.state !== 'running') throw new Error('Браузер приостановил звук. Нажмите Play ещё раз.');
    if (this.active) return true;
    const ctx = this.context;
    const start = Math.max(ctx.currentTime + 0.025, this.nextStartTime);
    this.master = ctx.createGain();
    this.master.gain.setValueAtTime(0, ctx.currentTime);
    this.master.gain.setTargetAtTime(this.volume / 100 * MAX_GAIN, start, 0.025);
    this.master.connect(ctx.destination);
    const values = coefficients(this.amplitudes);
    this.voices = values.map((value, i) => {
      const oscillator = ctx.createOscillator();
      const gain = ctx.createGain();
      oscillator.type = 'sine';
      oscillator.frequency.value = FUNDAMENTAL * (i + 1);
      gain.gain.setValueAtTime(value, ctx.currentTime);
      oscillator.connect(gain);
      gain.connect(this.master);
      oscillator.start(start);
      return { oscillator, gain };
    });
    this.active = true;
    return true;
  }

  setAmplitudes(amplitudes) {
    this.amplitudes = [...amplitudes];
    const values = coefficients(amplitudes);
    const now = this.context?.currentTime;
    // setTargetAtTime continues from the parameter's current computed value.
    this.voices.forEach((voice, i) => voice.gain.gain.setTargetAtTime(values[i], now, 0.02));
  }

  setVolume(volume) {
    this.volume = Math.max(0, Math.min(100, Number(volume) || 0));
    if (this.master && this.active) this.master.gain.setTargetAtTime(this.volume / 100 * MAX_GAIN, this.context.currentTime, 0.02);
  }

  stop() {
    ++this.generation; // Cancels a pending resume, including when a tab is hidden.
    this.active = false;
    if (!this.master) return;
    const ctx = this.context;
    const master = this.master;
    const voices = this.voices;
    this.master = null;
    this.voices = [];
    if (ctx.state === 'running') {
      this.nextStartTime = ctx.currentTime + 0.16;
      master.gain.cancelScheduledValues(ctx.currentTime);
      master.gain.setTargetAtTime(0, ctx.currentTime, 0.012);
      for (const { oscillator } of voices) oscillator.stop(ctx.currentTime + 0.15);
      voices[0].oscillator.onended = () => {
        master.disconnect();
        for (const { oscillator, gain } of voices) { oscillator.disconnect(); gain.disconnect(); }
      };
    } else {
      master.disconnect();
      for (const { oscillator, gain } of voices) { oscillator.stop(); oscillator.disconnect(); gain.disconnect(); }
    }
  }
}
