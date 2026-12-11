import { HarmonicEngine, PRESETS, FUNDAMENTAL, coefficients, waveAt } from './audio-engine.js?v=658da438971b';

const engine = new HarmonicEngine();
const amplitudes = [...PRESETS.sine];
const play = document.querySelector('#play');
const status = document.querySelector('#audio-status');
const controls = document.querySelector('#harmonics');
const presetButtons = [...document.querySelectorAll('[data-preset]')];
const names = { sine: 'Синус', saw: 'Пила · 8 гармоник', square: 'Квадрат · нечётные' };
const inputs = [];

for (let i = 0; i < 8; i++) {
  const item = document.createElement('div');
  item.className = 'harmonic';
  item.innerHTML = `<div class="harmonic-top"><label for="harmonic-${i + 1}">H${i + 1}<span class="hz">${FUNDAMENTAL * (i + 1)} Гц</span></label><output id="amp-${i + 1}" for="harmonic-${i + 1}"></output></div><input id="harmonic-${i + 1}" aria-label="Амплитуда гармоники ${i + 1}, ${FUNDAMENTAL * (i + 1)} герц" type="range" min="0" max="100" step="1">`;
  controls.append(item);
  const input = item.querySelector('input');
  const output = item.querySelector('output');
  inputs.push({ input, output });
  input.addEventListener('input', () => {
    amplitudes[i] = Number(input.value) / 100;
    presetButtons.forEach(button => button.setAttribute('aria-pressed', 'false'));
    document.querySelector('#preset-name').textContent = 'Свой звук';
    update();
  });
}

function update() {
  inputs.forEach(({ input, output }, i) => {
    const percent = Math.round(amplitudes[i] * 100);
    input.value = String(percent);
    output.textContent = `${percent}%`;
    input.setAttribute('aria-valuetext', `${percent} процентов`);
  });
  engine.setAmplitudes(amplitudes);
  draw();
}

for (const button of presetButtons) {
  button.addEventListener('click', () => {
    amplitudes.splice(0, 8, ...PRESETS[button.dataset.preset]);
    presetButtons.forEach(candidate => candidate.setAttribute('aria-pressed', String(candidate === button)));
    document.querySelector('#preset-name').textContent = names[button.dataset.preset];
    update();
  });
}

function setStopped(message = 'Звук выключен') {
  engine.stop();
  play.textContent = 'Play · Слушать';
  play.setAttribute('aria-pressed', 'false');
  status.textContent = message;
}

play.addEventListener('click', async () => {
  if (engine.active) { setStopped(); return; }
  play.disabled = true;
  try {
    document.dispatchEvent(new Event('initpatch:play-synth'));
    const started = await engine.play();
    if (!started || document.hidden) { setStopped(); return; }
    play.textContent = 'Stop · Остановить';
    play.setAttribute('aria-pressed', 'true');
    status.textContent = 'Звук включён';
  } catch (error) {
    setStopped(error.message || 'Не удалось включить звук. Попробуйте ещё раз.');
  } finally { play.disabled = false; }
});

engine.onInterruption = () => setStopped('Звук приостановлен. Нажмите Play.');
document.addEventListener('initpatch:stop-synth', () => setStopped());
document.querySelector('#volume').addEventListener('input', event => {
  engine.setVolume(event.target.value);
  document.querySelector('#volume-value').textContent = `${engine.volume}%`;
});
document.addEventListener('visibilitychange', () => { if (document.hidden) setStopped(); });
window.addEventListener('pagehide', () => setStopped());
window.addEventListener('keydown', event => {
  if (event.key === 'Escape') setStopped();
});

function prepare(canvas) {
  const rect = canvas.getBoundingClientRect();
  const ratio = Math.min(window.devicePixelRatio || 1, 2);
  canvas.width = Math.round(rect.width * ratio);
  canvas.height = Math.round(rect.height * ratio);
  const ctx = canvas.getContext('2d');
  if (!ctx) return null;
  ctx.scale(ratio, ratio);
  ctx.strokeStyle = '#303438';
  ctx.lineWidth = 1;
  for (let n = 0; n <= 4; n++) {
    const y = 5 + n * (rect.height - 10) / 4;
    ctx.beginPath(); ctx.moveTo(0, y); ctx.lineTo(rect.width, y); ctx.stroke();
  }
  return { ctx, width: rect.width, height: rect.height };
}

function draw() {
  const spectrum = prepare(document.querySelector('#spectrum'));
  if (spectrum) {
    const { ctx, width, height } = spectrum;
    const slot = width / 8;
    amplitudes.forEach((amplitude, i) => {
      ctx.fillStyle = '#dedfda';
      const bar = amplitude * (height - 24);
      ctx.fillRect(slot * i + slot * 0.3, height - 19 - bar, slot * 0.4, Math.max(1, bar));
      ctx.fillStyle = '#a0a4aa'; ctx.font = '10px monospace'; ctx.textAlign = 'center';
      ctx.fillText(String(i + 1), slot * (i + 0.5), height - 3);
    });
  }
  const wave = prepare(document.querySelector('#waveform'));
  if (wave) {
    const { ctx, width, height } = wave;
    const values = coefficients(amplitudes);
    ctx.strokeStyle = '#dedfda'; ctx.lineWidth = 2; ctx.beginPath();
    for (let x = 0; x <= width; x++) {
      const y = height / 2 - waveAt(x / width * 2, values) * (height / 2 - 8);
      if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
    }
    ctx.stroke();
  }
}

document.querySelector('#synth').hidden = false;
update();
if ('ResizeObserver' in window) new ResizeObserver(draw).observe(document.querySelector('.plots'));
else window.addEventListener('resize', draw);
