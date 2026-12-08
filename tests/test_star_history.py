from datetime import datetime, timezone
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import update_stars


class StarHistoryTests(unittest.TestCase):
    now = datetime(2026, 12, 8, 0, 17, tzinfo=timezone.utc)
    entries = [
        dict(repo='Dev/Tools', observed_at='2026-10-21', stars=50),
        dict(repo='dev/tools', observed_at='2026-10-21', stars=51),
        dict(repo='Else/Where', observed_at='2026-12-06', stars=3),
    ]

    def test_shared_repos_partial_failure_and_repeat_run(self):
        calls = []

        def read(path):
            calls.append(path)
            if path.endswith('/where'):
                raise TimeoutError('timeout')
            return {'stargazers_count': 0}

        previous = {'repositories': {'else/where': {'2026-12-07': 2}}}
        snapshot, errors = update_stars.collect(self.entries, previous, self.now, read)
        self.assertEqual(calls, ['repos/dev/tools', 'repos/else/where'])
        self.assertEqual(list(errors), snapshot['unavailable'])
        self.assertEqual(snapshot['repositories']['else/where'], {'2026-12-06': 3, '2026-12-07': 2})
        self.assertEqual(snapshot['repositories']['dev/tools'], {'2026-12-08': 0})
        retry, errors = update_stars.collect(self.entries, snapshot, self.now, lambda _: {'stargazers_count': 5})
        self.assertFalse(errors)
        self.assertEqual(retry['repositories']['dev/tools'], {'2026-12-08': 5})

    def test_history_keeps_last_30_observations(self):
        history = {f'2026-11-{day:02d}': day for day in range(1, 31)}
        previous = {'repositories': {'dev/tools': history}}
        snapshot, _ = update_stars.collect(self.entries[:1], previous, self.now, lambda _: {'stargazers_count': 10})
        days = list(snapshot['repositories']['dev/tools'])
        self.assertEqual((len(days), days[0], days[-1]), (30, '2026-11-02', '2026-12-08'))

    def test_total_failure_leaves_last_snapshot_on_disk(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'stars.json'
            original = json.dumps({'repositories': {'dev/tools': {'2026-12-07': 15}}})
            path.write_text(original)
            with patch.object(sys, 'argv', ['update_stars', '--output', str(path)]), \
                 patch.object(update_stars, 'catalogue', return_value=self.entries), \
                 patch.object(update_stars, 'api', return_value={'stargazers_count': -1}), \
                 self.assertRaises(SystemExit) as stopped:
                update_stars.main()
            self.assertEqual(stopped.exception.code, 1)
            self.assertEqual(path.read_text(), original)
