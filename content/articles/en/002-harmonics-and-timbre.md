---
number: 2
slug: 002-harmonics-and-timbre
lang: en
title: Harmonics & Timbre
date: '2026-12-12'
category: Synthesis foundations
summary: >-
  From a fundamental frequency to a timbre: distinguish harmonics from octaves, build a sound from eight sine waves, and transfer the experiment to a conventional synthesizer.
draft: false
cover: null
telegram: Build a sound from eight sine waves, distinguish harmonics from octaves, and compare Sine, Saw, Square and Triangle. Then connect the experiment to Waveform, Mixer, Cutoff and Pulse Width on a real synthesizer. Includes two audio labs and a knowledge check.
sources:
  - title: Synth Basics — Harmonics & Timbre
    url: https://synthbasics.com/learn/harmonics-and-timbre
    note: Starting point; original opened on 12 December 2026. This is an independently developed article, not a translation of the lesson.
  - title: UNSW — What is a Sound Spectrum?
    url: https://www.phys.unsw.edu.au/jw/sound.spectrum.html
    note: Checked on 12 December 2026. Spectrum, harmonic series, and the limits of describing timbre through a single spectrum.
  - title: UNSW — Note names, MIDI numbers and frequencies
    url: https://www.phys.unsw.edu.au/jw/notes.html
    note: Checked on 12 December 2026. Frequency ratios, octaves and equal temperament.
  - title: Sequential — Prophet Rev2 User’s Guide
    url: https://www.sequential.com/wp-content/uploads/2020/04/Prophet-Rev2-Users-Guide-1.2.3-.pdf
    note: Checked on 12 December 2026. Oscillators and Filter, printed pages 20–24; names and functions of physical controls.
---

## 1. Introduction: one note, different sounds

Hold one key and change an oscillator from Sine to Saw. The sound changes substantially without changing the key. [Timbre](glossary:timbre) is the quality that lets us distinguish sounds of similar pitch and loudness.

This lesson isolates one contributor: the balance of frequency components. We will assemble a signal, inspect it and listen. Then we will connect that experience to a conventional synthesizer, which usually has no separate knob for every harmonic.

## 2. Why this matters

Descriptions such as “brighter” and “softer” become more useful when you can connect them to actions: adding upper components, for example, or attenuating them with a filter. This helps when a sound dominates an arrangement or disappears through a small speaker.

There is no universally correct timbre. The aim is to predict a change and make it deliberately. First, distinguish a note’s pitch, its loudness, and its internal composition. These properties interact, but they are not interchangeable.

## 3. What you need to know first

[Frequency](glossary:frequency) counts repetitions per second. One Hertz, abbreviated Hz, means one repetition per second. [Amplitude](glossary:amplitude) describes the size of an oscillation. Increasing it generally increases perceived loudness, but frequency, duration and playback equipment also affect that perception.

An [Oscillator](glossary:oscillator) produces a repeating electrical or digital signal. Our simplest building block is a Sine Wave: a smooth oscillation containing one frequency. Combining sine waves creates a more complex [Waveform](glossary:waveform), the signal’s shape through time.

A musical interval is a distance between pitches defined by a frequency **ratio**, not a difference. An [Octave](glossary:octave) has a 2:1 ratio. Both 110 → 220 Hz and 220 → 440 Hz are octaves, despite different differences in hertz. With A4 tuned to 440 Hz, 110, 220, 440 and 880 Hz are A notes in successive octaves.

