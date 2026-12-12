# INIT PATCH design system

## Reading interface

A calm editorial application inspired by restrained translucent navigation, not a commercial landing page. Use the existing INIT PATCH image, system typography and generous space. The catalog is the homepage; no large hero, promotional slogans or decorative dashboards.

Light: warm off-white background #f4f4f0, reading surface #fbfbf8, graphite text #20282a. Dark: #15191b / #1a1f21 with #e7eae5 text. Muted text and boundaries come from CSS variables. Glass is restricted to navigation/preferences: translucent fill, blur, fine highlight and soft shadow. Body copy sits on a quiet opaque surface. No Apple trademarks or copied hardware brand marks.

Reading width: 760 px outer container, 18 px text on desktop / 16 px narrow screens, line height 1.85. Clear h1/h2 hierarchy; restrained monospace metadata. Header remains compact and changes to two rows on small screens. All media fit; wide tables and piano keys scroll inside their own containers. Reduced motion/transparency preferences have fallbacks.

## Instrument material

Silver panel, graphite harmonic bank, white/silver rotary controls, thin orange dividers, red active LED and dark displays. This is an original educational panel inspired by UDO Super 6's white/grey material palette, not a replica or claimed hardware emulation. The instrument keeps its silver material in both page themes.

## Reusable library: static/assets/components.js

- `Knob` / `<ip-knob>`: label, min/max/step/value/unit/log attributes. Vertical mouse and touch drag, Shift precision, double-click/double-tap reset, keyboard arrows/Home/End/PageUp/PageDown, exact numeric input. Emits `knob-change` with numeric detail; `setValue(value)` syncs UI without triggering feedback loops. ARIA slider and visible units.
- `fader(label,value,action)`: vertical native slider with output; reserved for meaningful mixer/envelope use. Tested in the component harness; not inserted decoratively in current articles.
- `toggle`: accessible hardware switch; `rotarySwitch`: discrete knob with readable selected label.
- `hardwareButton`, `led`, `numericDisplay`: real action/state displays. LED follows successful audio start and interruption, not just a click.
- `Monitor`: Oscilloscope and Spectrum Analyzer views. PREVIEW derives from the same signed coefficients and filter model; LIVE reads the actual post-level AnalyserNode. Fixed ±0.10 waveform scale; tone time window20ms, harmonic window2 fundamental cycles; spectrum −80…0dBFS. FFT8192, Blackman window per WebAudio, finite-bin leakage means live peaks differ from ideal spectral lines. At48kHz bin spacing≈5.86Hz.
- `pianoKeyboard`: C2–C6, black/white semitone keys, note/frequency labels, state follows selected tone. Selection changes frequency; transport controls sustained playback. Not a polyphonic or velocity-sensitive performance keyboard.
- `synthPanel`, `signalFlow`: shared instrument frame and ordered signal path.
- `audioPlayer`: native accessible audio controls. Markdown audio/video directives use the same media styling and single-source playback coordination.
- `abComparison`: stores and recalls two frequencies at unchanged output level; low-pass uses Filter on/off for A/B.
- `exercise`: question groups, actual radio controls and explanatory feedback.
- Glossary Tooltip: `site.js` enhances real glossary links on hover/focus; Escape hides. Touch uses the real glossary link. Definitions never depend on tooltip visibility.

Use these components for future labs. Do not introduce a new UI style per lesson. Visible knobs must actually control audio or a relevant model; no decorative dead controls. Horizontal range inputs must not be the primary synth interface.

## Sound

Eight phase-aligned sinusoids, signed gains normalized by max(1,sum(abs(gains))), conservative master ceiling0.08 and default30%. Level changes and frequency/gain changes are smoothed. Restart waits for the previous release. Triangle phase is part of the preset. The low-pass uses Web Audio's second-order BiquadFilter at Q parameter−6.0206dB, equivalent to Q0.5; its response has no resonant gain. Filter bypass crossfades smoothly. Stop all competing labs/media and stop when hidden or on Escape. Browser output is not calibrated sound pressure.
