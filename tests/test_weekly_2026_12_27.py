"""2026-12-27 weekly includes and three new categories."""
import json
import unittest

import bundles
import skills


class Weekly20261227Tests(unittest.TestCase):
    def setUp(self):
        self.entries = {e['id']: e for e in skills.catalogue()}
        self.packs = {b['id']: b for b in bundles.combinations()}
        self.evidence = skills.ROOT / 'reports/evidence/2026-12-27'

    def test_five_includes_match_findings_pins(self):
        expect = {
            'security-audit': ('security', 'cloudflare/security-audit-skill', 'ff8913ca900023b4b50b7d0db54fb9c321d7d29f', 90413, 'upstream-claimed', True),
            'icon-design': ('website-ui', 'Jaksenc/icon-design', 'da41f91f2d72e467571eb4332a8c0d113279b795', 1156, 'upstream-claimed', True),
            'threejs-cinematic-scenes': ('3d-creative-coding', 'michaelheina/threejs-cinematic-skill-for-agents', '97cabb3a2703d4793ac7ae94aba950fd8318267a', 447, 'upstream-claimed', True),
            'terrashark': ('infrastructure-devops', 'LukasNiessen/terrashark', '21f2c18b912818b6a8e2b7bdbf25a275ecb894b1', 533, 'upstream-claimed', True),
            'gamedev-craft-audit': ('game-development', 'ndragun92/gamedev-craft', '7a85bc13fb0fb1f7b204b708a34e40b99a67e4a5', 434, 'upstream-claimed', True),
        }
        self.assertEqual(len(self.entries), 81)
        self.assertEqual({e['category'] for e in skills.catalogue()}, skills.CATEGORIES)
        self.assertIn('security', skills.CATEGORIES)
        self.assertIn('infrastructure-devops', skills.CATEGORIES)
        self.assertIn('3d-creative-coding', skills.CATEGORIES)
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
            self.assertIn('2026-12-27', entry['observed_at'])
            evidence = json.loads((skills.ROOT / entry['stars_evidence']).read_text())
            self.assertEqual(evidence['stars'], stars)
            self.assertEqual(evidence['commit'], commit)
            files = {item['path']: item['blob'] for item in evidence['skill_blobs']}
            for item in entry['files']:
                self.assertEqual(files[item['path']], item['blob'])
            self.assertEqual(entry['license_files'][0]['blob'], evidence['license_files'][0]['blob'])
        app = (skills.ROOT / 'site/dist/app.js').read_text()
        self.assertIn("'security':'Security'", app)
        self.assertIn("'infrastructure-devops':'Infrastructure & DevOps'", app)
        self.assertIn("'3d-creative-coding':'3D & creative coding'", app)
        self.assertIn("'infrastructure-devops':'DevOps'", app)
        self.assertIn("'3d-creative-coding':'3D'", app)

    def test_risks_licenses_and_packaged_scope(self):
        audit = self.entries['security-audit']
        self.assertEqual(audit['files'][0]['path'] if audit['files'][0]['path']=='SKILL.md' else next(f['path'] for f in audit['files'] if f['path']=='SKILL.md'), 'SKILL.md')
        self.assertEqual(next(f['blob'] for f in audit['files'] if f['path']=='SKILL.md'), 'da5b0432f42bb1fdf5beb244ec334fe1837c2e2e')
        self.assertEqual(audit['license_files'][0]['blob'], '6dbc9ecb3a5b9080e95b962869e8c7ab16cfdc20')
        self.assertTrue(any(f['path'].endswith('.cjs') for f in audit['files']))
        self.assertIn('delegate/run-agents.cjs', {f['path'] for f in audit['files']})
        self.assertIn('container', audit['requirements'])
        self.assertIn('environment variables', audit['requirements'])
        self.assertIn('danger-full-access', audit['requirements'])
        self.assertIn('Copyright (c) 2025-2026 Cloudflare, Inc.', audit['requirements'])

        icons = self.entries['icon-design']
        self.assertEqual(next(f['blob'] for f in icons['files'] if f['path']=='SKILL.md'), '17a35416486b27447a162964c91332da4b0381cf')
        self.assertIn('scripts/icon_tool.py', {f['path'] for f in icons['files']})
        self.assertFalse(any(f['path'].startswith('.githooks/') for f in icons['files']))
        self.assertIn('Copyright (c) 2026 Jaksen', icons['requirements'])

        scene = self.entries['threejs-cinematic-scenes']
        self.assertEqual(len(scene['files']), 12)
        self.assertTrue(all(f['path']=='SKILL.md' or f['path'].startswith('references/') for f in scene['files']))
        self.assertEqual(next(f['blob'] for f in scene['files'] if f['path']=='SKILL.md'), 'c023fd860e721a22c74c45930ca1cfab666c1f8a')
        self.assertIn('Copyright (c) 2026 Michael Heina', scene['requirements'])

        terra = self.entries['terrashark']
        self.assertEqual(terra['path'], '.')
        self.assertTrue(all(f['path']=='SKILL.md' or f['path'].startswith('references/') for f in terra['files']))
        self.assertFalse(any(f['path'].startswith('docs/') for f in terra['files']))
        self.assertEqual(next(f['blob'] for f in terra['files'] if f['path']=='SKILL.md'), '108c4e8762f42514fd31e67540b587d90d61b7f2')
        self.assertIn('2026-09-13', terra['requirements'])
        self.assertIn('Copyright 2025 Lukas Niessen', terra['requirements'])

        game = self.entries['gamedev-craft-audit']
        self.assertEqual(game['files'], [{'path': 'SKILL.md', 'blob': '82f77b6ca8f7c894ecc93cb4680325bdf0ef2b70'}])
        self.assertEqual(game['license_files'][0]['blob'], '6d72105d8997f793e92aa86d525fb0682f135f9d')
        self.assertIn('assets/', game['requirements'])
        self.assertIn('excluded from the MIT license', game['requirements'])
        self.assertNotIn('assets/', ''.join(f['path'] for f in game['files']))
        evidence = json.loads((self.evidence / 'ndragun92--gamedev-craft.json').read_text())
        self.assertTrue(any(item['path'].startswith('assets/') for item in evidence['not_packaged']))

    def test_existing_pins_stars_and_combinations_were_not_rewritten(self):
        preserved = {
            'systematic-debugging': ('bb92a77741419a4ab5f06e711a283343f1ada0c3', None),
            'handoff': ('5beb35b040e3de97e54fa9e386d7e42d15c295c2', 300066),
            'remotion-best-practices': ('039e8a2fc78b67efc228d5645367838b85818a1c', 5431),
            'grilling': ('f72828b1963140a33111a18bb3c4c64ebac305bc', 340513),
        }
        for ident, (commit, stars) in preserved.items():
            self.assertEqual(self.entries[ident]['commit'], commit)
            if stars is not None:
                self.assertEqual(self.entries[ident]['stars'], stars)
        self.assertEqual(self.entries['handoff']['observed_at'], '2026-10-22')
        self.assertIsNone(self.entries['remotion-best-practices']['license'])
        prior_downloadable = {'react-motion', 'industrial-motion', 'article-to-presentation', 'evidence-to-article', 'clear-website-interactions'}
        downloadable = prior_downloadable | {'godot-2d-audit-fix', 'polish-findings-to-icon-fix'}
        self.assertEqual({ident for ident, pack in self.packs.items() if pack['downloadable']}, downloadable)
        self.assertEqual(len(self.packs), 38)
        self.assertEqual(sum(1 for pack in self.packs.values() if not pack['downloadable']), 31)
        report = (skills.ROOT / 'reports/2026-12-27-weekly.md').read_text()
        self.assertIn('security-audit', report)
        self.assertIn('terrashark', report)
        self.assertIn('gamedev-craft-audit', report)
        self.assertIn('license watch', report.lower())
        self.assertIn('remotion-dev/skills', report)
        self.assertIn('2026-09-13', report)
        self.assertIn('container', report)
        self.assertIn('38 combinations', report)
        self.assertIn('article-to-presentation', report)

    def test_five_combinations_are_static_reviewed_and_prior_records_remain(self):
        recipes = {
            'nestjs-security-diff-review': ['nestjs', 'security-audit'],
            'terraform-change-to-pr': ['terrashark', 'file-pr'],
            'workbook-build-then-audit': ['xlsx', 'audit-xls'],
        }
        packs = {
            'godot-2d-audit-fix': ['gamedev-craft-audit', '2d-essentials'],
            'polish-findings-to-icon-fix': ['make-interfaces-feel-better', 'icon-design'],
        }
        for ident, members in {**recipes, **packs}.items():
            pack = self.packs[ident]
            self.assertEqual(pack['skills'], members)
            self.assertNotIn('category', pack)
            self.assertIn('Static-reviewed only', pack['compatibility'])
            self.assertNotIn('runtime_tested', pack)
            self.assertNotIn('Codex-supported', pack['compatibility'])
        for ident, members in recipes.items():
            self.assertFalse(self.packs[ident]['downloadable'])
            self.assertEqual(self.packs[ident]['licenses'], {})
        for ident, members in packs.items():
            self.assertTrue(self.packs[ident]['downloadable'])
            for member in members:
                self.assertEqual(self.packs[ident]['licenses'][member]['path'], 'LICENSE')
                self.assertRegex(self.packs[ident]['licenses'][member]['blob'], r'^[0-9a-f]{40}$')
        godot = self.packs['godot-2d-audit-fix']
        self.assertEqual(godot['licenses']['gamedev-craft-audit']['blob'], '6d72105d8997f793e92aa86d525fb0682f135f9d')
        self.assertEqual(godot['licenses']['2d-essentials']['blob'], 'f5058316879cd83ed9ee5eec4cb1a180479ffa38')
        self.assertIn('assets/', godot['requirements'])
        self.assertIn('tools/install.py', godot['requirements'])
        self.assertEqual(godot['stages'][2]['skill'], 'gamedev-craft-audit')
        self.assertIn('Optional', godot['stages'][2]['title'])
        icons = self.packs['polish-findings-to-icon-fix']
        self.assertEqual(icons['licenses']['make-interfaces-feel-better']['blob'], '6a067e906e1346e640a0cda6ed37c5fb793104e4')
        self.assertEqual(icons['licenses']['icon-design']['blob'], '7a909eedf1fcc49ac564ac60dd0528d1ff6478af')
        self.assertIn('.githooks/pre-commit', icons['requirements'])
        nest = self.packs['nestjs-security-diff-review']
        self.assertIn('container', nest['requirements'])
        self.assertIn('danger-full-access', nest['requirements'])
        self.assertIn('environment variables', nest['requirements'])
        self.assertIn('diff review mode only', nest['stages'][1]['task'])
        self.assertFalse(self.entries['nestjs']['installable'])
        terra = self.packs['terraform-change-to-pr']
        self.assertIn('Required for stage 2 only', terra['requirements'])
        self.assertIn('gh', terra['requirements'])
        self.assertIn('real, non-draft', terra['requirements'])
        self.assertIn('2026-09-13', terra['requirements'])
        self.assertIn('full-send', terra['conflicts'])
        workbook = self.packs['workbook-build-then-audit']
        self.assertEqual(self.entries['xlsx']['license']['spdx_id'], 'Apache-2.0')
        self.assertFalse(self.entries['xlsx']['installable'])
        self.assertIn('Apache-2.0', workbook['requirements'])
        members = {skill for pack in self.packs.values() for skill in pack['skills']}
        self.assertNotIn('threejs-cinematic-scenes', members)
        prior = {
            'react-motion', 'industrial-motion', 'article-to-presentation', 'evidence-to-article',
            'clear-website-interactions', 'nestjs-then-verify', 'verify-then-file-pr',
            'interaction-spec-to-polish-review',
        }
        self.assertTrue(prior.issubset(self.packs))
        self.assertEqual(self.packs['nestjs-then-verify']['skills'], ['nestjs', 'verification-before-completion'])
        self.assertTrue(self.packs['article-to-presentation']['downloadable'])
        report = (skills.ROOT / 'reports/2026-12-27-weekly.md').read_text()
        self.assertIn('godot-2d-audit-fix', report)
        self.assertIn('polish-findings-to-icon-fix', report)
        self.assertIn('nestjs-security-diff-review', report)
        self.assertIn('terraform-change-to-pr', report)
        self.assertIn('workbook-build-then-audit', report)
        self.assertIn('threejs-cinematic-scenes', report)
        self.assertIn('Kept separate', report)
        self.assertNotIn('No new combinations', report)


if __name__ == '__main__':
    unittest.main()
