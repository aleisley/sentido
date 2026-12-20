"""Preview Sentido's domain index and role selections. No installation or network."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def catalog(root=ROOT):
    names = {p.parent.name for p in (root / 'skills').glob('*/SKILL.md')}
    domains, roles = {}, {}

    def checked(items, path):
        if (not isinstance(items, list) or not all(isinstance(x, str) and x in names for x in items)
                or len(items) != len(set(items))):
            raise ValueError(f'Invalid, duplicate or missing skill in {path}')
        return sorted(items)

    for path in [root / 'core/skills.json', *sorted(root.glob('domains/*/skills.json'))]:
        key = path.parent.name
        if key in domains:
            raise ValueError(f'Duplicate domain: {key}')
        domains[key] = checked(json.loads(path.read_text()), path)
    missing = names.difference(*domains.values())
    if missing:
        raise ValueError(f'Unclassified skills: {sorted(missing)}')
    for path in sorted(root.glob('roles/*.json')):
        data = json.loads(path.read_text())
        if not isinstance(data, dict) or set(data) != {'required', 'optional'}:
            raise ValueError(f'Invalid role: {path}')
        role = {k: checked(v, path) for k, v in data.items()}
        if set(role['required']).intersection(role['optional']):
            raise ValueError(f'A skill cannot be both required and optional: {path}')
        roles[path.stem] = role
    return domains, roles


def select(roles, selected):
    required, optional = set(), set()
    for name in selected:
        required.update(roles[name]['required'])
        optional.update(roles[name]['optional'])
    return {'required': sorted(required), 'optional': sorted(optional - required)}


if __name__ == '__main__':
    domains, roles = catalog()
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--role', choices=roles, action='append')
    group.add_argument('--domain', choices=domains)
    args = parser.parse_args()
    if args.role:
        result = select(roles, args.role)
    elif args.domain:
        result = domains[args.domain]
    else:
        result = {'domains': domains, 'roles': roles}
    print(json.dumps(result, indent=2))
