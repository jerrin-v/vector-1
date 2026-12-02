#!/usr/bin/env python3
"""Rewrites the "Latest updates" table in README.md from this repo's history.

Run after each site update is committed, before pushing. The table lists the newest 3 updates on main:
when each was made (UAE time and UTC), what changed (the first line of the commit), its version and the
commit. The version is v1.0.N, where N is the number of site updates up to that commit. Commits that
only save this table are left out. Running it twice changes nothing.

    python3 tools/update-log.py            the history up to HEAD
"""
import datetime, os, re, subprocess, sys

KEEP = 3
START, END = '<!-- latest-updates:start -->', '<!-- latest-updates:end -->'
LOG_SUBJECT = 'README:'
UAE = datetime.timezone(datetime.timedelta(hours=4), 'UAE')
REPO = os.environ.get('GITHUB_REPOSITORY', 'jerrin-v/vector-1')
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
readme = os.path.join(root, 'README.md')
ref = sys.argv[1] if len(sys.argv) > 1 else 'HEAD'
git = lambda *a: subprocess.check_output(['git', '-C', root, *a], text=True, stderr=subprocess.DEVNULL).strip()
DAYS, MONTHS = 'Mon Tue Wed Thu Fri Sat Sun'.split(), 'Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec'.split()


def fmt(d):  # Sat 14 Nov 2026, 9:05:07 AM
    return f'{DAYS[d.weekday()]} {d.day:02d} {MONTHS[d.month - 1]} {d.year}, {(d.hour + 11) % 12 + 1}:{d.minute:02d}:{d.second:02d} {"AM" if d.hour < 12 else "PM"}'


def version(n):  # the last place runs 0-99
    return f'v1.{n // 100}.{n % 100}'


log = [l.split('\t', 2) for l in git('log', '--first-parent', '--format=%H%x09%cI%x09%s', ref).splitlines()]
log = [l for l in log if not l[2].startswith(LOG_SUBJECT)]
rows = []
for i, (sha, when, subject) in enumerate(log[:KEEP]):
    when = datetime.datetime.fromisoformat(when)
    rows.append(f'| {fmt(when.astimezone(UAE))} UAE<br><sub>{fmt(when.astimezone(datetime.timezone.utc))} UTC</sub> '
                f'| {subject.replace("|", chr(92) + "|")} | {version(len(log) - i)} | [`{sha[:7]}`](https://github.com/{REPO}/commit/{sha}) |')
table = '\n'.join(['| Updated | Change | Version | Commit |', '| --- | --- | --- | --- |'] + rows)
text = open(readme).read()
new = re.sub(re.escape(START) + r'.*?' + re.escape(END), lambda m: START + '\n' + table + '\n' + END, text, flags=re.S)
if new != text:
    open(readme, 'w').write(new)
    print('README table updated')
else:
    print('README table already up to date')
