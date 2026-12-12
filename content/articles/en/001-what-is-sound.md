---
number: 1
slug: 001-what-is-sound
lang: en
title: What Is Sound?
date: '2026-12-12'
category: Foundations
summary: From a vibrating loudspeaker to a musical note. Understand frequency, amplitude and octaves, then connect what you hear to a waveform, a spectrum and a keyboard.
draft: false
cover: null
telegram: What actually changes when a sound becomes higher or louder? A beginner-friendly note on frequency, amplitude and octaves, with a tone generator, a keyboard and listening experiments.
sources:
  - title: Synth Basics — What Is Sound?
    url: https://synthbasics.com/learn/what-is-sound
    note: Starting point for the topic; independently developed explanation. Checked 12 December 2026.
  - title: UNSW — Sound, pressure and density
    url: https://www.animations.physics.unsw.edu.au/jw/sound-pressure-density.htm
    note: Longitudinal sound waves and pressure diagrams. Checked 12 December 2026.
  - title: UNSW — Note names, MIDI numbers and frequencies
    url: https://newt.phys.unsw.edu.au/jw/notes.html
    note: Octave ratios, equal temperament and the A4 reference. Checked 12 December 2026.
  - title: UNSW — What is a decibel?
    url: https://www.animations.physics.unsw.edu.au/jw/dB.htm
    note: Physical signal level versus perceived loudness. Checked 12 December 2026.
  - title: Ableton Live 12 Manual — Analog
    url: https://www.ableton.com/en/live-manual/12/live-instrument-reference/#analog
    note: Oscillator tuning, level and keyboard tracking controls. Checked 12 December 2026.
  - title: UDO Super 6 — Owner’s Manual
    url: https://cdn.prod.website-files.com/641dd1a703957e750da6b5e3/66e4297ca75f0eb7e730884b_UDO_Super6_Manual.pdf
    note: Range and Master Volume controls, pages 29 and 76. Official manual downloaded and checked 12 December 2026.
---

## 1. Introduction

A synthesizer gives us controls over a signal, but a panel of knobs does not explain what those controls mean. Before learning how to build a bass or a bell, it helps to separate three questions: what is moving, how often does it repeat, and how large is the movement?

This note starts with a single steady tone. We will connect its physical description to the sound we hear, then connect that sound to musical notes. The aim is to make the first useful distinction in synthesis: **changing pitch and changing level are different operations**.

## 2. Why this matters

Imagine that a sound sits too low in a melody. Turning up its volume will not move it to the right note. Conversely, moving it an octave upward does not mean you have doubled its loudness. Both changes may affect your impression of the sound, but they alter different parameters.

Keeping those parameters separate makes experimentation easier. You can compare two settings while holding everything else steady, predict what a graph should show, and diagnose whether a problem belongs to tuning, signal level or playback equipment. These habits remain useful when a patch becomes much more complex.

## 3. The starting vocabulary

[Sound](glossary:sound) is a mechanical disturbance travelling through a material; hearing is our perception of that disturbance. Here the material is air. A loudspeaker moves back and forth, producing small pressure changes that travel to the listener. Air particles move locally around their resting positions; they do not fly from the speaker to your ear.

[Vibration](glossary:vibration) means repeated motion around a resting position. A Sound Wave carries that disturbance through space. In air it is longitudinal: local particle motion is along the direction in which the wave travels. A pressure-versus-time drawing can look like a curved ribbon, but the air is not travelling along that drawn curve.

A cycle is one complete repetition, returning to the same point in the motion and moving in the same direction. Two neighbouring peaks of a steady repeating waveform mark one cycle. The time it takes is the [Period](glossary:period). This definition matters: the trip from a positive peak to a negative peak is only half a cycle.

## 4. Frequency, amplitude and musical notes

[Frequency](glossary:frequency) counts cycles per second. Its unit is the [Hertz](glossary:hertz), written Hz. A steady 220 Hz tone completes 220 cycles each second. Frequency describes repetition rate, not how quickly sound travels across the room.

Period and frequency describe the same timing from opposite directions: `T = 1 / f`. Here `T` is period in seconds and `f` is frequency in hertz. At 100 Hz, one cycle takes 0.01 seconds, or 10 milliseconds. At 200 Hz, it takes 5 milliseconds. Doubling frequency halves period.

