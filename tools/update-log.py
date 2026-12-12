#!/usr/bin/env python3
"""Rewrites the "Latest updates" table in README.md from this repo's history.

Run after each site update is committed, before pushing. The table lists the newest 3 updates on main:
when each was made (UAE time and UTC), what changed (the first line of the commit), its version and the
commit. The version comes from the number of site updates up to that commit and tools/versions.txt
(v1.0.1 ... v1.0.33, then v2.0.1 ...). Commits that only save this table ("README:") or only archive an
old release ("Archive:") are left out. Running it twice changes nothing.

    python3 tools/update-log.py            the history up to HEAD
"""
import datetime, os, re, subprocess, sys

KEEP = 3
START, END = '<!-- latest-updates:start -->', '<!-- latest-updates:end -->'
SKIP = ("README:", "Archive:", "Start fresh")
BEFORE = 45  # site updates made before the repo started fresh on 12 Dec 2026 (v1.0.1 ... v3.0.1); see tools/earlier-updates.md
UAE = datetime.timezone(datetime.timedelta(hours=4), 'UAE')
REPO = os.environ.get('GITHUB_REPOSITORY', 'jerrin-v/vector-1')
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
readme = os.path.join(root, 'README.md')
ref = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
git = lambda *a: subprocess.check_output(['git', '-C', root, *a], text=True, stderr=subprocess.DEVNULL).strip()
DAYS, MONTHS = 'Mon Tue Wed Thu Fri Sat Sun'.split(), 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def fmt(d):  # Sat 14 Nov 2026, 9:05:07 AM
    return f'{DAYS[d.weekday()]} {d.day:02d} {MONTHS[d.month - 1]} {d.year}, {(d.hour + 11) % 12 + 1}:{d.minute:02d}:{d.second:02d} {"AM" if d.hour < 12 else "PM"}'


MAJORS = sorted((int(a), int(b)) for a, b in (l.split()[:2] for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'versions.txt'))
                                                if l.strip() and not l.startswith('#')))


def version(n):  # n = site updates up to and including this one; the last place runs 0-99
    major, base = max((m for m in MAJORS if n > m[1]), key=lambda m: m[1])
    k = n - base
    return f'v{major}.{k // 100}.{k % 100}'


log = [l.split('\t', 2) for l in git('log', '--first-parent', '--format=%H%x09%cI%x09%s', ref).splitlines()]
log = [l for l in log if not l[2].startswith(SKIP)]
rows = []
for i, (sha, when, subject) in enumerate(log[:KEEP]):
    when = datetime.datetime.fromisoformat(when)
    rows.append(f'| {fmt(when.astimezone(UAE))} UAE<br><sub>{fmt(when.astimezone(datetime.timezone.utc))} UTC</sub> '
                f'| {subject.replace("|", chr(92) + "|")} | {version(BEFORE + len(log) - i)} | [`{sha[:7]}`](https://github.com/{REPO}/commit/{sha}) |')
EARLIER = os.path.join(root, 'tools', 'earlier-updates.md')
if len(rows) < KEEP and os.path.exists(EARLIER):
    rows += [l.strip() for l in open(EARLIER, encoding='utf-8') if l.startswith('| ')][:KEEP - len(rows)]
table = '\n'.join(['| Updated | Change | Version | Commit |', '| --- | --- | --- | --- |'] + rows)
text = open(readme).read()
new = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda m: START + '\n' + table + '\n' + END, text, flags=re.S)
if new != text:
    open(readme, 'w').write(new)
    print('README table updated')
else:
    print('README table already up to date')
