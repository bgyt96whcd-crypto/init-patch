# Release verification — 2026-12-12

## Completed before deployment

- Four localized articles built: two lessons × RU/EN. No dummy003/004 published.
- 10 Python publishing tests: paired translations, drafts, permanent legacy redirect, generated navigation/catalog/Telegram kits, links/media, cache versions, unknown glossary/components, fenced directives, video/tables, preserving prior build after failure.
- 19 Node tests: retained original engine regression plus signed Triangle, normalization/peak bound, notes/octaves, fixed-Q filter, phase-aligned starts, smoothing targets, rapid restart exclusion, cancelled pending start and unavailable-audio behavior.
- Real browser OfflineAudioContext: four presets render audible nonzero digital signals below0.08 peak; sample waveform matches signed mathematical model; filter preview magnitude/phase matches BiquadFilterNode.getFrequencyResponse. These are digital signal tests, not acoustic measurements or subjective listening claims.
- Browser control harness: keyboard increment/end, double-click reset, synthetic mouse/touch vertical drag and touch double-tap reset passed. Synthetic events are not a physical phone test.
- 18 responsive cases: RU/EN catalog and both lessons at320,375,768px. No document-level horizontal overflow. Tables/piano keys intentionally scroll within their containers.
- Browser UI: Tone Play/Stop, octave440Hz, Level keyboard change, note-mode switch; Triangle with H3/H7 phase labels; harmonic Solo; low-pass Play, cutoff minimum, bypass; mutual exclusion left one active LED/source; Escape stop. No errors/warnings captured during those flows.
- Original PNG and three WAV examples retained; original article source archived; old article URL now redirects to revised RU002.
- Original Synth Basics lessons and primary reference material verified by content research. Hardware examples are manual-based, not claimed physical instrument tests.

## Limits

Physical iPhone/Android touchscreen and audio-route tests are not available in this environment. A synthetic pointer test and narrow browser frame cannot certify those devices. Telegram's actual cached link card and embedded mobile browser have not been tested; no Telegram post was sent. Metadata/public assets can be checked independently, but the client decides whether and when to display a preview.

The labs use an eight-partial approximation, one monophonic sine tone and a fixed-Q digital low-pass. They do not emulate a full analog instrument or calibrated sound pressure. Browser audio starts by explicit user gesture; device playback level remains user-controlled.
