"""Stage a private Librarian setup for an approved, existing Hermes profile."""
import argparse
import json
from pathlib import Path

from catalog import ROOT, catalog, select

TEMPLATES = ROOT / 'templates/librarian'


def provision(profile, vault, create=False, apply=False):
    profile, vault = profile.expanduser(), vault.expanduser()
    for path in (profile, vault):
        if not path.is_absolute() or path.resolve() != path or path.is_relative_to(ROOT):
            raise ValueError('Use absolute, non-symlink paths outside Sentido')
    if profile.parent.name != 'profiles' or not (profile / 'profile.yaml').is_file():
        raise ValueError('Expected a named Hermes profile from hermes profile show')
    if vault.is_relative_to(profile.parent.parent) or profile.is_relative_to(vault) or ROOT.is_relative_to(vault):
        raise ValueError('Keep vault, Hermes home and checkout separate')
    if any((parent / '.git').exists() for parent in [vault, *vault.parents]):
        raise ValueError('Choose a private vault outside Git checkouts')
    registry = profile / 'vaults.json'
    identity = profile / 'SOUL.md'
    if (identity.is_symlink() or registry.is_symlink() or not identity.is_file()
            or identity.stat().st_nlink != 1):
        raise ValueError('Unsafe or missing profile files')
    section = (TEMPLATES / 'identity.md').read_text(encoding='utf8').replace('{{registry}}', str(registry))
    soul = identity.read_text(encoding='utf8')
    if '## Sentido Librarian' in soul and section.strip() not in soul:
        raise ValueError('Identity differs; reconcile manually')
    files = {}
    if registry.exists():
        data = json.loads(registry.read_text(encoding='utf8'))
        if data['vaults'][data['active']]['path'] != str(vault):
            raise ValueError('Refusing to switch existing vault')
    else:
        data = {'active': 'primary', 'vaults': {'primary': {
            'path': str(vault), 'sources': [], 'schedule': None}}}
        files[registry] = json.dumps(data, indent=2) + '\n'
    if create and not vault.exists() and not registry.exists():
        if not vault.parent.is_dir():
            raise ValueError('Choose an existing parent folder')
        files[vault / 'SCHEMA.md'] = (TEMPLATES / 'SCHEMA.md').read_text(encoding='utf8')
        files[vault / 'index.md'] = '# Research\n\n[[SCHEMA]] · [[log]]\n'
        files[vault / 'log.md'] = '# Activity\n\nInitialized [[index]].\n'
    else:
        if create and not registry.exists():
            raise ValueError('Vault exists; review before connecting')
        for name in ('SCHEMA.md', 'index.md', 'log.md'):
            path = vault / name
            if path.is_symlink() or not path.is_file():
                raise ValueError(f'Existing vault needs a regular {name}; no changes made')
    _, roles = catalog()
    for name in select(roles, ['librarian', 'researcher'])['required']:
        target = profile / 'skills/sentido' / name / 'SKILL.md'
        source = (ROOT / 'skills' / name / 'SKILL.md').read_text(encoding='utf8')
        if target.resolve() != target or target.is_symlink():
            raise ValueError('Unsafe skill path')
        matches = list((profile / 'skills').glob(f'**/{name}/SKILL.md'))
        if matches and (matches != [target] or target.read_text(encoding='utf8') != source):
            raise ValueError(f'Reconcile existing skill first: {name}')
        if not matches:
            files[target] = source
    append = section.strip() not in soul
    plan = {'create': list(map(str, files)), 'append_identity': append, 'apply': apply}
    if apply:
        if vault / 'SCHEMA.md' in files:
            vault.mkdir(mode=0o700)
            for folder in ('raw', 'concepts', 'comparisons', 'hypotheses', 'experiments'):
                (vault / folder).mkdir(mode=0o700)
        for path, text in files.items():
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open('x', encoding='utf8') as out:
                out.write(text)
        if append:
            with identity.open('a', encoding='utf8') as out:
                out.write('\n\n' + section)
    return plan


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--profile-dir', required=True, type=Path)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--new', type=Path)
    group.add_argument('--connect', type=Path)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    try:
        print(json.dumps(provision(args.profile_dir, args.new or args.connect,
                                   bool(args.new), args.apply), indent=2))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.error(str(exc))
