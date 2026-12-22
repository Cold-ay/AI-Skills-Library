import importlib.util
from pathlib import Path
import unittest
import hashlib
import json
import shutil
import tempfile
from unittest.mock import patch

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
    def test_publish_new_skill_and_report_from_english_sources_alone(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            shutil.copytree(site.HERE / 'dist', root / 'site/dist')
            for path in ('catalog/star-history.json', 'docs/MCP.md'):
                (root / path).parent.mkdir()
                shutil.copyfile(site.ROOT / path, root / path)
            skill = json.loads((site.ROOT / 'catalog/skills.json').read_text())[0]
            skill.update(id='sample-new-skill', invocation='sample-new-skill', summary='A new English description.')
            (root / 'catalog/skills.json').write_text(json.dumps([skill]))
            (root / 'reports').mkdir()
            source = '# New review\n\nA new finding.'
            (root / 'reports/2026-12-08-example.md').write_text(source)
            with patch.object(site, 'ROOT', root), patch.object(site, 'HERE', root / 'site'):
                site.build()
            script = (root / 'site/dist/data.js').read_text()
            data = json.loads(script.removeprefix('window.AI_SKILL_LIBRARY = ').strip().removesuffix(';'))
            self.assertEqual(data['skills'], [skill])
            self.assertEqual(data['posts'][0]['markdown'], source)
            self.assertNotIn('readingNotes', data)

    def test_asset_versions_match_content(self):
        site.build();html=(site.HERE/'dist/index.html').read_text()
        for name in ('style.css','data.js','library-ui.js','browser-import.js','star-tracker.js','app.js'):
            digest=hashlib.sha256((site.HERE/'dist'/name).read_bytes()).hexdigest()[:12]
            self.assertIn(name+'?v='+digest,html)
    def test_no_recurring_report_workflow(self):
        self.assertFalse((site.ROOT/'docs/workflows/weekly.yml').exists())
        for path in (site.ROOT/'.github/workflows').glob('*.yml'):
            if path.name == 'update-stars.yml':
                self.assertNotIn('report.py', path.read_text())
                continue
            self.assertNotIn('schedule:',path.read_text())

if __name__=='__main__':unittest.main()
