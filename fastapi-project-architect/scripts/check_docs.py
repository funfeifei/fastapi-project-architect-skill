#!/usr/bin/env python3
"""Check whether documentation accompanies relevant Git changes.

Heuristic only: does not prove semantic accuracy. Use --base for PR comparisons.
"""
import argparse
import subprocess
import sys
from pathlib import Path

RULES = [
    (lambda p: p.startswith(('app/', 'src/app/')) and (p.endswith('.py') or p.endswith('/__init__.py')),
     'docs/architecture/project-structure.md', 'Source structure changed; review project structure'),
    (lambda p: '/api/' in '/' + p or '/presentation/router' in '/' + p,
     'docs/api/overview.md', 'API changed; review API documentation'),
    (lambda p: p in {'pyproject.toml', 'uv.lock', '.env.example', 'Dockerfile', 'compose.yaml'} or p.startswith('deploy/'),
     'docs/development/setup.md', 'Dependencies/configuration changed; review setup documentation'),
]


def git(root, *args):
    return subprocess.run(['git', '-C', str(root), *args], text=True, capture_output=True, check=True).stdout


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--base', help='Git base ref for CI/PR diff')
    parser.add_argument('--strict', action='store_true', help='Fail if required docs not changed')
    args = parser.parse_args()
    root = args.root.resolve()
    try:
        if args.base:
            changed = git(root, 'diff', '--name-only', '--diff-filter=ACDMRT', f'{args.base}...HEAD').splitlines()
        else:
            changed = git(root, 'diff', '--name-only', 'HEAD').splitlines()
            changed += git(root, 'ls-files', '--others', '--exclude-standard').splitlines()
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        print(f'Unable to inspect Git changes: {exc}', file=sys.stderr)
        return 2
    changed = set(changed)
    source_changes = [p for p in changed if not p.startswith(('docs/', 'tests/')) and p != 'AGENTS.md']
    if not source_changes:
        print('No relevant source changes.')
        return 0
    required = {'docs/progress/CURRENT_STATUS.md', 'docs/changes/CHANGELOG.md'}
    for path in source_changes:
        for predicate, doc, _ in RULES:
            if predicate(path):
                required.add(doc)
    # Feature-specific documentation cannot be inferred reliably from paths.
    missing = [p for p in sorted(required) if not (root / p).is_file()]
    stale = [p for p in sorted(required) if p not in changed]
    for path in missing:
        print('MISSING:', path)
    for path in stale:
        print('NOT UPDATED:', path)
    if missing:
        return 1
    if args.strict and stale:
        return 1
    print('Document check complete; manually review content accuracy and feature docs.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
