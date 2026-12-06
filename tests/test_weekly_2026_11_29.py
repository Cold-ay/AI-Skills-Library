"""2026-11-29 weekly includes, categories, and static-reviewed recipes."""
import json
import unittest

import bundles
import skills


class Weekly20261129Tests(unittest.TestCase):
    def setUp(self):
        self.entries = {e['id']: e for e in skills.catalogue()}
        self.packs = {b['id']: b for b in bundles.combinations()}
        self.evidence = skills.ROOT / 'reports/evidence/2026-11-29'

    def test_five_includes_match_findings_pins(self):
        expect = {
            'socratic-tutor': ('education-tutoring', 'janestreet/agent_skills', '469868f4489cbdbe178c775a0af05bb6bef63689', 12196, 'unknown', True),
            'review-animations': ('website-ui', 'emilkowalski/skills', '64eb3deb9a5fbfa041faf783e0bc3fd635872e9c', 60935, 'unknown', True),
            'animate': ('website-ui', 'emilkowalski/skills', '64eb3deb9a5fbfa041faf783e0bc3fd635872e9c', 60935, 'unknown', True),
            'diagram-design': ('diagrams-visualization', 'cathrynlavery/diagram-design', '795eec47fd376e5dda0b9e056a49520060cd2f13', 74951, 'upstream-claimed', False),
            'nestjs': ('coding', 'nestjs/agent-skills', 'bbcc011bd4b90fa5d7408a0e9966ea8c4eaf09f2', 170, 'upstream-claimed', False),
        }
        # The 2026-12-06 land grew the live catalogue. Exact totals live in test_weekly_2026_12_06.
        self.assertGreaterEqual(len(skills.catalogue()), 67)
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
            self.assertIn('2026-11-29', entry['observed_at'])

    def test_packaged_files_are_the_pinned_reading_sets(self):
        self.assertEqual(self.entries['socratic-tutor']['files'], [
            {'path': 'SKILL.md', 'blob': '93bb7befeb73c41b4354175f9ef765547d4f3506'}])
        self.assertEqual([f['path'] for f in self.entries['review-animations']['files']], ['SKILL.md', 'STANDARDS.md'])
        self.assertEqual(self.entries['review-animations']['files'][1]['blob'], '065db58d4331a93c8efe4ea4e9b5f62b599527dc')
        self.assertEqual([f['path'] for f in self.entries['animate']['files']], ['SKILL.md', 'RECIPES.md'])
        self.assertEqual(self.entries['animate']['files'][1]['blob'], '20bc376c15b16541b1e45c94b60b23d73ab59656')
        nest = self.entries['nestjs']['files']
        self.assertEqual([f['path'] for f in nest], ['SKILL.md', 'references/docs-map.md'])
        self.assertEqual(nest[0]['blob'], '52cd3a5eb4b5006715123c5e209f97bef9fd9ae9')
        diagram = self.entries['diagram-design']
        self.assertTrue(all(f['path'] == 'SKILL.md' or f['path'].startswith(('references/', 'assets/')) for f in diagram['files']))
        self.assertFalse(any('scripts/' in f['path'] or f['path'].endswith('.py') for f in diagram['files']))
        self.assertEqual(diagram['files'][0]['blob'] if diagram['files'][0]['path'] == 'SKILL.md' else next(f['blob'] for f in diagram['files'] if f['path'] == 'SKILL.md'), '3b41b0f61db73b0e0a4505439b827bb2cd412e51')
        notice_paths = {f['path'] for f in diagram['license_files']}
        self.assertEqual(notice_paths, {'LICENSE', 'THIRD_PARTY_LICENSES.md'})
        evidence = json.loads((self.evidence / 'cathrynlavery--diagram-design.json').read_text())
        self.assertEqual(len(diagram['files']), len(evidence['documentation_files']))
        self.assertGreater(len(evidence['skill_scripts_not_packaged']), 0)
        self.assertGreater(len(evidence['root_scripts_not_packaged']), 0)
        self.assertIn('Copyright (c) 2026 Jane Street Group, LLC', self.entries['socratic-tutor']['requirements'])
        self.assertIn('Copyright (c) 2026 Emil Kowalski', self.entries['animate']['requirements'])
        self.assertIn('Copyright (c) 2025 Cathryn Lavery', diagram['requirements'])
        self.assertIn('Copyright (c) 2026-present Kamil Mysliwiec', self.entries['nestjs']['requirements'])
        self.assertIn('education-tutoring', skills.CATEGORIES)
        self.assertIn('diagrams-visualization', skills.CATEGORIES)
        self.assertIn("'education-tutoring':'Education & tutoring'", (skills.ROOT / 'site/dist/app.js').read_text())
        self.assertIn("'diagrams-visualization':'Diagrams & visualization'", (skills.ROOT / 'site/dist/app.js').read_text())

    def test_four_recipes_stay_unbundled_and_prior_combinations_remain(self):
        prior = {
            'react-motion', 'industrial-motion', 'article-to-presentation', 'evidence-to-article',
            'clear-website-interactions', 'website-interaction-qa', 'evidence-led-coding',
        }
        self.assertTrue(prior.issubset(self.packs))
        # The 2026-12-06 land added three recipes. Exact totals live in test_weekly_2026_12_06.
        self.assertGreaterEqual(len(self.packs), 30)
        recipes = {
            'motion-craft-loop': ['animate', 'review-animations'],
            'interaction-spec-to-motion': ['microinteractions', 'animate'],
            'prd-to-editorial-diagrams': ['deliver-prd', 'diagram-design'],
            'nestjs-then-verify': ['nestjs', 'verification-before-completion'],
        }
        for ident, members in recipes.items():
            pack = self.packs[ident]
            self.assertEqual(pack['skills'], members)
            self.assertFalse(pack['downloadable'])
            self.assertIn('Static-reviewed only', pack['compatibility'])
        self.assertNotIn('socratic-tutor', {skill for pack in self.packs.values() for skill in pack['skills']})
        self.assertNotIn('planning-with-files', self.entries)
        report = (skills.ROOT / 'reports/2026-11-29-weekly.md').read_text()
        self.assertIn('motion-craft-loop', report)
        self.assertIn('no earlier snapshot', report)
        self.assertNotIn('no new combinations', report.lower())


if __name__ == '__main__':
    unittest.main()
