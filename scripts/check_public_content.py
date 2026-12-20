#!/usr/bin/env python3
"""Block content that must not reach a public site.

Generic checks live here. Private names (employer, internal products, private
repos, colleagues) go in .sensitive-patterns.local, one regex per line; that
file is git-ignored so the names themselves never become public.
"""
import html
import pathlib
import re
import sys

GENERIC = {
    'local path': r'/Users/[A-Za-z]|/home/[a-z]|/private/tmp/',
    'private artifact link': r'claude\.ai/artifact',
    'email (use the GitHub noreply address)': r'[\w.+-]+@(?!users\.noreply\.github\.com\b)[\w-]+\.[\w.]+',
    'secret-looking token': r'ghp_[A-Za-z0-9]{20}|github_pat_|\bsk-[A-Za-z0-9]{20}|AKIA[0-9A-Z]{16}',
}


def load_private(root):
    path = root / '.sensitive-patterns.local'
    if not path.exists():
        print('note: .sensitive-patterns.local not found; private-name check skipped', file=sys.stderr)
        return {}
    pats = {}
    for line in path.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith('#'):
            pats['private pattern #%d' % (len(pats) + 1)] = line
    return pats


def main(files):
    root = pathlib.Path(__file__).resolve().parent.parent
    checks = {name: re.compile(p) for name, p in GENERIC.items()}
    checks.update({name: re.compile(p, re.I) for name, p in load_private(root).items()})
    bad = 0
    for f in files:
        text = html.unescape(pathlib.Path(f).read_text(errors='replace'))
        for name, rx in checks.items():
            for m in rx.finditer(text):
                line = text.count('\n', 0, m.start()) + 1
                print('%s:%d: %s' % (f, line, name))
                bad += 1
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
