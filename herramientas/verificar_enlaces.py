"""Static link check for a plain HTML site: every href/src and every JS location
assignment to a .html must point to an existing file, with the exact case
(GitHub Pages is case-sensitive, Windows is not)."""
import os, re, sys, posixpath
from urllib.parse import unquote
root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
files = set()
for d, _, fs in os.walk(root):
    if "/.git" in d.replace("\\", "/"): continue
    for f in fs:
        files.add(os.path.relpath(os.path.join(d, f), root).replace("\\", "/"))
pat = re.compile(r'''(?:href|src)\s*=\s*["']([^"'#?]+)|location(?:\.href)?\s*=\s*["']([^"'#?]+)|\.assign\(\s*["']([^"'#?]+)|window\.open\(\s*["']([^"'#?]+)''')
bad = []
for f in sorted(files):
    if not f.endswith(".html"): continue
    text = open(os.path.join(root, f), encoding="utf-8", errors="replace").read()
    for n, line in enumerate(text.splitlines(), 1):
        for m in pat.finditer(line):
            url = next(g for g in m.groups() if g)
            if re.match(r"^(https?:|mailto:|tel:|data:|javascript:|//|\$\{)", url) or not url.strip(): continue
            target = posixpath.normpath(posixpath.join(posixpath.dirname(f), unquote(url)))
            if target.endswith("/") or target == ".": target = posixpath.join(target, "index.html")
            if target not in files:
                hint = [x for x in files if x.lower() == target.lower()]
                bad.append(f"{f}:{n}  {url}  ->  {target}{'  (case: ' + hint[0] + ')' if hint else ''}")
if bad:
    print("\n".join(bad))
print(f"{len(bad)} broken links")
sys.exit(1 if bad else 0)
