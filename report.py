"""Read-only project signals. Never import or execute the target's code."""
import argparse
import json
import os
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parent
SKIP = {'.git', 'node_modules', 'vendor', 'dist', 'build', 'target', 'venv', '__pycache__'}
SIGNALS = {'pyproject.toml': 'python', 'requirements.txt': 'python', 'setup.py': 'python',
           'tsconfig.json': 'typescript', 'package.json': 'javascript', 'go.mod': 'go',
           'Cargo.toml': 'rust', 'pom.xml': 'java', 'Dockerfile': 'docker', 'Gemfile': 'ruby'}
GUIDES = {'AGENTS.md', 'CLAUDE.md', 'HERMES.md', '.hermes.md'}


def preset_roles(path):
    if not path:
        return {}
    agents = json.loads(path.read_text(encoding='utf-8'))['agents']
    if not isinstance(agents, dict) or not agents:
        raise ValueError
    result = {}
    for name, spec in agents.items():
        roles = spec['roles']
        if not isinstance(roles, list) or not roles or not all(
            isinstance(v, str) and re.fullmatch('[a-z][a-z0-9-]{0,47}', v)
            for v in [name, *roles]
        ):
            raise ValueError
        result[name] = {'roles': roles, 'provider': 'unverified', 'profile': 'unverified'}
    return result


def report(root, preset=None):
    if not root.is_dir():
        raise NotADirectoryError
    evidence, guides, checks = {}, [], []
    limited = False

    def fail(error):
        raise error

    for index, (folder, dirs, files) in enumerate(os.walk(root, onerror=fail)):
        if index >= 2000:
            limited = True
            break
        here = Path(folder)
        dirs[:] = sorted(d for d in dirs if d not in SKIP and not d.startswith('.')
                         and not (here / d).is_symlink())
        for name in sorted(files):
            path = here / name
            if path.is_symlink() or not path.is_file():
                continue
            rel = str(path.relative_to(root))
            if name in GUIDES:
                guides.append(rel)
            if name in {'Makefile', 'justfile', 'tox.ini', 'pytest.ini', 'package.json', 'README.md'}:
                checks.append(rel)
            if name in SIGNALS:
                evidence.setdefault(SIGNALS[name], []).append(rel)
    return {'mode': 'observe', 'agents': preset_roles(preset), 'guides': guides,
            'inspect_for_commands': checks, 'directory_limit_reached': limited,
            'stack_signals': evidence, 'practice_availability': {
                key: 'available' if (ROOT / 'practices' / (key + '.md')).is_file() else 'missing'
                for key in evidence},
            'next': 'Check applicable guides against the code.' if guides else
                    'Infer conventions from source, tests and CI. No onboarding files required.'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('--preset', type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(report(args.project, args.preset), indent=2, sort_keys=True))
    except (OSError, ValueError, KeyError, TypeError):
        parser.error('Check project access and preset format; expected an agents map with role lists.')
