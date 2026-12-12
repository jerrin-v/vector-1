#!/usr/bin/env python3
"""Builds the password-protected GitHub Pages copy of the Vector 1 website. Runs in the "Publish site" workflow.

    SITE_USERS=... python3 tools/encrypt-site.py <opened-site-folder> <output-folder>

Sign-in: SITE_USERS holds one or more "username:password" pairs (one per line, or comma separated; user names are not
case-sensitive, passwords are; each password at least 8 characters). One content key encrypts every file
(AES-256-GCM). It is derived from all the pairs (PBKDF2-SHA256), so it stays the same between builds and visitors stay
signed in. For each pair that key is wrapped with a key made from "username + password" (PBKDF2-SHA256,
600,000 rounds, salt fixed per pair). No user names or passwords are stored in the output.
Secrets are read from the environment only. They are never printed or written to disk.

The output holds the sign-in page, the unlock worker (sw.js), the sign-in page's font and picture (a/) and d/:
every site file encrypted under a random name, the encrypted file list (m.bin) and the wrapped keys (k.json).
"""
import base64, hashlib, json, mimetypes, os, random, secrets, shutil, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROUNDS = 600_000
if len(sys.argv) != 3:
    sys.exit('usage: python3 tools/encrypt-site.py <opened-site-folder> <output-folder>')
src, out = sys.argv[1], sys.argv[2]
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

def fail(msg):
    sys.exit('site-lock: ' + msg)


# SITE_USERS: one "user name:password" per line. Lines starting with # and empty lines are skipped. Each line is split
# at its first colon. User names count without capitals; passwords exactly as typed (spaces at the very start and end
# are dropped). At least 2 characters for a name and 8 for a password. A name can be there only once.
pairs, seen = [], set()
for no, line in enumerate(os.environ.get('SITE_USERS', '').replace('\r', '').split('\n'), 1):
    line = line.strip()
    if not line or line.startswith('#'):
        continue
    if ':' not in line:
        fail(f'line {no}: no colon between the user name and the password')
    u, p = line.split(':', 1)
    u, p = u.strip().lower(), p.strip()
    if len(u) < 2:
        fail(f'line {no}: the user name needs at least 2 characters')
    if len(p) < 8:
        fail(f'line {no}: the password needs at least 8 characters')
    if u in seen:
        fail(f'line {no}: the user name is there twice')
    seen.add(u); pairs.append((u, p))
if not pairs:
    fail('SITE_USERS is empty. It needs at least one user name:password line.')
if not os.path.isfile(os.path.join(src, 'index.html')):
    sys.exit('The opened site has no index.html.')

sha = lambda s: hashlib.sha256(s.encode()).digest()
pbk = lambda secret, salt: hashlib.pbkdf2_hmac('sha256', secret.encode(), salt, ROUNDS, 32)
cred = lambda u, p: u + '\n' + p

# Content key: the same while the sign-in list is unchanged, so a visitor stays signed in after an update.
key = pbk('\0'.join(sorted(cred(u, p) for u, p in pairs)), sha('vector-1 content key v1'))
slots = []
for u, p in pairs:
    c = cred(u, p)
    kek = AESGCM(pbk(c, sha('vector-1 site salt v1\0' + c)[:16]))
    iv = secrets.token_bytes(12)
    slots.append(base64.b64encode(iv + kek.encrypt(iv, key, None)).decode())
random.shuffle(slots)
aes = AESGCM(key)


def seal(data):
    iv = secrets.token_bytes(12)
    return iv + aes.encrypt(iv, data, None)


shutil.rmtree(out, ignore_errors=True)
d = os.path.join(out, 'd')
os.makedirs(d)
for f in ('index.html', 'sw.js', '404.html'):
    shutil.copy(os.path.join(root, f), out)
shutil.copytree(os.path.join(root, 'a'), os.path.join(out, 'a'))
open(os.path.join(out, '.nojekyll'), 'w').close()

mimetypes.add_type('image/webp', '.webp'); mimetypes.add_type('font/woff2', '.woff2'); mimetypes.add_type('text/javascript', '.js'); mimetypes.add_type('application/pdf', '.pdf')
man, n, size = {}, 0, 0
for dp, dn, fn in os.walk(src):
    dn[:] = [x for x in dn if not x.startswith(('.', '_'))]
    for f in sorted(fn):
        if f.startswith('.'):
            continue
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, src).replace(os.sep, '/')
        name = secrets.token_hex(12) + '.bin'
        blob = seal(open(p, 'rb').read())
        open(os.path.join(d, name), 'wb').write(blob)
        man[rel] = {'f': name, 't': mimetypes.guess_type(f)[0] or 'application/octet-stream'}
        n += 1; size += len(blob)
open(os.path.join(d, 'm.bin'), 'wb').write(seal(json.dumps(man).encode()))
json.dump({'v': 2, 'rounds': ROUNDS, 'slots': slots}, open(os.path.join(d, 'k.json'), 'w'))
print(f'{n} files encrypted ({size / 1e6:.1f} MB) for {len(pairs)} sign-in(s)')
