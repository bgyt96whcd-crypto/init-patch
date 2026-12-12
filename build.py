#!/usr/bin/env python3
"""Markdown → static journal, permanent article URLs and Telegram publication kits."""
import argparse
import datetime as dt
import html
import hashlib
from html.parser import HTMLParser
import json
import math
from pathlib import Path
import re
import shutil
from string import Template
import tempfile
from urllib.parse import urlsplit, unquote
import markdown
import yaml

BASE = Path(__file__).resolve().parent
MONTHS = ['января','февраля','марта','апреля','мая','июня','июля','августа','сентября','октября','ноября','декабря']
E = lambda value: html.escape(str(value), quote=True)

def load_article(path):
    raw = path.read_text(encoding='utf-8')
    parts = raw.split('---', 2)
    if len(parts) != 3 or parts[0].strip():
        raise ValueError(f'{path.name}: expected YAML front matter between --- lines')
    meta = yaml.safe_load(parts[1])
    if not isinstance(meta, dict):
        raise ValueError(f'{path.name}: metadata must be a mapping')
    if type(meta.get('draft', False)) is not bool:
        raise ValueError(f'{path.name}: draft must be true or false')
    if meta.get('draft'):
        return None
    for key in ('number','slug','title','date','category','summary','sources'):
        if not meta.get(key):
            raise ValueError(f'{path.name}: missing {key}')
    if type(meta['number']) is not int or meta['number'] < 1:
        raise ValueError(f'{path.name}: number must be a positive integer')
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', str(meta['slug'])):
        raise ValueError(f'{path.name}: invalid permanent slug')
    for key in ('title','category','summary'):
        if not isinstance(meta[key], str):
            raise ValueError(f'{path.name}: {key} must be text')
    meta['date'] = dt.date.fromisoformat(str(meta['date'])).isoformat()
    meta['body'] = parts[2].strip()
    if re.search(r'^#\s+', meta['body'], re.M):
        raise ValueError('Title comes from metadata; use ## for article sections')
    if re.search(r'<\s*(script|iframe|style)\b|\bon\w+\s*=|javascript:', meta['body'], re.I):
        raise ValueError('Use registered components, not executable HTML in Markdown')
    words = len(re.findall(r'\b[\w-]+\b', meta['body']))
    meta['reading_time'] = meta.get('reading_time') or max(1, math.ceil(words / 180))
    if type(meta['reading_time']) is not int or meta['reading_time'] < 1:
        raise ValueError('reading_time must be a positive integer')
    if not isinstance(meta['sources'], list):
        raise ValueError('sources must be a list')
    for source in meta['sources']:
        if not isinstance(source, dict) or not source.get('title') or not str(source.get('url','')).startswith('https://'):
            raise ValueError('Each source needs title and an HTTPS URL')
    return meta

def asset_url(src, root='../', base=BASE):
    src = str(src)
    parsed = urlsplit(src)
    if parsed.scheme:
        if parsed.scheme != 'https' or not parsed.netloc:
            raise ValueError(f'Unsupported asset URL: {src}')
        return src
    if not src.startswith('media/') or '..' in Path(unquote(parsed.path)).parts:
        raise ValueError(f'Use media/file.ext or an HTTPS URL: {src}')
    if not (base / 'static' / unquote(parsed.path)).is_file():
        raise ValueError(f'Missing asset: {src}')
    return root + src

