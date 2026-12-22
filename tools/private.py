#!/usr/bin/env python3
"""Private pages: stored encrypted in p/, readable only with the key inside the link.

    python3 tools/private.py new                      make a new key
    python3 tools/private.py seal KEY page.html       encrypt a page for that key
    python3 tools/private.py open KEY page.html       decrypt it again, to edit it

The link to send is https://gararizosgeorge.com/p/#KEY
Never commit a key or a decrypted page: this repository is public.
Needs: pip install cryptography
"""
import base64, hashlib, os, re, secrets, sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

root = Path(__file__).resolve().parent.parent
shell = root / 'p' / 'index.html'

def place(key):
    return root / 'p' / (hashlib.sha256(('id:' + key).encode()).hexdigest()[:24] + '.dat')

def cipher(key):
    return AESGCM(hashlib.sha256(('key:' + key).encode()).digest())

def script_hashes(s):
    return ["'sha256-" + base64.b64encode(hashlib.sha256(x.encode()).digest()).decode() + "'"
            for x in re.findall(r'<script>(.*?)</script>', s, flags=re.S)]

def own_policy(page):
    """The page carries its own policy too: list its current scripts there."""
    m = re.search(r'(<meta http-equiv="Content-Security-Policy" content="[^"]*?script-src )([^;"]*)', page)
    if not m:
        return page
    ev = " 'unsafe-eval'" if "'unsafe-eval'" in m.group(2) else ''
    return page[:m.start(2)] + ' '.join(script_hashes(page)) + ev + page[m.end(2):]

def allow(hashes):
    s = shell.read_text(encoding='utf-8')
    m = re.search(r"script-src ([^;]*)", s)
    keep = [x for x in m.group(1).split() if x.startswith("'sha256-")]
    allh = list(dict.fromkeys(script_hashes(s) + keep + hashes))
    shell.write_text(s[:m.start(1)] + ' '.join(allh) + " 'unsafe-eval'" + s[m.end(1):], encoding='utf-8')

if len(sys.argv) < 2 or sys.argv[1] not in ('new', 'seal', 'open'):
    sys.exit(__doc__)
if sys.argv[1] == 'new':
    print(secrets.token_urlsafe(16).replace('_', 'x').replace('-', 'y'))
elif sys.argv[1] == 'seal':
    key, page = sys.argv[2], Path(sys.argv[3]).read_text(encoding='utf-8')
    page = own_policy(page)
    iv = os.urandom(12)
    place(key).write_bytes(iv + cipher(key).encrypt(iv, page.encode(), None))
    allow(script_hashes(page))
    print('sealed', place(key).name)
else:
    b = place(sys.argv[2]).read_bytes()
    Path(sys.argv[3]).write_bytes(cipher(sys.argv[2]).decrypt(b[:12], b[12:], None))
    print('opened', sys.argv[3])