[Amplitude](glossary:amplitude) describes the size of a variation. For a simple pressure wave, peak amplitude is the largest departure from the resting pressure. For a digital signal, it is the size of the stored or calculated numerical values. A negative value represents the opposite direction of the variation; it does not mean a negative amount of sound.

[Pitch](glossary:pitch) is the perceived highness or lowness of a sound. For the steady sine tones used here, increasing frequency raises pitch. Many everyday sounds contain several frequencies or irregular fluctuations, so not every sound has one clear pitch. We begin with a case where the connection is easy to hear.

[Loudness](glossary:loudness) is the perceived strength of a sound. More amplitude usually makes an otherwise unchanged sound louder. It does not follow that twice the amplitude sounds twice as loud. Frequency, duration, spectral content, the listener and the playback system all influence the result. A Level control sets a signal parameter, not a direct measurement of your experience.

A [Musical Note](glossary:musical-note) is a musical label used to organise pitch. In the convention used here, A4 corresponds to 440 Hz. This is a chosen tuning reference, not a physical law. Other reference tunings exist. The letter tells us a note name; the number distinguishes its register.

An [Octave](glossary:octave) is the interval between frequencies in a 2:1 ratio. An interval is the distance between two musical pitches. Moving up an octave multiplies frequency by two; moving down divides it by two. The same note name returns in a different register:

| Note in this article | Frequency | Period, approximately |
| --- | ---: | ---: |
| A2 | 110 Hz | 9.09 ms |
| A3 | 220 Hz | 4.55 ms |
| A4 | 440 Hz | 2.27 ms |
| A5 | 880 Hz | 1.14 ms |

The successive differences are 110, 220 and 440 Hz. They are unequal, yet each step is an octave because the **ratio** remains two. Adding 110 Hz to 440 Hz gives 550 Hz, not the next A. In an octave pair, the higher tone completes exactly two cycles while the lower completes one. That recurring relationship helps explain the close relationship we hear between the pitches. Calling them the same note name is a musical convention; they are still different frequencies.

In twelve-tone equal temperament, the octave contains twelve equal [Semitone](glossary:semitone) steps. “Equal” means equal frequency ratios, not equal amounts of hertz. If each step multiplies frequency by `r`, twelve steps must produce `r^12 = 2`. Therefore `r = 2^(1/12)`, approximately 1.05946. One step above 440 Hz is about 466.16 Hz; two steps above is about 493.88 Hz.

Why twelve? This widely used tuning system divides the octave into twelve chromatic note positions and spaces them evenly, allowing the same interval relationships to work from different starting notes. Physics does not demand twelve divisions; other musical traditions and tuning systems use different arrangements.

On a standard keyboard, moving to the immediately adjacent key, black or white, moves one semitone in this system. B–C and E–F are adjacent white keys with no black key between them. Twelve adjacent-key steps bring you to the next occurrence of the starting note name. Instrument makers sometimes number octaves differently, so compare frequencies as well as labels when moving between devices.

## 5. Reading the visualisations

![110, 220 and 440 Hz in the same 20-millisecond window.](media/001-frequency.svg)

A [Waveform](glossary:waveform) shows how a signal changes over time. On the Oscilloscope, read horizontally for time and vertically for relative amplitude. With a fixed time window, higher frequency fits more cycles into the display. A higher level makes the trace taller while leaving the spacing of cycles unchanged.

A [Spectrum](glossary:spectrum) shows the frequency content instead. Read horizontally for frequency and vertically for the indicated strength of each component. An ideal steady sine wave contains one frequency. Its spectrum therefore has one component; its waveform has repeated smooth curves. These are two views of the same signal, not two different sounds.

The displays in this lesson describe the generated signal. They are not measurements of pressure beside your ears. Real measured spectra also depend on how much time is analysed and how the analysis is performed, so a narrow spread around a tone need not mean that several notes are playing.

The signal path is: **tone generator → level adjustment → device output → headphones or loudspeaker → air → hearing**. The first stages manipulate numbers or electrical signals. Only the loudspeaker or headphone converts them into the pressure variations we hear.

## 6. Listening demonstration

Start with a low device volume, then press Play in the lab. Listen to 220 Hz briefly. Move to 440 Hz while keeping Level unchanged, then return to 220 Hz. Concentrate on the higher/lower relationship. The second tone is one octave above the first; it is not defined as twice as loud.