def render_body(body, base=BASE, lang="ru", root="../../"):
    glossary=json.loads((base/"content/glossary.json").read_text())
    registry = json.loads((base / 'components/registry.json').read_text())
    scripts, blocks, processed = [], [], []
    lines = body.splitlines()
    index, fence = 0, None
    used_components = set()
    while index < len(lines):
        line = lines[index]
        marker = re.match(r'^\s*(`{3,}|~{3,})', line)
        if marker:
            token = marker.group(1)
            if fence is None: fence = token[0]
            elif fence == token[0]: fence = None
        if not fence and line.startswith('::: '):
            header = line[4:].split()
            options = []
            index += 1
            while index < len(lines) and lines[index].strip() != ':::':
                options.append(lines[index]); index += 1
            if index == len(lines): raise ValueError('Unclosed ::: component block')
            if header[0] == 'interactive':
                if len(header) != 2 or header[1] not in registry:
                    raise ValueError('Unknown interactive component')
                name = header[1]
                if name in used_components: raise ValueError('Only one instance of each interactive per article')
                used_components.add(name)
                component = registry[name]
                block = f'<div class="interactive-mount" data-component="{name}"><p>{"Для лаборатории нужен JavaScript." if lang=="ru" else "Enable JavaScript to use this lab."}</p></div>'
                scripts.append(component['script'])
            elif header[0] in ('audio','video') and len(header) == 1:
                opts = yaml.safe_load('\n'.join(options)) or {}
                if not opts.get('src') or not opts.get('title'):
                    raise ValueError('Media block needs src and title')
                src, title = asset_url(opts['src'], root=root, base=base), E(opts['title'])
                caption = E(opts.get('caption',''))
                poster = f' poster="{E(asset_url(opts["poster"], root=root, base=base))}"' if opts.get('poster') else ''
                kind = header[0]
                tracks = ''
                if kind == 'video' and opts.get('captions'):
                    tracks = f'<track kind="captions" src="{E(asset_url(opts["captions"], root=root, base=base))}" srclang="ru" label="Русский" default>'
                block = f'<figure class="media-example"><figcaption>{title}</figcaption><{kind} controls preload="metadata" playsinline aria-label="{title}"{poster} src="{E(src)}">{tracks}<a href="{E(src)}">Открыть файл</a></{kind}><p>{caption}</p><a class="media-download" href="{E(src)}" download>Открыть или скачать файл</a></figure>'
            else: raise ValueError(f'Unknown directive: {line}')
            placeholder = f'<div>INITPATCH_BLOCK_{len(blocks)}</div>'
            blocks.append(block)
            processed.extend(['', placeholder, ''])
        else: processed.append(line)
        index += 1
    result = markdown.markdown('\n'.join(processed), extensions=['tables','fenced_code','footnotes','sane_lists','toc'], output_format='html')
    for i, block in enumerate(blocks): result = result.replace(f'<div>INITPATCH_BLOCK_{i}</div>', block)
    def media_rewrite(match):
        return f'{match.group(1)}="{E(asset_url(html.unescape(match.group(2)), root=root, base=base))}"'
    result = re.sub(r'(src|href)="(media/[^\"]+)"', media_rewrite, result)
    result = re.sub(r'<table>(.*?)</table>', r'<div class="table-scroll" tabindex="0" role="region" aria-label="Таблица"><table>\1</table></div>', result, flags=re.S)
    def term_link(m):
        key=m[1]
        if key not in glossary: raise ValueError(f'Unknown glossary term: {key}')
        term=glossary[key]
        return f'<a class="glossary-link" href="{root}{lang}/glossary.html#{key}" data-definition="{E(term[lang])}">{m[2]}</a>'
    result=re.sub(r'<a href="glossary:([^"<>]+)">(.*?)</a>',term_link,result)
    if lang=='en':
        result=result.replace('Открыть или скачать файл','Open or download file').replace('Открыть файл','Open file').replace('aria-label="Таблица"','aria-label="Table"').replace('srclang="ru" label="Русский"','srclang="en" label="English"')
    return result, list(dict.fromkeys(scripts))

class LinkChecker(HTMLParser):
    def __init__(self, path, output):
        super().__init__(); self.path=path; self.output=output
    def handle_starttag(self, tag, attrs):
        attrs=dict(attrs)
        if tag=='img' and not attrs.get('alt'): raise ValueError(f'{self.path}: image needs alt text')
        for key in ('src','href','poster'):
            url=attrs.get(key)
            if not url: continue
            parsed=urlsplit(url)
            if parsed.scheme or url.startswith('#'): continue
            target=(self.path.parent / unquote(parsed.path)).resolve()
            if not target.is_relative_to(self.output.resolve()) or not target.exists():
                raise ValueError(f'{self.path}: broken local {key}: {url}')

