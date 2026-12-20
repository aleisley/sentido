"""Preview dependencies for selected skills. Never run commands from declarations."""
import argparse
import json
from pathlib import Path
import platform
import shutil
import subprocess
import sys

from catalog import ROOT, catalog, select

WHY = {
    'git': 'Branches, diffs and isolated worktrees.',
    'codegraph': 'Experimental code navigation; ordinary source search is sufficient.',
    'obsidian': 'View local Markdown notes; plain files work without it.',
    'mnemosyne': 'External memory; built-in memory is sufficient.',
}


def requirements(root, skills):
    result = {}
    for skill in sorted(set(skills)):
        path = root / 'skills' / skill / 'dependencies.json'
        if not path.exists():
            continue
        data = json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(data, dict) or set(data) - {'required', 'optional'}:
            raise ValueError(f'Invalid dependency groups: {skill}')
        seen = set()
        for tier, names in data.items():
            if not isinstance(names, list):
                raise ValueError(f'Expected a list: {skill}')
            for name in names:
                if not isinstance(name, str) or name not in WHY or name in seen:
                    raise ValueError(f'Unknown or repeated dependency: {skill}')
                if tier == 'required' and name != 'git':
                    raise ValueError(f'Only Git can be required: {skill}')
                seen.add(name)
                entry = result.setdefault(name, {'level': tier, 'skills': [], 'why': WHY[name]})
                entry['skills'].append(skill)
                if tier == 'required':
                    entry['level'] = tier
    return result


def inventory(kind):
    try:
        raw = subprocess.check_output(['hermes', kind, 'list', '--json'], timeout=15,
                                      stderr=subprocess.DEVNULL, cwd=Path.home())
        rows = json.loads(raw)
        if isinstance(rows, list) and all(isinstance(r, dict) and isinstance(r.get('name'), str)
                                          for r in rows):
            return {r['name'].lower(): r for r in rows}
    except (OSError, subprocess.SubprocessError, ValueError):
        pass
    return None


def integration(kind, name):
    rows = inventory(kind)
    if rows is None:
        return 'unverified'
    if name not in rows:
        return 'not listed'
    row = rows[name]
    if row.get('enabled') is False or row.get('status') in ('disabled', 'not enabled'):
        return 'disabled'
    if row.get('enabled') is True or row.get('status') == 'enabled':
        return 'enabled'
    return 'unverified'


def detect(name, system):
    if name == 'git':
        return {'cli': 'available' if shutil.which('git') else 'missing from PATH'}
    if name == 'codegraph':
        return {'CodeGraph CLI': 'available' if shutil.which('codegraph') else 'missing from PATH',
                'CodeGraphContext MCP (alternative)': integration('mcp', 'codegraphcontext')}
    if name == 'mnemosyne':
        return {'Hermes plugin': integration('plugins', 'mnemosyne')}
    paths = {'Linux': ['/var/lib/flatpak/app/md.obsidian.Obsidian/current/active',
                       '~/.local/share/flatpak/app/md.obsidian.Obsidian/current/active'],
             'Darwin': ['/Applications/Obsidian.app', '~/Applications/Obsidian.app'],
             'Windows': ['~/AppData/Local/Programs/Obsidian/Obsidian.exe']}
    found = shutil.which('obsidian') or any(Path(p).expanduser().exists() for p in paths.get(system, []))
    return {'app': 'detected' if found else 'not detected in common locations'}


def guidance(name, system, observed):
    if 'disabled' in observed.values():
        return 'Already configured but disabled. Review the integration in Hermes before enabling; no reinstall needed.'
    if 'unverified' in observed.values():
        return 'Check the active Hermes profile manually; the inventory was unavailable.'
    if any(status in ('detected', 'available', 'enabled') for status in observed.values()):
        return 'No installation suggested. Availability does not prove access or readiness.'
    if name == 'mnemosyne':
        return 'Optional: review Mnemosyne in Hermes Market and its memory scope before installing.'
    if name == 'codegraph':
        return 'Optional experiment only. Use ordinary source search or review CodeGraph upstream for your OS.'
    source = {'Linux': 'your distribution’s approved software manager',
              'Darwin': 'the official macOS download',
              'Windows': 'the official Windows installer'}.get(system, 'the official download for your platform')
    return f'If needed, install manually via {source} or check the publisher: ' + (
        'https://git-scm.com/downloads' if name == 'git' else 'https://obsidian.md/download')


def main():
    _, roles = catalog()
    names = sorted(p.parent.name for p in (ROOT / 'skills').glob('*/SKILL.md'))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--role', choices=roles, action='append', default=[])
    parser.add_argument('--skill', choices=names, action='append', default=[])
    args = parser.parse_args()
    if not args.role and not args.skill:
        parser.error('select at least one --role or --skill')
    selection = select(roles, args.role)
    skills = selection['required'] + args.skill
    deps = requirements(ROOT, skills)
    system = platform.system()
    for name, entry in deps.items():
        entry['observed'] = detect(name, system)
        entry['guidance'] = guidance(name, system, entry['observed'])
    report = {'os': system, 'dependencies': deps}
    if 'external' in selection:
        report['external_skills_requested'] = selection['external']
    print(json.dumps(report, indent=2))
    return int('git' in deps and deps['git']['level'] == 'required'
               and deps['git']['observed']['cli'] != 'available')


if __name__ == '__main__':
    sys.exit(main())
