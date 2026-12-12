import importlib.util,json,shutil,tempfile,unittest
from pathlib import Path
BASE=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('builder',BASE/'build.py');builder=importlib.util.module_from_spec(spec);spec.loader.exec_module(builder)
class PublishingTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)
  for folder in ('static','templates','components','content'):shutil.copytree(BASE/folder,self.root/folder)
  shutil.copy(BASE/'site.json',self.root/'site.json')
 def tearDown(self):self.tmp.cleanup()
 def add(self,lang,draft=False,body='## Test\n\nTemporary test only.'):
  path=self.root/f'content/articles/{lang}/003-test.md'
  path.write_text(f"---\nnumber: 3\nslug: 003-test\nlang: {lang}\ntitle: Test\ndate: '2026-12-12'\ncategory: Test\nsummary: Temporary test\ndraft: {str(draft).lower()}\nsources:\n  - title: Source\n    url: https://example.com/\n---\n"+body)
  return path
 def test_bilingual_pages_and_legacy_redirect(self):
  self.assertEqual(len(builder.build(self.root)),4)
  for lang in ('ru','en'):
   for slug in ('001-what-is-sound','002-harmonics-and-timbre'):
    page=(self.root/f'docs/{lang}/lessons/{slug}.html').read_text();self.assertIn(f'<html lang="{lang}"',page);self.assertIn('property="og:image"',page);self.assertIn('hreflang="en"',page);self.assertIn('hreflang="ru"',page)
  old=(self.root/'docs/lessons/001-harmonics-and-timbre.html').read_text();self.assertIn('http-equiv="refresh"',old);self.assertIn('002-harmonics-and-timbre.html',old)
  page=(self.root/'docs/ru/lessons/002-harmonics-and-timbre.html').read_text();self.assertEqual(page.count('<audio '),3);self.assertIn('../../media/001-saw.wav',page)
 def test_new_markdown_updates_catalog_navigation_share(self):
  for lang in ('ru','en'):self.add(lang)
  builder.build(self.root)
  for lang in ('ru','en'):
   self.assertEqual(len(json.loads((self.root/f'docs/{lang}/articles.json').read_text())),3)
   self.assertIn('003-test.html',(self.root/f'docs/{lang}/lessons/002-harmonics-and-timbre.html').read_text())
   kit=json.loads((self.root/f'docs/{lang}/share/003-test.json').read_text());self.assertIn(kit['url'],kit['text']);self.assertIsNone(kit['cover_url'])
 def test_missing_translation_rejected(self):
  self.add('ru')
  with self.assertRaisesRegex(ValueError,'paired'):builder.build(self.root)
 def test_drafts_do_not_publish(self):
  self.add('ru',True);builder.build(self.root);self.assertFalse((self.root/'docs/ru/lessons/003-test.html').exists())
 def test_cache_version_changes(self):
  builder.build(self.root);before=(self.root/'docs/index.html').read_text();p=self.root/'static/assets/lab-engine.js';p.write_text(p.read_text()+'\n// cache test');builder.build(self.root);self.assertNotEqual(before,(self.root/'docs/index.html').read_text());self.assertIn('lab-engine.js?v=',(self.root/'docs/assets/labs.js').read_text())
 def test_unknown_glossary_and_component_fail(self):
  with self.assertRaisesRegex(ValueError,'glossary'):builder.render_body('[Unknown](glossary:no-term)',self.root)
  with self.assertRaisesRegex(ValueError,'Unknown interactive'):builder.render_body('::: interactive missing\n:::',self.root)
 def test_fenced_directive_is_not_executed(self):
  body,scripts=builder.render_body('```markdown\n::: interactive missing\n:::\n```',self.root);self.assertIn('<code',body);self.assertEqual(scripts,[])
 def test_missing_media_preserves_previous_build(self):
  builder.build(self.root);before=(self.root/'docs/index.html').read_text()
  for lang in ('ru','en'):self.add(lang,body='![Test](media/missing.svg)')
  with self.assertRaises(ValueError):builder.build(self.root)
  self.assertEqual(before,(self.root/'docs/index.html').read_text())
 def test_video_table(self):
  body,scripts=builder.render_body('::: video\nsrc: https://example.com/video.mp4\ntitle: Test\nposter: media/init-patch.png\n:::\n\n| A | B |\n|---|---|\n| 1 | 2 |',self.root,'en');self.assertIn('playsinline',body);self.assertIn('table-scroll',body);self.assertNotIn('autoplay',body)
 def test_sequence_cannot_be_removed(self):
  for lang in ('ru','en'):(self.root/f'content/articles/{lang}/001-what-is-sound.md').unlink()
  with self.assertRaisesRegex(ValueError,'Existing lessons'):builder.build(self.root)
if __name__=='__main__':unittest.main()