def build(base=BASE, destination=None):
    site=json.loads((base/'site.json').read_text()); site_url=site['url'].rstrip('/')
    glossary=json.loads((base/'content/glossary.json').read_text())
    version=hashlib.sha256(b''.join(p.read_bytes() for p in sorted((base/'static/assets').rglob('*')) if p.is_file())).hexdigest()[:12]
    articles=[a for lang in ('ru','en') for p in sorted((base/f'content/articles/{lang}').glob('*.md')) if (a:=load_article(p))]
    articles.sort(key=lambda a:(a.get('lang',''),a['number']))
    if not articles: raise ValueError('No published articles')
    for a in articles:
        if a.get('lang') not in ('ru','en'): raise ValueError('Article needs lang: ru or en')
    for lang in ('ru','en'):
        group=[a for a in articles if a['lang']==lang]
        for key in ('number','slug'):
            if len({a[key] for a in group})!=len(group): raise ValueError(f'Duplicate {lang} {key}')
    ru={(a['number'],a['slug']) for a in articles if a['lang']=='ru'}
    en={(a['number'],a['slug']) for a in articles if a['lang']=='en'}
    if ru!=en: raise ValueError('Published RU and EN articles must be paired')
    if (1,'001-what-is-sound') not in ru or (2,'002-harmonics-and-timbre') not in ru:
        raise ValueError('Existing lessons and migrated permalink must remain available')
    template=Template((base/'templates/page.html').read_text())
    article_template=Template((base/'templates/article.html').read_text())
    def absolute(src): return src if src.startswith('https://') else f'{site_url}/{src}'
    def page_html(title,description,content,path,lang,og_type='website',cover=None,scripts=(),extra=''):
        root='../'*path.count('/'); other='en' if lang=='ru' else 'ru'; alternate=path.replace(lang+'/',other+'/',1)
        t=lambda r,e:r if lang=='ru' else e
        return template.substitute(lang=lang,title=E(title),description=E(description),content=content,root=root,version=version,canonical=E(absolute(path)),og_type=og_type,og_image=E(absolute(cover or site['default_image'])),extra=extra,home=root+lang+'/',glossary=root+lang+'/glossary.html',about=root+lang+'/about.html',alternate=root+alternate,other=other.upper(),catalog=t('Статьи','Articles'),terms=t('Словарь','Glossary'),about_label=t('О проекте','About'),theme=t('Сменить тему','Change theme'),skip=t('К содержанию','Skip to content'),footer=t('Личный конспект о звуке и синтезе.','Personal notes on sound and synthesis.'),locale='ru_RU' if lang=='ru' else 'en_US',alternates=''.join(f'<link rel="alternate" hreflang="{l}" href="{absolute(path.replace(lang+"/",l+"/",1))}">' for l in ('ru','en')),scripts='\n'.join(f'<script type="module" src="{root}{E(src)}?v={version}"></script>' for src in dict.fromkeys(['assets/site.js',*scripts])))
    with tempfile.TemporaryDirectory(prefix='.build-',dir=base) as temp:
        output=Path(temp); shutil.copytree(base/'static',output,dirs_exist_ok=True)
        for module in (output/'assets').glob('*.js'):
            module.write_text(re.sub(r'''(from\s+['"])(\./[^'"?]+\.js)(['"])''',lambda m:m[1]+m[2]+'?v='+version+m[3],module.read_text()))
        urls=[]; index=[]
        for lang in ('ru','en'):
            t=lambda r,e:r if lang=='ru' else e
            for folder in (lang,lang+'/lessons',lang+'/share'): (output/folder).mkdir(exist_ok=True)
            group=[a for a in articles if a['lang']==lang]; cards=[]
            for i,a in enumerate(group):
                slug=a['slug']; path=f'{lang}/lessons/{slug}.html'; url=absolute(path);urls.append(url)
                body,scripts=render_body(a['body'],base,lang)
                cover=a.get('cover'); cover_html=''
                if cover:
                    if not a.get('cover_alt'): raise ValueError('cover_alt required')
                    cover_html=f'<figure><img src="{asset_url(cover,root="../../",base=base)}" alt="{E(a["cover_alt"])}"></figure>'
                d=dt.date.fromisoformat(a['date']);date=f'{d.day} {MONTHS[d.month-1]} {d.year}' if lang=='ru' else d.strftime('%d %B %Y')
                sources='<ol>'+''.join(f'<li><a href="{E(s["url"])}" rel="noopener noreferrer">{E(s["title"])}</a><p>{E(s.get("note",""))}</p></li>' for s in a['sources'])+'</ol>'
                nav=[]
                if i: nav.append(f'<a href="{group[i-1]["slug"]}.html"><small>{t("Назад","Previous")}</small>{group[i-1]["number"]:03d} / {E(group[i-1]["title"])}</a>')
                if i+1<len(group): nav.append(f'<a href="{group[i+1]["slug"]}.html"><small>{t("Далее","Next")}</small>{group[i+1]["number"]:03d} / {E(group[i+1]["title"])}</a>')
                post=f'{a["number"]:03d} / {a["title"]}\n\n{a.get("telegram") or a["summary"]}\n\n{url}'
                kit={'title':f'{a["number"]:03d} / {a["title"]}','url':url,'text':post,'cover_url':absolute(cover) if cover else None,'og_image':absolute(cover or site['default_image'])}
                (output/lang/'share'/f'{slug}.txt').write_text(post+'\n'); (output/lang/'share'/f'{slug}.json').write_text(json.dumps(kit,ensure_ascii=False,indent=2)+'\n')
                content=article_template.substitute(number=f'{a["number"]:03d}',title=E(a['title']),category=E(a['category']),date=date,date_iso=a['date'],reading=f'{a["reading_time"]} '+t('мин чтения','min read'),summary=E(a['summary']),cover=cover_html,body=body,sources=sources,sources_label=t('Источники и проверка','Sources and verification'),navigation=''.join(nav),share_label=t('Анонс для Telegram','Telegram publication kit'),copy=t('Скопировать анонс','Copy announcement'),telegram_post=E(post),slug=slug,download=t('Скачать текст','Download text'),back=t('Все статьи','All articles'))
                (output/path).write_text(page_html(f'{a["number"]:03d} / {a["title"]} — INIT PATCH',a['summary'],content,path,lang,'article',cover,scripts,f'<meta property="article:published_time" content="{a["date"]}">'))
                entry={k:a[k] for k in ('number','slug','title','lang','date','category','summary','reading_time')}; entry['url']=url;index.append(entry)
                cards.append(f'<a class="lesson-card" href="lessons/{slug}.html" data-search="{E(a["title"]+" "+a["summary"]+" "+a["body"])}"><span class="lesson-number">{a["number"]:03d}</span><div><div class="card-meta">{E(a["category"])} <span>·</span> {a["reading_time"]} {t("мин","min")}</div><h2>{E(a["title"])}</h2><p>{E(a["summary"])}</p><small>{date} <span>↗</span></small></div></a>')
            home=f'<section class="catalog"><div class="catalog-heading"><div><p class="eyebrow">INIT PATCH / JOURNAL</p><h1>{t("Статьи","Articles")}</h1></div><span class="count">{len(group):02d}</span></div><p class="intro">{t("Изучаю синтез. Разбираю принципы, собираю знания, экспериментирую со звуком.","Learning synthesis. Unpacking principles, collecting knowledge and experimenting with sound.")}</p><label class="search"><span>⌕</span><input type="search" id="search" aria-label="{t("Поиск по статьям","Search articles")}" placeholder="{t("Найти тему или термин","Find a topic or term")}"></label><div class="article-list">{"".join(cards)}</div><p id="search-empty" hidden>{t("Ничего не найдено. Попробуйте другой термин.","No results. Try another term.")}</p></section>'
            path=lang+'/index.html'; urls.append(absolute(path));(output/path).write_text(page_html('INIT PATCH — '+t('Синтез и звук','Sound & synthesis'),t('Личная энциклопедия синтеза и саунд-дизайна.','A personal encyclopedia of synthesis and sound design.'),home,path,lang))
            terms=[]
            for key,term in glossary.items():
                refs=[]
                for a in group:
                    if f'glossary:{key}' in a['body']: refs.append(f'<a href="lessons/{a["slug"]}.html">{a["number"]:03d} / {E(a["title"])}</a>')
                terms.append(f'<section class="term" id="{key}"><h2>{E(term["title"])}</h2><p>{E(term[lang])}</p><div class="term-links">{" · ".join(refs)}</div></section>')
            path=lang+'/glossary.html';urls.append(absolute(path));(output/path).write_text(page_html(t('Словарь','Glossary')+' — INIT PATCH',t('Термины синтеза простым языком.','Synthesis terms in plain language.'),f'<article class="reading"><p class="eyebrow">REFERENCE</p><h1>{t("Словарь","Glossary")}</h1><p class="lead">{t("Английские термины — с объяснениями и ссылками на уроки.","Technical terms, clear explanations and links to the lessons.")}</p>{"".join(terms)}</article>',path,lang))
            about=t('<h1>О проекте</h1><p class="lead">INIT PATCH — моя личная публичная энциклопедия синтеза, саунд-дизайна и музыкальных технологий.</p><p>Я самостоятельно изучаю дисциплину, фиксирую знания и провожу эксперименты. Эти записи — конспект обучения, а не позиция преподавателя или эксперта.</p><p>Мне важно понять принцип, услышать его, увидеть и применить на инструменте. Поэтому рядом с теорией появляются схемы, звук и небольшие лаборатории. Источники помогают проверить объяснение и продолжить исследование.</p><h2>Telegram</h2><p>Проект связан с каналом INIT PATCH. Ссылка появится, когда будет указан его адрес.</p>','<h1>About</h1><p class="lead">INIT PATCH is my personal, public encyclopedia of synthesis, sound design and music technology.</p><p>I am learning independently, recording what I discover and running experiments. These are learning notes, not the claims of a teacher or an expert.</p><p>I want to understand a principle, hear it, see it and apply it on an instrument. That is why the notes include diagrams, sound and small laboratories. Sources make the explanations verifiable and offer ways to explore further.</p><h2>Telegram</h2><p>The project is connected to the INIT PATCH channel. Its link will be added when the address is available.</p>')
            path=lang+'/about.html';urls.append(absolute(path));(output/path).write_text(page_html(t('О проекте','About')+' — INIT PATCH','INIT PATCH',f'<article class="reading">{about}</article>',path,lang))
            (output/lang/'articles.json').write_text(json.dumps([a for a in index if a['lang']==lang],ensure_ascii=False,indent=2))
        def redirect(path,target):
            file=output/path;file.parent.mkdir(exist_ok=True,parents=True)
            file.write_text(f'<!doctype html><html lang="ru"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="refresh" content="0;url={target}"><link rel="canonical" href="{absolute("ru/lessons/002-harmonics-and-timbre.html") if "harmonics" in path else absolute("ru/")}"><title>INIT PATCH</title><p><a href="{target}">Открыть INIT PATCH / Open INIT PATCH</a></p></html>')
        redirect('lessons/001-harmonics-and-timbre.html','../ru/lessons/002-harmonics-and-timbre.html');redirect('about.html','ru/about.html')
        # Server-rendered RU catalog works without JS; saved language only affects the root entry point.
        root_html=(output/'ru/index.html').read_text().replace('href="../','href="').replace('src="../','src="').replace('href="lessons/','href="ru/lessons/')
        root_html=root_html.replace('<body>','<body data-root-entry>')
        (output/'index.html').write_text(root_html)
        (output/'articles.json').write_text(json.dumps(index,ensure_ascii=False,indent=2))
        (output/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{E(u)}</loc></url>' for u in urls)+'</urlset>')
        (output/'.nojekyll').touch()
        for file in output.rglob('*.html'): LinkChecker(file,output).feed(file.read_text())
        dest=Path(destination) if destination else base/'docs'
        if dest.exists(): shutil.rmtree(dest)
        shutil.copytree(output,dest)
    return articles

if __name__=='__main__':
    args=argparse.ArgumentParser();args.add_argument('--output',type=Path);options=args.parse_args()
    print(f'Built {len(build(destination=options.output))} localized articles')
