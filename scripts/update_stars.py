"""Collect one GitHub star count per catalogue repository and UTC day."""
import argparse
from collections import defaultdict
from datetime import datetime, timezone
from http.client import HTTPException
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from report import api
from skills import ROOT, catalogue


def collect(entries, previous, now, get):
    # Some reviews took multiple readings on the same date without recording a
    # time. Only use an unambiguous catalogue count as a historical baseline.
    baselines = defaultdict(lambda: defaultdict(set))
    for skill in entries:
        baselines[skill['repo'].lower()][skill['observed_at'][:10]].add(skill['stars'])

    today = now.date().isoformat()
    repositories = {}
    failures = {}
    for repo, dates in sorted(baselines.items()):
        counts = {day: next(iter(values)) for day, values in dates.items() if len(values) == 1}
        counts.update(previous.get('repositories', {}).get(repo, {}))
        try:
            stars = get('repos/' + repo)['stargazers_count']
            if type(stars) is not int or stars < 0:
                raise ValueError('invalid star count')
        except (HTTPException, OSError, ValueError, KeyError, TypeError) as error:
            failures[repo] = str(error)
        else:
            counts[today] = stars
        repositories[repo] = dict(sorted(counts.items())[-30:])

    return {
        'updated_at': now.isoformat(timespec='seconds'),
        'unavailable': sorted(failures),
        'repositories': repositories,
    }, failures


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT / 'catalog/star-history.json')
    args = parser.parse_args()
    previous = json.loads(args.output.read_text()) if args.output.exists() else {}
    snapshot, failures = collect(catalogue(), previous, datetime.now(timezone.utc), api)
    for repo, error in failures.items():
        print(f'{repo}: {error}', file=sys.stderr)
    total = len(snapshot['repositories'])
    if total == len(failures):
        parser.exit(1, 'No repositories refreshed. Keeping the previous snapshot.\n')
    temporary = args.output.with_suffix('.tmp')
    temporary.write_text(json.dumps(snapshot, indent=2) + '\n')
    temporary.replace(args.output)
    print(f'Refreshed {total - len(failures)} of {total} repositories.')


if __name__ == '__main__':
    main()
