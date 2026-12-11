#!/usr/bin/env python3
"""Generate GitHub Pages HTML using only Python's standard library."""
import json
from html import escape
from pathlib import Path
from string import Template

BASE = Path(__file__).resolve().parent
DOCS = BASE / 'docs'
lessons = json.loads((BASE / 'content/lessons.json').read_text())
page = Template((BASE / 'templates/page.html').read_text())
cards = []
for lesson in lessons:
    slug = lesson['slug']
    if not slug or any(c not in 'abcdefghijklmnopqrstuvwxyz0123456789-' for c in slug):
        raise ValueError('Use a lowercase, URL-safe slug')
    title = escape(lesson['title'])
    number = escape(lesson['number'])
    cards.append(f'''<a class="lesson-card" href="lessons/{slug}.html"><span class="lesson-number">{number}</span><div><div class="eyebrow">{escape(lesson['category'])}</div><h3>{title}</h3><p>{escape(lesson['description'])}</p><div class="card-meta"><span>{escape(lesson['duration'])}</span>{'<span class="tag">Интерактив</span>' if lesson.get('interactive') else ''}</div></div><span class="card-plus" aria-hidden="true">+</span></a>''')
    body = (BASE / 'content' / lesson['body']).read_text()
    output = page.substitute(title=f'{number} / {title} — INIT PATCH', description=escape(lesson['description']), root='../', content=body, scripts='<script type="module" src="../assets/synth.js"></script>' if lesson.get('interactive') else '')
    (DOCS / 'lessons').mkdir(parents=True, exist_ok=True)
    (DOCS / 'lessons' / f'{slug}.html').write_text(output)
home = Template((BASE / 'templates/home.html').read_text()).substitute(count=f'{len(lessons):02d} / записей', cards=''.join(cards))
(DOCS / 'index.html').write_text(page.substitute(title='INIT PATCH — дневник синтеза и саунд-дизайна', description='Русскоязычный публичный дневник изучения синтеза. Статьи, эксперименты и интерактивные звуковые лаборатории.', root='', content=home, scripts=''))
(DOCS / '.nojekyll').touch()
print(f'Built {len(lessons)} lesson(s) in docs/')
