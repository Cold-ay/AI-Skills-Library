import json
import unittest

import skills


class WritingExcelReview(unittest.TestCase):
    def test_new_entries_match_dated_repo_and_file_observations(self):
        rows = {row['id']: row for row in skills.catalogue()}
        for name in ('copy-editing','doc-coauthoring','content-research-writer','xlsx','audit-xls'):
            row = rows[name]
            observed = json.loads((skills.ROOT / row['stars_evidence']).read_bytes())
            self.assertEqual((row['repo'], row['stars'], row['commit'], row['observed_at']),
                             (observed['repo'], observed['stars'], observed['commit'], observed['observed_at']))
            self.assertTrue(row['source'].endswith('/' + row['commit'] + '/' + row['path'] + '/SKILL.md'))
            files = {item['path']: item['blob'] for item in observed['skills'][row['path']]}
            for item in row['files']:
                self.assertEqual(files[row['path'] + '/' + item['path']], item['blob'])
            self.assertFalse(row['codex']['runtime_tested'])
            if row['installable']:
                self.assertEqual(len(row['files']), len(files))
                self.assertTrue(row['license_files'])
                self.assertTrue(all(item in observed['documents'] for item in row['license_files']))

    def test_installation_scope_and_report_sources(self):
        base = skills.ROOT / 'reports'
        proof = json.loads((base / 'evidence/2026-12-08/codex-discovery.json').read_bytes())
        self.assertEqual(proof['found'], ['audit-xls','copy-editing'])
        self.assertEqual(proof['agent_tasks_run'], 0)
        name = '2026-12-08-writing-excel.md'
        en = (base / name).read_text()
        for row in skills.catalogue():
            if row['observed_at'].startswith('2026-12-08'):
                self.assertIn(row['source'], en)
                self.assertEqual(row['installable'], row['id'] in proof['found'])
        self.assertIn('330', en)