Next, keep frequency at 220 Hz and reduce Level. The tone should become quieter without changing its note. Compare these two experiences before trying to describe their graphs. If a small speaker barely reproduces a low tone, do not compensate with a large increase in volume; try 440 Hz at a comfortable setting instead.

## 7. Interactive Lab

::: interactive tone
:::

Frequency sets the repetition rate. Level changes output amplitude. The keyboard selects note frequencies using the tuning convention explained above. Switching between note and frequency modes offers two ways to specify the same pitch. Use the octave examples to compare 110, 220, 440 and 880 Hz without estimating a knob position.

Use A/B to alternate between two frequencies at a fixed Level. For a separate level comparison, keep Frequency fixed and adjust Level manually. Write down what you expect before listening. The point is to connect a controlled change with a perceptual result, not to guess a number from memory.

This is a steady sine-tone model, produced by an [Oscillator](glossary:oscillator): a signal generator that repeats a pattern. It deliberately omits the changing onset, complex spectrum and movement of most musical sounds. Its restrained digital output does not determine the sound pressure of every headphone or speaker. Keep your device volume low and stop if listening is uncomfortable.

## 8. On a real synthesizer

An oscillator generates the repeating electrical or digital signal inside an instrument. In a normal keyboard-controlled patch, pressing a key tells the instrument which pitch to produce; tuning controls shift that relationship. The key itself is not an audio waveform.

Ableton Analog provides a concrete software example. Its oscillator section has Octave and Semi tuning controls: Octave moves by octaves, Semi by semitones. Its oscillator level control changes the contribution of that oscillator to the signal. These controls are described in the official manual; their functions explain why a tuning control cannot replace a level control.

On the UDO Super 6 hardware synthesizer, the first oscillator's Range switch changes coarse tuning. Master Volume controls the instrument's output and headphone volume. These are separate functions, documented on pages 29 and 76 of its manual. On other hardware, consult the manual for Range, Octave or Tune labels: a range switch may select a register while the keyboard selects notes within it. An individual oscillator's level and the final output volume occupy different places in the signal path.

Do not expect every patch to respond as a plain sine oscillator. Multiple sound sources, pitch modulation and other processing may be active. A useful starting patch has one audible oscillator and no intentional pitch movement. There is no need to buy a particular synthesizer to understand or complete this lesson.

## 9. Practical exercise

Build a four-row listening log with the frequencies from the table. For each one, predict the period and how many cycles should fit into the same time window. Listen briefly, then check the display. Record observations rather than simply writing “correct”.

Next, begin at 220 Hz. Predict one octave up, two octaves up, and one octave down before changing a control. The expected frequencies are 440, 880 and 110 Hz. Now try adding 220 Hz to each starting frequency and notice why addition produces different musical intervals.

Finally, choose one note and change only Level. Describe what changed in the waveform and spectrum, and what stayed fixed. This exercise trains parameter isolation. It is not a hearing test or a way of calibrating headphone loudness, and your listening impressions need not match another person's exactly.

## 10. Check your understanding

::: interactive sound-check
:::

Explain each answer in your own words. If 300 Hz becomes 600 Hz, the frequency doubles and the period halves: it is an octave upward. If the peak amplitude is reduced while frequency remains 300 Hz, the signal becomes smaller without moving to another note. A perception of reduced loudness is expected, but no universal numerical loudness ratio follows.

If 220 Hz becomes 330 Hz, the sound rises but not by an octave: the ratio is 1.5, not 2. If two devices label the same 440 Hz tone with different octave numbers, the number alone does not establish a tuning disagreement. These checks are about relationships, not memorising the names of controls.

## 11. Keep these distinctions

- Frequency counts repetitions; Period is the duration of one repetition.
- Amplitude is a signal property; Loudness is a perceptual result.
- Waveform describes time; Spectrum describes frequency content.
- An octave multiplies or divides frequency by two.
- Twelve equal-tempered semitones form an octave through equal ratios.
- Note labels require a tuning reference and an octave-number convention.

The next step is to ask why two sounds can share a pitch while having different characters. That takes us from a single sine tone to harmonics and timbre.

## 12. Sources and scope

Synth Basics provided the starting topic, rather than a text to translate. The explanation, numerical examples and exercises here are independently written. The references below separate acoustics, tuning and instrument-specific controls so that each can be investigated further. Sources were checked on 12 December 2026. A browser model illustrates the principles; it does not measure a listener's room, device or hearing.
