#!/usr/bin/env python3
"""Recompute the script hashes in each page's Content-Security-Policy.

Every inline <script> on the site is allowed by its SHA-256 hash, so any
change to a script needs this run afterwards, or the browser will refuse to
run the changed script. Run from the repository root:

    python3 tools/update-csp.py
"""
import base64, hashlib, re, sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
changed = 0
for page in sorted(root.glob('*.html')):
    s = page.read_text(encoding='utf-8')
    m = re.search(r'(<meta http-equiv="Content-Security-Policy" content=")([^"]*)(")', s)
    if not m or 'script-src' not in m.group(2):
        continue
    hashes = ["'sha256-" + base64.b64encode(hashlib.sha256(x.group(1).encode('utf-8')).digest()).decode() + "'"
              for x in re.finditer(r'<script>(.*?)</script>', s, flags=re.S)]
    policy = re.sub(r"script-src [^;]*", lambda _: 'script-src ' + ' '.join(hashes) + (" 'unsafe-eval'" if "'unsafe-eval'" in m.group(2) else ''), m.group(2))
    if policy != m.group(2):
        page.write_text(s[:m.start(2)] + policy + s[m.end(2):], encoding='utf-8')
        changed += 1
        print('updated', page.name, '(%d scripts)' % len(hashes))
print('done,', changed, 'page(s) changed')
sys.exit(0)
