# INIT PATCH

A bilingual personal encyclopedia of synthesis and sound design. Independent learning notes, original diagrams and Web Audio experiments. Free static hosting on GitHub Pages; no paid services, analytics, remote fonts or runtime framework.

- Site: https://bgyt96whcd-crypto.github.io/init-patch/
- Lesson001: `ru/lessons/001-what-is-sound.html` and the equivalent `en/` URL.
- Lesson002: `ru/lessons/002-harmonics-and-timbre.html` and the equivalent `en/` URL.
- Original `lessons/001-harmonics-and-timbre.html` remains an explicit redirect to RU002.

## Publish an article

1. Give an AI agent the note/sources and ask it to follow `AGENTS.md`, or copy `ARTICLE_TEMPLATE.md` into matching `content/articles/ru/NNN-slug.md` and `content/articles/en/NNN-slug.md` files.
2. Fill the metadata and twelve educational sections, independently verify sources, add media to `static/media/`. Use `draft: true` while working. No HTML/CSS/JS changes are needed for an ordinary article.
3. Complete both language versions, set `draft: false`, build and run the checks below. A missing published translation fails the build.
4. Commit/push to main. The existing GitHub Actions workflow rebuilds, tests and publishes Pages automatically. Check that the workflow succeeds and verify the resulting public links.
5. Use generated `/{lang}/share/{slug}.txt` or `.json` for Telegram. They contain title, announcement, permanent URL and optional cover. OG metadata uses the article cover or the existing INIT PATCH logo. Actual Telegram previews depend on its cache/client. No post is sent automatically; the channel URL remains unknown.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python build.py
.venv/bin/python -m unittest discover -s tests -p 'test_*.py'
node --test tests/*.test.js
python3 -m http.server 8000 --bind 127.0.0.1
```

Open `http://127.0.0.1:8000/docs/`. `tests/framework-browser.html` runs real OfflineAudioContext renders, compares audio and model, checks controls and narrow layouts. `tests/audio-browser.html` retains the original engine regression checks. Tests are not deployed under the public site.

## Structure

`content/articles/{ru,en}` → `build.py` + `templates` → `docs`. The generated directory is not committed; GitHub Actions creates it for deployment. Metadata creates catalog, full-text article search, reading time, previous/next links, canonical/hreflang, Open Graph, sitemap and publication kits. `content/glossary.json` supplies linked bilingual definitions. The root catalog defaults to RU; saved language/theme preferences use local storage with graceful fallback.

Interactive directives are registered in `components/registry.json`. `components.js` supplies reusable hardware controls, monitors, keyboard and exercises. `labs.js` assembles instruments, `lab-engine.js` handles Web Audio, `audio-math.js` shares formulas with tests. `style.css` separates a restrained light/dark reading interface from the silver instrument panels. Assets and imports are versioned together on every change.

## Current scope and limits

Two complete lessons in two languages, Tone Generator, eight-partial Harmonic Lab, low-pass comparison, glossary, quizzes and retained WAV examples. No placeholder lessons003/004 are published. Piano keys choose a sustained monophonic tone; this is not a full performance synth. Eight harmonics and a fixed-Q digital low-pass are educational models. LIVE displays the digital output, not acoustic measurements; no microphone is requested. Autoplay is disabled; one source plays at a time, with smooth changes and stop on hidden page/Escape. Digital limits do not calibrate headphone loudness.

The implementation supports pointer/touch controls, but synthetic event tests and narrow desktop frames cannot certify physical iOS/Android or Telegram's embedded browser. See `CHECKS.md` for the checks actually completed for this release. Design rules and educational standards are in their named documents.
