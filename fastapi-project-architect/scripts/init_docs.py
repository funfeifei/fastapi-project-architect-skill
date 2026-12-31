#!/usr/bin/env python3
"""Initialize a non-destructive documentation layout for a FastAPI project."""
import argparse
from pathlib import Path

DOCS = {
    'docs/architecture/overview.md': '# Architecture Overview\n\nDescribe components and dependencies based on implemented code.\n',
    'docs/architecture/project-structure.md': '# Project Structure\n\nUpdate this tree whenever source paths change.\n',
    'docs/development/setup.md': '# Development Setup\n\nWSL/Linux; run `uv sync` then `uv run pytest`.\n',
    'docs/development/conventions.md': '# Development Conventions\n\nRecord project-specific coding and testing conventions.\n',
    'docs/api/overview.md': '# API Overview\n\nList implemented endpoints only.\n',
    'docs/features/README.md': '# Features\n\nLink completed feature documentation here.\n',
    'docs/changes/CHANGELOG.md': '# Changelog\n\n## Unreleased\n\n- Initial documentation scaffold.\n',
    'docs/progress/CURRENT_STATUS.md': '# Current Status\n\n## Completed\n\n- Documentation initialized.\n\n## Open work\n\n- Verify project-specific content.\n\n## Verification\n\n- Not run.\n',
}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('root', type=Path)
    parser.add_argument('--profile', choices=['lite', 'enterprise'], default='lite')
    args = parser.parse_args()
    root = args.root.resolve()
    chosen = DOCS if args.profile == 'enterprise' else {k: v for k, v in DOCS.items() if k in {
        'docs/architecture/project-structure.md', 'docs/changes/CHANGELOG.md', 'docs/progress/CURRENT_STATUS.md'}}
    for rel, content in chosen.items():
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if not target.exists():
            target.write_text(content, encoding='utf-8')
            print('created', rel)
        else:
            print('preserved', rel)
    source = Path(__file__).resolve().parent.parent / 'assets' / 'AGENTS.md'
    agent = root / 'AGENTS.md'
    if not agent.exists():
        agent.write_text(source.read_text(encoding='utf-8'), encoding='utf-8')
        print('created AGENTS.md')
    else:
        print('preserved AGENTS.md')


if __name__ == '__main__':
    main()
