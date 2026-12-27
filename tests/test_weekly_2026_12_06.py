"""2026-12-06 weekly includes, planning-specs, and static-reviewed recipes."""
import json
import unittest

import bundles
import skills


class Weekly20261206Tests(unittest.TestCase):
    def setUp(self):
        self.entries = {e['id']: e for e in skills.catalogue()}
        self.packs = {b['id']: b for b in bundles.combinations()}
        self.evidence = skills.ROOT / 'reports/evidence/2026-12-06'

    def test_four_includes_match_findings_pins(self):
        expect = {
            'make-interfaces-feel-better': ('website-ui', 'jakubkrehel/make-interfaces-feel-better', '7e2fab591128e6d41fa03e04f4a4926136c0b3cf', 4476, 'unknown', True),
            'file-pr': ('coding', 't3dotgg/tstack', '1a1d7b076a633d31a33b2f3b984b7f9a9351246d', 4543, 'upstream-claimed', True),
            'grilling': ('planning-specs', 'mattpocock/skills', 'f72828b1963140a33111a18bb3c4c64ebac305bc', 340513, 'upstream-claimed', True),
            'simple-english': ('writing-communication', 'AminBlg/SimpleEnglish', '300432a9e4c473229a7049ab61b8ca2522d9214c', 4811, 'upstream-claimed', True),
        }
        self.assertEqual(sum(e['observed_at'][:10] <= '2026-12-06' for e in self.entries.values()), 71)
        self.assertEqual(len({e['category'] for e in self.entries.values() if e['observed_at'][:10] <= '2026-12-06'}), 17)
        self.assertIn('planning-specs', skills.CATEGORIES)
        self.assertEqual({e['category'] for e in skills.catalogue()}, skills.CATEGORIES)
        for ident, (category, repo, commit, stars, status, installable) in expect.items():
            entry = self.entries[ident]
            self.assertEqual(entry['category'], category)
            self.assertEqual(entry['repo'], repo)
            self.assertEqual(entry['commit'], commit)
            self.assertEqual(entry['stars'], stars)
            self.assertEqual(entry['codex']['status'], status)
            self.assertIs(entry['codex']['runtime_tested'], False)
            self.assertEqual(entry['license']['spdx_id'], 'MIT')
            self.assertIs(entry['installable'], installable)
            self.assertEqual(entry['license_files'][0]['path'], 'LICENSE')
            self.assertIn('2026-12-06', entry['observed_at'])
        app = (skills.ROOT / 'site/dist/app.js').read_text()
        self.assertIn("'planning-specs':'Planning & specs'", app)
        self.assertIn("'planning-specs':'Planning'", app)

    def test_packaged_files_are_the_pinned_reading_sets(self):
        polish = self.entries['make-interfaces-feel-better']
        self.assertEqual([f['path'] for f in polish['files']], [
            'SKILL.md', 'animations.md', 'icons.md', 'performance.md', 'surfaces.md', 'typography.md', 'agents/openai.yaml'])
        self.assertEqual(polish['files'][0]['blob'], 'e47b87b369396655fa6bea7240c17f108ea494d5')
        self.assertEqual(polish['license_files'][0]['blob'], '6a067e906e1346e640a0cda6ed37c5fb793104e4')
        self.assertIn('Copyright (c) 2026 Jakub Krehel', polish['requirements'])

        filed = self.entries['file-pr']
        self.assertEqual(filed['files'], [{'path': 'SKILL.md', 'blob': '322710527cce9e65535d236294ef62da481fcbf5'}])
        self.assertIn('real, non-draft', filed['requirements'])
        self.assertIn('only when the user asks', filed['requirements'])
        self.assertIn('gh api repos/<owner>/<repo>/pulls', filed['requirements'])
        self.assertIn('Copyright (c) 2026 Theo Browne', filed['requirements'])
        self.assertNotIn('full-send', ''.join(f['path'] for f in filed['files']))

        grilling = self.entries['grilling']
        self.assertEqual([f['path'] for f in grilling['files']], ['SKILL.md', 'agents/openai.yaml'])
        self.assertEqual(grilling['files'][0]['blob'], '692b3210bcb2cfc964038c543634898fd20fe0ae')
        self.assertTrue(all('..' not in f['path'] for f in grilling['files']))
        self.assertIn('SKILL.md', {f['path'] for f in grilling['files']})
        self.assertIn('grill-me', grilling['requirements'])
        self.assertIn('3947ff9c4ad980d14fc07fccbf659d47c114e81d', grilling['requirements'])
        self.assertIn('4d6fb0c746c5d21364dce5d0cf8c51eab9712e7b', grilling['requirements'])
        self.assertIn('Copyright (c) 2026 Matt Pocock', grilling['requirements'])
        self.assertIn('planning-specs', grilling['requirements'])
        evidence = json.loads((self.evidence / 'mattpocock--skills.json').read_text())
        self.assertEqual(evidence['grill_me'][0]['blob'], '3947ff9c4ad980d14fc07fccbf659d47c114e81d')
        self.assertEqual(evidence['grill_me'][1]['blob'], '4d6fb0c746c5d21364dce5d0cf8c51eab9712e7b')

        plain = self.entries['simple-english']
        self.assertEqual([f['path'] for f in plain['files']], [
            'SKILL.md', 'references/rule-catalog.md', 'references/strict-vocabulary.md', 'references/use-cases.md', 'references/word-swaps.md'])
        self.assertEqual(plain['files'][0]['blob'], 'ac85b28d6a8ab3b946a4f11c29ef056ee4c61df2')
        self.assertFalse(any(f['path'].startswith(('src/', 'output-styles/')) for f in plain['files']))
        self.assertIn('separate install', plain['requirements'])
        self.assertIn('not shipped', plain['requirements'])
        self.assertIn('chat-reply', plain['requirements'])
        self.assertIn('marketing copy', plain['requirements'])
        self.assertIn('Copyright (c) 2026 AminBlg', plain['requirements'])
        self.assertNotIn('95%', plain['requirements'])
        self.assertNotIn('−95', plain['requirements'])

    def test_existing_pins_and_stars_were_not_rewritten(self):
        preserved = {
            'systematic-debugging': 'bb92a77741419a4ab5f06e711a283343f1ada0c3',
            'taste-skill': '63aba5f43b5056758b15bbe7d683da8c86a7a7ad',
            'hallmark': '13ac0ec7e148655948100b6396439e481361d690',
            'remotion-best-practices': '039e8a2fc78b67efc228d5645367838b85818a1c',
            'handoff': '5beb35b040e3de97e54fa9e386d7e42d15c295c2',
            'tdd': '5beb35b040e3de97e54fa9e386d7e42d15c295c2',
            'diagnosing-bugs': '5beb35b040e3de97e54fa9e386d7e42d15c295c2',
        }
        for ident, commit in preserved.items():
            self.assertEqual(self.entries[ident]['commit'], commit)
        self.assertEqual(self.entries['handoff']['stars'], 300066)
        self.assertEqual(self.entries['handoff']['observed_at'], '2026-10-22')

    def test_three_recipes_stay_unbundled_and_prior_packs_remain(self):
        downloadable = {'react-motion', 'industrial-motion', 'article-to-presentation', 'evidence-to-article', 'clear-website-interactions'}
        # Later lands may add packs. The 2026-12-06 downloadable set stays present.
        self.assertTrue(downloadable.issubset({ident for ident, pack in self.packs.items() if pack['downloadable']}))
        # The 2026-12-27 combinations land added five workflows. Exact totals live in test_weekly_2026_12_27.
        self.assertGreaterEqual(len(self.packs), 33)
        recipes = {
            'grill-to-prd': ['grilling', 'deliver-prd'],
            'verify-then-file-pr': ['verification-before-completion', 'file-pr'],
            'interaction-spec-to-polish-review': ['microinteractions', 'make-interfaces-feel-better'],
        }
        for ident, members in recipes.items():
            pack = self.packs[ident]
            self.assertEqual(pack['skills'], members)
            self.assertFalse(pack['downloadable'])
            self.assertNotIn('category', pack)
            self.assertIn('Static-reviewed only', pack['compatibility'])
        verify = self.packs['verify-then-file-pr']
        self.assertIn('Required for stage 2', verify['requirements'])
        self.assertIn('gh api repos/<owner>/<repo>/pulls', verify['requirements'])
        self.assertIn('real, non-draft', verify['requirements'])
        grill = self.packs['grill-to-prd']
        self.assertIn('planning-specs', grill['requirements'])
        self.assertIn('optional-degraded', grill['requirements'])
        polish = self.packs['interaction-spec-to-polish-review']
        self.assertIn('review-animations', polish['conflicts'])
        self.assertNotIn('review-animations', polish['skills'])
        led = self.packs['evidence-led-coding']
        self.assertEqual(led['skills'][:3], ['test-driven-development', 'receiving-code-review', 'verification-before-completion'])
        self.assertEqual(led['skills'][3], 'file-pr')
        self.assertEqual(led['stages'][3]['skill'], 'file-pr')
        self.assertIn('Optional', led['stages'][3]['title'])
        self.assertIn('not a prerequisite of this combo', led['requirements'])
        self.assertFalse(led['downloadable'])
        members = {skill for pack in self.packs.values() for skill in pack['skills']}
        self.assertNotIn('simple-english', members)
        self.assertIn('grilling', self.packs['grill-to-prd']['skills'])
        self.assertEqual(self.entries['grilling']['category'], 'planning-specs')
        report = (skills.ROOT / 'reports/2026-12-06-weekly.md').read_text()
        self.assertIn('planning-specs', report)
        self.assertIn('last30days', report)
        self.assertIn('systematic-debugging', report)
        self.assertIn('simple-english stays solo', report)
        self.assertIn('review-animations', report)
        self.assertNotIn('no new combinations', report.lower())


if __name__ == '__main__':
    unittest.main()
