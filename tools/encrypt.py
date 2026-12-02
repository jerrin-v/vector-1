#!/usr/bin/env python3
"""Encrypts a static site folder so it can sit in a public repo.

Usage:  SITE_PASSWORD='...' python3 tools/encrypt.py <site-folder> <repo-root>

Every file is encrypted with AES-256-GCM. The key comes from the password with
PBKDF2-SHA256 (600,000 rounds). File names are replaced by random names and the
name list itself is encrypted. The password is read from the SITE_PASSWORD
environment variable and is never written to disk.
"""
import os, sys, json, secrets, mimetypes, shutil
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ROUNDS = 600_000
src, root = sys.argv[1], sys.argv[2]
pw = os.environ.get('SITE_PASSWORD')
if not pw:
    sys.exit('Set SITE_PASSWORD first.')
# The salt is kept from the last build, so a visitor who already unlocked the site stays unlocked after an update.
_kj = os.path.join(root, 'd', 'k.json')
salt = bytes.fromhex(json.load(open(_kj))['salt']) if os.path.exists(_kj) else secrets.token_bytes(16)
key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ROUNDS).derive(pw.encode())
aes = AESGCM(key)

def seal(data):
    iv = secrets.token_bytes(12)
    return iv + aes.encrypt(iv, data, None)

out = os.path.join(root, 'd')
shutil.rmtree(out, ignore_errors=True)
os.makedirs(out)
mimetypes.add_type('image/webp', '.webp'); mimetypes.add_type('font/woff2', '.woff2'); mimetypes.add_type('text/javascript', '.js')
man, n, size = {}, 0, 0
for dp, dn, fn in os.walk(src):
    dn[:] = [x for x in dn if not x.startswith(('.', '_'))]      # skip _source and hidden folders
    for f in sorted(fn):
        if f.startswith('.'):
            continue
        p = os.path.join(dp, f)
        rel = os.path.relpath(p, src).replace(os.sep, '/')
        name = secrets.token_hex(12) + '.bin'
        blob = seal(open(p, 'rb').read())
        open(os.path.join(out, name), 'wb').write(blob)
        typ = mimetypes.guess_type(f)[0] or 'application/octet-stream'
        if typ.startswith('text/') or typ.endswith(('javascript', 'json', 'xml')):
            typ += '; charset=utf-8'
        man[rel] = {'f': name, 't': typ}
        n += 1; size += len(blob)
open(os.path.join(out, 'm.bin'), 'wb').write(seal(json.dumps(man).encode()))
json.dump({'salt': salt.hex(), 'rounds': ROUNDS}, open(os.path.join(root, 'd', 'k.json'), 'w'))
print(f'{n} files encrypted, {size / 1e6:.1f} MB')
