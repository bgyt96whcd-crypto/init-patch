---
number: 3
slug: 003-your-permanent-slug
lang: ru
title: Your Topic
date: 'YYYY-MM-DD'
category: Основы синтеза
summary: Одно-два предложения о вопросе и результате исследования.
draft: true
cover: null
# cover: media/003-cover.jpg
# cover_alt: Meaningful localized image description.
telegram: Короткий анонс без заголовка и ссылки — сборка добавит их автоматически.
sources:
  - title: Original source title
    url: https://example.com/replace-with-verified-source
    note: Что подтверждает источник, какие разделы проверены и когда.
---

<!-- Copy into content/articles/ru/NNN-slug.md AND en/NNN-slug.md.
Set matching number/slug, lang ru/en and complete natural localized content.
This is a draft template, not an article to publish unchanged.
Use ## headings: h1, metadata, bibliography and navigation are generated. -->

## 1. Введение

Какой вопрос исследуем? Сформулируйте самостоятельно.

## 2. Зачем это нужно

Какая практическая задача становится понятнее?

## 3. Необходимые знания

Объясните все предпосылки. Пример ссылки: [Frequency](glossary:frequency).

## 4. Теория

Причины, следствия, числовые примеры. Английский термин, перевод и объяснение при первом использовании.

## 5. Визуализация

Собственная схема с объяснением осей, единиц, масштаба и ограничений.

```markdown
![Localized meaningful alt](media/003-diagram.svg)

| Parameter | Meaning |
| --- | --- |
| Frequency | Repetitions per second |
```

## 6. Аудиодемонстрация

Что сравниваем и что сохраняем неизменным?

```markdown
::: audio
src: media/003-example.wav
title: Localized accessible title
caption: What to listen for and how the example was produced.
:::

::: video
src: media/003-example.mp4
title: Localized video title
poster: media/003-poster.jpg
captions: media/003-captions.vtt
caption: Purpose and limitations.
:::
```

Use local `media/...` or actual HTTPS media URLs. Link to YouTube as an ordinary source unless an independently verified embed component is needed. Never fabricate its content.

## 7. Interactive Lab

Purpose, steps, expected observations and model limits. Reuse an existing directive when appropriate:

```markdown
::: interactive tone
:::
```

Available: `tone`, `harmonics`, `lowpass`, `sound-check`, `harmonics-check`. Do not reuse a quiz if it does not assess this article's topic. New lab types are registered in `components/registry.json` and use the shared library.

## 8. На настоящем синтезаторе

Which real controls implement the principle? Verify names in the actual manual. Explain how the simplified model differs from hardware.

## 9. Практическое задание

An independent experiment, one changing parameter, purpose and limits.

## 10. Проверка понимания

Questions requiring reasoning; supply explanations, not just correct letters.

## 11. Главное

A concise reference list of the underlying principles.

## 12. Источники и границы

Distinguish confirmed facts, models and subjective observations. The source list is generated from YAML below this section.
