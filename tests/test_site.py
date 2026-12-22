import importlib.util
from pathlib import Path
import unittest
import hashlib
import json

spec=importlib.util.spec_from_file_location('site_builder',Path(__file__).resolve().parents[1]/'site/build.py')
site=importlib.util.module_from_spec(spec);spec.loader.exec_module(site)

class SiteTests(unittest.TestCase):
    def test_raw_html_and_javascript_are_escaped(self):
        text=site.markdown('<script>alert(1)</script>\n\n[click](javascript:evil)')
        self.assertNotIn('<script>',text);self.assertNotIn('href="javascript:',text)
        self.assertIn('&lt;script&gt;',text)
    def test_links_and_tables(self):
        text=site.markdown('| Source | Status |\n|---|---|\n| [GitHub](https://github.com) | unknown |')
        self.assertIn('<table>',text);self.assertIn('rel="noopener noreferrer"',text)
        self.assertIn('<th scope="col">Source</th>',text)
    def test_code_is_not_interpreted(self):
        text=site.markdown('```html\n<img src=x onerror=alert(1)>\n```')
        self.assertIn('&lt;img',text);self.assertNotIn('<img',text)
    def test_reports_and_skills_are_built_from_repository(self):
        posts=site.build()
        self.assertEqual(len(posts),len(list((site.ROOT/'reports').glob('*.md'))))
        self.assertTrue(any(p['slug']=='2026-10-21-video-review' for p in posts))
        by={p['slug']:p for p in posts}
        self.assertEqual(by['2026-10-21']['category'],'Discovery')
        self.assertIn('preserved discovery snapshot',by['2026-10-21']['excerpt'])
        self.assertEqual(by['2026-10-21-weekly']['category'],'Discovery')
        self.assertIn('humanizer',by['2026-10-21-weekly']['excerpt'])
        self.assertNotEqual(by['2026-10-21']['excerpt'],by['2026-10-21-weekly']['excerpt'])
        self.assertTrue((site.HERE/'dist/data.js').read_text().startswith('window.AI_SKILL_LIBRARY = '))
    def test_asset_versions_match_content(self):
        site.build();html=(site.HERE/'dist/index.html').read_text()
        for name in ('style.css','data.js','library-ui.js','star-tracker.js','app.js','ask-library.js'):
            digest=hashlib.sha256((site.HERE/'dist'/name).read_bytes()).hexdigest()[:12]
            self.assertIn(name+'?v='+digest,html)
    def test_deployment_stays_read_only(self):
        config = json.loads((site.ROOT / 'vercel.json').read_text())
        self.assertEqual(config['outputDirectory'], 'site/dist')
        self.assertEqual((config['installCommand'], config['buildCommand']), ('', ''))
        self.assertFalse({'functions', 'rewrites', 'routes', 'builds'} & config.keys())
        self.assertFalse((site.ROOT / 'api').exists())
        headers = {h['key'].lower(): h['value'] for rule in config['headers']
                   if rule['source'] == '/(.*)' for h in rule['headers']}
        self.assertIn("form-action 'none'", headers['content-security-policy'].split('; '))
        dist = site.HERE / 'dist'
        html = (dist / 'index.html').read_text()
        self.assertIn('data-catalogue="read-only"', html)
        self.assertIn('id="ask-task"', html)
        for item in ('draft-form', 'ask-edit-form', 'project-import-start', 'browser-import.js'):
            self.assertNotIn(item, html)
        self.assertFalse((dist / 'browser-import.js').exists())
        for script in dist.glob('*.js'):
            if script.name == 'data.js':
                continue  # Documentation and examples are inert catalogue data.
            content = script.read_text()
            for marker in ('/api/ask', 'showDirectoryPicker', 'localStorage.setItem'):
                self.assertNotIn(marker, content, script.name)
        self.assertNotIn('fetch(', (dist / 'ask-library.js').read_text())

    def test_no_recurring_report_workflow(self):
        self.assertFalse((site.ROOT/'docs/workflows/weekly.yml').exists())
        for path in (site.ROOT/'.github/workflows').glob('*.yml'):
            if path.name == 'update-stars.yml':
                self.assertNotIn('report.py', path.read_text())
                continue
            self.assertNotIn('schedule:',path.read_text())

if __name__=='__main__':unittest.main()
