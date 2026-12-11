import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

BASE=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('site_build',BASE/'build.py')
builder=importlib.util.module_from_spec(spec);spec.loader.exec_module(builder)

class PublishingTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory();self.root=Path(self.temp.name)
        for folder in ('static','templates','components','content'):
            shutil.copytree(BASE/folder,self.root/folder)
        shutil.copy(BASE/'site.json',self.root/'site.json')
    def tearDown(self): self.temp.cleanup()
    def add(self,extra='',body='## Теория\n\nТестовая запись только во временной папке.'):
        p=self.root/'content/articles/002-test.md'
        p.write_text("---\nnumber: 2\nslug: 002-test\ntitle: Проверка публикации\ndate: '2026-12-12'\ncategory: Тест\nsummary: Временная тестовая запись.\nsources:\n  - title: Источник\n    url: https://example.com/\n"+extra+'---\n'+body)
        return p
    def test_existing_permalink_and_media(self):
        builder.build(self.root)
        page=(self.root/'docs/lessons/001-harmonics-and-timbre.html').read_text()
        self.assertIn('id="synth"',page);self.assertEqual(page.count('<audio '),3)
        self.assertIn('../media/harmonics-signal.svg',page)
        self.assertIn('property="og:image" content="https://bgyt96whcd-crypto.github.io/init-patch/media/init-patch.png"',page)
    def test_adding_markdown_updates_catalog_navigation_and_share(self):
        self.add();builder.build(self.root)
        first=(self.root/'docs/lessons/001-harmonics-and-timbre.html').read_text()
        second=(self.root/'docs/lessons/002-test.html').read_text()
        self.assertIn('Следующая запись',first);self.assertIn('Предыдущая запись',second)
        index=json.loads((self.root/'docs/articles.json').read_text())
        self.assertEqual(len(index),2)
        kit=json.loads((self.root/'docs/share/002-test.json').read_text())
        self.assertTrue(kit['url'].endswith('/init-patch/lessons/002-test.html'))
        self.assertIn(kit['url'],kit['text']);self.assertIsNone(kit['cover_url'])
    def test_drafts_do_not_publish(self):
        self.add('draft: true\n');builder.build(self.root)
        self.assertFalse((self.root/'docs/lessons/002-test.html').exists())
        self.assertEqual(len(json.loads((self.root/'docs/articles.json').read_text())),1)
    def test_asset_changes_invalidate_browser_cache(self):
        builder.build(self.root)
        before=(self.root/'docs/index.html').read_text()
        p=self.root/'static/assets/audio-engine.js';p.write_text(p.read_text()+'\n// cache test\n')
        builder.build(self.root)
        after=(self.root/'docs/index.html').read_text()
        self.assertNotEqual(before,after)
        self.assertIn('audio-engine.js?v=',(self.root/'docs/assets/synth.js').read_text())
    def test_missing_asset_fails_before_replacing_site(self):
        builder.build(self.root);before=(self.root/'docs/index.html').read_text()
        self.add(body='![Описание](media/missing.png)')
        with self.assertRaises(ValueError):builder.build(self.root)
        self.assertEqual((self.root/'docs/index.html').read_text(),before)
    def test_duplicate_slug_fails(self):
        p=self.add();p.write_text(p.read_text().replace('slug: 002-test','slug: 001-harmonics-and-timbre'))
        with self.assertRaisesRegex(ValueError,'Duplicate'):builder.build(self.root)
    def test_video_table_cover_and_component_validation(self):
        self.add('cover: media/init-patch.png\ncover_alt: Тестовая обложка\n',body='## Пример\n\n| A | B |\n| --- | --- |\n| 1 | 2 |\n\n::: video\nsrc: https://example.com/clip.mp4\ntitle: Тест\nposter: media/init-patch.png\n:::')
        builder.build(self.root)
        page=(self.root/'docs/lessons/002-test.html').read_text()
        self.assertIn('<video controls preload="metadata" playsinline',page)
        self.assertIn('class="table-scroll"',page)
        self.assertNotIn('autoplay',page)
        with self.assertRaisesRegex(ValueError,'Unknown interactive'):
            builder.render_body('::: interactive unknown\n:::',self.root)
    def test_component_directives_in_code_are_not_executed(self):
        result,scripts=builder.render_body('```markdown\n::: interactive unknown\n:::\n```',self.root)
        self.assertIn('<code',result);self.assertEqual(scripts,[])
    def test_existing_article_cannot_be_silently_removed(self):
        (self.root/'content/articles/001-harmonics-and-timbre.md').unlink();self.add()
        with self.assertRaisesRegex(ValueError,'Existing article'):builder.build(self.root)

if __name__=='__main__':unittest.main()
