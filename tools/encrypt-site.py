#!/usr/bin/env python3
"""Builds the password-protected GitHub Pages copy of the Vector 1 website. Runs in the "Publish site" workflow.

    SITE_USERS=... python3 tools/encrypt-site.py <opened-site-folder> <output-folder>

Sign-in: SITE_USERS holds one or more "username:password" pairs (one per line, or comma separated; user names are not
case-sensitive, passwords are; each password at least 8 characters). One content key encrypts every file
(AES-256-GCM). It is derived from all the pairs (PBKDF2-SHA256), so it stays the same between builds and visitors stay
signed in. For each pair that key is wrapped with a key made from "username + password" (PBKDF2-SHA256,
600,000 rounds, salt fixed per pair). No user names or passwords are stored in the output.
Fallback: without SITE_USERS, SITE_PASSWORD alone works as a password with an empty user name.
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

pairs = []
for item in os.environ.get('SITE_USERS', '').replace('\r', '\n').replace(',', '\n').split('\n'):
    item = item.strip()
    if not item:
        continue
    if ':' not in item:
        sys.exit('SITE_USERS: every entry must be username:password.')
    u, p = item.split(':', 1)
    pairs.append((u.strip().lower(), p))
if not pairs and os.environ.get('SITE_PASSWORD'):
    pairs = [('', os.environ['SITE_PASSWORD'])]
if not pairs:
    sys.exit('Set the SITE_USERS secret (username:password, one per line).')
if any(len(p) < 8 for _, p in pairs) or any(not u for u, _ in pairs if os.environ.get('SITE_USERS')):
    sys.exit('SITE_USERS: every entry needs a user name and a password of at least 8 characters.')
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
