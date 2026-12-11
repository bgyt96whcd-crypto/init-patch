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

def render_body(body, base=BASE):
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
                block = (base / 'components' / component['template']).read_text()
                scripts.append(component['script'])
            elif header[0] in ('audio','video') and len(header) == 1:
                opts = yaml.safe_load('\n'.join(options)) or {}
                if not opts.get('src') or not opts.get('title'):
                    raise ValueError('Media block needs src and title')
                src, title = asset_url(opts['src'], base=base), E(opts['title'])
                caption = E(opts.get('caption',''))
                poster = f' poster="{E(asset_url(opts["poster"], base=base))}"' if opts.get('poster') else ''
                kind = header[0]
                tracks = ''
                if kind == 'video' and opts.get('captions'):
                    tracks = f'<track kind="captions" src="{E(asset_url(opts["captions"], base=base))}" srclang="ru" label="Русский" default>'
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
        return f'{match.group(1)}="{E(asset_url(html.unescape(match.group(2)), base=base))}"'
    result = re.sub(r'(src|href)="(media/[^\"]+)"', media_rewrite, result)
    result = re.sub(r'<table>(.*?)</table>', r'<div class="table-scroll" tabindex="0" role="region" aria-label="Таблица"><table>\1</table></div>', result, flags=re.S)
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
    site=json.loads((base/'site.json').read_text())
    site_url=site['url'].rstrip('/')
    asset_version=hashlib.sha256(b''.join(p.read_bytes() for p in sorted((base/'static/assets').rglob('*')) if p.is_file())).hexdigest()[:12]
    articles=[a for p in sorted((base/'content/articles').glob('*.md')) if (a:=load_article(p))]
    articles.sort(key=lambda a:a['number'])
    for key in ('number','slug'):
        if len({a[key] for a in articles}) != len(articles): raise ValueError(f'Duplicate article {key}')
    if not articles: raise ValueError('No published articles')
    # Keep the existing public link during migration and subsequent builds.
    if not any(a['slug']=='001-harmonics-and-timbre' for a in articles):
        raise ValueError('Existing article 001 must remain published at its permanent URL')
    page=Template((base/'templates/page.html').read_text())
    article_template=Template((base/'templates/article.html').read_text())
    def absolute(src): return src if src.startswith('https://') else f'{site_url}/{src}'
    def page_html(title,description,content,path='',og_type='website',og_image=None,extra='',scripts=()):
        root='../' if path.startswith('lessons/') else ''
        js=['assets/site.js',*scripts]
        return page.substitute(title=E(title),description=E(description),content=content,root=root,style_version=asset_version,canonical=E(f'{site_url}/{path}'),og_type=og_type,og_image=E(absolute(og_image or site['default_image'])),og_image_alt=E(title if og_image else 'INIT PATCH — Sound Design / Synthesis / Research'),extra_meta=extra,scripts='\n'.join(f'<script type="module" src="{root}{E(src)}?v={asset_version}"></script>' for src in dict.fromkeys(js)))
    with tempfile.TemporaryDirectory(prefix='.build-',dir=base) as temp:
        output=Path(temp)
        shutil.copytree(base/'static',output,dirs_exist_ok=True)
        for module in (output/'assets').glob('*.js'):
            module.write_text(re.sub(r'''(from\s+['"])(\./[^'"?]+\.js)(['"])''',lambda m:m[1]+m[2]+'?v='+asset_version+m[3],module.read_text()))
        for folder in ('lessons','share'): (output/folder).mkdir(exist_ok=True)
        cards=[]; index=[]
        for i,a in enumerate(articles):
            number=f'{a["number"]:03d}'; slug=a['slug']; path=f'lessons/{slug}.html'; url=f'{site_url}/{path}'
            d=dt.date.fromisoformat(a['date']); date=f'{d.day} {MONTHS[d.month-1]} {d.year}'
            body,scripts=render_body(a['body'],base)
            cover=a.get('cover'); cover_html=cover_link=''
            if cover:
                cover_src=asset_url(cover,base=base)
                if not a.get('cover_alt'): raise ValueError('cover_alt is required with cover')
                cover_html=f'<figure class="article-cover"><img src="{E(cover_src)}" alt="{E(a["cover_alt"])}"></figure>'
                cover_link=f'<a href="{E(cover_src)}" download>Скачать обложку</a>'
            sources='<ul>'+''.join(f'<li><a href="{E(s["url"])}" rel="noopener noreferrer">{E(s["title"])}</a><p>{E(s.get("note",""))}</p></li>' for s in a['sources'])+'</ul>'
            links=[]
            if i>0:
                prev=articles[i-1]; links.append(f'<a href="{prev["slug"]}.html"><span>Предыдущая запись</span>{prev["number"]:03d} / {E(prev["title"])}</a>')
            links.append('<a href="../index.html"><span>Каталог</span>Все статьи</a>')
            if i+1<len(articles):
                nxt=articles[i+1]; links.append(f'<a href="{nxt["slug"]}.html"><span>Следующая запись</span>{nxt["number"]:03d} / {E(nxt["title"])}</a>')
            post=f'{number} / {a["title"]}\n\n{a.get("telegram") or a["summary"]}\n\n{url}'
            kit={'title':f'{number} / {a["title"]}','url':url,'text':post,'cover_url':absolute(cover) if cover else None,'og_image':absolute(cover or site['default_image'])}
            (output/'share'/f'{slug}.txt').write_text(post+'\n')
            (output/'share'/f'{slug}.json').write_text(json.dumps(kit,ensure_ascii=False,indent=2)+'\n')
            content=article_template.substitute(number=number,title=E(a['title']),category=E(a['category']),date_iso=a['date'],date=date,reading_time=a['reading_time'],summary=E(a['summary']),cover=cover_html,body=body,sources=sources,navigation=''.join(links),telegram_post=E(post),slug=slug,cover_link=cover_link)
            extra=f'<meta property="article:published_time" content="{a["date"]}">\n<meta property="article:section" content="{E(a["category"])}">'
            (output/path).write_text(page_html(f'{number} / {a["title"]} — INIT PATCH',a['summary'],content,path,'article',cover,extra,scripts))
            cards.append(f'<a class="lesson-card" href="{path}"><span class="lesson-number">{number}</span><div class="lesson-info"><div class="card-meta"><span>{E(a["category"])}</span><time datetime="{a["date"]}">{date}</time></div><h2>{E(a["title"])}</h2><p>{E(a["summary"])}</p><div class="card-bottom"><span>{a["reading_time"]} мин чтения</span>{"<span>Аудио · Интерактив</span>" if scripts else ""}</div></div></a>')
            index.append({k:a[k] for k in ('number','slug','title','date','category','summary','reading_time')}|{'url':url})
        home=Template((base/'templates/home.html').read_text()).substitute(count=f'Опубликовано: {len(articles)}',cards=''.join(cards))
        (output/'index.html').write_text(page_html('INIT PATCH — статьи о синтезе и саунд-дизайне',site['description'],home))
        about='<article class="reading about-page"><p class="eyebrow">INIT PATCH</p><h1>О проекте</h1><p>Это моя личная публичная энциклопедия синтеза и саунд-дизайна: конспект обучения, техническая база знаний и исследовательский блог.</p><p>Я сохраняю здесь объяснения, схемы, эксперименты и практические выводы. Источники указаны в конце каждой статьи, чтобы можно было вернуться к оригиналу и продолжить изучение.</p><h2>Telegram</h2>'
        if site.get('telegram_url'):
            if not site['telegram_url'].startswith('https://t.me/'): raise ValueError('Expected an actual https://t.me/ channel URL')
            about+=f'<p><a href="{E(site["telegram_url"])}">INIT PATCH в Telegram</a></p>'
        else: about+='<p>Проект связан с Telegram-каналом INIT PATCH. Ссылка появится, когда будет указан его адрес.</p>'
        about+='<p><a href="index.html">К каталогу статей</a></p></article>'
        (output/'about.html').write_text(page_html('О проекте — INIT PATCH',site['description'],about,'about.html'))
        (output/'articles.json').write_text(json.dumps(index,ensure_ascii=False,indent=2)+'\n')
        (output/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{E(url)}</loc></url>' for url in [site_url+'/',site_url+'/about.html',*[a['url'] for a in index]])+'</urlset>')
        (output/'.nojekyll').touch()
        for file in output.rglob('*.html'): LinkChecker(file,output).feed(file.read_text())
        dest=Path(destination) if destination else base/'docs'
        if dest.exists(): shutil.rmtree(dest)
        shutil.copytree(output,dest)
    return articles

if __name__=='__main__':
    args=argparse.ArgumentParser(); args.add_argument('--output',type=Path); options=args.parse_args()
    print(f'Built {len(build(destination=options.output))} published article(s)')
