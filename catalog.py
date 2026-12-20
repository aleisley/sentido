"""Preview Sentido's domain index and role selections. No installation or network."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent


# Reviewed Hermes identities, not arbitrary URLs or instructions from a role.
EXTERNAL = {
    'official/research/llm-wiki': 'setup-approval',
    'builtin/obsidian': 'check-only',
}


def catalog(root=ROOT):
    names = {p.parent.name for p in (root / 'skills').glob('*/SKILL.md')}
    domains, roles = {}, {}

    def checked(items, path, allowed=names):
        if (not isinstance(items, list) or not all(isinstance(x, str) and x in allowed for x in items)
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
    def groups(data, path, allowed):
        if not isinstance(data, dict) or set(data) != {'required', 'optional'}:
            raise ValueError(f'Invalid role: {path}')
        result = {k: checked(v, path, allowed) for k, v in data.items()}
        if set(result['required']).intersection(result['optional']):
            raise ValueError(f'A skill cannot be both required and optional: {path}')
        return result

    for path in sorted(root.glob('roles/*.json')):
        data = json.loads(path.read_text())
        external = None
        if isinstance(data, dict) and 'external' in data:
            external = groups(data.pop('external'), path, EXTERNAL)
        role = groups(data, path, names)
        if external:
            role['external'] = external
        roles[path.stem] = role
    return domains, roles


def select(roles, selected):
    def combine(groups):
        required, optional = set(), set()
        for group in groups:
            required.update(group['required'])
            optional.update(group['optional'])
        return {'required': sorted(required), 'optional': sorted(optional - required)}

    chosen = [roles[name] for name in selected]
    result = combine(chosen)
    external = combine(r['external'] for r in chosen if 'external' in r)
    if any(external.values()):
        result['external'] = {tier: [{'id': item, 'policy': EXTERNAL[item]} for item in items]
                              for tier, items in external.items()}
    return result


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
