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

## Public deployment checks

- GitHub Actions build and deployment succeeded. All28 anonymous HTTP resource checks returned200 and exactly matched the local build: both languages, both direct lesson URLs, catalog/glossary/about, legacy redirect, PNG/SVG/WAV assets, scripts/styles and sharing kits. Requests carried no cookies or authorization.
- Safari private window opened the legacy URL and followed its redirect to RU002. Play/Stop and Triangle worked; an actual native mouse drag changed H3 from11.1% to33.3%, and Escape stopped sound.
- Public in-app browser: language switch preserved Lesson001, all images loaded, three Tone controls mounted, Play/Stop worked and no console errors/warnings were captured.
- Public WAV verification: all three files decoded with3-second duration and no media errors; Sine advanced to its3-second end after playback.
- Light/dark switching persisted after reload in local browser checks; search matched full article content and showed an empty-result state correctly. Root respected the selected language.

## Limits

Physical iPhone/Android touchscreen and audio-route tests are not available in this environment. A synthetic pointer test and narrow browser frame cannot certify those devices. Telegram's actual cached link card and embedded mobile browser have not been tested; no Telegram post was sent. Metadata/public assets can be checked independently, but the client decides whether and when to display a preview.

The labs use an eight-partial approximation, one monophonic sine tone and a fixed-Q digital low-pass. They do not emulate a full analog instrument or calibrated sound pressure. Browser audio starts by explicit user gesture; device playback level remains user-controlled.