A [Semitone](glossary:semitone) is one of twelve equal steps per octave in common equal temperament. Each step multiplies frequency by approximately 1.05946; twelve steps double it. This keyboard tuning system differs from the harmonic series. [UNSW’s tables and formulas](https://www.phys.unsw.edu.au/jw/notes.html) connect note names with frequency ratios.

## 4. Theory: the components of a tone

### Fundamentals, harmonics and overtones

The [Fundamental Frequency](glossary:fundamental-frequency), written f₀, is the base repetition frequency of a periodic signal. We will choose f₀ = 110 Hz as the reference for calculating other components.

A [Harmonic](glossary:harmonic) is a component at an integer multiple of that frequency: f₀, 2f₀, 3f₀ and so on. These frequencies form the [Harmonic Series](glossary:harmonic-series). **H stands for Harmonic; its number identifies its position.** Thus H1 = 110 Hz, H2 = 220 Hz and H3 = 330 Hz. The fundamental is already the first harmonic.

A Partial is a more general term for a frequency component. An [Overtone](glossary:overtones) is a component above the fundamental. In a complete harmonic series, the first overtone is H2 and the second is H3. Some components may be absent from an actual sound, so frequency and harmonic number provide clearer identification than overtone numbering alone.

An overtone need not be harmonic. A component at 287 Hz is not an integer multiple of 110 Hz: it is an Inharmonic Partial relative to that fundamental. Metallic and percussive sounds can contain such components. Noise cannot be reduced to a handful of discrete harmonics either.

### Why the next harmonic is not the next octave

Harmonic numbers increase by one; an octave requires **doubling frequency**. The octave chain within the series is therefore H1 → H2 → H4 → H8. H2 → H3 has a 3:2 ratio, a pure fifth: an interval close to seven semitones.

Relative to H1, H3 is an octave plus a fifth: 3:1 = 2:1 × 3:2. A 3:2 fifth differs slightly from seven equal-tempered semitones. At f₀ = 110 Hz, H3 is exactly 330 Hz, while the nearby E4 key is approximately 329.63 Hz with A4 = 440 Hz. The lab uses the exact harmonic multiplier, without rounding to keyboard notes.

| Component | Frequency at f₀ = 110 Hz | Ratio to H1 | Interval above H1 |
| --- | --- | --- | --- |
| H1 | 110 Hz | 1:1 | Starting pitch |
| H2 | 220 Hz | 2:1 | One octave |
| H3 | 330 Hz | 3:1 | Octave plus pure fifth |
| H4 | 440 Hz | 4:1 | Two octaves |
| H5 | 550 Hz | 5:1 | Between H4 and H8, not another octave |
| H6 | 660 Hz | 6:1 | One octave above H3 |
| H7 | 770 Hz | 7:1 | Between H4 and H8, not another octave |
| H8 | 880 Hz | 8:1 | Three octaves |

Doubling f₀ doubles every row, preserving the ratios while changing register. By contrast, adjacent harmonics have progressively smaller ratios: 2:1, then 3:2, then 4:3. Equal spacing in hertz is not equal musical spacing.

### Even, odd and four waveforms

Even Harmonics have numbers 2, 4, 6, 8. Odd Harmonics have numbers 1, 3, 5, 7: H1 belongs to the odd group. These labels classify numbers, not listening preferences.

Ideal periodic waveforms have specific harmonic patterns. Here n means harmonic number, so 1/n gives one-half for H2 and one-third for H3. The values are relative to H1 before overall level adjustment.

| Preset | Components | Relative amplitudes |
| --- | --- | --- |
| Sine | H1 only | 1 |
| Saw | All integer numbers | 1/n |
| Square | Odd numbers only | 1/n |
| Triangle | Odd numbers only | 1/n² |

Triangle’s upper components fall away faster than Square’s: H3 is 1/9 rather than 1/3. Positive amplitudes alone do not fully specify the waveform, however. In our sine-based Triangle series, the coefficient signs alternate: positive H1, negative H3, positive H5, negative H7.

A negative coefficient inverts that component, equivalent to shifting its Phase—its position within the cycle—by half a cycle. It does not mean negative loudness. A magnitude spectrum displays amplitude sizes, without these signs. Phase affects the sum’s shape: identical spectral bar heights do not guarantee identical waveforms.

Ideal Saw, Square and Triangle require infinite series. Eight components produce finite approximations, with rounded corners and possible ripples near abrupt transitions. Our Square is consequently not an exact geometric square.

## 5. Visualization: two views of one signal

![Harmonic series: H2, H4 and H8 mark octaves; bar heights follow the sawtooth 1/n series.](media/002-harmonic-series.svg)

A [Spectrum](glossary:spectrum) shows which frequencies are present and their amounts. A Waveform shows how the combined signal varies over time. Spectral bars represent simultaneous components, not notes played sequentially.

Our signal flow is **H1–H8 sine waves → individual levels → addition → overall level → output**. Removing H3 removes its contribution; the other oscillations do not acquire new harmonic numbers.

Read each display’s label. A mathematical preview is calculated from settings and works without playback. An analyzer measurement describes a passing digital signal with finite frequency resolution. Neither measures the room’s air pressure or sound level at your ear. These demonstrations do not require microphone access.

## 6. Audio demonstration

Turn down your device first. These preserved examples last three seconds at a fundamental of 110 Hz. They use the same eight-harmonic recipes, rather than recordings of an analog oscillator. Play them individually, then compare.

::: audio
src: media/001-sine.wav
title: Sine — one component
caption: H1 only, at 110 Hz.
:::

::: audio
src: media/001-saw.wav
title: Saw — the series through H8
caption: H1–H8 with relative amplitudes of 1/n.
:::

::: audio
src: media/001-square.wav
title: Square — the odd series
caption: H1, H3, H5 and H7 with amplitudes of 1/n.
:::

Which example makes the upper components more apparent? “Hollow,” “sharp” and “soft” are useful personal descriptions, not universal laws. Odd harmonics alone do not guarantee the sound of any particular acoustic instrument.

## 7. Interactive lab

[Additive Synthesis](glossary:additive-synthesis) builds a complex signal by adding simpler components. That is why this lab exposes H1–H8 individually. It is an educational model, not a universal synthesizer panel.

::: interactive harmonics
:::

Choose Sine, set the fundamental to 110 Hz and press Play. Raise H3 to approximately 50% (amplitude 0.5), then return it to zero. Listen to H3 alone before returning to the sum. This connects its individual pitch to its contribution to the whole. Remember that Solo also changes the listening level.

Compare Saw, Square and Triangle. Even and Odd isolate groups: Even excludes H1, leaving H2 as the lowest component. That experiment can change perceived pitch as well as timbre.

The fundamental range is 55–220 Hz; the highest component is always H8. The sum is scaled using the absolute coefficient total to avoid digital overload as components are added. This does not equalize perceived loudness, nor does a digital output limit determine your amplifier or headphone volume.

## 8. Applying this to a real synthesizer

[Subtractive Synthesis](glossary:subtractive-synthesis) usually starts with a rich spectrum and reshapes it with a filter. A typical path is **Oscillator → Mixer → Filter → Amplifier**. The final block controls output level; an Envelope describes how a parameter develops over time.

Waveform selects an initial harmonic pattern. Mixer combines whole oscillators, not individual harmonics within one oscillator. A Low-pass Filter attenuates high frequencies more strongly than low frequencies. [Filter Cutoff](glossary:filter-cutoff) moves its transition region. It is gradual attenuation, not a knife removing everything above one number.

[Resonance](glossary:resonance) emphasizes frequencies around cutoff. It can increase level; some filters can produce their own oscillation at high resonance. That behavior depends on the circuit. Begin with modest resonance while learning to hear the cutoff change.

::: interactive lowpass
:::

This experiment sends the eight-harmonic Saw approximation through an actual browser Low-pass Filter with fixed resonance. Press Play and slowly lower Cutoff: upper components should fade progressively. This is not an emulation of a Minimoog or another analog filter. The source contains nothing above H8 for the filter to reveal. Its display models the filter response rather than measuring acoustic output.

[Pulse Width](glossary:pulse-width) specifies the fraction of a Pulse Wave’s period spent at its upper level. At 50%, the wave is symmetrical: Square. Changing that proportion changes harmonic amplitudes and generally introduces even components. Pulse Width Modulation, abbreviated PWM, varies the width over time, moving the spectrum without necessarily changing the fundamental.

A concrete example: on Prophet Rev2, Shape selects Pulse; Shape Mod adjusts its width, with 50 producing Square. OSC MIX balances the oscillators. Cutoff and Resonance sit in the Filter section. These functions are documented in [Sequential’s official guide](https://www.sequential.com/wp-content/uploads/2020/04/Prophet-Rev2-Users-Guide-1.2.3-.pdf). Other instruments use different labels and ranges.

An actual analog oscillator need not match a mathematical drawing precisely. Asymmetry, finite transition speed, tuning drift and nonlinear behavior in later stages can alter the result. A spectrum differing from an ideal table does not by itself identify a fault.

## 9. Practical assignment

1. Make version A: H1 = 100%, H3 = 30%, everything else = 0. Record the settings and describe the sound in one sentence.
2. Make version B by adding H2 = 30%. Compare at similar perceived loudness. Identify the changed frequency as well as your impression.
3. Transfer the idea to your synthesizer: one Oscillator, Saw, modest Resonance. Hold a note and lower Cutoff slowly. An exact copy of A is unnecessary: an ordinary filter cannot adjust each harmonic independently.
4. Optional: remove H1 from Saw. You may still perceive the original pitch—the Missing Fundamental effect. It is not guaranteed; the remaining spectrum, level and playback affect perception.

Separate changes in composition from changes in note. Record the starting setting, your action and the observation; label subjective impressions as impressions.

## 10. Check your understanding

::: interactive harmonics-check
:::

At f₀ = 150 Hz, calculate H3 and H4. Which is two octaves above H1? Why does moving Cutoff from 1000 to 500 Hz not mean the oscillator now plays a 500 Hz note?

Check your reasoning: H3 = 450 Hz and H4 = 600 Hz; H4 is two octaves above H1. Cutoff filters an existing signal rather than setting the oscillator’s fundamental. Substantial changes to the audible components can make pitch perception less clear, but that is a separate issue.

## 11. Key takeaways

- Harmonics occupy integer multiples of f₀; octaves follow successive doublings. H3 is not the third octave.
- Waveform and Spectrum describe the same signal differently. A magnitude spectrum does not show phase.
- Eight harmonics form a limited model. Square and Triangle both use odd components, with different levels and phases.
- Additive Synthesis assembles components; Subtractive Synthesis reshapes a source spectrum.
- Timbre develops over time. Attack, decay, noise and spectral movement cannot fit into one static graph.

## 12. Sources and limits

Synth Basics provided a starting point. The explanations, numerical tasks and experiment sequence were developed independently for INIT PATCH. The sources below support physical definitions and the connection to actual instrument controls.

[UNSW cautions against identifying instrumental timbre from a spectrum alone](https://www.phys.unsw.edu.au/jw/sound.spectrum.html). We studied a sustained tone; onset, noise and parameter movement need further experiments. This restriction makes the lab useful for one question, without making eight knobs a complete model of musical sound.
